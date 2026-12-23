"""Flow, pressure, continuity, resistance and short-term homeostatic feedback."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={
 'vessels5':('arteriole5',{'c5_070':'artery5 arteriole5','c5_071':'arteriole5 cap5','c5_072':'cap5 venule5','c5_073':'venule5 vein5','c5_078':'arteriole5 resist5','c5_079':'cap5 velocity5'}),
 'bp5':('baro5',{'c5_108':'hr5 co5','c5_109':'sv5 co5','c5_112':'co5 bp5','c5_113':'resist5 bp5','c5_115':'barolo5 baro5','c5_116':'barohi5 baro5','c5_117':'baro5 medulla','c5_118':'medulla sym','c5_119':'medulla para','c5_120':'sym barorest5','c5_121':'para barorest5','c5_131':'barorest5 barolo5','c5_132':'barorest5 barohi5'})}
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH57_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    assert len(ids)==19
    with (root/'docs/RC32_BATCH56_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f) if r['group_ref']=='G20'}=={'c5_078','c5_079'}
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B57 starting',w,flush=True)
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
                def do(k):click('button[data-ph57="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B57_{w}_{k}.png'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc57');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")


                for term,node in [('ปรับรัศมี','arteriole5'),('พื้นที่หน้าตัดรวม','velocity5'),('แรงต้านการไหล','resist5'),('เครือข่ายฝอย','cap5')]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                click('#organlist [data-organ=cap5]');click('#detail [data-ab57=cap5]')
                ck('capillary shortcut',pg.locator('[data-topic57=c5_079]').count()==1)
                do('tab0')
                for scene,target in enumerate([0,0,1,0,1,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene57]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place57]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage57').textContent;
                         const ok=+g.dataset.scene57===scene&&+g.dataset.phase57===phase&&nodes.length===3&&+active.dataset.place57===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&svg.querySelectorAll('[data-branch57]').length===(scene<3?6:0)&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B57.scenes[scene][phase?'effect':'main'])&&text.includes(B57.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        if phase==1:shot('scene'+str(scene))
                    for j in range(3):
                        sel='g[data-place57="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place57="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model57="'+str([0,1,0,2,2,2][scene])+'"]').count()==1)
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model57]')
                    got=list(map(float,el.get_attribute('data-values57').split('|')))
                    ok=int(el.get_attribute('data-model57'))==m and len(got)==len(expected) and all(abs(a-b)<0.000501 for a,b in zip(got,expected)) and answer in pg.locator('#result57').text_content()
                    if m==0:ok=ok and el.locator('[data-branch57]').count()==expected[0]
                    if m==1:ok=ok and [float(a.get_attribute('r'))for a in el.locator('[data-radius57]').all()]==[42,42*expected[0]]
                    if m==2:ok=ok and abs(float(el.locator('svg rect').last.get_attribute('width'))-expected[3]*2.6)<0.001
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                def fmt(v):return f'{int(v*1000+.5)/1000:g}'
                do('model0')
                for i,n in enumerate([1,2,4,8]):
                    do('n'+str(i))
                    for j,q in enumerate([2,4,6,8]):
                        do('q'+str(j))
                        model(0,[n,q,n/2,2*q/n],fmt(2*q/n)+' cm/s')
                        if n in (1,8)and q==4:shot('bed'+str(n))
                do('model1')
                for i,r in enumerate([.5,.75,1,1.25,1.5]):
                    do('r'+str(i))
                    for j in [0,1]:
                        do('lock'+str(j))
                        a=r*r
                        v=1/a if j else a
                        model(1,[r,j,1/(a*a),1 if j else a*a,1/(a*a) if j else 1,v],'v × '+fmt(v))
                        if r==.5:shot('tube'+str(j))
                do('model2')
                for i,co in enumerate([4,5,6,7]):
                    do('co'+str(i))
                    for j,svr in enumerate([12,14,16,18]):
                        do('svr'+str(j))
                        model(2,[co,svr,co*svr,co*svr+4],str(co*svr+4)+' mmHg')
                        if co==6 and svr in (12,16):shot('mean'+str(svr))
                for m,key,initial in [(1,8,'1|0|1|1|1|1'),(2,9,'5|16|80|84'),(0,4,'4|4|2|2')]:
                    do('model'+str(m));do('base')
                    ck('reset model '+str(m),pg.locator('[data-values57]').get_attribute('data-values57')==initial)
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph57=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=0:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph57=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,0),(0,1,1),(2,2,1),(1,3,1),(0,4,0),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy57').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy57').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph57^=guess]:disabled').count()==3 and pg.locator('[data-ph57=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene57="'+str(target)+'"][data-phase57="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy57').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-c5_079')
                ck('area',pg.locator('[data-topic57=c5_079]').count()==1)
                do('edge-c5_132');shot('mechanism')
                do('inspect');ck('feedback',pg.locator('[data-scene57="5"]').count()==1)
                do('tab1');do('go-c5_132')
                ck('reflex panel',pg.evaluate("state.view==='bp5'&&state.edge==='c5_132'"))
                click('#detail [data-ab57=c5_132]')
                do('tab3')
                seq=[['หลอดเลือดแดง', 'หลอดเลือดแดงเล็ก', 'หลอดเลือดฝอย', 'หลอดเลือดดำเล็ก', 'หลอดเลือดดำ'], ['ผนังบริเวณตัวรับยืดน้อยลง', 'สัญญาณเข้าเมดัลลาลดลง', 'ซิมพาเทติกเพิ่มขึ้น', 'หัวใจเต้นเร็วขึ้นและหลอดเลือดหลายแห่งหดตัว', 'ความดันขยับกลับขึ้น'], ['ผนังบริเวณตัวรับยืดมากขึ้น', 'สัญญาณเข้าเมดัลลาเพิ่มขึ้น', 'เวกัสที่หัวใจทำงานเพิ่มขึ้น', 'หัวใจเต้นช้าลง', 'ความดันขยับกลับลง']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick5')
                    ck('distractor '+str(idx),pg.locator('[data-count57="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy57').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc57 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count57="'+str(j+1)+'"]').count()==1 and pg.locator('.taken57').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy57').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count57="0"]').count()==1)
                do('tab4')
                # The calculation shortcut was the last quiz position before leaving the module.
                ck('preserved calculation position',pg.locator('#rc57 [aria-current=step]').get_attribute('data-ph57')=='q4')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc57 [aria-current=step]').get_attribute('data-ph57')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph57')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why57').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic57]').dataset.topic57===B57.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally57').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally57').inner_text())
                do('exit');ck('explore',pg.evaluate("state.edge==='c5_132'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B57.links[id],box=$('detail').querySelector('.guide57');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab57===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B57.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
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
                         const marker=p.getAttribute('marker-end'),tag=B57.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           !!marker&&rc32Semantic(E[id]).arrow&&((id==='c5_131'||id==='c5_132')===(tag==='FEEDBACK'&&marker==='url(#arr2)'))};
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
            local.locator('button[data-ph57=launch]').click()


            def offline(k):local.locator('button[data-ph57="'+k+'"]').click()
            offline('scene4');offline('phase1')
            results['checks']['file offline reflex']='กลับสูงขึ้น' in local.locator('#stage57').text_content()
            offline('try')
            results['checks']['file offline pressure']='84 mmHg' in local.locator('#result57').text_content()
            offline('model1');offline('r0')
            results['checks']['file offline tube']='v × 0.25' in local.locator('#result57').text_content()
            offline('lock1')
            results['checks']['file offline fixed Q']='v × 4' in local.locator('#result57').text_content()
            offline('model0');offline('n3')
            results['checks']['file offline bed']='1 cm/s' in local.locator('#result57').text_content()
            local.locator('button[data-ph57=tab2]').click()
            local.locator('button[data-ph57=case4]').click()
            local.locator('button[data-ph57=guess0]').click()
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy57').inner_text()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph57=launch]').click()
            local.locator('button[data-ph57=tab2]').click()
            local.locator('button[data-ph57=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy57').count()==0 and local.locator('button[data-ph57=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH57',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[57,57,30,54,36,45,126]
