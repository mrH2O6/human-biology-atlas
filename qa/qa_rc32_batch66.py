"""Breathing cycle, pressure, respiratory muscles and ventilation."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'breath6':('vent6',{'r6_031': 'dia6 inhale6', 'r6_032': 'extic6 inhale6', 'r6_033': 'inhale6 palv6', 'r6_034': 'recoil6 exhale6', 'r6_035': 'intic6 forced6', 'r6_036': 'exhale6 palv6', 'r6_037': 'inhale6 ppl6', 'r6_079': 'dia6 vent6'})}
EXPECTED=[[[0, 0, 0, 0], [1, 50, -1, 1], [2, 100, 0, 0], [3, 50, 1, -1]], [[0, -1, 1, 1.0], [1, -1, 2, 0.5], [2, -1, 3, 0.3333333333333333], [3, 0, 1, 0.0], [4, 0, 2, 0.0], [5, 0, 3, 0.0], [6, 1, 1, -1.0], [7, 1, 2, -0.5], [8, 1, 3, -0.3333333333333333]], [[0, -1, -5, 4], [1, -1, -8, 7], [2, 0, -5, 5], [3, 0, -8, 8], [4, 1, -5, 6], [5, 1, -8, 9]], [[0, 250, 12, 100, 3.0, 1.8], [1, 250, 12, 150, 3.0, 1.2], [2, 250, 24, 100, 6.0, 3.6], [3, 250, 24, 150, 6.0, 2.4], [4, 500, 12, 100, 6.0, 4.8], [5, 500, 12, 150, 6.0, 4.2], [6, 500, 24, 100, 12.0, 9.6], [7, 500, 24, 150, 12.0, 8.4]]]
ACTIONS=[[['step0'], ['step1'], ['step2'], ['step3']], [['pa0', 'res0'], ['pa0', 'res1'], ['pa0', 'res2'], ['pa1', 'res0'], ['pa1', 'res1'], ['pa1', 'res2'], ['pa2', 'res0'], ['pa2', 'res1'], ['pa2', 'res2']], [['pb0', 'pl0'], ['pb0', 'pl1'], ['pb1', 'pl0'], ['pb1', 'pl1'], ['pb2', 'pl0'], ['pb2', 'pl1']], [['tv0', 'hz0', 'dead0'], ['tv0', 'hz0', 'dead1'], ['tv0', 'hz1', 'dead0'], ['tv0', 'hz1', 'dead1'], ['tv1', 'hz0', 'dead0'], ['tv1', 'hz0', 'dead1'], ['tv1', 'hz1', 'dead0'], ['tv1', 'hz1', 'dead1']]]
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH66_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    assert len(ids)==8
    with (root/'docs/RC32_BATCH65_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f)if r['group_ref']=='G32'}==set(ids)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B66 starting',w,flush=True)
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
                def do(k):click('button[data-ph66="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B66_{w}_{k}.png'
                    assert name not in results['screens'], f'Duplicate Batch 66 capture {name}'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc66');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")


                for term,node,scene in [('โดมกะบังลม','dia6',0),('แรงดันช่องเยื่อหุ้ม','ppl6',3),('ปอดคืนรูป','recoil6',None)]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                    click('#organlist [data-organ='+node+']');click('#detail [data-ab66='+node+']')
                    if scene is not None:
                        ck('shortcut '+node,pg.locator('[data-scene66="'+str(scene)+'"]').count()==1)
                        do('exit')
                ck('recoil shortcut',pg.locator('[data-topic66=r6_034]').count()==1)
                do('tab0')
                for scene,target in enumerate([0,0,1,1,0,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene66]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place66]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage66').textContent;
                         const ok=+g.dataset.scene66===scene&&+g.dataset.phase66===phase&&nodes.length===3&&+active.dataset.place66===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&Number(svg.querySelector('[data-illustration66]').dataset.illustration66)===scene&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B66.scenes[scene][phase?'effect':'main'])&&text.includes(B66.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        layers=pg.locator('[data-scene66] [data-layer66]').evaluate_all("xs=>xs.map(t=>t.dataset.layer66)")
                        wanted='scene'+str(scene)+'p'+str(phase) if scene!=5 else 'minute'
                        if scene!=5:ck('phase direction '+str([scene,phase]),pg.locator('[data-body66]').get_attribute('data-body66')==str([[0,1],[0,1],[1,3],[0,2],[3,3]][scene][phase]))
                        ck('evolving picture '+str([scene,phase]),wanted in layers)
                        shot('scene'+str(scene)+'p'+str(phase))
                    for j in range(3):
                        sel='g[data-place66="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place66="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model66="'+str([0,0,1,2,0,3][scene])+'"]').count()==1)
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model66]')
                    got=list(map(float,el.get_attribute('data-values66').split('|')))
                    ok=int(el.get_attribute('data-model66'))==m and len(got)==len(expected) and all(abs(a-b)<0.000501 for a,b in zip(got,expected)) and answer in pg.locator('#result66').text_content()
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                def layer(k):return pg.locator('[data-layer66='+k+']').count()==1
                def directions():
                    return pg.locator('[data-model66] svg path[stroke-width="2.7"]').evaluate_all('''ps=>ps.map(p=>{const [x,y,u,v]=p.getAttribute('d').split(" m")[0].replace(/[ML]/g,'').split(' ').map(Number);return [Math.sign(u-x),Math.sign(v-y)]})''')
                def vals():return list(map(float,pg.locator('[data-values66]').get_attribute('data-values66').split('|')))
                def title():return pg.locator('#result66 h3').text_content()
                for m,commands in enumerate(ACTIONS):
                    do('model'+str(m))
                    for i,ks in enumerate(commands):
                        for cmd in ks:do(cmd)
                        exp=EXPECTED[m][i]
                        key=str([m,i])
                        texts=pg.locator('[data-model66] svg text').all_text_contents()
                        direction=lambda v:'ลมหยุดไหล' if v==0 else 'อากาศเข้า' if v<0 else 'อากาศออก'
                        if m==0:
                            model(m,exp,direction(exp[2]))
                            ck('chart pointers '+key,pg.locator('[data-model66] circle[r="5"]').evaluate_all("a=>a.map(c=>[+c.getAttribute('cx'),Math.round(+c.getAttribute('cy'))])")==[[274+44*i,[83,58,33,58][i]],[274+44*i,[158,182,158,134][i]]])
                            ck('cycle direction '+key,directions()==[[0,-exp[2]]]*2 if exp[2] else directions()==[])
                            ck('dome and width '+key,pg.locator('[data-body66]').evaluate("a=>[+a.dataset.level66,+a.dataset.width66]")==[[140,87],[158,95],[176,103],[158,95]][i])
                            ck('cycle phase '+key,layer('cycle'+str(i)) and ['สิ้นสุดลมออก','ลมเข้า','สิ้นสุดลมเข้า','ลมออก'][i] in title())
                        elif m==1:
                            p=exp[1];model(m,exp,direction(p))
                            ck('flow geometry '+key,directions()==([[-p,0]]if p else []))
                            ck('flow width '+key,int(pg.locator('[data-layer66=flow] rect').last.get_attribute('height'))==36//exp[2])
                            ck('rate text '+key,'อัตราเทียบค่าอ้างอิง  '+format(abs(exp[3]),'.3g')+' เท่า' in texts)
                            ck('reverse availability '+key,pg.locator('[data-ph66=reverse]').is_disabled()==(p==0))
                        elif m==2:
                            model(m,exp,direction(exp[1]))
                            ck('distension '+key,'ความดันข้ามปอด '+str(exp[-1])+' cmH₂O'==title())
                            ck('pressure points '+key,pg.locator('[data-layer66=spread] circle').evaluate_all("a=>a.map(c=>+c.getAttribute('cx'))")==[345+25*exp[1],345+25*exp[2]])
                            ck('difference '+key,'Palv − Ppl = '+str(exp[-1])+' cmH₂O' in texts)
                        else:
                            model(m,exp,'ลมใหม่ถึงถุงลม '+format(exp[-1],'g')+' L/min')
                            widths=pg.locator('[data-layer66=minute] rect').evaluate_all("a=>a.map(v=>+v.getAttribute('width'))")
                            ck('ventilation bar '+key,len(widths)==6 and all(abs(a-d)<.001 for a,d in zip(widths,[264,22*exp[4],264,22*(exp[4]-exp[5]),264,22*exp[5]])))
                            ck('ventilation total '+key,format(exp[4],'g') in texts and format(exp[5],'g') in texts)
                            ck('ventilation result '+key,str((exp[1]-exp[3])*exp[2])+' mL/min' in pg.locator('#result66').text_content())
                        if i in [[0,1,2,3],[0,4,8],[0,2,3],[3,5,7]][m]:shot(['cycle','flow','spread','minute'][m]+str(i))
                do('model0');do('base')
                for i in [0,1,2,3,0]:
                    ck('walk '+str(i)+' '+str(len(results['checks'])),vals()==EXPECTED[0][i]);do('walk')
                for i in [0,3,2,1]:
                    do('backstep');ck('reverse '+str(i),vals()==EXPECTED[0][i])
                do('model1');ck('preserve flow',vals()==EXPECTED[1][8])
                for m,shortcut,i in [(1,'reverse',2),(1,'equal',5),(2,'endin',3),(2,'endout',2),(3,'quick',3),(3,'deep',5)]:
                    do('model'+str(m));do(shortcut)
                    ck('shortcut '+shortcut,vals()==EXPECTED[m][i])
                for m,key,i in [(0,5,0),(1,6,0),(2,7,2),(3,9,5)]:
                    do('model'+str(m));do('base')
                    ck('reset model '+str(m),vals()==EXPECTED[m][i])
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph66=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=3:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph66=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,1),(0,1,1),(2,2,1),(1,3,1),(0,4,1),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy66').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy66').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph66^=guess]:disabled').count()==3 and pg.locator('[data-ph66=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene66="'+str(target)+'"][data-phase66="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy66').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-r6_037');shot('mechanism')
                do('both');ck('paired experiment',pg.locator('[data-model66="0"]').count()==1)
                do('tab1');do('inspect');ck('pleural pressure',pg.locator('[data-scene66="3"][data-phase66="1"]').count()==1)
                do('tab1');do('go-r6_037')
                ck('pressure map',pg.evaluate("state.pump66&&state.view==='breath6'&&state.edge==='r6_037'"))
                click('#switchPump66')
                ck('original anatomy',pg.locator('[data-hit=vent6]').count()==1 and pg.locator('[data-hit=inhale6]').count()==1)
                click('#back')
                ck('back to pathway',pg.evaluate("state.pump66&&state.edge==='r6_037'"))
                click('#forward');click('#switchPump66')
                ck('return to map',pg.evaluate("state.pump66&&state.view==='breath6'"))
                click('#drawing [data-hit=palv6] rect')
                ck('hit retains map',pg.evaluate("state.pump66&&state.id==='palv6'"))
                click('#detail [data-ab66=palv6]')
                do('tab3')
                seq=[['กะบังลมหด', 'โดมลดระดับ', 'ช่องอกขยาย', 'ปอดขยาย', 'Palv ต่ำกว่า Patm', 'อากาศไหลเข้า', 'Palv กลับเท่า Patm'], ['กล้ามเนื้อหายใจเข้าคลาย', 'โดมสูงขึ้น', 'ปอดคืนตัว', 'ปริมาตรปอดลด', 'Palv สูงกว่า Patm', 'อากาศไหลออก', 'Palv กลับเท่า Patm'], ['หน้าท้องหดตัว', 'ความดันช่องท้องเพิ่ม', 'กะบังลมถูกดันขึ้น', 'ปริมาตรทรวงอกลด', 'ลมออกเมื่อ Palv สูงกว่า Patm']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick'+str(len(order)))
                    ck('distractor '+str(idx),pg.locator('[data-count66="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy66').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc66 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count66="'+str(j+1)+'"]').count()==1 and pg.locator('.taken66').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy66').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count66="0"]').count()==1)
                do('tab4')
                # The experiment shortcut was the last quiz position before leaving the module.
                ck('preserved experiment position',pg.locator('#rc66 [aria-current=step]').get_attribute('data-ph66')=='q9')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc66 [aria-current=step]').get_attribute('data-ph66')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph66')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why66').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic66]').dataset.topic66===B66.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally66').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally66').inner_text())
                do('exit');ck('explore',pg.evaluate("state.id==='palv6'&&state.pump66&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B66.links[id],box=$('detail').querySelector('.guide66');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab66===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B66.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
                })""",[w,ids])
                for view,(source,paths) in ROUTES.items():
                    pg.evaluate("([a,v])=>{openPump66(true,a);if(!arrows)$('toggleEdges').click()}",[source,view])
                    pg.locator('#atlas').scroll_into_view_if_needed()
                    shot('atlas_'+view,'#atlas')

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
                         const marker=p.getAttribute('marker-end'),tag=B66.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           rc32Semantic(E[id]).arrow===true&&marker==='url(#arr)'&&
                           !!document.getElementById('arr')&&p.hasAttribute('stroke-dasharray')===(id==='r6_079')};
                        }""",[w,view,id,ab.split()])
                        if 'x'in item:
                            if touch:pg.touchscreen.tap(item['x'],item['y'])
                            else:pg.mouse.click(item['x'],item['y'])
                        item['activated']=pg.evaluate('id=>state.edge===id',id)
                        results['svg'].append(item)
                    click('#toggleEdges');ck(view+' hidden',pg.locator('#edges [data-edge]').count()==0)
                    click('#toggleEdges');ck(view+' restored',pg.locator('#edges [data-edge]').count()>=len(paths))
                dump();pg.close()
            screens=results['screens']
            results['checks']['unique screenshots']=len(screens)==len(set(screens))==93 and all((out/name).stat().st_size>0 for name in screens)
            results['checks']['separate model and atlas captures']=all(
                f'preview_B66_{w}_{label}.png' in screens
                for w,_,_ in VIEWS for label in ('cycle2','minute3','atlas_breath6'))
            # Direct opening with the network disabled, without injecting the exam fixture.
            local=b.new_page(viewport=dict(width=1280,height=800))
            local.on('pageerror',lambda e:results['errors'].append(str(e)))
            local.context.set_offline(True)
            local.set_default_timeout(8000)
            local.goto((root/'index.html').resolve().as_uri(),wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph66=launch]').click()


            def offline(k):local.locator('button[data-ph66="'+k+'"]').click()
            offline('scene4');offline('phase1')
            results['checks']['file offline scene']='กล้ามเนื้อหน้าท้อง' in local.locator('#stage66').text_content()
            offline('try')
            results['checks']['file offline cycle']=local.locator('[data-values66]').get_attribute('data-values66')=='3|50|1|-1'
            offline('model1');offline('equal')
            results['checks']['file offline flow']='ลมหยุดไหล' in local.locator('#result66').text_content()
            offline('model2');offline('endin')
            results['checks']['file offline pressure']='8 cmH₂O' in local.locator('#result66').text_content()
            offline('model3');offline('quick')
            results['checks']['file offline volume']='2.4 L/min' in local.locator('#result66 h3').text_content()
            offline('tab2');offline('case4');offline('guess0')
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy66').text_content()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph66=launch]').click()
            local.locator('button[data-ph66=tab2]').click()
            local.locator('button[data-ph66=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy66').count()==0 and local.locator('button[data-ph66=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH66',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[24,24,30,54,36,57,81]
