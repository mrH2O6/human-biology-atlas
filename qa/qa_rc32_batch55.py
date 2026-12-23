"""Animal circulation. Classification, directed paths, comparison and recall."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'circover': ('circ', {'c5_001': 'circ nocirc', 'c5_002': 'circ opencl', 'c5_003': 'circ closedcl', 'c5_004': 'closedcl singlecl', 'c5_005': 'closedcl doublecl', 'c5_006': 'singlecl fishcirc', 'c5_007': 'doublecl amphcirc', 'c5_008': 'doublecl reptcirc', 'c5_009': 'doublecl mammcirc'})}
STAGES=[['น้ำภายนอก', 'ผิวลำตัว', 'ภายในเซลล์'], ['หัวใจด้านหลัง', 'เอออร์ตา', 'ฮีโมซีล', 'รูรับของเหลว'], ['หลอดเลือดแดงเล็ก', 'หลอดเลือดฝอย', 'หลอดเลือดดำเล็ก'], ['ห้องบน', 'ห้องล่าง', 'เหงือก', 'ร่างกาย'], ['ห้องบนขวา', 'ห้องล่างร่วม', 'ปอด', 'ห้องบนซ้าย', 'ห้องล่างร่วม', 'ร่างกาย'], ['ห้องบนขวา', 'ห้องล่างร่วม', 'ปอด', 'ห้องบนซ้าย', 'ห้องล่างร่วม', 'ร่างกาย'], ['ห้องบนขวา', 'ห้องล่างขวา', 'ปอด', 'ห้องบนซ้าย', 'ห้องล่างซ้าย', 'ร่างกาย'], ['ห้องบนขวา', 'ห้องล่างขวา', 'ปอด', 'ห้องบนซ้าย', 'ห้องล่างซ้าย', 'ร่างกาย']]
FEATURES=[['ไม่มีระบบเฉพาะ', 'ไม่จัดวงจรเลือด', 'ไม่มีหัวใจ', 'ผิวและช่องภายใน'], ['เปิด', 'ไม่จัดวงจรแบบปลา', 'หัวใจเป็นท่อ', 'ฮีโมซีล'], ['ปิด', 'ดูเฉพาะช่วงหลอด', 'ไม่ได้แสดงหัวใจ', 'ผ่านผนังหลอด'], ['ปิด', 'วงจรเดียว', '2 ห้องหลัก', 'เหงือก'], ['ปิด', 'วงจรคู่', '3 ห้อง', 'ปอดและผิวหนัง'], ['ปิด', 'วงจรคู่', '3 ห้อง', 'ปอด'], ['ปิด', 'วงจรคู่', '4 ห้อง', 'ปอด'], ['ปิด', 'วงจรคู่', '4 ห้อง', 'ปอด']]
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH55_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    ids.update({'r6_011': ['spiracle6', 'tracheole6'], 'c5_015': ['pulv5', 'ptrunk5'], 'c5_016': ['ptrunk5', 'pa5'], 'c5_017': ['pa5', 'lung5'], 'c5_018': ['lung5', 'pv5'], 'c5_019': ['pv5', 'la5']})
    assert len(ids)==15
    with (root/'docs/RC32_BATCH54_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f) if r['group_ref']=='G18'}=={'c5_001','c5_002','c5_003','c5_005','c5_007','c5_008','c5_009'}
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B55 starting',w,flush=True)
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
                def do(k):click('button[data-ph55="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B55_{w}_{k}.png'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc55');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")


                for term,node in [('ฮีโมซีล','opencl'),('จระเข้','reptcirc'),('ไฮดรา','nocirc'),('หัวใจกบ','amphcirc')]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                click('#organlist [data-organ=amphcirc]');click('#detail [data-ab55=amphcirc]')
                ck('frog shortcut',pg.locator('[data-topic55=c5_007]').count()==1)
                do('tab0')
                for scene,expected in enumerate(STAGES):
                    do('scene'+str(scene))
                    for phase,title in enumerate(expected):
                        val=pg.evaluate("""([scene,phase,expected])=>{
                         const g=document.querySelector('[data-scene55]'),svg=g.querySelector('svg');
                         const shared=[4,5].includes(scene),map=i=>shared&&i===4?1:i;
                         const places=[...svg.querySelectorAll('[data-place55]')],markers=[...svg.querySelectorAll('[data-flow55]')];
                         const coords=i=>svg.querySelector('[data-place55="'+map(i)+'"] rect').getBBox();
                         const bounds=(q,r)=>Math.hypot(Math.max(r.x-q.x,q.x-r.x-r.width,0),Math.max(r.y-q.y,q.y-r.y-r.height,0));
                         const legs=markers.map((m,i)=>{
                          const p=m.querySelector('path[marker-end]'),len=p.getTotalLength(),a=p.getPointAtLength(0),b=p.getPointAtLength(len),next=(i+1)%expected.length;
                          const clear=Array.from({length:31},(_,j)=>p.getPointAtLength(len*j/30)).every(q=>places.every(el=>bounds(q,el.querySelector('rect').getBBox())>0.2));
                          return {i,next,clear,ok:+m.dataset.target55===next&&bounds(a,coords(i))<2&&bounds(b,coords(next))<=6&&clear&&p.getAttribute('marker-end')==='url(#m55-'+i+')'&&!!svg.getElementById('m55-'+i)}
                         });
                         const active=svg.querySelector('[aria-pressed=true]');
                         const ok=+g.dataset.scene55===scene&&+g.dataset.phase55===phase&&active.dataset.place55==String(map(phase))&&active.textContent.includes(expected[phase])&&
                          document.querySelector('#stage55 p')?.textContent!==''&&document.querySelector('#stage55 h3').textContent.endsWith(expected[phase])&&
                          document.getElementById('stage55').textContent.includes(B55.scenes[scene].detail[phase])&&
                          places.length===expected.length-Number(shared)&&legs.length===expected.length-Number([0,2].includes(scene))&&legs.every(l=>l.ok);
                         return {scene,phase,expected,legs,ok}
                        }""",[scene,phase,expected])
                        results['observations'].append(dict(w=w,**val))
                        ck('model '+str([scene,phase]),val['ok'])
                        if phase==0 or (phase==4 and scene in (4,5)):shot('state'+str(scene)+'_'+str(phase))
                        do('advance')
                    ck('loop '+str(scene),pg.locator('[data-phase55="0"]').count()==1 and pg.locator('button[data-ph55=backstep]').is_disabled())
                    click('g[data-place55="1"]');ck('select '+str(scene),pg.locator('[data-phase55="1"]').count()==1)
                    pg.locator('g[data-place55="0"]').press('Enter')
                    ck('key '+str(scene),pg.locator('[data-phase55="0"]').count()==1)
                ck('keyboard select',pg.locator('[data-phase55="0"]').count()==1)
                do('pair');ck('pair from scene',pg.locator('[data-pair55="7-3"]').count()==1)
                for i in range(8):
                    do('left'+str(i))
                    for j in range(8):
                        do('right'+str(j))
                        result=pg.evaluate("""([i,j,features])=>{
                          const q=document.querySelector('[data-pair55]'),rows=[...q.querySelectorAll('tbody tr')];
                          const ok=q.dataset.pair55===i+'-'+j&&rows.length===4&&rows.every((r,x)=>r.cells[1].textContent===features[i][x]&&r.cells[2].textContent===features[j][x]&&r.dataset.diff55===String(features[i][x]!==features[j][x]));
                          return {i,j,ok}
                        }""",[i,j,FEATURES])
                        results['pairs'].append(dict(w=w,**result));ck('pair '+str([i,j]),result['ok'])
                for k,v in [('fishpair','3-4'),('reptpair','5-6')]:
                    do(k);ck('preset '+k,pg.locator('[data-pair55="'+v+'"]').count()==1);shot(k)
                do('openB');ck('compare link',pg.locator('[data-scene55="6"]').count()==1)
                do('tab5');do('pairquiz');ck('pair practice',pg.locator('[data-ph55=q4][aria-current=step]').count()==1)
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph55=case2][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,1),(0,1,2),(2,3,2),(1,4,3),(0,6,4),(2,7,3)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy55').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy55').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph55^=guess]:disabled').count()==3 and pg.locator('[data-ph55=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene55="'+str(target)+'"][data-phase55="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy55').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-c5_005')
                ck('double',pg.locator('[data-topic55=c5_005]').count()==1)
                do('edge-c5_004');shot('mechanism')
                do('inspect');ck('fish',pg.locator('[data-scene55="3"]').count()==1)
                do('tab1');do('go-c5_004')
                ck('single panel',pg.evaluate("state.view==='circover'&&state.edge==='c5_004'"))
                click('#detail [data-ab55=c5_004]')
                do('tab3')
                seq=[['ห้องบน', 'ห้องล่าง', 'หลอดเลือดฝอยเหงือก', 'หลอดเลือดฝอยร่างกาย', 'หลอดเลือดดำกลับหัวใจ'], ['ห้องล่างขวา', 'หลอดเลือดแดงปอด', 'หลอดเลือดฝอยปอด', 'หลอดเลือดดำปอด', 'ห้องบนซ้าย'], ['อากาศภายนอก', 'ช่องเปิดท่อลม', 'ท่อลม', 'ท่อลมฝอย', 'เซลล์เป้าหมาย']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick5')
                    ck('distractor '+str(idx),pg.locator('[data-count55="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy55').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc55 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count55="'+str(j+1)+'"]').count()==1 and pg.locator('.taken55').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy55').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count55="0"]').count()==1)
                do('tab4')
                # The pair shortcut was the last quiz position before leaving the module.
                ck('preserved pair position',pg.locator('#rc55 [aria-current=step]').get_attribute('data-ph55')=='q4')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc55 [aria-current=step]').get_attribute('data-ph55')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph55')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why55').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic55]').dataset.topic55===B55.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally55').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally55').inner_text())
                do('exit');ck('explore',pg.evaluate("state.edge==='c5_004'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B55.links[id],box=$('detail').querySelector('.guide55');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab55===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B55.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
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
                         const others=[...document.querySelectorAll('#drawing .hit')].filter(g=>![a,b].includes(g.dataset.hit)).map(g=>g.querySelector('rect').getBBox());
                         const crosses=others.some(r=>Array.from({length:101},(_,j)=>p.getPointAtLength(len*j/100)).some(q=>q.x>=r.x&&q.x<=r.x+r.width&&q.y>=r.y&&q.y<=r.y+r.height));
                         const pt=[.5,.28,.75,.14,.87].map(f=>p.getPointAtLength(f*len).matrixTransform(mat)).find(q=>document.elementFromPoint(q.x,q.y)?.closest('[data-edge]')===g);
                         const marker=p.getAttribute('marker-end'),tag=B55.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           (marker===null&&!rc32Semantic(E[id]).arrow)};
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
            local.locator('button[data-ph55=launch]').click()


            local.locator('button[data-ph55=scene4]').click()
            local.locator('button[data-ph55=phase4]').click()
            results['checks']['file offline frog']=local.locator('[data-scene55="4"][data-phase55="4"] g[data-place55="1"][aria-pressed=true]').count()==1 and 'ห้องล่างเดิม' in local.locator('#stage55').text_content()
            local.locator('button[data-ph55=tab5]').click()
            local.locator('button[data-ph55=reptpair]').click()
            results['checks']['file offline compare']=local.locator('[data-pair55="5-6"] tr[data-diff55=true]').count()==1
            local.locator('button[data-ph55=tab2]').click()
            local.locator('button[data-ph55=case4]').click()
            local.locator('button[data-ph55=guess0]').click()
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy55').inner_text()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph55=launch]').click()
            local.locator('button[data-ph55=tab2]').click()
            local.locator('button[data-ph55=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy55').count()==0 and local.locator('button[data-ph55=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH55',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[45,27,30,54,114,45,192]
