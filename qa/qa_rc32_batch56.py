"""Cardiac control. Direct effects, conduction, arithmetic, practice and recall."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'autonomic':('sym',{'n19':'sym hearttarget','n20':'para hearttarget','e91':'epi hearttarget','c5_046':'hearttarget heart5','c5_059':'epi heart5'})}
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH56_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    ids.update({'c5_056':['sym','sa5'],'c5_057':['para','sa5'],'c5_058':['para','av5'],'e90':['sym','adrmed'],'e19':['adrmed','epi'],'e20':['adrmed','norepi'],'e93':['norepi','hearttarget'],'c5_047':['sa5','atrdep5'],'c5_048':['atrdep5','av5'],'c5_049':['av5','his5'],'c5_114':['sa5','hr5'],'c5_110':['edv5','sv5'],'c5_111':['esv5','sv5'],'c5_108':['hr5','co5'],'c5_109':['sv5','co5']})
    assert len(ids)==20
    with (root/'docs/RC32_BATCH55_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f) if r['group_ref'] in ['G19','G26']}=={'c5_046','c5_059','c5_108','c5_109','c5_110','c5_111','c5_114'}
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B56 starting',w,flush=True)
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
                def do(k):click('button[data-ph56="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B56_{w}_{k}.png'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc56');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")


                for term,node in [('จุดหน่วงสัญญาณ','av5'),('มัดฮิส','his5'),('ปริมาตรเลือดต่อนาที','co5'),('จุดกำหนดจังหวะ','sa5')]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                click('#organlist [data-organ=sa5]');click('#detail [data-ab56=sa5]')
                ck('SA shortcut',pg.locator('[data-topic56=c5_047]').count()==1)
                do('tab0')
                for scene,target in enumerate([0,0,0,2,1,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene56]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place56]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('circle');return [+t.getAttribute('cx'),+t.getAttribute('cy')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage56').textContent;
                         const ok=+g.dataset.scene56===scene&&+g.dataset.phase56===phase&&nodes.length===3&&+active.dataset.place56===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos[0][1]<pos[1][1]&&pos[1][1]<pos[2][1]&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B56.scenes[scene][phase?'effect':'main'])&&text.includes(B56.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        if phase==1:shot('scene'+str(scene))
                    for j in range(3):
                        sel='g[data-place56="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place56="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                do('tab5')
                for i,hr in enumerate([60,75,90,110]):
                    do('hr'+str(i))
                    for j,edv in enumerate([100,106,120,140]):
                        do('edv'+str(j))
                        for t,esv in enumerate([35,50,60,70]):
                            do('esv'+str(t))
                            sv=edv-esv;co=hr*sv
                            litres=f'{(co+5)//10/100:.2f}'
                            val=pg.evaluate("""([hr,edv,esv,sv,co,litres])=>{
                              const box=document.querySelector('[data-co56]'),txt=document.querySelector('#result56').textContent;
                              const sizes=[...box.querySelectorAll('svg rect')].map(el=>+el.getAttribute('width'));
                              const ok=+box.dataset.co56===co && +box.dataset.sv56===sv&&txt.includes(litres+' L/min')&&txt.includes(hr+' × '+sv+' = '+co)&&txt.includes(edv+' − '+esv+' = '+sv)&&
                                sizes[1]+sizes[2]===edv*3&&sizes[1]===esv*3&&Math.abs(sizes[4]/sizes[3]-co/5250)<1e-6;
                              return {hr,edv,esv,sv,co,litres,ok}
                            }""",[hr,edv,esv,sv,co,litres])
                            delta=round(abs(co-5250)/52.5,2)
                            diff='เท่าค่าตั้งต้น' if co==5250 else ('เพิ่มขึ้น ' if co>5250 else 'ลดลง ')+f'{delta:g}%'
                            val['delta']=diff
                            val['ok']=val['ok'] and diff in pg.locator('#result56 h3').text_content()
                            results['pairs'].append(dict(w=w,**val));ck('CO '+str([i,j,t]),val['ok'])
                for k,v in [('base','5.25 L/min · เท่าค่าตั้งต้น'),('fast','6.30 L/min · เพิ่มขึ้น 20%'),('both','5.04 L/min · ลดลง 4%')]:
                    do(k);ck('preset '+k,v in pg.locator('#result56').text_content());shot(k)
                do('calcquiz');ck('calculation practice',pg.locator('[data-ph56=q4][aria-current=step]').count()==1)
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph56=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,0),(0,1,1),(2,2,1),(1,3,0),(0,4,1),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy56').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy56').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph56^=guess]:disabled').count()==3 and pg.locator('[data-ph56=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene56="'+str(target)+'"][data-phase56="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy56').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-n20')
                ck('vagus',pg.locator('[data-topic56=n20]').count()==1)
                do('edge-c5_059');shot('mechanism')
                do('inspect');ck('hormone',pg.locator('[data-scene56="3"]').count()==1)
                do('tab1');do('go-c5_059')
                ck('epi panel',pg.evaluate("state.view==='autonomic'&&state.edge==='c5_059'"))
                click('#detail [data-ab56=c5_059]')
                do('tab3')
                seq=[['SA node', 'กล้ามเนื้อห้องบน', 'AV node', 'มัดฮิส', 'แขนงมัดฮิสและเส้นใยเพอร์คินเจ'], ['ใยประสาทซิมพาเทติกก่อนปม', 'ปล่อย ACh', 'ต่อมหมวกไตส่วนใน', 'อะดรีนาลีนเข้าสู่เลือด', 'กระตุ้นหัวใจ'], ['ตั้งผลต่าง 120 − 50', 'ได้ SV 70 mL ต่อครั้ง', 'คูณด้วย 75 ครั้งต่อนาที', 'ได้ 5,250 mL ต่อนาที', 'แปลงเป็น 5.25 L ต่อนาที']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick5')
                    ck('distractor '+str(idx),pg.locator('[data-count56="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy56').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc56 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count56="'+str(j+1)+'"]').count()==1 and pg.locator('.taken56').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy56').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count56="0"]').count()==1)
                do('tab4')
                # The calculation shortcut was the last quiz position before leaving the module.
                ck('preserved calculation position',pg.locator('#rc56 [aria-current=step]').get_attribute('data-ph56')=='q4')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc56 [aria-current=step]').get_attribute('data-ph56')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph56')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why56').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic56]').dataset.topic56===B56.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally56').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally56').inner_text())
                do('exit');ck('explore',pg.evaluate("state.edge==='c5_059'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B56.links[id],box=$('detail').querySelector('.guide56');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab56===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B56.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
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
                         const marker=p.getAttribute('marker-end'),tag=B56.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           (id==='c5_046'?marker===null&&!rc32Semantic(E[id]).arrow:!!marker&&rc32Semantic(E[id]).arrow)};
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
            local.locator('button[data-ph56=launch]').click()


            local.locator('button[data-ph56=scene4]').click()
            local.locator('button[data-ph56=phase1]').click()
            results['checks']['file offline AV']=local.locator('[data-scene56="4"][data-phase56="1"] g[data-place56="1"][aria-pressed=true]').count()==1 and 'มัดฮิส' in local.locator('#stage56').text_content()
            local.locator('#stage56 button[data-ph56=tab5]').click()
            results['checks']['file offline CO shortcut']='5.25 L/min' in local.locator('#result56').text_content()
            local.locator('.nav49 button[data-ph56=tab0]').click()
            local.locator('.nav49 button[data-ph56=tab5]').click()
            local.locator('button[data-ph56=both]').click()
            results['checks']['file offline CO']='5.04 L/min · ลดลง 4%' in local.locator('#result56').text_content()
            local.locator('button[data-ph56=tab2]').click()
            local.locator('button[data-ph56=case4]').click()
            local.locator('button[data-ph56=guess0]').click()
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy56').inner_text()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph56=launch]').click()
            local.locator('button[data-ph56=tab2]').click()
            local.locator('button[data-ph56=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy56').count()==0 and local.locator('button[data-ph56=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH56',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[60,15,30,54,36,45,192]
