"""G40 Comparative digestion. Chromium clicks, touch, keyboard, diagrams and offline exam isolation."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,770,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'animal7': ('intra7', {'dg7_001': 'intra7 extra7', 'dg7_002': 'crop7 gizzard7', 'dg7_003': 'rumen7 reticulum7', 'dg7_004': 'reticulum7 rumen7', 'dg7_005': 'reticulum7 omasum7', 'dg7_006': 'omasum7 abomasum7'})}
EXPECTED=[[[0, 1, 0, 0], [1, 0, 1, 1], [2, 1, 0, 1], [3, 0, 1, 2]], [[0, 2, 0, 1], [1, 2, 2, 0], [2, 2, 2, 0], [3, 3, 0, 1], [4, 3, 1, 2], [5, 3, 2, 0]], [[0, 5, 1, 0], [1, 6, 0, 0], [2, 7, 3, 2], [3, 9, 2, 1]], [[0, 4, 0, 1], [1, 6, 1, 3], [2, 10, 2, 0], [3, 11, 3, 2]]]
ANSWERS=[['ในเซลล์ • ไม่มี', 'นอกเซลล์ • ไม่สมบูรณ์', 'ในเซลล์ • ไม่สมบูรณ์', 'นอกเซลล์ • สมบูรณ์'], ['กระเพาะพัก • เก็บชั่วคราว', 'กึ๋น • บด', 'กึ๋น • บด', 'กระเพาะพัก • เก็บชั่วคราว', 'กระเพาะต่อม • หลั่งน้ำย่อย', 'กึ๋น • บด'], ['เรติคูลัม • คลุกในคู่ห้อง', 'รูเมน • คลุกในคู่ห้อง', 'ปาก • ย้อนกลับปาก', 'โอมาซัม • ผ่านไปห้องถัดไป'], ['รูเมน • หมักเส้นใย', 'เรติคูลัม • คัดอนุภาค', 'โอมาซัม • ดูดน้ำ', 'อะโบมาซัม • หลั่งกรด']]
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH74_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    assert len(ids)==6
    with (root/'docs/RC32_BATCH73_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f)if r['group_ref']=='G40'}==set(ids)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B74 starting',w,flush=True)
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
                def do(k):click('button[data-ph74="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B74_{w}_{k}.png'
                    assert name not in results['screens'], f'Duplicate Batch 74 capture {name}'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc74');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))
                original=pg.evaluate("JSON.stringify(Learning10.progress())")
                for term,node,scene in [('ย่อยในฟูดแวคิวโอล', 'intra7', 0), ('ย่อยในโพรงไฮดรา', 'extra7', None), ('ที่พักอาหารไส้เดือน', 'crop7', 1), ('ส่วนบดเชิงกล', 'gizzard7', None), ('ห้องหมักผ้าขี้ริ้ว', 'rumen7', 2), ('ห้องรังผึ้ง', 'reticulum7', None), ('ห้องสามสิบกลีบ', 'omasum7', 4), ('ห้องกระเพาะแท้', 'abomasum7', None)]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                    click('#organlist [data-organ='+node+']');click('#detail [data-ab74='+node+']')
                    if scene is not None:
                        ck('shortcut '+node,pg.locator('[data-scene74="'+str(scene)+'"]').count()==1)
                        do('exit')
                    else:
                        ck('shortcut '+node,pg.locator('[data-topic74='+{'extra7':'dg7_001','gizzard7':'dg7_002','reticulum7':'dg7_004','abomasum7':'dg7_006'}[node]+']').count()==1)
                        if node!='abomasum7':do('exit')
                do('tab0')
                for scene,target in enumerate([1,0,0,1,2,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene74]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place74]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage74').textContent;
                         const ok=+g.dataset.scene74===scene&&+g.dataset.phase74===phase&&nodes.length===3&&+active.dataset.place74===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&Number(svg.querySelector('[data-illustration74]').dataset.illustration74)===scene&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B74.scenes[scene][phase?'effect':'main'])&&text.includes(B74.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        layers=pg.locator('[data-scene74] [data-layer74]').evaluate_all("xs=>xs.map(t=>t.dataset.layer74)")
                        wanted='art'+str(scene*2+phase)
                        motion=pg.locator('[data-scene74] [data-transfer74]').evaluate_all('xs=>xs.map(t=>t.dataset.transfer74)')
                        ck('passage '+str([scene,phase]),motion==[[],[],[],[],[],['0-1'],['1-0'],['1-4'],[],['1-2'],[],['2-3']][scene*2+phase])
                        ck('evolving picture '+str([scene,phase]),wanted in layers)
                        shot('scene'+str(scene)+'p'+str(phase))
                    for j in range(3):
                        sel='g[data-place74="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place74="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model74="'+str([0,1,2,2,2,3][scene])+'"]').count()==1)
                    ck('scene preset '+str(scene),int(pg.locator('[data-values74]').get_attribute('data-values74').split('|')[0])==[2,4,0,2,3,3][scene])
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model74]')
                    got=list(map(float,el.get_attribute('data-values74').split('|')))
                    ok=int(el.get_attribute('data-model74'))==m and len(got)==len(expected) and all(abs(a-b)<0.000001 for a,b in zip(got,expected)) and answer in pg.locator('#result74').text_content()
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                def layer(k):return pg.locator('[data-layer74='+k+']').count()==1
                def vals():return list(map(float,pg.locator('[data-values74]').get_attribute('data-values74').split('|')))
                def title():return pg.locator('#result74 h3').text_content()
                for m,examples in enumerate(EXPECTED):
                    do('model'+str(m));do('base')
                    for i,exp in enumerate(examples):
                        if m==1:
                            do('step'+str(i%3))
                            if i==3:do('slot3')
                        else:do('slot'+str(i))
                        model(m,exp,ANSWERS[m][i])
                        ck('art '+str([m,i]),layer('art'+str(exp[1])))
                        if m==3:
                            names=['รูเมน','เรติคูลัม','โอมาซัม','อะโบมาซัม']
                            organs=pg.locator('[data-model74] svg [data-organ74]').evaluate_all('els=>els.map(g=>g.dataset.organ74)')
                            labels=pg.locator('[data-model74] svg text').all_text_contents()
                            ck('single compartment '+str(i),organs==[str(i)] and names[i] in labels and not any(n in labels for n in names if n!=names[i]))
                            do('challenge')
                            ck('covered name '+str(i),not set(names).intersection(pg.locator('[data-model74] svg text').all_text_contents()) and pg.locator('[data-model74] svg [data-organ74]').get_attribute('data-organ74')==str(i))
                            do('display')
                        if i in [[0,1,2,3],[1,3,4],[0,1,2],[2,3,0]][m]:shot(['site','pass','move','surface'][m]+str(i))
                do('model0');do('base');do('challenge')
                def locked():return pg.locator('button[data-ph74=grade]').is_disabled()
                ck('blind',locked() and '?' in pg.locator('[data-model74] svg').text_content())
                do('vote00');ck('incomplete',locked());do('vote10');shot('challenge')
                do('grade')
                ck('two correct','ถูก 2 / 2' in pg.locator('#result74').text_content() and title()==ANSWERS[0][0])
                do('again');do('vote02');do('vote11');do('slot1')
                ck('clear votes',locked() and pg.locator('button[data-ph74^=vote][aria-pressed=true]').count()==0)
                do('vote00');do('vote11');do('grade')
                ck('one correct','ถูก 1 / 2' in pg.locator('#result74').text_content() and title()==ANSWERS[0][1])
                do('display');do('base');ck('reset site',vals()==EXPECTED[0][0])
                do('model1');do('base');do('step1');do('slot4')
                ck('chicken adds glandular stomach',vals()==EXPECTED[1][4]);do('slot1')
                ck('worm to gizzard',vals()==EXPECTED[1][1])
                for m,key,i in [(0,0,0),(1,3,0),(2,7,0),(3,9,0)]:
                    do('model'+str(m));do('base')
                    ck('reset model '+str(m),vals()==EXPECTED[m][i])
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph74=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=3:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph74=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,1),(0,1,1),(2,2,1),(1,3,1),(0,4,1),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy74').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy74').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph74^=guess]:disabled').count()==3 and pg.locator('[data-ph74=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene74="'+str(target)+'"][data-phase74="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy74').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-dg7_006');shot('mechanism')
                do('both');ck('paired experiment',pg.locator('[data-model74="3"]').count()==1)
                do('tab1');do('inspect');ck('Abomasum',pg.locator('[data-scene74="5"][data-phase74="1"]').count()==1)
                do('tab1');do('go-dg7_006')
                ck('Abomasum map',pg.evaluate("state.view==='animal7'&&state.feed74&&state.edge==='dg7_006'"))
                click('#detail [data-ab74=dg7_006]')
                ck('Abomasum detail',pg.locator('[data-topic74=dg7_006]').count()==1)
                do('tab3')
                seq=[['หนวดจับเหยื่อ', 'นำเหยื่อเข้าปาก', 'เหยื่ออยู่ในโพรงอาหาร', 'เอนไซม์ย่อยในโพรง', 'เซลล์รับอนุภาคเล็ก', 'อาหารอยู่ในฟูดแวคิวโอล', 'ย่อยต่อในเซลล์'], ['ปาก', 'หลอดอาหารส่วนต้น', 'กระเพาะพัก', 'หลอดอาหารส่วนถัดไป', 'กระเพาะต่อม', 'กึ๋น', 'ลำไส้เล็ก'], ['เรติคูลัม', 'ช่องเปิดไปโอมาซัม', 'โอมาซัม', 'อะโบมาซัม', 'ลำไส้เล็ก']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick'+str(len(order)))
                    ck('distractor '+str(idx),pg.locator('[data-count74="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy74').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc74 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count74="'+str(j+1)+'"]').count()==1 and pg.locator('.taken74').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy74').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count74="0"]').count()==1)
                do('tab4')
                # The experiment shortcut was the last quiz position before leaving the module.
                ck('preserved experiment position',pg.locator('#rc74 [aria-current=step]').get_attribute('data-ph74')=='q9')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc74 [aria-current=step]').get_attribute('data-ph74')=='q'+str(i))
                    if i in (0,3,7,9):
                        ck('question cue '+str(i),layer({0:'art1',3:'art3',7:'art9',9:'art11'}[i]) and '?' in pg.locator('#rc74 svg').text_content() and pg.locator('#why74').count()==0)
                        if i==7:shot('question')
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph74')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why74').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic74]').dataset.topic74===B74.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally74').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally74').inner_text())
                do('exit');ck('explore',pg.evaluate("state.id==='omasum7'&&state.feed74&&state.view==='animal7'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B74.links[id],box=$('detail').querySelector('.guide74');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab74===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B74.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
                })""",[w,ids])
                for view,(source,paths) in ROUTES.items():
                    pg.evaluate("([a,v])=>{select(a,v);if(!arrows)$('toggleEdges').click()}",[source,view]);click('#swapFeed74')
                    pg.locator('#atlas').scroll_into_view_if_needed()
                    ck('all targets visible',pg.locator('#drawing .hit[data-hit]').count()==8 and pg.evaluate('''()=>[...document.querySelectorAll('#drawing .hit')].every(g=>{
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
                         const marker=p.getAttribute('marker-end'),tag=B74.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           (id==='dg7_001'?(!rc32Semantic(E[id]).arrow&&!marker&&p.getAttribute('stroke-dasharray')==='4 3'):
                            (rc32Semantic(E[id]).arrow&&marker==='url(#arr)'&&!!document.getElementById('arr')&&!p.getAttribute('stroke-dasharray')))};
                        }""",[w,view,id,ab.split()])
                        if 'x'in item:
                            if touch:pg.touchscreen.tap(item['x'],item['y'])
                            else:pg.mouse.click(item['x'],item['y'])
                        item['activated']=pg.evaluate('id=>state.edge===id',id)
                        results['svg'].append(item)
                    click('#toggleEdges');ck(view+' hidden',pg.locator('#edges [data-edge]').count()==0)
                    click('#toggleEdges');ck(view+' restored',pg.locator('#edges [data-edge]').count()>=len(paths))
                    click('#swapFeed74')
                    ck('digestion map restored',pg.evaluate("!state.feed74&&state.id==='intra7'") and pg.locator('#drawing [data-hit=intra7]').count()==1)
                dump();pg.close()
            screens=results['screens']
            results['checks']['unique screenshots']=len(screens)==len(set(screens))==99 and all((out/name).stat().st_size>0 for name in screens)
            results['checks']['separate model and atlas captures']=all(
                f'preview_B74_{w}_{label}.png' in screens
                for w,_,_ in VIEWS for label in ('site1','pass4','move1','surface3','challenge','question','atlas_animal7'))
            # Direct opening with the network disabled, without injecting the exam fixture.
            local=b.new_page(viewport=dict(width=1280,height=800))
            local.on('pageerror',lambda e:results['errors'].append(str(e)))
            local.context.set_offline(True)
            local.set_default_timeout(8000)
            local.goto((root/'index.html').resolve().as_uri(),wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph74=launch]').click()
            def offline(k):local.locator('button[data-ph74="'+k+'"]').click()
            offline('scene4');offline('phase1')
            results['checks']['file offline scene']='โอมาซัม' in local.locator('#stage74').text_content()
            offline('try')
            results['checks']['file offline passage']=ANSWERS[2][3] in local.locator('#result74').text_content()
            offline('model0');offline('challenge');offline('vote00');offline('vote10');offline('grade')
            results['checks']['file offline votes']='ถูก 2 / 2' in local.locator('#result74').text_content()
            offline('model1');offline('base')
            results['checks']['file offline crop']=ANSWERS[1][0] in local.locator('#result74 h3').text_content()
            offline('model2');offline('base')
            results['checks']['file offline exchange']=ANSWERS[2][0] in local.locator('#result74 h3').text_content()
            offline('tab2');offline('case4');offline('guess0')
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy74').text_content()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph74=launch]').click()
            local.locator('button[data-ph74=tab2]').click()
            local.locator('button[data-ph74=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy74').count()==0 and local.locator('button[data-ph74=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH74',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[18,18,30,54,36,57,54]
