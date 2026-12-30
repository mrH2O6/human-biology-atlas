"""G36 blood pH. Compare relative alveolar ventilation, buffer shifts and compensatory responses."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,770,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'control6': ('buffer', {'r6_081': 'hypervent6 alkalosis', 'r6_082': 'hypovent6 acidosis', 'r6_083': 'co26 buffer', 'r4_057': 'buffer acidbase', 'r4_058': 'lungph buffer', 'r4_059': 'renalph buffer', 'r4_061': 'acidosis renalph', 'r4_063': 'alkalosis renalph'})}
EXPECTED=[[[0, 80, 80, 1, 1], [1, 80, 100, 0, 2], [2, 80, 120, 0, 2], [3, 100, 80, 2, 0], [4, 100, 100, 1, 1], [5, 100, 120, 0, 2], [6, 120, 80, 2, 0], [7, 120, 100, 2, 0], [8, 120, 120, 1, 1]], [[0, 2, 0], [1, 0, 2], [2, 0, 0], [3, 2, 2]], [[0, 1, 2], [1, 1, 0], [2, 0, 0], [3, 0, 2]], [[0, 18, 30, 20.0, 7.401], [1, 18, 40, 15.0, 7.2761], [2, 18, 50, 12.0, 7.1792], [3, 24, 30, 26.6667, 7.526], [4, 24, 40, 20.0, 7.401], [5, 24, 50, 16.0, 7.3041], [6, 30, 30, 33.3333, 7.6229], [7, 30, 40, 25.0, 7.4979], [8, 30, 50, 20.0, 7.401]]]
ACTIONS=[[['prod0', 'va0'], ['prod0', 'va1'], ['prod0', 'va2'], ['prod1', 'va0'], ['prod1', 'va1'], ['prod1', 'va2'], ['prod2', 'va0'], ['prod2', 'va1'], ['prod2', 'va2']], [['change0'], ['change1'], ['change2'], ['change3']], [['cause0'], ['cause1'], ['cause2'], ['cause3']], [['bicar0', 'pc0'], ['bicar0', 'pc1'], ['bicar0', 'pc2'], ['bicar1', 'pc0'], ['bicar1', 'pc1'], ['bicar1', 'pc2'], ['bicar2', 'pc0'], ['bicar2', 'pc1'], ['bicar2', 'pc2']]]
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH70_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    assert len(ids)==8
    with (root/'docs/RC32_BATCH69_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f)if r['group_ref']=='G36'}=={'r6_083', 'r6_082', 'r6_081'}
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B70 starting',w,flush=True)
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
                def do(k):click('button[data-ph70="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B70_{w}_{k}.png'
                    assert name not in results['screens'], f'Duplicate Batch 70 capture {name}'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc70');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")

                for term,node,scene in [('ระบายเกินการสร้าง','hypervent6',0),('ชดเชยด้วยไต','renalph',4),('ระบายไม่พอคาร์บอนไดออกไซด์คั่ง','hypovent6',None)]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                    click('#organlist [data-organ='+node+']');click('#detail [data-ab70='+node+']')
                    if scene is not None:
                        ck('shortcut '+node,pg.locator('[data-scene70="'+str(scene)+'"]').count()==1)
                        do('exit')
                ck('CO2 shortcut',pg.locator('[data-topic70=r6_082]').count()==1)
                do('tab0')
                for scene,target in enumerate([0,0,1,1,0,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene70]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place70]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage70').textContent;
                         const ok=+g.dataset.scene70===scene&&+g.dataset.phase70===phase&&nodes.length===3&&+active.dataset.place70===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&Number(svg.querySelector('[data-illustration70]').dataset.illustration70)===scene&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B70.scenes[scene][phase?'effect':'main'])&&text.includes(B70.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        layers=pg.locator('[data-scene70] [data-layer70]').evaluate_all("xs=>xs.map(t=>t.dataset.layer70)")
                        wanted=['demand','demand','ratio','ratio','buffer0','buffer1','buffer2','buffer3','organs0','organs1','organs2','organs3'][2*scene+phase]
                        ck('direction indicators '+str([scene,phase]),pg.locator('[data-scene70] [data-shift70]').count()==int(scene in (2,3)))
                        ck('evolving picture '+str([scene,phase]),wanted in layers)
                        shot('scene'+str(scene)+'p'+str(phase))
                    for j in range(3):
                        sel='g[data-place70="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place70="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model70="'+str([0,3,1,1,2,2][scene])+'"]').count()==1)
                    ck('scene preset '+str(scene),int(pg.locator('[data-values70]').get_attribute('data-values70').split('|')[0])==[5,8,1,3,1,3][scene])
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model70]')
                    got=list(map(float,el.get_attribute('data-values70').split('|')))
                    ok=int(el.get_attribute('data-model70'))==m and len(got)==len(expected) and all(abs(a-b)<0.000001 for a,b in zip(got,expected)) and answer in pg.locator('#result70').text_content()
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                def layer(k):return pg.locator('[data-layer70='+k+']').count()==1
                def vals():return list(map(float,pg.locator('[data-values70]').get_attribute('data-values70').split('|')))
                def title():return pg.locator('#result70 h3').text_content()
                for m,commands in enumerate(ACTIONS):
                    do('model'+str(m))
                    last={}
                    for i,ks in enumerate(commands):
                        for cmd in ks:
                            if last.get(cmd[:-1])!=cmd:
                                do(cmd);last[cmd[:-1]]=cmd
                        exp=EXPECTED[m][i]
                        key=str([m,i])
                        texts=pg.locator('[data-model70] svg text').all_text_contents()
                        dirs=['ลดลง','เท่าเดิม','เพิ่มขึ้น']
                        if m==0:
                            model(m,exp,'PaCO₂ '+dirs[exp[3]]+' • pH '+dirs[exp[4]])
                            bars=pg.locator('[data-bar70] rect').evaluate_all("xs=>xs.map(x=>+x.getAttribute('width'))")
                            ck('demand '+key,layer('demand') and bars==[2*exp[1],2*exp[2]] and 'PaCO₂ '+dirs[exp[3]] in texts and 'pH '+dirs[exp[4]] in texts)
                        elif m==1:
                            model(m,exp,('เลื่อนไปขวา' if exp[1] else 'เลื่อนไปซ้าย')+' • pH '+dirs[exp[2]])
                            ck('direction '+key,layer('buffer'+str(i)) and pg.locator('[data-shift70]').get_attribute('data-shift70')==('right' if exp[1] else 'left'))
                        elif m==2:
                            loss=['ไตเพิ่ม HCO₃⁻','ไตลด HCO₃⁻','ปอดลด PaCO₂','ปอดเพิ่ม PaCO₂'][i]
                            model(m,exp,loss)
                            ck('both organs '+key,layer('organs'+str(i)) and loss in texts[-1] and 'ปอด • Lungs' in texts and 'ไต • Kidneys' in texts)
                        else:
                            model(m,exp,f'pH ≈ {exp[-1]:.2f} • H⁺ '+dirs[1+(i%3>i//3)-(i%3<i//3)])
                            ck('ratio '+key,layer('ratio') and f'{exp[-1]:.2f}' in texts and str(exp[1]) in texts and str(exp[2]) in texts)
                        if i in [[0,3,4,5],[0,1,2],[0,3,2],[0,4,8]][m]:shot(['demand','buffer','organs','ratio'][m]+str(i))

                do('model0');do('base');do('challenge')
                def locked():return pg.locator('button[data-ph70=grade]').is_disabled()
                ck('blind',locked() and 'PaCO₂ ?' in pg.locator('[data-model70] svg').text_content() and 'pH' not in title())
                do('vote02');ck('incomplete',locked());do('vote10');shot('challenge')
                do('grade')
                ck('two correct','ถูก 2 / 2' in pg.locator('#result70').text_content() and 'PaCO₂ เพิ่มขึ้น' in title())
                do('again');do('vote02');do('vote11');do('va2')
                ck('clear votes',locked() and pg.locator('button[data-ph70^=vote][aria-pressed=true]').count()==0)
                do('vote01');do('vote12');do('grade')
                ck('one correct','ถูก 1 / 2' in pg.locator('#result70').text_content() and 'PaCO₂ ลดลง' in title())
                do('display');do('base')
                ck('reset demand',vals()==EXPECTED[0][3])
                do('match');ck('matched rates',vals()==EXPECTED[0][4])
                do('model3');do('base');do('bicar0');do('same');ck('same ratio',vals()==EXPECTED[3][0])
                for m,key,i in [(0,0,3),(1,3,0),(2,7,0),(3,9,4)]:

                    do('model'+str(m));do('base')
                    ck('reset model '+str(m),vals()==EXPECTED[m][i])
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph70=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=3:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph70=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,1),(0,1,1),(2,2,1),(1,3,1),(0,4,1),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy70').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy70').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph70^=guess]:disabled').count()==3 and pg.locator('[data-ph70=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene70="'+str(target)+'"][data-phase70="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy70').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-r6_082');shot('mechanism')
                do('both');ck('paired experiment',pg.locator('[data-model70="0"]').count()==1)
                do('tab1');do('inspect');ck('CO2',pg.locator('[data-scene70="0"][data-phase70="0"]').count()==1)
                do('tab1');do('go-r6_082')
                ck('CO2 map',pg.evaluate("state.view==='control6'&&state.ph70&&state.edge==='r6_082'"))
                click('#detail [data-ab70=r6_082]')
                ck('CO2 detail',pg.locator('[data-topic70=r6_082]').count()==1)
                do('tab3')
                seq=[['VA ลดลงเมื่อสร้าง CO₂ เท่าเดิม', 'PaCO₂ สูงขึ้น', 'CO₂ ละลายในเลือดเพิ่ม', 'เกิด H₂CO₃ เพิ่ม', 'H₂CO₃ แตกตัว', 'H⁺ เพิ่มขึ้น', 'pH ลดลง'], ['PaCO₂ ลดลงเป็นเหตุหลัก', 'H⁺ ลดลง', 'pH สูงขึ้น', 'ไตลดการเก็บ HCO₃⁻', 'HCO₃⁻ ในเลือดลดลง', 'อัตราส่วนลดจากจุดที่สูง', 'pH ขยับกลับลงมา'], ['HCO₃⁻ ในเลือดลดลงก่อน', 'pH ลดลง', 'VA เพิ่มขึ้น', 'PaCO₂ ลดลง', 'pH ขยับกลับขึ้นมา']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick'+str(len(order)))
                    ck('distractor '+str(idx),pg.locator('[data-count70="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy70').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc70 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count70="'+str(j+1)+'"]').count()==1 and pg.locator('.taken70').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy70').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count70="0"]').count()==1)
                do('tab4')
                # The experiment shortcut was the last quiz position before leaving the module.
                ck('preserved experiment position',pg.locator('#rc70 [aria-current=step]').get_attribute('data-ph70')=='q9')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc70 [aria-current=step]').get_attribute('data-ph70')=='q'+str(i))
                    if i in (0,3,7,9):
                        ck('hidden answers '+str(i),layer({0:'demand',3:'buffer2',7:'organs2',9:'ratio'}[i]) and '?' in pg.locator('#rc70 svg').text_content() and pg.locator('#rc70 [data-shift70]').count()==0)
                        if i==7:shot('question')

                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph70')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why70').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic70]').dataset.topic70===B70.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally70').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally70').inner_text())
                do('exit');ck('explore',pg.evaluate("state.id==='hypovent6'&&state.ph70&&state.view==='control6'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B70.links[id],box=$('detail').querySelector('.guide70');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab70===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B70.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
                })""",[w,ids])
                for view,(source,paths) in ROUTES.items():
                    pg.evaluate("([a,v])=>{select('medulla',v);if(!arrows)$('toggleEdges').click()}",[source,view]);click('#switchPH70')
                    pg.locator('#atlas').scroll_into_view_if_needed()
                    ck('renal caption clearance',pg.evaluate('''()=>{
                        const labels=[...document.querySelectorAll('#drawing text')];
                        const bbox=text=>labels.find(n=>n.textContent===text).getBBox();
                        const top=bbox('ไตชดเชยเมื่อเหตุยังคงอยู่'),bottom=bbox('ปรับ HCO₃⁻');
                        return top.x>134 && top.x+top.width<366 && top.y>236 && top.y+top.height<270 && bottom.x>260;
                    }'''))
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
                         const marker=p.getAttribute('marker-end'),tag=B70.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           rc32Semantic(E[id]).arrow===true&&marker==='url(#arr)'&&
                           !!document.getElementById(marker.slice(5,-1))&&p.getAttribute('stroke-dasharray')===(['r6_081','r6_082'].includes(id)?'9 4':null)};

                        }""",[w,view,id,ab.split()])
                        if 'x'in item:
                            if touch:pg.touchscreen.tap(item['x'],item['y'])
                            else:pg.mouse.click(item['x'],item['y'])
                        item['activated']=pg.evaluate('id=>state.edge===id',id)
                        results['svg'].append(item)
                    click('#toggleEdges');ck(view+' hidden',pg.locator('#edges [data-edge]').count()==0)
                    click('#toggleEdges');ck(view+' restored',pg.locator('#edges [data-edge]').count()>=len(paths))
                    click('#switchPH70')
                    ck('respiratory map restored',pg.evaluate("!state.ph70&&state.id==='medulla'") and pg.locator('#drawing [data-hit=medulla]').count()==1)
                dump();pg.close()
            screens=results['screens']
            results['checks']['unique screenshots']=len(screens)==len(set(screens))==99 and all((out/name).stat().st_size>0 for name in screens)
            results['checks']['separate model and atlas captures']=all(
                f'preview_B70_{w}_{label}.png' in screens
                for w,_,_ in VIEWS for label in ('demand3','buffer2','organs2','ratio8','challenge','question','atlas_control6'))
            # Direct opening with the network disabled, without injecting the exam fixture.
            local=b.new_page(viewport=dict(width=1280,height=800))
            local.on('pageerror',lambda e:results['errors'].append(str(e)))
            local.context.set_offline(True)
            local.set_default_timeout(8000)
            local.goto((root/'index.html').resolve().as_uri(),wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph70=launch]').click()

            def offline(k):local.locator('button[data-ph70="'+k+'"]').click()
            offline('scene4');offline('phase1')
            results['checks']['file offline scene']='ลด HCO₃⁻ ในเลือด' in local.locator('#stage70').text_content()
            offline('try')
            results['checks']['file offline kidney']='ไตลด HCO₃⁻' in local.locator('#result70').text_content()
            offline('model0');offline('challenge');offline('vote02');offline('vote10');offline('grade')
            results['checks']['file offline votes']='ถูก 2 / 2' in local.locator('#result70').text_content()
            offline('model1');offline('change2')
            results['checks']['file offline buffer']='เลื่อนไปซ้าย' in local.locator('#result70 h3').text_content()
            offline('model3');offline('same')
            results['checks']['file offline ratio']='pH ≈ 7.40' in local.locator('#result70 h3').text_content()

            offline('tab2');offline('case4');offline('guess0')
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy70').text_content()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph70=launch]').click()
            local.locator('button[data-ph70=tab2]').click()
            local.locator('button[data-ph70=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy70').count()==0 and local.locator('button[data-ph70=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH70',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[24,24,30,54,36,57,78]
