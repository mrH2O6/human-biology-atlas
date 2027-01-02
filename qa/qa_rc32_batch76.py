"""G42 Oral processing. Chromium clicks, touch, keyboard, diagrams and offline exam isolation."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,770,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'mouth7': ('teeth7', {'dg7_022': 'teeth7 bolus7', 'dg7_023': 'salivary7 saliva7', 'dg7_024': 'saliva7 bolus7', 'dg7_025': 'tongue bolus7', 'dg7_026': 'medulla swallow7', 'dg7_027': 'swallow7 epi6', 'dg7_028': 'swallow7 esophagus7', 'dg7_029': 'peristalsis7 esophagus7'})}
EXPECTED=[[[0, 0, 0, 0], [1, 1, 1, 1], [2, 2, 2, 2], [3, 5, 3, 3]], [[0, 12, 0, 0], [1, 13, 0, 1], [2, 14, 1, 1], [3, 15, 1, 1], [4, 16, 2, 1], [5, 17, 2, 1]], [[0, 6, 0, 0], [1, 7, 1, 1], [2, 8, 2, 2], [3, 9, 3, 3]], [[0, 10, 0, 0], [1, 11, 1, 1], [2, 18, 2, 2], [3, 19, 3, 3]]]
ANSWERS=[['ฟันหน้า • ตัดชิ้น', 'ฟันกราม • บดละเอียด', 'ต่อมน้ำลาย • ส่งน้ำลาย', 'ลิ้น • ดันก้อน'], ['แป้ง • สายแป้งสั้นลง', 'แป้ง • ไม่ย่อยสารนี้', 'มอลโทส • ไม่ย่อยสารนี้', 'มอลโทส • ไม่ย่อยสารนี้', 'โปรตีน • ไม่ย่อยสารนี้', 'โปรตีน • ไม่ย่อยสารนี้'], ['ตัวรับ • ส่งข้อมูลเข้า', 'เมดัลลา • ประสานกล้ามเนื้อ', 'ทางหายใจ • ยังเปิดอยู่', 'หูรูดส่วนบน • คลายรับก้อน'], ['หลังก้อน • หดบีบ', 'หน้าก้อน • คลายรับก้อน', 'LES ระหว่างกลืน • คลายให้ผ่าน', 'LES ขณะพัก • คงความตึง']]
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH76_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    assert len(ids)==8
    with (root/'docs/RC32_BATCH75_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f)if r['group_ref']=='G42'}==set(ids)-{'dg7_026','dg7_027'}
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B76 starting',w,flush=True)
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
                def do(k):click('button[data-ph76="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B76_{w}_{k}.png'
                    assert name not in results['screens'], f'Duplicate Batch 76 capture {name}'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc76');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))
                original=pg.evaluate("JSON.stringify(Learning10.progress())")
                points=['teeth7', 'salivary7', 'saliva7', 'tongue', 'bolus7', 'medulla', 'swallow7', 'epi6', 'esophagus7', 'peristalsis7']
                for term,node,key in [('ลดขนาดชิ้นอาหาร', 'teeth7', 'dg7_022'), ('สามคู่ส่งน้ำลาย', 'salivary7', 'dg7_023'), ('เมือกช่วยกลืนแป้งเริ่มย่อย', 'saliva7', 'dg7_024'), ('ลิ้นดันก้อนขึ้นเพดาน', 'tongue', 'dg7_025'), ('ก้อนก่อนกลืน', 'bolus7', 'dg7_025'), ('ก้านสมองประสานการกลืน', 'medulla', 'dg7_026'), ('ระยะกลืนอัตโนมัติ', 'swallow7', 'dg7_028'), ('ปิดทางเข้ากล่องเสียง', 'epi6', 'dg7_027'), ('ท่อส่งก้อนหลังท่อลม', 'esophagus7', 'dg7_028'), ('คลื่นตามหลังก้อน', 'peristalsis7', 'dg7_029')]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                    click('#organlist [data-organ='+node+']');click('#detail [data-ab76='+node+']')
                    ck('shortcut '+node,pg.locator('[data-topic76='+key+']').count()==1)
                    if node!=points[-1]:do('exit')
                do('tab6')
                for idx,k in enumerate(points):
                    ck('trace '+k,pg.locator('[data-stop76='+k+']').count()==1 and pg.evaluate("id=>$('where76').textContent.includes(N[id].th)",k))
                    if idx in [1,4,7,9]:shot('trail'+str(idx))
                    do('nextstop')
                ck('wrap',pg.locator('[data-stop76=teeth7]').count()==1 and pg.locator('[data-ph76=prevstop]').is_disabled())
                do('stop9');do('prevstop');ck('back one',pg.locator('[data-stop76=esophagus7]').count()==1)
                do('stop0')

                do('tab7')
                for j in range(5):
                    ck('wave '+str(j),pg.locator('[data-pulse76="'+str(j)+'"]').count()==1 and pg.locator('button[data-ph76=wave'+str(j)+'][aria-pressed=true]').count()==1 and pg.locator('path[d^="M19 51 H'+str(35+j*49)+' "]').count()>=2)
                    if j in [0,2,4]:shot('wave'+str(j))
                    do('afterwave')
                ck('wave loop',pg.locator('[data-pulse76="0"]').count()==1 and pg.locator('button[data-ph76=beforewave]').is_disabled())
                do('wave3');do('beforewave')
                ck('wave reverse',pg.locator('[data-pulse76="2"]').count()==1)
                do('wavequiz')
                ck('wave quiz',pg.locator('[data-ph76=q9][aria-current=step]').count()==1)
                do('tab0')
                for scene,target in enumerate([1,0,2,1,1,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene76]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place76]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage76').textContent;
                         const ok=+g.dataset.scene76===scene&&+g.dataset.phase76===phase&&nodes.length===3&&+active.dataset.place76===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&Number(svg.querySelector('[data-illustration76]').dataset.illustration76)===scene&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B76.scenes[scene][phase?'effect':'main'])&&text.includes(B76.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        layers=pg.locator('[data-scene76] [data-layer76]').evaluate_all("xs=>xs.map(t=>t.dataset.layer76)")
                        wanted='art'+str(scene*2+phase)
                        ck('evolving picture '+str([scene,phase]),wanted in layers)
                        shot('scene'+str(scene)+'p'+str(phase))
                    for j in range(3):
                        sel='g[data-place76="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place76="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model76="'+str([0,1,0,2,2,3][scene])+'"]').count()==1)
                    ck('scene preset '+str(scene),int(pg.locator('[data-values76]').get_attribute('data-values76').split('|')[0])==[1,0,3,1,3,1][scene])
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model76]')
                    got=list(map(float,el.get_attribute('data-values76').split('|')))
                    ok=int(el.get_attribute('data-model76'))==m and len(got)==len(expected) and all(abs(a-b)<0.000001 for a,b in zip(got,expected)) and answer in pg.locator('#result76').text_content()
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                def layer(k):return pg.locator('[data-layer76='+k+']').count()==1
                def vals():return list(map(float,pg.locator('[data-values76]').get_attribute('data-values76').split('|')))
                def title():return pg.locator('#result76 h3').text_content()
                for m,examples in enumerate(EXPECTED):
                    do('model'+str(m));do('base')

                    for i,exp in enumerate(examples):
                        if m==1:do('step'+str(i%2))
                        do('slot'+str(i))
                        model(m,exp,ANSWERS[m][i])
                        ck('art '+str([m,i]),layer('art'+str(exp[1])))
                        if m==1:
                            do('challenge')
                            ck('hidden amylase '+str(i),title()=='เลือกคำตอบทั้งสองข้อ' and '?' in pg.locator('[data-model76] svg').text_content())
                            do('display')
                        if i in [[0,1,2,3],[1,3,4],[0,1,2],[2,3,0]][m]:shot(['site','pass','move','surface'][m]+str(i))
                do('model0');do('base');do('challenge')
                def locked():return pg.locator('button[data-ph76=grade]').is_disabled()
                ck('blind',locked() and '?' in pg.locator('[data-model76] svg').text_content())
                do('vote00');ck('incomplete',locked());do('vote10');shot('challenge')
                do('grade')
                ck('two correct','ถูก 2 / 2' in pg.locator('#result76').text_content() and title()==ANSWERS[0][0])
                do('again');do('vote02');do('vote11');do('slot1')
                ck('clear votes',locked() and pg.locator('button[data-ph76^=vote][aria-pressed=true]').count()==0)
                do('vote00');do('vote11');do('grade')
                ck('one correct','ถูก 1 / 2' in pg.locator('#result76').text_content() and title()==ANSWERS[0][1])
                do('display');do('base');ck('reset site',vals()==EXPECTED[0][0])
                do('model1');do('base');do('step1');do('slot5')
                ck('protein absent enzyme',vals()==EXPECTED[1][5]);do('step0')
                ck('protein with enzyme',vals()==EXPECTED[1][4]);do('slot2')
                ck('maltose with enzyme',vals()==EXPECTED[1][2])
                for m,key,i in [(0,0,0),(1,3,0),(2,7,0),(3,9,0)]:
                    do('model'+str(m));do('base')
                    ck('reset model '+str(m),vals()==EXPECTED[m][i])
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph76=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=3:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph76=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,1),(0,1,1),(2,2,1),(1,3,1),(0,4,1),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy76').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy76').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph76^=guess]:disabled').count()==3 and pg.locator('[data-ph76=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene76="'+str(target)+'"][data-phase76="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy76').inner_text().startswith('ถูกต้อง'))

                do('tab1')
                for j,k in enumerate(ids):
                    do('group'+str([0,1,1,2,3,4,4,5][j]))
                    do('edge-'+k)
                    ck('active '+k,pg.locator('[data-topic76='+k+']').count()==1)
                    do('follow');ck('source '+k,pg.locator('[data-stop76='+ids[k][0]+']').count()==1);do('tab1')
                shot('mechanism')
                do('both');ck('paired experiment',pg.locator('[data-model76="3"]').count()==1)
                do('tab1');do('inspect');ck('Peristalsis',pg.locator('[data-scene76="5"][data-phase76="1"]').count()==1)
                do('tab1');do('go-dg7_029')
                ck('Peristalsis map',pg.evaluate("state.view==='mouth7'&&state.oral76&&state.edge==='dg7_029'"))
                click('#detail [data-ab76=dg7_029]')
                ck('Peristalsis detail',pg.locator('[data-topic76=dg7_029]').count()==1)
                do('tab3')
                seq=[['ช่องปาก', 'คอหอย', 'หูรูดหลอดอาหารส่วนบน', 'หลอดอาหารส่วนต้น', 'หลอดอาหารส่วนปลาย', 'หูรูดหลอดอาหารส่วนล่าง', 'กระเพาะอาหาร'], ['เซลล์ต่อมสร้างเอนไซม์', 'หลั่งเข้าสู่ระบบท่อ', 'ไหลตามท่อข้างหู', 'ออกสู่ช่องปาก', 'อะไมเลสจับแป้ง', 'ตัดสายแป้ง', 'ปล่อยผลิตภัณฑ์สายสั้น'], ['ตัวรับถูกกระตุ้น', 'ประสาทรับความรู้สึก', 'เครือข่ายในเมดัลลา', 'ประสาทสั่งการ', 'กล้ามเนื้อตอบสนอง']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick'+str(len(order)))
                    ck('distractor '+str(idx),pg.locator('[data-count76="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy76').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc76 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count76="'+str(j+1)+'"]').count()==1 and pg.locator('.taken76').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy76').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count76="0"]').count()==1)
                do('tab4')
                # The experiment shortcut was the last quiz position before leaving the module.
                ck('preserved experiment position',pg.locator('#rc76 [aria-current=step]').get_attribute('data-ph76')=='q9')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc76 [aria-current=step]').get_attribute('data-ph76')=='q'+str(i))
                    if i in (0,3,7,9):
                        ck('question cue '+str(i),layer({0:'art1',3:'art5',7:'art9',9:'art11'}[i]) and '?' in pg.locator('#rc76 svg').text_content() and pg.locator('#why76').count()==0)
                        if i==7:shot('question')
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph76')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why76').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic76]').dataset.topic76===B76.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally76').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally76').inner_text())
                do('exit');ck('explore',pg.evaluate("state.id==='peristalsis7'&&state.oral76&&state.view==='mouth7'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B76.links[id],box=$('detail').querySelector('.guide76');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab76===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B76.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
                })""",[w,ids])
                for view,(source,paths) in ROUTES.items():
                    pg.evaluate("([a,v])=>{select(a,v);if(!arrows)$('toggleEdges').click()}",[source,view]);click('#swapOral76')
                    pg.locator('#atlas').scroll_into_view_if_needed()
                    ck('all targets visible',pg.locator('#drawing .hit[data-hit]').count()==10 and pg.evaluate('''()=>[...document.querySelectorAll('#drawing .hit')].every(g=>{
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
                         const pt=[.5,.28,.76,.14,.87].map(f=>p.getPointAtLength(f*len).matrixTransform(mat)).find(q=>document.elementFromPoint(q.x,q.y)?.closest('[data-edge]')===g);
                         const marker=p.getAttribute('marker-end'),tag=B76.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                            (rc32Semantic(E[id]).arrow&&marker==='url(#arr)'&&!!document.getElementById('arr')&&!p.getAttribute('stroke-dasharray'))};
                        }""",[w,view,id,ab.split()])
                        if 'x'in item:
                            if touch:pg.touchscreen.tap(item['x'],item['y'])
                            else:pg.mouse.click(item['x'],item['y'])
                        item['activated']=pg.evaluate('id=>state.edge===id',id)
                        results['svg'].append(item)
                    click('#toggleEdges');ck(view+' hidden',pg.locator('#edges [data-edge]').count()==0)
                    click('#toggleEdges');ck(view+' restored',pg.locator('#edges [data-edge]').count()>=len(paths))
                    click('#swapOral76')
                    ck('digestion map restored',pg.evaluate("!state.oral76&&state.id==='oral7'") and pg.locator('#drawing [data-hit=oral7]').count()==1)
                dump();pg.close()
            screens=results['screens']
            results['checks']['unique screenshots']=len(screens)==len(set(screens))==120 and all((out/name).stat().st_size>0 for name in screens)
            results['checks']['separate model and atlas captures']=all(
                f'preview_B76_{w}_{label}.png' in screens
                for w,_,_ in VIEWS for label in ('site1','pass4','move1','surface3','challenge','question','atlas_mouth7'))
            # Direct opening with the network disabled, without injecting the exam fixture.
            local=b.new_page(viewport=dict(width=1280,height=800))
            local.on('pageerror',lambda e:results['errors'].append(str(e)))
            local.context.set_offline(True)
            local.set_default_timeout(8000)
            local.goto((root/'index.html').resolve().as_uri(),wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph76=launch]').click()
            def offline(k):local.locator('button[data-ph76="'+k+'"]').click()
            offline('tab7');offline('afterwave')
            results['checks']['file offline wave']=local.locator('[data-pulse76="1"]').count()==1
            offline('tab0');offline('scene4');offline('phase1')
            results['checks']['file offline scene']='ฝาปิดกล่องเสียง' in local.locator('#stage76').text_content()
            offline('try')
            results['checks']['file offline passage']=ANSWERS[2][3] in local.locator('#result76').text_content()
            offline('model0');offline('challenge');offline('vote00');offline('vote10');offline('grade')
            results['checks']['file offline votes']='ถูก 2 / 2' in local.locator('#result76').text_content()
            offline('model1');offline('base')
            results['checks']['file offline amylase']=ANSWERS[1][0] in local.locator('#result76 h3').text_content()
            offline('model2');offline('base')
            results['checks']['file offline reflex']=ANSWERS[2][0] in local.locator('#result76 h3').text_content()
            offline('tab2');offline('case4');offline('guess0')
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy76').text_content()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph76=launch]').click()
            local.locator('button[data-ph76=tab2]').click()
            local.locator('button[data-ph76=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy76').count()==0 and local.locator('button[data-ph76=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH76',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[24,24,30,54,36,57,54]
