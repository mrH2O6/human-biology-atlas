"""Renal perfusion, RAAS and atrial stretch. Test all teaching paths and offline state."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'raasview':('raas',{
 'c5_122':'lowperf raas','c5_123':'raas bp5','c5_124':'ra5 anp','c5_125':'anp bp5',
 'r4_042':'lowperf jg','r4_044':'jg renin','r4_045':'liver agt','r4_046':'renin ang1',
 'r4_047':'agt ang1','r4_048':'ang1 ang2','r4_049':'ace ang2','r4_050':'ang2 aldo',
 'r4_051':'aldo naret','r4_052':'naret volrestore','r4_053':'ang2 volrestore',
 'r4_054':'volrestore jg','r4_055':'anp natriuresis','r4_056':'anp aldo'})}
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH61_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    assert len(ids)==18
    with (root/'docs/RC32_BATCH60_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f)if r['group_ref']=='G27'}=={'c5_122','c5_124'}<=ids.keys()
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B61 starting',w,flush=True)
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
                def do(k):click('button[data-ph61="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B61_{w}_{k}.png'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc61');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")


                for term,node in [('แรงดันไปไตลด','lowperf'),('หัวใจหลั่งฮอร์โมน','anp'),('เอนไซม์จากไต','renin')]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                    click('#organlist [data-organ='+node+']');click('#detail [data-ab61='+node+']')
                    if node!='renin':
                        ck('shortcut '+node,pg.locator('[data-scene61="'+('4'if node=='anp' else '0')+'"]').count()==1)
                        do('exit')
                ck('renin shortcut',pg.locator('[data-topic61=r4_044]').count()==1)
                do('tab0')
                for scene,target in enumerate([0,2,1,0,1,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene61]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place61]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage61').textContent;
                         const ok=+g.dataset.scene61===scene&&+g.dataset.phase61===phase&&nodes.length===3&&+active.dataset.place61===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&Number(svg.querySelector('[data-illustration61]').dataset.illustration61)===scene&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B61.scenes[scene][phase?'effect':'main'])&&text.includes(B61.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        layers=pg.locator('[data-scene61] [data-layer61]').evaluate_all("xs=>xs.map(t=>t.dataset.layer61)")
                        wanted=[['baseP','lowP'],['lackII','madeII'],['rest','narrow'],['basalNa','moreNa'],['restAtrium','stretched'],['stimulated','restored']][scene][phase]
                        ck('evolving picture '+str([scene,phase]),wanted in layers)
                        if phase==1:shot('scene'+str(scene))
                    for j in range(3):
                        sel='g[data-place61="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place61="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model61="'+str([0,1,2,2,3,0][scene])+'"]').count()==1)
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model61]')
                    got=list(map(float,el.get_attribute('data-values61').split('|')))
                    ok=int(el.get_attribute('data-model61'))==m and len(got)==len(expected) and all(abs(a-b)<0.000501 for a,b in zip(got,expected)) and answer in pg.locator('#result61').text_content()
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                def layer(k):return pg.locator('[data-layer61='+k+']').count()==1
                for m,controls in enumerate([['low','stretch','osm'],['agt','ren','ace'],['ang','cortex','tubule'],['fill','gland','renal']]):
                    do('model'+str(m))
                    for i in range(8):
                        for bit,key in zip(f'{i:03b}',controls):do(key+bit)
                        if m==0:
                            bits=list(map(int,f'{i:03b}'))
                            model(m,[i]+bits,'สิ่งกระตุ้นของ' if i else 'ไม่มีสิ่งกระตุ้นเพิ่ม')
                            ck('inputs '+str(i),all(layer('input'+str(j)+'v'+str(n))for j,n in enumerate(bits)))
                            if i>=6:ck('no net '+str(i),'สรุปผลสุทธิไม่ได้' in pg.locator('#result61').inner_text())
                        elif m==1:
                            model(m,[i,int(i>=6),int(i==7)],'สร้างได้ทั้ง Ang I และ Ang II' if i==7 else 'สร้างได้ถึง Ang I' if i==6 else 'ยังสร้าง Ang I ไม่ได้')
                            ck('substrate '+str(i),layer('madeI')==(i>=6) and layer('madeII')==(i==7))
                        elif m==2:
                            model(m,[i,int(i>=4),int(i>=6),int(i==7)],'หลอดเลือดหดและเก็บ Na⁺ เพิ่ม' if i==7 else 'Aldo เพิ่ม แต่ท่อไตไม่ตอบสนอง' if i==6 else 'หลอดเลือดหด แต่ Aldo ไม่เพิ่ม' if i>=4 else 'ไม่มีแรงกระตุ้นเพิ่ม')
                            ck('branches '+str(i),layer('narrow')==(i>=4) and layer('aldoUp')==(i>=6) and layer('retain')==(i==7))
                        else:
                            model(m,[i,int(i>=6),int(i==7)],'ANP เพิ่มและขับ Na⁺ เพิ่ม' if i==7 else 'ANP เพิ่ม แต่ไตไม่ตอบสนอง' if i==6 else 'ผนังยืด แต่ ANP ไม่เพิ่ม' if i>=4 else 'ไม่มีแรงยืดเพิ่ม')
                            ck('ANP '+str(i),layer('stretched')==(i>=4) and layer('highANP')==(i>=6) and layer('excrete')==(i==7))
                        if i in (5,6,7):shot(['signal','enzyme','branch','anp'][m]+str(i))
                do('model0')
                ck('keep independent inputs',layer('input0v1') and layer('input1v1') and layer('input2v1'))
                for m,key,initial in [(0,1,[4,1,0,0]),(1,3,[7,1,1]),(3,8,[7,1,1]),(2,4,[7,1,1,1])]:
                    do('model'+str(m));do('base')
                    obs=list(map(float,pg.locator('[data-values61]').get_attribute('data-values61').split('|')))
                    ck('reset model '+str(m),obs==initial)
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph61=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=2:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph61=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,1),(0,1,0),(2,2,1),(1,3,1),(0,4,1),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy61').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy61').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph61^=guess]:disabled').count()==3 and pg.locator('[data-ph61=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene61="'+str(target)+'"][data-phase61="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy61').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-c5_122')
                ck('renal signal',pg.locator('[data-topic61=c5_122]').count()==1)
                do('edge-c5_124');shot('mechanism')
                do('inspect');ck('atrial',pg.locator('[data-scene61="4"]').count()==1)
                do('tab1');do('go-c5_124')
                ck('atrial panel',pg.evaluate("state.view==='raasview'&&state.edge==='c5_124'"))
                click('#detail [data-ab61=c5_124]')
                do('tab3')
                seq=[['ตับสร้าง AGT', 'เรนินตัด AGT', 'ได้ Ang I', 'ACE ตัด Ang I', 'ได้ Ang II'], ['Ang II เพิ่ม', 'ต่อมหมวกไตส่วนนอกถูกกระตุ้น', 'แอลโดสเตอโรนเพิ่ม', 'ท่อไตดูด Na⁺ กลับเพิ่ม', 'ขับ Na⁺ ลดลงเมื่อปัจจัยอื่นคงที่'], ['เลือดเติมห้องบนเพิ่ม', 'ผนังห้องบนยืดมากขึ้น', 'หลั่ง ANP เพิ่ม', 'ไตขับ Na⁺ และน้ำเพิ่ม', 'ปริมาตรส่วนเกินลดลง']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick5')
                    ck('distractor '+str(idx),pg.locator('[data-count61="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy61').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc61 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count61="'+str(j+1)+'"]').count()==1 and pg.locator('.taken61').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy61').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count61="0"]').count()==1)
                do('tab4')
                # The experiment shortcut was the last quiz position before leaving the module.
                ck('preserved experiment position',pg.locator('#rc61 [aria-current=step]').get_attribute('data-ph61')=='q4')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc61 [aria-current=step]').get_attribute('data-ph61')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph61')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why61').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic61]').dataset.topic61===B61.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally61').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally61').inner_text())
                do('exit');ck('explore',pg.evaluate("state.edge==='c5_124'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B61.links[id],box=$('detail').querySelector('.guide61');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab61===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B61.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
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
                         const others=[...document.querySelectorAll('#drawing .hit')].filter(g=>![a,b].includes(g.dataset.hit)).map(g=>g.querySelector('.shape').getBBox());
                         const crosses=others.some(r=>Array.from({length:101},(_,j)=>p.getPointAtLength(len*j/100)).some(q=>q.x>=r.x&&q.x<=r.x+r.width&&q.y>=r.y&&q.y<=r.y+r.height));
                         const pt=[.5,.28,.75,.14,.87].map(f=>p.getPointAtLength(f*len).matrixTransform(mat)).find(q=>document.elementFromPoint(q.x,q.y)?.closest('[data-edge]')===g);
                         const marker=p.getAttribute('marker-end'),tag=B61.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           !!marker&&rc32Semantic(E[id]).arrow&&marker===(id==='r4_054'?'url(#arr2)':id==='r4_056'?'url(#stop47)':'url(#arr)')&&!!document.getElementById(marker.slice(5,-1))&&p.hasAttribute('stroke-dasharray')===['r4_054','r4_051'].includes(id)};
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
            local.locator('button[data-ph61=launch]').click()


            def offline(k):local.locator('button[data-ph61="'+k+'"]').click()
            offline('scene4');offline('phase1')
            results['checks']['file offline stretch']='ANP เพิ่ม' in local.locator('#stage61').text_content()
            offline('try');offline('renal0')
            results['checks']['file offline kidney']='ANP เพิ่ม แต่ไตไม่ตอบสนอง' in local.locator('#result61').text_content()
            offline('model0');offline('stretch1')
            results['checks']['file offline opposing']='สรุปผลสุทธิไม่ได้' in local.locator('#result61').text_content()
            offline('model1');offline('ace0')
            results['checks']['file offline ACE']='สร้างได้ถึง Ang I' in local.locator('#result61').text_content()
            offline('model2');offline('cortex0')
            results['checks']['file offline split']=local.locator('[data-layer61=narrow]').count()==1 and 'หลอดเลือดหด แต่ Aldo ไม่เพิ่ม' in local.locator('#result61').text_content()
            local.locator('button[data-ph61=tab2]').click()
            local.locator('button[data-ph61=case4]').click()
            local.locator('button[data-ph61=guess0]').click()
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy61').inner_text()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph61=launch]').click()
            local.locator('button[data-ph61=tab2]').click()
            local.locator('button[data-ph61=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy61').count()==0 and local.locator('button[data-ph61=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH61',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[54,54,30,54,36,45,96]
