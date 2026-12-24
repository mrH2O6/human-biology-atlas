"""Blood typing, antigen/antibody recognition, RhD, IgG and offline regression."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'abo5':('rh5',{'c5_092':'typea5 aggl5','c5_093':'typeb5 aggl5','c5_094':'typeab5 aggl5','c5_095':'rh5 hdn5'})}
DETAIL={'i8_094':'plasmacell8 antibodyroot8','i8_095':'antibodyroot8 antigen8','i8_097':'antibodyroot8 agglut8','i8_107':'igg8 maternal8','v9_115':'igg8 maternal9'}
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH59_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    ids.update({k:v.split()for k,v in DETAIL.items()})
    assert len(ids)==9
    with (root/'docs/RC32_BATCH58_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f) if r['group_ref']=='G24'}==set(ROUTES['abo5'][1])-{'c5_095'}
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B59 starting',w,flush=True)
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
                def do(k):click('button[data-ph59="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B59_{w}_{k}.png'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc59');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")


                for term,node in [('จับคู่พลาสมา','plasma5'),('ผลน้ำยา','aggl5'),('แอนติบอดีผ่านรก','hdn5')]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                    click('#organlist [data-organ='+node+']');click('#detail [data-ab59='+node+']')
                    if node!='hdn5':
                        ck('shortcut '+node,pg.locator('[data-scene59="'+('4'if node=='plasma5' else '2')+'"]').count()==1)
                        do('exit')
                ck('RhD shortcut',pg.locator('[data-topic59=c5_095]').count()==1)
                do('tab0')
                for scene,target in enumerate([0,2,1,0,1,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene59]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place59]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage59').textContent;
                         const ok=+g.dataset.scene59===scene&&+g.dataset.phase59===phase&&nodes.length===3&&+active.dataset.place59===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&Number(svg.querySelector('[data-illustration59]').dataset.illustration59)===scene&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B59.scenes[scene][phase?'effect':'main'])&&text.includes(B59.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        if phase==1:shot('scene'+str(scene))
                    for j in range(3):
                        sel='g[data-place59="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place59="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model59="'+str([0,0,0,1,2,3][scene])+'"]').count()==1)
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model59]')
                    got=list(map(float,el.get_attribute('data-values59').split('|')))
                    ok=int(el.get_attribute('data-model59'))==m and len(got)==len(expected) and all(abs(a-b)<0.000501 for a,b in zip(got,expected)) and answer in pg.locator('#result59').text_content()
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                do('model0')
                for i,group in enumerate(['O−','O+','B−','B+','A−','A+','AB−','AB+']):
                    for bit,key in zip(f'{i:03b}','abd'):do(key+bit)
                    model(0,[i,0,[0,0,2,2,1,1,3,3][i],i%2],'หมู่เลือด '+group)
                    if i in (0,5):shot('typing'+str(i))
                table=[[0,0,0,0],[1,0,1,0],[2,2,0,0],[3,2,1,0]]
                def label(x):return ['ไม่พบคู่จับในโจทย์นี้','พบคู่จับ A กับ anti-A','พบคู่จับ B กับ anti-B','พบคู่จับ ทั้ง A กับ anti-A และ B กับ anti-B'][x]
                do('model1')
                for i in range(8):
                    do('donor'+str(i))
                    for j in range(8):
                        do('recipient'+str(j))
                        x=table[i//2][j//2]
                        risk=int(i%2 and j%2==0)
                        model(1,[i,j,x,risk],label(x))
                        ck('RhD '+str([i,j]),('จึงอาจสร้าง anti-D' in pg.locator('#result59').text_content())==bool(risk))
                        if (i,j) in [(0,3),(3,4)]:shot('cells'+str(i))
                do('donor0');do('recipient3');do('model2')
                ck('switch to plasma',pg.locator('[data-values59="0|1|1|0"]').count()==1)
                for i in range(4):
                    do('pg'+str(i))
                    for j in range(4):
                        do('pr'+str(j))
                        x=table[j][i]
                        model(2,[i,j,x,0],label(x))
                        if (i,j) in [(0,1),(3,1)]:shot('plasma'+str(i))
                do('model1');ck('preserve D',pg.locator('[data-values59="6|7|0|0"]').count()==1)
                do('model3')
                for i in range(2):
                    do('immune'+str(i))
                    for j in range(2):
                        do('fetus'+str(j))
                        model(3,[i,j,i*j],'มีโอกาสจับ D' if i*j else 'เงื่อนไขการจับ D ไม่ครบ')
                        if i:shot('fetus'+str(j))
                for m,key,initial in [(0,2,[5,0,1,1]),(2,5,[0,1,1,0]),(3,9,[1,1,1]),(1,4,[0,3,0,0])]:
                    do('model'+str(m));do('base')
                    obs=list(map(float,pg.locator('[data-values59]').get_attribute('data-values59').split('|')))
                    ck('reset model '+str(m),obs==initial)
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph59=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=1:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph59=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,0),(0,1,1),(2,2,1),(1,3,1),(0,4,0),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy59').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy59').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph59^=guess]:disabled').count()==3 and pg.locator('[data-ph59=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene59="'+str(target)+'"][data-phase59="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy59').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-c5_092')
                ck('ABO',pg.locator('[data-topic59=c5_092]').count()==1)
                do('edge-c5_095');shot('mechanism')
                do('inspect');ck('RhD',pg.locator('[data-scene59="5"]').count()==1)
                do('tab1');do('go-c5_095')
                ck('RhD panel',pg.evaluate("state.view==='abo5'&&state.edge==='c5_095'"))
                click('#detail [data-ab59=c5_095]')
                do('tab3')
                seq=[['ดูช่อง anti-A และ anti-B', 'เกาะกลุ่มเฉพาะช่อง anti-B ในสองช่องนี้', 'สรุป ABO เป็น B', 'พบการเกาะกลุ่มในช่อง anti-D ด้วย', 'สรุปหมู่ B+'], ['เม็ดเลือดแดงผู้ให้หมู่ A', 'ระบุ A บนผิวเซลล์', 'พบ anti-A ในพลาสมาผู้รับ B', 'แอนติบอดีจับ A เชื่อมหลายเซลล์', 'เกิดการเกาะกลุ่ม'], ['มารดามี IgG anti-D', 'IgG ผ่านรก', 'เข้าสู่เลือดทารก', 'จับ D บนเม็ดเลือดแดงทารก', 'เซลล์ที่ถูกจับอาจถูกทำลาย']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick5')
                    ck('distractor '+str(idx),pg.locator('[data-count59="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy59').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc59 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count59="'+str(j+1)+'"]').count()==1 and pg.locator('.taken59').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy59').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count59="0"]').count()==1)
                do('tab4')
                # The experiment shortcut was the last quiz position before leaving the module.
                ck('preserved experiment position',pg.locator('#rc59 [aria-current=step]').get_attribute('data-ph59')=='q4')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc59 [aria-current=step]').get_attribute('data-ph59')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph59')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why59').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic59]').dataset.topic59===B59.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally59').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally59').inner_text())
                do('exit');ck('explore',pg.evaluate("state.edge==='c5_095'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B59.links[id],box=$('detail').querySelector('.guide59');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab59===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B59.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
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
                         const marker=p.getAttribute('marker-end'),tag=B59.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           !!marker&&rc32Semantic(E[id]).arrow&&marker==='url(#arr)'};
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
            local.locator('button[data-ph59=launch]').click()


            def offline(k):local.locator('button[data-ph59="'+k+'"]').click()
            offline('scene4');offline('phase1')
            results['checks']['file offline plasma']='พลาสมา O มี anti-A' in local.locator('#stage59').text_content()
            offline('try')
            results['checks']['file offline conflict']='พบคู่จับ A กับ anti-A' in local.locator('#result59').text_content()
            offline('model1')
            results['checks']['file offline cells']='ไม่พบคู่จับ' in local.locator('#result59').text_content()
            offline('model0');offline('b1')
            results['checks']['file offline typing']='หมู่เลือด AB+' in local.locator('#result59').text_content()
            offline('model3');offline('immune0')
            results['checks']['file offline IgG']='เงื่อนไขการจับ D ไม่ครบ' in local.locator('#result59').text_content()
            local.locator('button[data-ph59=tab2]').click()
            local.locator('button[data-ph59=case4]').click()
            local.locator('button[data-ph59=guess0]').click()
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy59').inner_text()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph59=launch]').click()
            local.locator('button[data-ph59=tab2]').click()
            local.locator('button[data-ph59=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy59').count()==0 and local.locator('button[data-ph59=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH59',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[27,12,30,54,36,45,276]
