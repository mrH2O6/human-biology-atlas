"""G37 Airflow, diffusion and oxygen carriage. Test diagrams, interactions, offline study and saved exams."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,770,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'disresp6': ('asthma6', {'r6_085': 'asthma6 bronchio6', 'r6_086': 'emphy6 alve6', 'r6_087': 'co6gas hb5'})}
EXPECTED=[[[0, 1, 1], [1, 2, 0], [2, 1, 1], [3, 0, 0]], [[0, 50, 50, 16.0, 3.125], [1, 50, 100, 16.0, 6.25], [2, 50, 150, 16.0, 9.375], [3, 75, 50, 3.160494, 15.820313], [4, 75, 100, 3.160494, 31.640625], [5, 75, 150, 3.160494, 47.460938], [6, 100, 50, 1.0, 50.0], [7, 100, 100, 1.0, 100.0], [8, 100, 150, 1.0, 150.0]], [[0, 50, 1.0, 50.0], [1, 50, 1.5, 33.333333], [2, 50, 2.0, 25.0], [3, 75, 1.0, 75.0], [4, 75, 1.5, 50.0], [5, 75, 2.0, 37.5], [6, 100, 1.0, 100.0], [7, 100, 1.5, 66.666667], [8, 100, 2.0, 50.0]], [[0, 4, 1], [1, 3, 0], [2, 2, 0]]]
ACTIONS=[[['image0'], ['image1'], ['image2'], ['image3']], [['radius0', 'drive0'], ['radius0', 'drive1'], ['radius0', 'drive2'], ['radius1', 'drive0'], ['radius1', 'drive1'], ['radius1', 'drive2'], ['radius2', 'drive0'], ['radius2', 'drive1'], ['radius2', 'drive2']], [['area0', 'depth0'], ['area0', 'depth1'], ['area0', 'depth2'], ['area1', 'depth0'], ['area1', 'depth1'], ['area1', 'depth2'], ['area2', 'depth0'], ['area2', 'depth1'], ['area2', 'depth2']], [['bound0'], ['bound1'], ['bound2']]]
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH71_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    assert len(ids)==3
    with (root/'docs/RC32_BATCH70_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f)if r['group_ref']=='G37'}=={'r6_085', 'r6_086', 'r6_087'}
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B71 starting',w,flush=True)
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
                def do(k):click('button[data-ph71="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B71_{w}_{k}.png'
                    assert name not in results['screens'], f'Duplicate Batch 71 capture {name}'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc71');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))
                original=pg.evaluate("JSON.stringify(Learning10.progress())")
                for term,node,scene in [('หอบหืดหลอดลมตีบ','asthma6',0),('ตำแหน่งจับออกซิเจน','hb5',4),('คาร์บอกซีฮีโมโกลบิน','co6gas',None)]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                    click('#organlist [data-organ='+node+']');click('#detail [data-ab71='+node+']')
                    if scene is not None:
                        ck('shortcut '+node,pg.locator('[data-scene71="'+str(scene)+'"]').count()==1)
                        do('exit')
                ck('CO shortcut',pg.locator('[data-topic71=r6_087]').count()==1)
                do('tab0')
                for scene,target in enumerate([0,0,1,1,0,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene71]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place71]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage71').textContent;
                         const ok=+g.dataset.scene71===scene&&+g.dataset.phase71===phase&&nodes.length===3&&+active.dataset.place71===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&Number(svg.querySelector('[data-illustration71]').dataset.illustration71)===scene&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B71.scenes[scene][phase?'effect':'main'])&&text.includes(B71.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        layers=pg.locator('[data-scene71] [data-layer71]').evaluate_all("xs=>xs.map(t=>t.dataset.layer71)")
                        wanted=['shape0', 'shape1', 'flow', 'flow', 'shape2', 'shape3', 'diffusion', 'diffusion', 'heme0', 'heme1', 'diffusion', 'diffusion'][2*scene+phase]
                        ck('heme sites '+str([scene,phase]),pg.locator('[data-scene71] [data-site71]').count()==4*int(scene==4))
                        ck('evolving picture '+str([scene,phase]),wanted in layers)
                        shot('scene'+str(scene)+'p'+str(phase))
                    for j in range(3):
                        sel='g[data-place71="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place71="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model71="'+str([0,1,0,2,3,2][scene])+'"]').count()==1)
                    ck('scene preset '+str(scene),int(pg.locator('[data-values71]').get_attribute('data-values71').split('|')[0])==[1,1,3,0,1,2][scene])
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model71]')
                    got=list(map(float,el.get_attribute('data-values71').split('|')))
                    ok=int(el.get_attribute('data-model71'))==m and len(got)==len(expected) and all(abs(a-b)<0.000001 for a,b in zip(got,expected)) and answer in pg.locator('#result71').text_content()
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                def layer(k):return pg.locator('[data-layer71='+k+']').count()==1
                def vals():return list(map(float,pg.locator('[data-values71]').get_attribute('data-values71').split('|')))
                def title():return pg.locator('#result71 h3').text_content()
                for m,commands in enumerate(ACTIONS):
                    do('model'+str(m))
                    last={}
                    for i,ks in enumerate(commands):
                        for cmd in ks:
                            if last.get(cmd[:-1])!=cmd:
                                do(cmd);last[cmd[:-1]]=cmd
                        exp=EXPECTED[m][i]
                        key=str([m,i])
                        texts=pg.locator('[data-model71] svg text').all_text_contents()
                        def attr(name):
                            return pg.locator('[data-'+name+'71]').evaluate_all("(xs,k)=>xs.map(x=>+x.getAttribute('data-'+k+'71'))",name)
                        if m==0:
                            model(m,exp,['ช่องลมเปิด','ช่องลมแคบ','ผนังครบ','ผนังเสียหาย'][i])
                            actual=attr('lumen' if i<2 else 'septa')
                            ck('geometry '+key,layer('shape'+str(i)) and actual==[[55,55],[55,27],[5,5],[5,1]][i])
                        elif m in (1,2):
                            from decimal import Decimal,ROUND_HALF_UP
                            v=float(Decimal(str(exp[-1])).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP))
                            model(m,exp,('อัตราไหล' if m==1 else 'อัตราการแพร่')+f' ≈ {v:g}% ของเดิม')
                            if m==1:ck('radius '+key,layer('flow') and attr('radius')==exp[1:2] and str(exp[2])+'%' in texts)
                            else:
                                dims=pg.locator('[data-wall71] rect').evaluate("x=>[+x.getAttribute('width'),+x.getAttribute('height')]")
                                ck('membrane '+key,layer('diffusion') and dims==[2*exp[1],14*exp[2]])
                        else:
                            model(m,exp,f'จับ O₂ ได้สูงสุด {4-i} โมเลกุล')
                            ck('heme '+key,layer('heme'+str(i)) and pg.locator('[data-site71=CO]').count()==i and pg.locator('[data-site71=open]').count()==4-i)
                        if i in [[0,1,2,3],[0,1,5],[0,2,6],[0,1,2]][m]:shot(['shape','flow','diff','heme'][m]+str(i))
                do('model0');do('base');do('challenge')
                def locked():return pg.locator('button[data-ph71=grade]').is_disabled()
                ck('blind',locked() and 'ภาพขวาต่างจากภาพซ้ายอย่างไร ?' in pg.locator('[data-model71] svg').text_content() and 'ช่องลมแคบ' not in title())
                do('vote02');ck('incomplete',locked());do('vote10');shot('challenge')
                do('grade')
                ck('two correct','ถูก 2 / 2' in pg.locator('#result71').text_content() and 'ช่องลมแคบ' in title())
                do('again');do('vote02');do('vote11');do('image3')
                ck('clear votes',locked() and pg.locator('button[data-ph71^=vote][aria-pressed=true]').count()==0)
                do('vote00');do('vote12');do('grade')
                ck('one correct','ถูก 1 / 2' in pg.locator('#result71').text_content() and 'ผนังเสียหาย' in title())
                do('display');do('base')
                ck('reset image',vals()==EXPECTED[0][1])
                do('model1');do('base');do('drive2');do('baseflow');ck('pressure reset',vals()==EXPECTED[1][1])
                do('model2');do('base');do('thin');ck('thickness reset',vals()==EXPECTED[2][0])
                for m,key,i in [(0,0,1),(1,3,1),(2,7,2),(3,9,1)]:
                    do('model'+str(m));do('base')
                    ck('reset model '+str(m),vals()==EXPECTED[m][i])
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph71=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=3:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph71=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,1),(0,1,1),(2,2,1),(1,3,1),(0,4,1),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy71').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy71').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph71^=guess]:disabled').count()==3 and pg.locator('[data-ph71=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene71="'+str(target)+'"][data-phase71="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy71').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-r6_087');shot('mechanism')
                do('both');ck('paired experiment',pg.locator('[data-model71="3"]').count()==1)
                do('tab1');do('inspect');ck('CO',pg.locator('[data-scene71="4"][data-phase71="1"]').count()==1)
                do('tab1');do('go-r6_087')
                ck('CO map',pg.evaluate("state.view==='disresp6'&&state.air71&&state.edge==='r6_087'"))
                click('#detail [data-ab71=r6_087]')
                ck('CO detail',pg.locator('[data-topic71=r6_087]').count()==1)
                do('tab3')
                seq=[['กล้ามเนื้อเรียบหดตัว', 'รัศมีช่องลมลดลง', 'ความต้านทานเพิ่ม', 'กำหนดผลต่างความดันเดิม', 'อัตราไหลลดลง', 'เทียบในเวลาที่เท่ากัน', 'ปริมาตรลมผ่านน้อยลง'], ['ผนังกั้นถุงลมเสียหาย', 'พื้นที่แลกเปลี่ยนลดลง', 'กำหนดพื้นที่ใหม่ 50%', 'ให้ความหนาเท่าเดิม', 'คงสมบัติการแพร่และผลต่างความดันย่อย', 'คูณอัตราเดิมด้วย 0.5', 'อัตราใหม่เหลือครึ่งหนึ่ง'], ['CO จับฮีม 1 จุด', 'เกิด COHb', 'เหลือที่ให้ O₂ จับ 3 จุด', 'ความจุขน O₂ ลดลง', 'อีกผลหนึ่งคือปล่อย O₂ ยากขึ้น']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick'+str(len(order)))
                    ck('distractor '+str(idx),pg.locator('[data-count71="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy71').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc71 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count71="'+str(j+1)+'"]').count()==1 and pg.locator('.taken71').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy71').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count71="0"]').count()==1)
                do('tab4')
                # The experiment shortcut was the last quiz position before leaving the module.
                ck('preserved experiment position',pg.locator('#rc71 [aria-current=step]').get_attribute('data-ph71')=='q9')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc71 [aria-current=step]').get_attribute('data-ph71')=='q'+str(i))
                    if i in (0,3,7,9):
                        ck('hidden answers '+str(i),layer({0:'shape1',3:'flow',7:'diffusion',9:'heme2'}[i]) and '?' in pg.locator('#rc71 svg').text_content())
                        if i==7:shot('question')
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph71')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why71').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic71]').dataset.topic71===B71.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally71').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally71').inner_text())
                do('exit');ck('explore',pg.evaluate("state.id==='co6gas'&&state.air71&&state.view==='disresp6'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B71.links[id],box=$('detail').querySelector('.guide71');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab71===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B71.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
                })""",[w,ids])
                for view,(source,paths) in ROUTES.items():
                    pg.evaluate("([a,v])=>{select(a,v);if(!arrows)$('toggleEdges').click()}",[source,view]);click('#swapAir71')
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
                         const marker=p.getAttribute('marker-end'),tag=B71.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           rc32Semantic(E[id]).arrow===true&&marker==='url(#arr)'&&
                           !!document.getElementById(marker.slice(5,-1))&&p.getAttribute('stroke-dasharray')===(['r6_085','r6_086'].includes(id)?'9 4':null)};
                        }""",[w,view,id,ab.split()])
                        if 'x'in item:
                            if touch:pg.touchscreen.tap(item['x'],item['y'])
                            else:pg.mouse.click(item['x'],item['y'])
                        item['activated']=pg.evaluate('id=>state.edge===id',id)
                        results['svg'].append(item)
                    click('#toggleEdges');ck(view+' hidden',pg.locator('#edges [data-edge]').count()==0)
                    click('#toggleEdges');ck(view+' restored',pg.locator('#edges [data-edge]').count()>=len(paths))
                    click('#swapAir71')
                    ck('respiratory map restored',pg.evaluate("!state.air71&&state.id==='asthma6'") and pg.locator('#drawing [data-hit=asthma6]').count()==1)
                dump();pg.close()
            screens=results['screens']
            results['checks']['unique screenshots']=len(screens)==len(set(screens))==99 and all((out/name).stat().st_size>0 for name in screens)
            results['checks']['separate model and atlas captures']=all(
                f'preview_B71_{w}_{label}.png' in screens
                for w,_,_ in VIEWS for label in ('shape1','flow1','diff2','heme2','challenge','question','atlas_disresp6'))
            # Direct opening with the network disabled, without injecting the exam fixture.
            local=b.new_page(viewport=dict(width=1280,height=800))
            local.on('pageerror',lambda e:results['errors'].append(str(e)))
            local.context.set_offline(True)
            local.set_default_timeout(8000)
            local.goto((root/'index.html').resolve().as_uri(),wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph71=launch]').click()
            def offline(k):local.locator('button[data-ph71="'+k+'"]').click()
            offline('scene4');offline('phase1')
            results['checks']['file offline scene']='สูงสุด 3 โมเลกุล' in local.locator('#stage71').text_content()
            offline('try')
            results['checks']['file offline Hb']='สูงสุด 3 โมเลกุล' in local.locator('#result71').text_content()
            offline('model0');offline('challenge');offline('vote02');offline('vote10');offline('grade')
            results['checks']['file offline votes']='ถูก 2 / 2' in local.locator('#result71').text_content()
            offline('model1');offline('base')
            results['checks']['file offline airflow']='6.25%' in local.locator('#result71 h3').text_content()
            offline('model2');offline('base')
            results['checks']['file offline diffusion']='25%' in local.locator('#result71 h3').text_content()
            offline('tab2');offline('case4');offline('guess0')
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy71').text_content()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph71=launch]').click()
            local.locator('button[data-ph71=tab2]').click()
            local.locator('button[data-ph71=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy71').count()==0 and local.locator('button[data-ph71=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH71',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[9,9,30,54,36,57,75]
