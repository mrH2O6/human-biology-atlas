"""Kidney, lung and marrow responses. Independent stage, feedback, direction and reuse checks."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'renaldis':('failure',{'r4_086':'failure acidbase','r4_087':'failure epo'})}
STAGES=[
 [['ระดับเดิม','ระดับเดิม','ใกล้เดิม'],['สมดุล','สมดุล','ใกล้เดิม']],
 [['ยังไม่ชดเชย','ลดลง','ลดลง'],['ลดลง','ยังต่ำ','ขยับขึ้น']],
 [['เพิ่มขึ้น','เพิ่มเล็กน้อย','ลดลง'],['ยังสูง','เพิ่มขึ้น','ขยับขึ้น']],
 [['ลดลง','ลดเล็กน้อย','เพิ่มขึ้น'],['ยังต่ำ','ลดลง','ขยับลง']],
 [['ยังไม่ชดเชย','ลดลง','ลดลง'],['ลดลง','ยังต่ำ','ขยับขึ้น']],
 [['เพิ่มขึ้น','เริ่มรับสัญญาณ','ยังไม่เพิ่ม'],['กระตุ้นต่อ','สร้างเพิ่ม','ทยอยเพิ่ม']],
 [['เคยเพิ่ม','สร้างเพิ่ม','เพิ่มขึ้น'],['ลดจากจุดสูง','กระตุ้นน้อยลง','ยังคงอยู่']],
 [['ไม่เพียงพอ','สัญญาณน้อย','ยังไม่สรุป'],['ไม่เพียงพอ','สร้างไม่ทัน','อาจลดลง']]]
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[])
    def dump():(out/'RC32_BATCH53_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    ids.update(r4_057=['buffer','acidbase'],r4_058=['lungph','buffer'],r4_059=['renalph','buffer'],r4_064=['kidney','renalph'],
      r4_060=['acidosis','lungph'],r4_061=['acidosis','renalph'],r4_063=['alkalosis','renalph'],r6_089=['hypox6','epo'],
      e32=['kidney','epo'],e110=['epo','marrow'],c5_084=['marrow','erypo5'],c5_085=['erypo5','rbc5'],c5_086=['rbc5','hb5'])
    assert len(ids)==15
    with (root/'docs/RC32_BATCH52_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f) if r['group_ref']=='G16'}=={'r4_086','r4_087'}
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B53 starting',w,flush=True)
                pg=b.new_page(viewport=dict(width=w,height=h),has_touch=touch)
                pg.on('pageerror',lambda e:results['errors'].append(str(e)))
                pg.set_default_timeout(6000)
                pg.set_content(html.replace('<head>','<head>'+shim,1),wait_until='domcontentloaded')
                pg.locator('#startupNotice').wait_for(state='hidden')
                pg.context.set_offline(True)
                def ck(k,v):results['checks'][str(w)+' '+k]=bool(v)
                def click(q):
                    e=pg.locator(q).last
                    if touch:e.tap()
                    else:e.click()
                def do(k):click('button[data-ph53="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B53_{w}_{k}.png'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc53');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")


                for term,node in [('ฮอร์โมนสร้างเม็ดเลือดแดง','epo'),('renal anemia','failure'),('renal hypoxia','hypox6'),('ขับกรดสุทธิ','renalph')]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                click('#organlist [data-organ=renalph]');click('#detail [data-ab53=renalph]')
                ck('renal shortcut',pg.locator('[data-topic53=r4_059]').count()==1)
                do('tab0')
                for scene,pair in enumerate(STAGES):
                    do('scene'+str(scene))
                    for phase,expected in enumerate(pair):
                        do('phase'+str(phase))
                        val=pg.evaluate("""([scene,phase,expected])=>{
                         const g=document.querySelector('[data-scene53]'),svg=g.querySelector('svg'),s=q=>svg.querySelector(q);
                         const displayed=[...svg.querySelectorAll('[data-ph53]')].map(x=>[...x.querySelectorAll('text')].at(-1).textContent.replace('pH เลือด · ',''));
                         const direction=key=>{const a=s(key+' path'),b=a.getPointAtLength(0),e=a.getPointAtLength(a.getTotalLength());return [e.x-b.x,e.y-b.y]};
                         let signal=s('[data-signal53]')?.dataset.signal53,loop=s('[data-feedback53]')?.dataset.feedback53;
                         const vectors=scene<5?[direction('[data-control53=lung]'),direction('[data-control53=kidney]')]:[direction('[data-signal53]'),direction('[data-feedback53]')];
                         const correct=scene<5?!signal&&!loop&&vectors.every(p=>p[1]>0)&&svg.textContent.includes('ระบาย CO₂')&&svg.textContent.includes('ขับกรดสุทธิ')&&svg.textContent.includes('CO₂ + H₂O ⇌ H₂CO₃ ⇌ H⁺ + HCO₃⁻'):
                            vectors[0][0]>0&&vectors[1][0]<0&&vectors[1][1]<0&&signal===(scene===7||scene===6&&phase?'limited':'active')&&loop===(scene===6?'restored':'loop');
                         const ok=+g.dataset.scene53===scene&&+g.dataset.phase53===phase&&JSON.stringify(displayed)===JSON.stringify(expected)&&correct&&
                            document.getElementById('stage53').textContent===B53.scenes[scene][3+phase];
                         return {scene,phase,expected,displayed,signal,loop,vectors,ok}
                        }""",[scene,phase,expected])
                        results['observations'].append(dict(w=w,**val))
                        ck('model '+str([scene,phase]),val['ok'])
                        shot('state'+str(scene)+'_'+str(phase))
                for scene,targets in [(0,['r4_058','r4_059','r4_057']),(5,['e32','e110','c5_086'])]:
                    do('scene'+str(scene))
                    for j,link in enumerate(targets):
                        click('g[data-ph53=part'+str(j)+']')
                        ck('hit '+str([scene,j]),pg.locator('#explain53 [data-ph53=go-'+link+']').count()==1)
                pg.locator('g[data-ph53=part0]').press('Enter')
                ck('keyboard select',pg.locator('#explain53 [data-ph53=go-e32]').count()==1)
                do('scene7');do('practice');ck('anemia practice',pg.locator('[data-ph53=q9][aria-current=step]').count()==1)
                do('tab0');do('scene2');do('practice')
                ck('guided practice',pg.locator('button[data-ph53=case1][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,1,1),(0,2,1),(2,3,1),(1,4,0),(0,5,0),(2,6,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy53').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy53').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph53^=guess]:disabled').count()==3 and pg.locator('[data-ph53=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene53="'+str(target)+'"][data-phase53="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy53').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-r4_086')
                ck('reopen renal mechanism',pg.locator('[data-topic53=r4_086]').count()==1)
                do('edge-r4_087');shot('mechanism')
                do('inspect');ck('inspect anemia',pg.locator('[data-scene53="7"]').count()==1)
                do('tab1');do('go-r4_087')
                ck('EPO panel',pg.evaluate("state.view==='renaldis'&&state.edge==='r4_087'"))
                click('#detail [data-ab53=r4_087]')
                do('tab3')
                seq=[['H⁺ เพิ่ม','pH ลดลง','ระบายอากาศถุงลมเพิ่ม','CO₂ ในเลือดลดลง','pH ขยับขึ้น'],['CO₂ ค้าง','pH ลดลง','ไตเพิ่มการขับกรดสุทธิ','HCO₃⁻ ในเลือดเพิ่ม','pH ขยับขึ้น'],['ไตได้รับ O₂ น้อย','ไตหลั่ง EPO เพิ่ม','ไขกระดูกสร้างเม็ดเลือดแดงเพิ่ม','O₂ ถึงไตดีขึ้น','ไตลดการหลั่ง EPO']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick5')
                    ck('distractor '+str(idx),pg.locator('[data-count53="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy53').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc53 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count53="'+str(j+1)+'"]').count()==1 and pg.locator('.taken53').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy53').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count53="0"]').count()==1)
                do('tab4')
                # The anemia shortcut was the last quiz position before leaving the module.
                ck('preserved anemia position',pg.locator('#rc53 [aria-current=step]').get_attribute('data-ph53')=='q9')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc53 [aria-current=step]').get_attribute('data-ph53')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph53')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why53').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic53]').dataset.topic53===B53.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally53').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally53').inner_text())
                do('exit');ck('explore',pg.evaluate("state.edge==='r4_087'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B53.links[id],box=$('detail').querySelector('.guide53');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab53===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B53.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
                })""",[w,ids])
                for view,(source,paths) in ROUTES.items():
                    pg.evaluate("([a,v])=>{select(a,v);if(!arrows)$('toggleEdges').click()}",[source,view])
                    pg.locator('#atlas').scroll_into_view_if_needed()
                    shot(view,'#atlas')

                    ck('inside SVG '+view,pg.evaluate("""()=>[...document.querySelectorAll('#drawing text')].every(t=>{let a=t.getBBox();return a.x>=-1&&a.x+a.width<501&&a.y>=0&&a.y+a.height<=701})"""))
                    for i,ab in paths.items():
                        id=i
                        item=pg.evaluate("""([w,v,id,[a,b]])=>{
                         const g=document.querySelector('#edges [data-edge="'+id+'"]'),p=g.querySelector('.edgevisible'),len=p.getTotalLength(),mat=p.getScreenCTM();
                         const u=p.getPointAtLength(0),t=p.getPointAtLength(len),dist=(q,k)=>Math.hypot(q.x-anchors[k][0],q.y-anchors[k][1]);
                         const fwd=dist(u,a)+dist(t,b),rev=dist(t,a)+dist(u,b);
                         const others=[...document.querySelectorAll('#drawing .hit')].filter(g=>![a,b].includes(g.dataset.hit)).map(g=>g.querySelector('rect').getBBox());
                         const crosses=others.some(r=>Array.from({length:101},(_,j)=>p.getPointAtLength(len*j/100)).some(q=>q.x>=r.x&&q.x<=r.x+r.width&&q.y>=r.y&&q.y<=r.y+r.height));
                         const pt=[.5,.28,.75,.14,.87].map(f=>p.getPointAtLength(f*len).matrixTransform(mat)).find(q=>document.elementFromPoint(q.x,q.y)?.closest('[data-edge]')===g);
                         const marker=p.getAttribute('marker-end'),tag=B53.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           (marker==='url(#arr)'&&!!document.getElementById('arr'))};
                        }""",[w,view,id,ab.split()])
                        if 'x'in item:
                            if touch:pg.touchscreen.tap(item['x'],item['y'])
                            else:pg.mouse.click(item['x'],item['y'])
                        item['activated']=pg.evaluate('id=>state.edge===id',id)
                        results['svg'].append(item)
                    click('#toggleEdges');ck(view+' hidden',pg.locator('#edges [data-edge]').count()==0)
                    click('#toggleEdges');ck(view+' restored',pg.locator('#edges [data-edge]').count()>=len(paths))
                dump();pg.close()
            # Direct opening with the network disabled, without injecting the exam fixture.
            local=b.new_page(viewport=dict(width=1280,height=800))
            local.on('pageerror',lambda e:results['errors'].append(str(e)))
            local.context.set_offline(True)
            local.set_default_timeout(8000)
            local.goto((root/'index.html').resolve().as_uri(),wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph53=launch]').click()


            local.locator('button[data-ph53=scene2]').click()
            local.locator('button[data-ph53=phase1]').click()
            results['checks']['file offline compensation']=local.locator('[data-scene53="2"][data-phase53="1"]').count()==1 and 'ขยับขึ้น' in local.locator('#rc53 .pic49').first.text_content()
            local.locator('button[data-ph53=scene6]').click()
            local.locator('button[data-ph53=phase1]').click()
            results['checks']['file offline feedback']=local.locator('[data-feedback53=restored]').count()==1 and local.locator('[data-signal53=limited]').count()==1
            local.locator('button[data-ph53=tab2]').click()
            local.locator('button[data-ph53=case4]').click()
            local.locator('button[data-ph53=guess0]').click()
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy53').inner_text()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph53=launch]').click()
            local.locator('button[data-ph53=tab2]').click()
            local.locator('button[data-ph53=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy53').count()==0 and local.locator('button[data-ph53=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH53',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[45,6,30,54,48,45]
