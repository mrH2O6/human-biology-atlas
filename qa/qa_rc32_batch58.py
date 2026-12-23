"""Gas exchange, hemoglobin and oxygen delivery. Diagrams, arithmetic and offline regression."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'exchange6':('partial6',{
 'r6_050':'alve6 lung5','r6_051':'lung5 alve6','r6_052':'tissues5 o26','r6_053':'co26 tissues5',
 'r6_054':'partial6 external6','r6_055':'partial6 internal6','c5_087':'lung5 hb5','c5_088':'hb5 tissues5','c5_089':'anemia5 hb5','c5_091':'thal5 hb5'})}
DETAIL={'c5_086':'rbc5 hb5','r6_058':'heme6 oxyhb6','r6_056':'hb5 oxyhb6','r6_057':'oxyhb6 deoxy6','r6_059':'curve6 sat6','r6_060':'bohr6 right6','r6_061':'right6 deoxy6','r6_062':'left6 oxyhb6','r6_063':'hbf6 left6'}
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH58_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    ids.update({k:v.split()for k,v in DETAIL.items()})
    assert len(ids)==19
    with (root/'docs/RC32_BATCH57_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f) if r['group_ref']in ['G23','G34']}==set(ROUTES['exchange6'][1])
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B58 starting',w,flush=True)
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
                def do(k):click('button[data-ph58="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B58_{w}_{k}.png'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc58');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")


                for term,node in [('สร้างสายโกลบิน','thal5'),('กราฟเลื่อนขวา','bohr6'),('ทิศการแพร่แก๊ส','partial6'),('เปอร์เซ็นต์อิ่มตัว','sat6'),('รับและปล่อยออกซิเจน','hb5')]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                click('#organlist [data-organ=hb5]');click('#detail [data-ab58=hb5]')
                ck('Hb shortcut',pg.locator('[data-topic58=c5_087]').count()==1)
                do('tab0')
                for scene,target in enumerate([0,0,1,0,1,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene58]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place58]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage58').textContent;
                         const ok=+g.dataset.scene58===scene&&+g.dataset.phase58===phase&&nodes.length===3&&+active.dataset.place58===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&svg.querySelectorAll('[data-bound58="1"]').length===(scene===4?18:0)&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B58.scenes[scene][phase?'effect':'main'])&&text.includes(B58.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        if phase==1:shot('scene'+str(scene))
                    for j in range(3):
                        sel='g[data-place58="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place58="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model58="'+str([1,0,1,1,0,2][scene])+'"]').count()==1)
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model58]')
                    got=list(map(float,el.get_attribute('data-values58').split('|')))
                    ok=int(el.get_attribute('data-model58'))==m and len(got)==len(expected) and all(abs(a-b)<0.000501 for a,b in zip(got,expected)) and answer in pg.locator('#result58').text_content()
                    if m==0:
                        ok=ok and el.locator('[data-hb58]').count()==expected[0]+4 and el.locator('[data-bound58="1"]').count()==expected[-1]+12
                    if m==1:
                        mark=el.locator('[data-point58] circle')
                        ok=ok and abs(float(mark.get_attribute('cx'))-(55+expected[0]*3.93))<.001 and abs(float(mark.get_attribute('cy'))-(167-1.32*expected[2]))<.001
                    if m==2:
                        ok=ok and abs(float(el.locator('svg rect').last.get_attribute('width'))-expected[-1]*.3)<.001
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                do('model0')
                for i,n in enumerate([2,4,6,8]):
                    do('count'+str(i))
                    for j,sat in enumerate([25,50,75,100]):
                        do('sat'+str(j))
                        bound=n*sat//25
                        model(0,[n,sat,4*n,bound],f'จับ O₂ ได้ {bound} โมเลกุล')
                        if n in (2,4)and sat==75:shot('count'+str(n))
                do('model1')
                for i,pO in enumerate([20,26.6,40,60,100]):
                    do('po'+str(i))
                    for j,f in enumerate([20,26.6,34]):
                        do('shift'+str(j))
                        def curve(t):return 100*pO**2.7/(pO**2.7+t**2.7)
                        model(1,[pO,f,curve(f),curve(26.6)],f'{curve(f):.1f}%')
                        if pO==40 and j!=1:shot('shift'+str(j))
                do('model2')
                for i,hb in enumerate([8,10,12,15]):
                    do('hb'+str(i))
                    for j,co in enumerate([4,5,6,7]):
                        do('co'+str(j))
                        bound=13132*hb/10000
                        supply=(bound+.3)*co*10
                        model(2,[hb,co,bound,bound+.3,supply],f'{supply:.3f}'.rstrip('0').rstrip('.')+' mL/min')
                        if co==5 and hb in (10,15):shot('hb'+str(hb))
                for m,key,initial in [(1,8,None),(2,9,[15,5,19.698,19.998,999.9]),(0,4,[4,75,16,12])]:
                    do('model'+str(m));do('base')
                    if m==1:
                        mid=100*40**2.7/(40**2.7+26.6**2.7)
                        initial=[40,26.6,mid,mid]
                    obs=list(map(float,pg.locator('[data-values58]').get_attribute('data-values58').split('|')))
                    ck('reset model '+str(m),len(obs)==len(initial) and all(abs(a-b)<.000501 for a,b in zip(obs,initial)))
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph58=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=0:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph58=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,0),(0,1,1),(2,2,1),(1,3,1),(0,4,0),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy58').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy58').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph58^=guess]:disabled').count()==3 and pg.locator('[data-ph58=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene58="'+str(target)+'"][data-phase58="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy58').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-c5_087')
                ck('loading',pg.locator('[data-topic58=c5_087]').count()==1)
                do('edge-c5_091');shot('mechanism')
                do('inspect');ck('globin',pg.locator('[data-scene58="5"]').count()==1)
                do('tab1');do('go-c5_091')
                ck('globin panel',pg.evaluate("state.view==='exchange6'&&state.edge==='c5_091'"))
                click('#detail [data-ab58=c5_091]')
                do('tab3')
                seq=[['อากาศในถุงลม', 'เยื่อแลกเปลี่ยนแก๊ส', 'พลาสมาในหลอดเลือดฝอยปอด', 'จับ Hb ในเม็ดเลือดแดง', 'เดินทางผ่านหลอดเลือดดำปอดถึงหัวใจซ้าย'], ['หัวใจห้องล่างซ้าย', 'เอออร์ตา', 'หลอดเลือดฝอยของกล้ามเนื้อ', 'O₂ แยกจาก Hb แล้วผ่านของเหลวระหว่างเซลล์', 'O₂ แพร่เข้าสู่เซลล์กล้ามเนื้อ'], ['เนื้อเยื่อสร้าง CO₂ เพิ่ม', 'CO₂ แพร่เข้าเลือดมากขึ้น', 'เลือดเป็นกรดมากขึ้น', 'ความชอบจับ O₂ ของ Hb ลดลง', 'Hb ปล่อย O₂ ง่ายขึ้น']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick5')
                    ck('distractor '+str(idx),pg.locator('[data-count58="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy58').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc58 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count58="'+str(j+1)+'"]').count()==1 and pg.locator('.taken58').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy58').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count58="0"]').count()==1)
                do('tab4')
                # The calculation shortcut was the last quiz position before leaving the module.
                ck('preserved calculation position',pg.locator('#rc58 [aria-current=step]').get_attribute('data-ph58')=='q4')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc58 [aria-current=step]').get_attribute('data-ph58')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph58')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why58').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic58]').dataset.topic58===B58.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally58').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally58').inner_text())
                do('exit');ck('explore',pg.evaluate("state.edge==='c5_091'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B58.links[id],box=$('detail').querySelector('.guide58');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab58===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B58.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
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
                         const marker=p.getAttribute('marker-end'),tag=B58.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           !!marker&&rc32Semantic(E[id]).arrow&&(marker===(['r6_051','r6_053'].includes(id)?'url(#arrRed5)':['r6_050','r6_052','c5_087','c5_088'].includes(id)?'url(#arrBlue5)':'url(#arr)'))};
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
            local.locator('button[data-ph58=launch]').click()


            def offline(k):local.locator('button[data-ph58="'+k+'"]').click()
            offline('scene4');offline('phase1')
            results['checks']['file offline anemia']='6 จาก 8' in local.locator('#stage58').text_content()
            offline('try');offline('count0')
            results['checks']['file offline binding']='จับ O₂ ได้ 6 โมเลกุล' in local.locator('#result58').text_content()
            offline('model1');offline('po1')
            results['checks']['file offline curve']='50.0%' in local.locator('#result58').text_content()
            offline('model2');offline('hb1')
            results['checks']['file offline delivery']='671.6 mL/min' in local.locator('#result58').text_content()
            local.locator('button[data-ph58=tab2]').click()
            local.locator('button[data-ph58=case4]').click()
            local.locator('button[data-ph58=guess0]').click()
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy58').inner_text()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph58=launch]').click()
            local.locator('button[data-ph58=tab2]').click()
            local.locator('button[data-ph58=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy58').count()==0 and local.locator('button[data-ph58=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH58',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[57,30,30,54,36,45,141]
