"""Hemostasis. Interactive SVG paths, qualitative mechanisms and offline regression."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'clot5':('platelet5',{
 'c5_096':'injury5 spasm5','c5_097':'injury5 plug5','c5_098':'platelet5 plug5','c5_099':'injury5 factor5',
 'c5_100':'factor5 proth5','c5_101':'proth5 throm5','c5_102':'throm5 fibrinogen5','c5_103':'fibrinogen5 fibrin5',
 'c5_104':'fibrin5 clotfinal5','c5_105':'plug5 clotfinal5','c5_106':'throm5 factor5','c5_107':'plug5 platelet5'})}
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH60_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    assert len(ids)==12
    with (root/'docs/RC32_BATCH59_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f)if r['group_ref']=='G25'}=={'c5_098'}<=ids.keys()
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B60 starting',w,flush=True)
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
                def do(k):click('button[data-ph60="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B60_{w}_{k}.png'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc60');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")


                for term,node in [('จุกเกล็ดเลือด','plug5'),('ตาข่ายไฟบริน','fibrin5'),('ตัวตัดไฟบริโนเจน','throm5')]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                    click('#organlist [data-organ='+node+']');click('#detail [data-ab60='+node+']')
                    if node!='throm5':
                        ck('shortcut '+node,pg.locator('[data-scene60="'+('4'if node=='fibrin5' else '2')+'"]').count()==1)
                        do('exit')
                ck('thrombin shortcut',pg.locator('[data-topic60=c5_102]').count()==1)
                do('tab0')
                for scene,target in enumerate([0,2,1,0,1,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene60]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place60]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage60').textContent;
                         const ok=+g.dataset.scene60===scene&&+g.dataset.phase60===phase&&nodes.length===3&&+active.dataset.place60===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&Number(svg.querySelector('[data-illustration60]').dataset.illustration60)===scene&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B60.scenes[scene][phase?'effect':'main'])&&text.includes(B60.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        layers=pg.locator('[data-scene60] [data-layer60]').evaluate_all("xs=>xs.map(t=>t.dataset.layer60)")
                        wanted=[['stage0','stage1'],['stage2','stage3'],['idle','recruited'],['noThrombin','thrombin'],['thrombin','plug'],['mesh','fragments']][scene][phase]
                        ck('evolving picture '+str([scene,phase]),wanted in layers)
                        if phase==1:shot('scene'+str(scene))
                    for j in range(3):
                        sel='g[data-place60="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place60="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model60="'+str([0,0,1,2,2,3][scene])+'"]').count()==1)
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model60]')
                    got=list(map(float,el.get_attribute('data-values60').split('|')))
                    ok=int(el.get_attribute('data-model60'))==m and len(got)==len(expected) and all(abs(a-b)<0.000501 for a,b in zip(got,expected)) and answer in pg.locator('#result60').text_content()
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                do('model0')
                ck('first step locked',pg.locator('button[data-ph60=earlier]').is_disabled())
                for i,name in enumerate(['บาดเจ็บ','หดตัว','ยึดเกาะ','เกิดจุก','เสริมจุก','สลายใย']):
                    if i:do('later')
                    model(0,[i,0,int(i in (3,4)),int(i==4),int(i==5)],'ช่วง '+str(i+1)+' · '+name)
                    ck('stage visual '+str(i),pg.locator('[data-layer60=stage'+str(i)+']').count()==1)
                    if i in (2,4):shot('stage'+str(i))
                ck('last step locked',pg.locator('button[data-ph60=later]').is_disabled())
                do('earlier')
                ck('back one step',pg.locator('[data-layer60=stage4]').count()==1)
                do('stage1')
                def layer(k):return pg.locator('[data-layer60='+k+']').count()>0
                for m,controls in enumerate([['seed','release','respond'],['pro','enzyme','substrate'],['plug','mesh','lysis']],1):
                    do('model'+str(m))
                    for i in range(8):
                        for bit,key in zip(f'{i:03b}',controls):do(key+bit)
                        if m==1:
                            model(m,[i,0,int(i>=6),int(i==7)],'ส่งสัญญาณต่อได้'if i==7 else 'มี ADP แต่กลุ่มถัดไปไม่ตอบสนอง'if i==6 else 'ยังไม่มี ADP จากกลุ่มแรก')
                            ck('ADP '+str(i),layer('ADP')==(i>=6) and layer('recruited')==(i==7))
                        elif m==2:
                            model(m,[i,0,int(i>=6),int(i==7)],'เกิดทรอมบินและไฟบริน'if i==7 else 'มีทรอมบิน แต่ไม่มีไฟบริน'if i==6 else 'ยังไม่เกิดทรอมบิน')
                            ck('enzyme '+str(i),layer('thrombin')==(i>=6) and layer('mesh')==(i==7))
                        else:
                            model(m,[i,0,int(i in [2,6]),int(i==6),int(i in [3,7])],'จุกมีร่างแหเสริม'if i==6 else 'จุกไม่มีร่างแหสมบูรณ์เสริม'if i>=4 else 'ไม่มีจุกให้เสริม')
                            ck('fibrin '+str(i),layer('mesh')==(i in [2,6]) and layer('fragments')==(i in [3,7]) and layer('plug')==(i>=4))
                        if i in (6,7):shot(['','adp','enzyme','mesh'][m]+str(i))
                do('model0')
                ck('keep stage',layer('stage1'))
                for m,key,initial in [(0,1,[0,0,0,0,0]),(1,3,[7,0,1,1]),(3,9,[6,0,1,1,0]),(2,4,[7,0,1,1])]:
                    do('model'+str(m));do('base')
                    obs=list(map(float,pg.locator('[data-values60]').get_attribute('data-values60').split('|')))
                    ck('reset model '+str(m),obs==initial)
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph60=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=2:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph60=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,1),(0,1,1),(2,2,0),(1,3,1),(0,4,0),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy60').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy60').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph60^=guess]:disabled').count()==3 and pg.locator('[data-ph60=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene60="'+str(target)+'"][data-phase60="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy60').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-c5_098')
                ck('platelet',pg.locator('[data-topic60=c5_098]').count()==1)
                do('edge-c5_104');shot('mechanism')
                do('inspect');ck('fibrin',pg.locator('[data-scene60="5"]').count()==1)
                do('tab1');do('go-c5_104')
                ck('fibrin panel',pg.evaluate("state.view==='clot5'&&state.edge==='c5_104'"))
                click('#detail [data-ab60=c5_104]')
                do('tab3')
                seq=[['เยื่อบุเสียหาย', 'คอลลาเจนใต้เยื่อบุเปิดเผย', 'เกล็ดเลือดยึดเกาะ', 'เกล็ดเลือดถูกกระตุ้นและรวมตัว', 'เกิดจุกชั่วคราว'], ['โพรทรอมบินมีอยู่ในพลาสมา', 'prothrombinase เปลี่ยนสารตั้งต้น', 'ได้ทรอมบินที่ออกฤทธิ์', 'ทรอมบินตัดไฟบริโนเจน', 'หน่วยไฟบรินต่อกันเป็นเส้นใย'], ['เกล็ดเลือดกลุ่มแรกถูกกระตุ้น', 'ปล่อย ADP', 'ADP จับตัวรับของเกล็ดเลือดข้างเคียง', 'เกล็ดเลือดข้างเคียงถูกกระตุ้น', 'กลุ่มที่เข้าร่วมส่งสัญญาณเพิ่ม']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick5')
                    ck('distractor '+str(idx),pg.locator('[data-count60="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy60').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc60 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count60="'+str(j+1)+'"]').count()==1 and pg.locator('.taken60').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy60').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count60="0"]').count()==1)
                do('tab4')
                # The experiment shortcut was the last quiz position before leaving the module.
                ck('preserved experiment position',pg.locator('#rc60 [aria-current=step]').get_attribute('data-ph60')=='q4')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc60 [aria-current=step]').get_attribute('data-ph60')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph60')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why60').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic60]').dataset.topic60===B60.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally60').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally60').inner_text())
                do('exit');ck('explore',pg.evaluate("state.edge==='c5_104'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B60.links[id],box=$('detail').querySelector('.guide60');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab60===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B60.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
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
                         const marker=p.getAttribute('marker-end'),tag=B60.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           !!marker&&rc32Semantic(E[id]).arrow&&marker===(['c5_106','c5_107'].includes(id)?'url(#arr2)':'url(#arr)')&&p.hasAttribute('stroke-dasharray')===['c5_106','c5_107'].includes(id)};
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
            local.locator('button[data-ph60=launch]').click()


            def offline(k):local.locator('button[data-ph60="'+k+'"]').click()
            offline('scene4');offline('phase1')
            results['checks']['file offline distinction']='agglutination' in local.locator('#stage60').text_content()
            offline('try');offline('substrate0')
            results['checks']['file offline enzyme']='มีทรอมบิน แต่ไม่มีไฟบริน' in local.locator('#result60').text_content()
            offline('model1');offline('respond0')
            results['checks']['file offline ADP']='มี ADP แต่กลุ่มถัดไปไม่ตอบสนอง' in local.locator('#result60').text_content()
            offline('model0');offline('stage3')
            results['checks']['file offline stage']='เกิดจุก' in local.locator('#result60').text_content()
            offline('model3');offline('lysis1')
            results['checks']['file offline mesh']=local.locator('[data-layer60=fragments]').count()==1 and 'จุกไม่มีร่างแหสมบูรณ์เสริม' in local.locator('#result60').text_content()
            local.locator('button[data-ph60=tab2]').click()
            local.locator('button[data-ph60=case4]').click()
            local.locator('button[data-ph60=guess0]').click()
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy60').inner_text()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph60=launch]').click()
            local.locator('button[data-ph60=tab2]').click()
            local.locator('button[data-ph60=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy60').count()==0 and local.locator('button[data-ph60=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH60',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[36,36,30,54,36,45,90]
