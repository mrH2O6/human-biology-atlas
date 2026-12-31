"""G39 Pleural pressure, airflow and epinephrine. Chromium mouse, touch, keyboard and file checks."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,770,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'disresp6': ('pneumo6', {'r6_092': 'pneumo6 ppl6', 'r6_093': 'epi bronchio6'})}
EXPECTED=[[[0, -5, 0, 5], [1, -2, 0, 2], [2, 0, 0, 0], [3, -7, 0, 7]], [[0, -1, -7, 6, 1], [1, -1, -5, 4, 1], [2, -1, -2, 1, 1], [3, 0, -7, 7, 0], [4, 0, -5, 5, 0], [5, 0, -2, 2, 0], [6, 1, -7, 8, -1], [7, 1, -5, 6, -1], [8, 1, -2, 3, -1]], [[0, 0, 1, 0.0], [1, 0, 2, 0.0], [2, 0, 4, 0.0], [3, 2, 1, 2.0], [4, 2, 2, 1.0], [5, 2, 4, 0.5], [6, 4, 1, 4.0], [7, 4, 2, 2.0], [8, 4, 4, 1.0]], [[0, 1, 1], [1, 2, 0], [2, 0, 2]]]
ACTIONS=[[['pleura0'], ['pleura1'], ['pleura2'], ['pleura3']], [['alveolus0', 'space0'], ['alveolus0', 'space1'], ['alveolus0', 'space2'], ['alveolus1', 'space0'], ['alveolus1', 'space1'], ['alveolus1', 'space2'], ['alveolus2', 'space0'], ['alveolus2', 'space1'], ['alveolus2', 'space2']], [['drive0', 'load0'], ['drive0', 'load1'], ['drive0', 'load2'], ['drive1', 'load0'], ['drive1', 'load1'], ['drive1', 'load2'], ['drive2', 'load0'], ['drive2', 'load1'], ['drive2', 'load2']], [['beta0'], ['beta1'], ['beta2']]]
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH73_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    assert len(ids)==2
    with (root/'docs/RC32_BATCH72_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f)if r['group_ref']=='G39'}=={'r6_092','r6_093'}
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B73 starting',w,flush=True)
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
                def do(k):click('button[data-ph73="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B73_{w}_{k}.png'
                    assert name not in results['screens'], f'Duplicate Batch 73 capture {name}'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc73');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))
                original=pg.evaluate("JSON.stringify(Learning10.progress())")
                for term,node,scene in [('ปอดแฟบจากลม','pneumo6',0),('อะดรีนาลีนขยายหลอดลม','epi',4),('ช่องลมกับแรงต้าน','bronchio6',5),('ความดันเยื่อหุ้มปอด','ppl6',None)]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                    click('#organlist [data-organ='+node+']');click('#detail [data-ab73='+node+']')
                    if scene is not None:
                        ck('shortcut '+node,pg.locator('[data-scene73="'+str(scene)+'"]').count()==1)
                        do('exit')
                ck('pleural shortcut',pg.locator('[data-topic73=r6_092]').count()==1)
                do('tab0')
                for scene,target in enumerate([0,0,1,1,0,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene73]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place73]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage73').textContent;
                         const ok=+g.dataset.scene73===scene&&+g.dataset.phase73===phase&&nodes.length===3&&+active.dataset.place73===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&Number(svg.querySelector('[data-illustration73]').dataset.illustration73)===scene&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B73.scenes[scene][phase?'effect':'main'])&&text.includes(B73.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        layers=pg.locator('[data-scene73] [data-layer73]').evaluate_all("xs=>xs.map(t=>t.dataset.layer73)")
                        wanted=['lung0', 'lung1', 'lung1', 'lung2', 'air', 'air', 'air', 'air', 'beta0', 'beta1', 'tube', 'tube'][2*scene+phase]
                        ck('air direction '+str([scene,phase]),pg.locator('[data-scene73] [data-flow73]').evaluate_all('xs=>xs.map(t=>Number(t.dataset.flow73))')==[[],[],[],[],[0],[1],[1],[2],[],[],[],[]][2*scene+phase])
                        ck('evolving picture '+str([scene,phase]),wanted in layers)
                        shot('scene'+str(scene)+'p'+str(phase))
                    for j in range(3):
                        sel='g[data-place73="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place73="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model73="'+str([0,0,1,1,3,2][scene])+'"]').count()==1)
                    ck('scene preset '+str(scene),int(pg.locator('[data-values73]').get_attribute('data-values73').split('|')[0])==[1,2,3,7,1,3][scene])
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model73]')
                    got=list(map(float,el.get_attribute('data-values73').split('|')))
                    ok=int(el.get_attribute('data-model73'))==m and len(got)==len(expected) and all(abs(a-b)<0.000001 for a,b in zip(got,expected)) and answer in pg.locator('#result73').text_content()
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                def layer(k):return pg.locator('[data-layer73='+k+']').count()==1
                def vals():return list(map(float,pg.locator('[data-values73]').get_attribute('data-values73').split('|')))
                def title():return pg.locator('#result73 h3').text_content()
                for m,commands in enumerate(ACTIONS):
                    do('model'+str(m))
                    last={}
                    for i,ks in enumerate(commands):
                        for cmd in ks:
                            if last.get(cmd[:-1])!=cmd:
                                do(cmd);last[cmd[:-1]]=cmd
                        exp=EXPECTED[m][i]
                        key=str([m,i])
                        texts=pg.locator('[data-model73] svg text').all_text_contents()
                        def meter(tag):
                            return float(pg.locator('[data-meter73='+tag+'] rect').get_attribute('width'))
                        if m==0:
                            model(m,exp,f'PA − Ppl = {exp[3]} cmH₂O')
                            ck('pleural '+key,layer('lung'+str(i)) and meter('expand')==32*exp[3])
                        elif m==1:
                            a=exp[1]+1
                            model(m,exp,['ลมเข้า','ไม่มีลมสุทธิ','ลมออก'][a]+f' • PA − Ppl = {exp[3]} cmH₂O')
                            ck('air '+key,layer('air') and pg.locator('[data-flow73]').get_attribute('data-flow73')==str(a))
                        elif m==2:
                            model(m,exp,f'Q = {exp[-1]:g} หน่วยสมมติ')
                            ck('flow '+key,layer('tube') and meter('rate')==59*exp[3])
                        else:
                            model(m,exp,['ช่องลมระดับอ้างอิง','ช่องลมกว้างขึ้น','ช่องลมกลับสู่ระดับอ้างอิง'][i])
                            ck('signal '+key,layer('beta'+str(i)) and pg.locator('[data-wall73]').get_attribute('data-wall73')==['22','36','22'][i])
                        if i in [[0,1,2,3],[0,3,7],[2,3,5],[0,1,2]][m]:shot(['lung','air','tube','beta'][m]+str(i))
                do('model0');do('base');do('challenge')
                def locked():return pg.locator('button[data-ph73=grade]').is_disabled()
                ck('blind',locked() and 'ผลต่างที่ช่วยกางปอดเท่าไร ?' in pg.locator('[data-model73] svg').text_content() and 'PA − Ppl = 2' not in title())
                do('vote02');ck('incomplete',locked());do('vote10');shot('challenge')
                do('grade')
                ck('two correct','ถูก 2 / 2' in pg.locator('#result73').text_content() and 'PA − Ppl = 2 cmH₂O' in title())
                do('again');do('vote02');do('vote11');do('pleura0')
                ck('clear votes',locked() and pg.locator('button[data-ph73^=vote][aria-pressed=true]').count()==0)
                do('vote00');do('vote11');do('grade')
                ck('one correct','ถูก 1 / 2' in pg.locator('#result73').text_content() and 'PA − Ppl = 5 cmH₂O' in title())
                do('display');do('base')
                ck('reset pressure',vals()==EXPECTED[0][1])
                do('model1');do('base');do('pauseair');ck('pause preset',vals()==EXPECTED[1][3])
                do('model2');do('base');do('nodrive');ck('zero drive',vals()==EXPECTED[2][2])
                for m,key,i in [(0,0,1),(1,3,1),(2,7,5),(3,9,1)]:
                    do('model'+str(m));do('base')
                    ck('reset model '+str(m),vals()==EXPECTED[m][i])
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph73=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=3:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph73=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,1),(0,1,1),(2,2,1),(1,3,1),(0,4,1),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy73').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy73').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph73^=guess]:disabled').count()==3 and pg.locator('[data-ph73=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene73="'+str(target)+'"][data-phase73="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy73').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-r6_093');shot('mechanism')
                do('both');ck('paired experiment',pg.locator('[data-model73="3"]').count()==1)
                do('tab1');do('inspect');ck('Epinephrine',pg.locator('[data-scene73="4"][data-phase73="1"]').count()==1)
                do('tab1');do('go-r6_093')
                ck('Epinephrine map',pg.evaluate("state.view==='disresp6'&&state.air73&&state.edge==='r6_093'"))
                click('#detail [data-ab73=r6_093]')
                ck('Epinephrine detail',pg.locator('[data-topic73=r6_093]').count()==1)
                do('tab3')
                seq=[['กะบังลมหดตัว', 'ปริมาตรทรวงอกเพิ่ม', 'ปอดขยายตาม', 'PA ต่ำกว่าบรรยากาศ', 'อากาศไหลเข้า', 'PA กลับมาเท่าบรรยากาศ', 'ลมสุทธิหยุดไหล'], ['ต่อมหมวกไตส่วนในหลั่งเอพิเนฟริน', 'ฮอร์โมนเดินทางในเลือด', 'กระตุ้น β₂ ที่หลอดลมฝอย', 'กล้ามเนื้อเรียบคลายตัว', 'ช่องลมกว้างขึ้น', 'ความต้านทานลดลง', 'อัตราการไหลเพิ่มขึ้น'], ['ลมเข้าช่องเยื่อหุ้มปอด', 'Ppl สูงขึ้น', 'PA − Ppl ลดลง', 'แรงดันที่ช่วยกางปอดลดลง', 'ปอดด้านนั้นหดกลับได้มากขึ้น']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick'+str(len(order)))
                    ck('distractor '+str(idx),pg.locator('[data-count73="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy73').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc73 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count73="'+str(j+1)+'"]').count()==1 and pg.locator('.taken73').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy73').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count73="0"]').count()==1)
                do('tab4')
                # The experiment shortcut was the last quiz position before leaving the module.
                ck('preserved experiment position',pg.locator('#rc73 [aria-current=step]').get_attribute('data-ph73')=='q9')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc73 [aria-current=step]').get_attribute('data-ph73')=='q'+str(i))
                    if i in (0,3,7,9):
                        ck('hidden answers '+str(i),layer({0:'lung1',3:'air',7:'tube',9:'beta1'}[i]) and '?' in pg.locator('#rc73 svg').text_content() and pg.locator('#rc73 [data-flow73],#rc73 [data-meter73],#rc73 [data-wall73] circle').count()==0)
                        if i==7:shot('question')
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph73')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why73').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic73]').dataset.topic73===B73.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally73').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally73').inner_text())
                do('exit');ck('explore',pg.evaluate("state.id==='epi'&&state.air73&&state.view==='disresp6'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B73.links[id],box=$('detail').querySelector('.guide73');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab73===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B73.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
                })""",[w,ids])
                for view,(source,paths) in ROUTES.items():
                    pg.evaluate("([a,v])=>{select(a,v);if(!arrows)$('toggleEdges').click()}",[source,view]);click('#swapAir73')
                    pg.locator('#atlas').scroll_into_view_if_needed()
                    ck('all targets visible',pg.locator('#drawing .hit[data-hit]').count()==4 and pg.evaluate('''()=>[...document.querySelectorAll('#drawing .hit')].every(g=>{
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
                         const marker=p.getAttribute('marker-end'),tag=B73.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           rc32Semantic(E[id]).arrow===true&&marker==='url(#arr)'&&
                           !!document.getElementById(marker.slice(5,-1))&&p.getAttribute('stroke-dasharray')===(['r6_092'].includes(id)?'9 4':null)};
                        }""",[w,view,id,ab.split()])
                        if 'x'in item:
                            if touch:pg.touchscreen.tap(item['x'],item['y'])
                            else:pg.mouse.click(item['x'],item['y'])
                        item['activated']=pg.evaluate('id=>state.edge===id',id)
                        results['svg'].append(item)
                    click('#toggleEdges');ck(view+' hidden',pg.locator('#edges [data-edge]').count()==0)
                    click('#toggleEdges');ck(view+' restored',pg.locator('#edges [data-edge]').count()>=len(paths))
                    click('#swapAir73')
                    ck('respiratory map restored',pg.evaluate("!state.air73&&state.id==='pneumo6'") and pg.locator('#drawing [data-hit=pneumo6]').count()==1)
                dump();pg.close()
            screens=results['screens']
            results['checks']['unique screenshots']=len(screens)==len(set(screens))==99 and all((out/name).stat().st_size>0 for name in screens)
            results['checks']['separate model and atlas captures']=all(
                f'preview_B73_{w}_{label}.png' in screens
                for w,_,_ in VIEWS for label in ('lung1','air3','tube3','beta1','challenge','question','atlas_disresp6'))
            # Direct opening with the network disabled, without injecting the exam fixture.
            local=b.new_page(viewport=dict(width=1280,height=800))
            local.on('pageerror',lambda e:results['errors'].append(str(e)))
            local.context.set_offline(True)
            local.set_default_timeout(8000)
            local.goto((root/'index.html').resolve().as_uri(),wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph73=launch]').click()
            def offline(k):local.locator('button[data-ph73="'+k+'"]').click()
            offline('scene4');offline('phase1')
            results['checks']['file offline scene']='กล้ามเนื้อคลายตัว' in local.locator('#stage73').text_content()
            offline('try')
            results['checks']['file offline bronchodilation']='ช่องลมกว้างขึ้น' in local.locator('#result73').text_content()
            offline('model0');offline('challenge');offline('vote02');offline('vote10');offline('grade')
            results['checks']['file offline votes']='ถูก 2 / 2' in local.locator('#result73').text_content()
            offline('model1');offline('base')
            results['checks']['file offline airflow']='ลมเข้า • PA − Ppl = 4 cmH₂O' in local.locator('#result73 h3').text_content()
            offline('model2');offline('base')
            results['checks']['file offline flow']='Q = 0.5 หน่วยสมมติ' in local.locator('#result73 h3').text_content()
            offline('tab2');offline('case4');offline('guess0')
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy73').text_content()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph73=launch]').click()
            local.locator('button[data-ph73=tab2]').click()
            local.locator('button[data-ph73=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy73').count()==0 and local.locator('button[data-ph73=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH73',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[6,6,30,54,36,57,75]
