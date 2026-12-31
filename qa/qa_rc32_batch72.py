"""G38 Atmospheric oxygen, renal signaling and exercise. Chromium mouse, touch, keyboard and file checks."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,770,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'disresp6': ('alt6', {'r6_088': 'alt6 hypox6', 'r6_089': 'hypox6 epo', 'r6_090': 'exercise6 vent6', 'r6_091': 'exercise6 co5'})}
EXPECTED=[[[0, 760, 21, 159.6], [1, 600, 21, 126.0], [2, 500, 21, 105.0], [3, 400, 21, 84.0]], [[0, 12, 250, 3.0, 1.2], [1, 12, 500, 6.0, 4.2], [2, 12, 750, 9.0, 7.2], [3, 20, 250, 5.0, 2.0], [4, 20, 500, 10.0, 7.0], [5, 20, 750, 15.0, 12.0], [6, 24, 250, 6.0, 2.4], [7, 24, 500, 12.0, 8.4], [8, 24, 750, 18.0, 14.4]], [[0, 60, 50, 3.0], [1, 60, 70, 4.2], [2, 60, 90, 5.4], [3, 100, 50, 5.0], [4, 100, 70, 7.0], [5, 100, 90, 9.0], [6, 140, 50, 7.0], [7, 140, 70, 9.8], [8, 140, 90, 12.6]], [[0, 1, 1], [1, 2, 2], [2, 0, 0]]]
ACTIONS=[[['pressure0'], ['pressure1'], ['pressure2'], ['pressure3']], [['rate0', 'tidal0'], ['rate0', 'tidal1'], ['rate0', 'tidal2'], ['rate1', 'tidal0'], ['rate1', 'tidal1'], ['rate1', 'tidal2'], ['rate2', 'tidal0'], ['rate2', 'tidal1'], ['rate2', 'tidal2']], [['pulse0', 'stroke0'], ['pulse0', 'stroke1'], ['pulse0', 'stroke2'], ['pulse1', 'stroke0'], ['pulse1', 'stroke1'], ['pulse1', 'stroke2'], ['pulse2', 'stroke0'], ['pulse2', 'stroke1'], ['pulse2', 'stroke2']], [['epo0'], ['epo1'], ['epo2']]]
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH72_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    assert len(ids)==4
    with (root/'docs/RC32_BATCH71_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f)if r['group_ref']=='G38'}=={'r6_088', 'r6_089', 'r6_090', 'r6_091'}
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B72 starting',w,flush=True)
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
                def do(k):click('button[data-ph72="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B72_{w}_{k}.png'
                    assert name not in results['screens'], f'Duplicate Batch 72 capture {name}'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc72');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))
                original=pg.evaluate("JSON.stringify(Learning10.progress())")
                for term,node,scene in [('ความดันบนภูเขา','alt6',0),('เลือดที่สูบต่อนาที','co5',4),('เนื้อเยื่อพร่องออกซิเจน','hypox6',None)]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                    click('#organlist [data-organ='+node+']');click('#detail [data-ab72='+node+']')
                    if scene is not None:
                        ck('shortcut '+node,pg.locator('[data-scene72="'+str(scene)+'"]').count()==1)
                        do('exit')
                ck('hypoxia shortcut',pg.locator('[data-topic72=r6_088]').count()==1)
                do('tab0')
                for scene,target in enumerate([0,0,1,1,0,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene72]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place72]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage72').textContent;
                         const ok=+g.dataset.scene72===scene&&+g.dataset.phase72===phase&&nodes.length===3&&+active.dataset.place72===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&Number(svg.querySelector('[data-illustration72]').dataset.illustration72)===scene&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B72.scenes[scene][phase?'effect':'main'])&&text.includes(B72.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        layers=pg.locator('[data-scene72] [data-layer72]').evaluate_all("xs=>xs.map(t=>t.dataset.layer72)")
                        wanted=['sky0', 'sky1', 'renal0', 'renal1', 'renal1', 'renal2', 'air', 'air', 'pump', 'pump', 'air', 'air'][2*scene+phase]
                        ck('renal signal '+str([scene,phase]),pg.locator('[data-scene72] [data-hormone72]').count()==[0,0,2,5,5,2,0,0,0,0,0,0][2*scene+phase])
                        ck('evolving picture '+str([scene,phase]),wanted in layers)
                        shot('scene'+str(scene)+'p'+str(phase))
                    for j in range(3):
                        sel='g[data-place72="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place72="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model72="'+str([0,3,3,1,2,1][scene])+'"]').count()==1)
                    ck('scene preset '+str(scene),int(pg.locator('[data-values72]').get_attribute('data-values72').split('|')[0])==[1,1,2,5,5,6][scene])
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model72]')
                    got=list(map(float,el.get_attribute('data-values72').split('|')))
                    ok=int(el.get_attribute('data-model72'))==m and len(got)==len(expected) and all(abs(a-b)<0.000001 for a,b in zip(got,expected)) and answer in pg.locator('#result72').text_content()
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                def layer(k):return pg.locator('[data-layer72='+k+']').count()==1
                def vals():return list(map(float,pg.locator('[data-values72]').get_attribute('data-values72').split('|')))
                def title():return pg.locator('#result72 h3').text_content()
                for m,commands in enumerate(ACTIONS):
                    do('model'+str(m))
                    last={}
                    for i,ks in enumerate(commands):
                        for cmd in ks:
                            if last.get(cmd[:-1])!=cmd:
                                do(cmd);last[cmd[:-1]]=cmd
                        exp=EXPECTED[m][i]
                        key=str([m,i])
                        texts=pg.locator('[data-model72] svg text').all_text_contents()
                        def meter(tag):
                            return float(pg.locator('[data-meter72='+tag+'] rect').get_attribute('width'))
                        if m==0:
                            model(m,exp,f'PO₂ ในอากาศแห้ง = {exp[-1]:g} mmHg')
                            ck('pressure '+key,layer('sky'+str(i)) and abs(meter('pressure')-216*exp[1]/760)<1e-6 and '21%' in texts)
                        elif m==1:
                            model(m,exp,f'รวม {exp[3]:g} • ถึงถุงลม {exp[4]:g} L/min')
                            ck('air '+key,layer('air') and meter('dead')==84 and abs(meter('fresh')-(exp[2]-150)*.56)<1e-6)
                        elif m==2:
                            model(m,exp,f'Cardiac output = {exp[-1]:g} L/min')
                            ck('stroke '+key,layer('pump') and meter('stroke')==2*exp[2] and pg.locator('[data-pulse72]').count()==exp[1]//20)
                        else:
                            model(m,exp,['EPO ระดับพื้นฐาน','EPO เพิ่มขึ้น','EPO ลดลงจากช่วงพร่อง O₂'][i])
                            ck('signal '+key,layer('renal'+str(i)) and pg.locator('[data-hormone72]').count()==[2,5,2][i])
                        if i in [[0,1,2,3],[1,5,6],[1,5,8],[0,1,2]][m]:shot(['sky','air','pump','renal'][m]+str(i))
                do('model0');do('base');do('challenge')
                def locked():return pg.locator('button[data-ph72=grade]').is_disabled()
                ck('blind',locked() and 'PO₂ ของอากาศแห้งเท่าไร ?' in pg.locator('[data-model72] svg').text_content() and '126 mmHg' not in title())
                do('vote01');ck('incomplete',locked());do('vote10');shot('challenge')
                do('grade')
                ck('two correct','ถูก 2 / 2' in pg.locator('#result72').text_content() and '126 mmHg' in title())
                do('again');do('vote02');do('vote11');do('pressure0')
                ck('clear votes',locked() and pg.locator('button[data-ph72^=vote][aria-pressed=true]').count()==0)
                do('vote00');do('vote11');do('grade')
                ck('one correct','ถูก 1 / 2' in pg.locator('#result72').text_content() and '159.6 mmHg' in title())
                do('display');do('base')
                ck('reset pressure',vals()==EXPECTED[0][1])
                do('model1');do('base');do('shallow');ck('shallow preset',vals()==EXPECTED[1][6])
                do('model2');do('base');do('resting');ck('rest preset',vals()==EXPECTED[2][1])
                for m,key,i in [(0,0,1),(1,3,1),(2,7,5),(3,9,1)]:
                    do('model'+str(m));do('base')
                    ck('reset model '+str(m),vals()==EXPECTED[m][i])
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph72=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=3:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph72=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,1),(0,1,1),(2,2,1),(1,3,1),(0,4,1),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy72').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy72').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph72^=guess]:disabled').count()==3 and pg.locator('[data-ph72=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene72="'+str(target)+'"][data-phase72="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy72').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-r6_089');shot('mechanism')
                do('both');ck('paired experiment',pg.locator('[data-model72="3"]').count()==1)
                do('tab1');do('inspect');ck('EPO',pg.locator('[data-scene72="1"][data-phase72="1"]').count()==1)
                do('tab1');do('go-r6_089')
                ck('EPO map',pg.evaluate("state.view==='disresp6'&&state.air72&&state.edge==='r6_089'"))
                click('#detail [data-ab72=r6_089]')
                ck('EPO detail',pg.locator('[data-topic72=r6_089]').count()==1)
                do('tab3')
                seq=[['ความดันบรรยากาศลด', 'PO₂ ของอากาศลด', 'ไตได้รับ O₂ ไม่พอ', 'ไตหลั่ง EPO เพิ่ม', 'ไขกระดูกสร้างเม็ดเลือดแดงเพิ่ม', 'การส่ง O₂ ให้ไตดีขึ้น', 'แรงกระตุ้นการหลั่ง EPO ลด'], ['เริ่มที่ 500 mL ต่อครั้ง', 'หัก dead space 150 mL', 'เหลือ 350 mL ต่อครั้ง', 'คูณ 12 ครั้งต่อนาที', 'ได้ 4,200 mL/min', 'หารด้วย 1,000', 'ได้ 4.2 L/min'], ['HR 100 ครั้งต่อนาที', 'คูณ SV 90 mL ต่อครั้ง', 'ได้ 9,000 mL/min', 'แปลง mL เป็น L', 'ได้ 9 L/min']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick'+str(len(order)))
                    ck('distractor '+str(idx),pg.locator('[data-count72="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy72').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc72 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count72="'+str(j+1)+'"]').count()==1 and pg.locator('.taken72').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy72').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count72="0"]').count()==1)
                do('tab4')
                # The experiment shortcut was the last quiz position before leaving the module.
                ck('preserved experiment position',pg.locator('#rc72 [aria-current=step]').get_attribute('data-ph72')=='q9')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc72 [aria-current=step]').get_attribute('data-ph72')=='q'+str(i))
                    if i in (0,3,7,9):
                        ck('hidden answers '+str(i),layer({0:'sky1',3:'air',7:'pump',9:'renal2'}[i]) and '?' in pg.locator('#rc72 svg').text_content() and pg.locator('#rc72 [data-hormone72]').count()==0)
                        if i==7:shot('question')
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph72')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why72').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic72]').dataset.topic72===B72.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally72').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally72').inner_text())
                do('exit');ck('explore',pg.evaluate("state.id==='hypox6'&&state.air72&&state.view==='disresp6'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B72.links[id],box=$('detail').querySelector('.guide72');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab72===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B72.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
                })""",[w,ids])
                for view,(source,paths) in ROUTES.items():
                    pg.evaluate("([a,v])=>{select(a,v);if(!arrows)$('toggleEdges').click()}",[source,view]);click('#swapAir72')
                    pg.locator('#atlas').scroll_into_view_if_needed()
                    ck('all targets visible',pg.locator('#drawing .hit[data-hit]').count()==6 and pg.evaluate('''()=>[...document.querySelectorAll('#drawing .hit')].every(g=>{
                        const a=g.querySelector('.shape').getBBox(),t=g.querySelector('text').getBBox();
                        return t.x>=a.x&&t.x+t.width<=a.x+a.width&&t.y>=a.y&&t.y+t.height<=a.y+a.height;
                    })'''))
                    shot('atlas_'+view,'#atlas')
                    ck('inside SVG '+view,pg.evaluate("""()=>[...document.querySelectorAll('#drawing text')].every(t=>{let a=t.getBBox();return a.x>=-1&&a.x+a.width<501&&a.y>=0&&a.y+a.height<=700})"""))
                    for i,ab in paths.items():
                        id=i
                        item=pg.evaluate("""([w,v,id,[a,b]])=>{
                         const g=document.querySelector('#edges [data-edge="'+id+'"]'),p=g.querySelector('.edgevisible'),len=p.getTotalLength(),mat=p.getScreenCTM();
                         const u=p.getPointAtLength(0),t=p.getPointAtLength(len),dist=(q,k)=>Math.hypot(q.x-anchors[k][0],q.y-anchors[k][1]);
                         const fwd=dist(u,a)+dist(t,b),rev=dist(t,a)+dist(u,b);
                         const others=[...document.querySelectorAll('#drawing .hit')].filter(g=>![a,b].includes(g.dataset.hit)).map(g=>g.querySelector('.shape').getBBox());
                         const crosses=others.some(r=>Array.from({length:101},(_,j)=>p.getPointAtLength(len*j/100)).some(q=>q.x>=r.x&&q.x<=r.x+r.width&&q.y>=r.y&&q.y<=r.y+r.height));
                         const pt=[.5,.28,.75,.14,.87].map(f=>p.getPointAtLength(f*len).matrixTransform(mat)).find(q=>document.elementFromPoint(q.x,q.y)?.closest('[data-edge]')===g);
                         const marker=p.getAttribute('marker-end'),tag=B72.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           rc32Semantic(E[id]).arrow===true&&marker==='url(#arr)'&&
                           !!document.getElementById(marker.slice(5,-1))&&p.getAttribute('stroke-dasharray')===(['r6_088','r6_090','r6_091'].includes(id)?'9 4':null)};
                        }""",[w,view,id,ab.split()])
                        if 'x'in item:
                            if touch:pg.touchscreen.tap(item['x'],item['y'])
                            else:pg.mouse.click(item['x'],item['y'])
                        item['activated']=pg.evaluate('id=>state.edge===id',id)
                        results['svg'].append(item)
                    click('#toggleEdges');ck(view+' hidden',pg.locator('#edges [data-edge]').count()==0)
                    click('#toggleEdges');ck(view+' restored',pg.locator('#edges [data-edge]').count()>=len(paths))
                    click('#swapAir72')
                    ck('respiratory map restored',pg.evaluate("!state.air72&&state.id==='alt6'") and pg.locator('#drawing [data-hit=alt6]').count()==1)
                dump();pg.close()
            screens=results['screens']
            results['checks']['unique screenshots']=len(screens)==len(set(screens))==99 and all((out/name).stat().st_size>0 for name in screens)
            results['checks']['separate model and atlas captures']=all(
                f'preview_B72_{w}_{label}.png' in screens
                for w,_,_ in VIEWS for label in ('sky1','air6','pump5','renal2','challenge','question','atlas_disresp6'))
            # Direct opening with the network disabled, without injecting the exam fixture.
            local=b.new_page(viewport=dict(width=1280,height=800))
            local.on('pageerror',lambda e:results['errors'].append(str(e)))
            local.context.set_offline(True)
            local.set_default_timeout(8000)
            local.goto((root/'index.html').resolve().as_uri(),wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph72=launch]').click()
            def offline(k):local.locator('button[data-ph72="'+k+'"]').click()
            offline('scene4');offline('phase1')
            results['checks']['file offline scene']='9 L/min' in local.locator('#stage72').text_content()
            offline('try')
            results['checks']['file offline cardiac output']='9 L/min' in local.locator('#result72').text_content()
            offline('model0');offline('challenge');offline('vote01');offline('vote10');offline('grade')
            results['checks']['file offline votes']='ถูก 2 / 2' in local.locator('#result72').text_content()
            offline('model1');offline('base')
            results['checks']['file offline airflow']='4.2 L/min' in local.locator('#result72 h3').text_content()
            offline('model3');offline('base')
            results['checks']['file offline signal']='EPO เพิ่มขึ้น' in local.locator('#result72 h3').text_content()
            offline('tab2');offline('case4');offline('guess0')
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy72').text_content()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph72=launch]').click()
            local.locator('button[data-ph72=tab2]').click()
            local.locator('button[data-ph72=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy72').count()==0 and local.locator('button[data-ph72=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH72',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[12,12,30,54,36,57,75]
