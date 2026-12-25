"""Coronary circulation, changes to the vessel wall, hemostasis and oxygen balance."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'dis5':('athero5',{
 'c5_027':'aorta5 corart5','c5_028':'corart5 myoc5','c5_029':'myoc5 corvein5','c5_030':'corvein5 corsin5','c5_031':'corsin5 ra5',
 'c5_128':'athero5 corart5','c5_129':'athero5 mi5'}),
 'clot5':('platelet5',{'c5_098':'platelet5 plug5','c5_102':'throm5 fibrinogen5','c5_103':'fibrinogen5 fibrin5','c5_104':'fibrin5 clotfinal5','c5_105':'plug5 clotfinal5'})}
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH62_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    assert len(ids)==12
    with (root/'docs/RC32_BATCH61_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f)if r['group_ref']=='G28'}=={'c5_128','c5_129'}<=ids.keys()
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B62 starting',w,flush=True)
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
                def do(k):click('button[data-ph62="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B62_{w}_{k}.png'
                    assert name not in results['screens'], f'Duplicate Batch 62 capture {name}'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc62');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")


                for term,node in [('หลอดเลือดเลี้ยงหัวใจ','corart5'),('คราบในผนังหลอดเลือด','athero5'),('หลอดเลือดดำของกล้ามเนื้อหัวใจ','corvein5')]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                    click('#organlist [data-organ='+node+']');click('#detail [data-ab62='+node+']')
                    if node!='corvein5':
                        ck('shortcut '+node,pg.locator('[data-scene62="'+('2'if node=='athero5' else '0')+'"]').count()==1)
                        do('exit')
                ck('vein shortcut',pg.locator('[data-topic62=c5_030]').count()==1)
                do('tab0')
                for scene,target in enumerate([0,2,1,0,1,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene62]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place62]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage62').textContent;
                         const ok=+g.dataset.scene62===scene&&+g.dataset.phase62===phase&&nodes.length===3&&+active.dataset.place62===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&Number(svg.querySelector('[data-illustration62]').dataset.illustration62)===scene&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B62.scenes[scene][phase?'effect':'main'])&&text.includes(B62.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        layers=pg.locator('[data-scene62] [data-layer62]').evaluate_all("xs=>xs.map(t=>t.dataset.layer62)")
                        wanted=[['artery0','artery1'],['vein0','vein1'],['open','plaque'],['plaque','thrombus'],['enough','deficit'],['reversible','irreversible']][scene][phase]
                        ck('evolving picture '+str([scene,phase]),wanted in layers)
                        if phase==1:shot('scene'+str(scene))
                    for j in range(3):
                        sel='g[data-place62="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place62="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model62="'+str([0,0,1,2,3,3][scene])+'"]').count()==1)
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model62]')
                    got=list(map(float,el.get_attribute('data-values62').split('|')))
                    ok=int(el.get_attribute('data-model62'))==m and len(got)==len(expected) and all(abs(a-b)<0.000501 for a,b in zip(got,expected)) and answer in pg.locator('#result62').text_content()
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                def layer(k):return pg.locator('[data-layer62='+k+']').count()==1
                for m,controls in enumerate([['main','left','right'],['size','wall','clot'],['damage','plate','mesh'],['flow','unit','need']]):
                    do('model'+str(m))
                    for i in range(8):
                        for bit,key in zip(f'{i:03b}',controls):do(key+bit)
                        top=i>=4;left=i in (2,3,6,7);right=bool(i%2)
                        if m==0:
                            model(m,[i,int(top and left),int(top and right)],'เลือดไปถึงทั้ง A และ B' if i==7 else 'เลือดไปถึงเฉพาะ A' if i==6 else 'เลือดไปถึงเฉพาะ B' if i==5 else 'เลือดไปไม่ถึงทั้งสองส่วน')
                            ck('branch '+str(i),layer('A'+str(int(i>=6))) and layer('B'+str(int(i in (5,7)))) and layer('main'+str(int(top))))
                        elif m==1:
                            size=12 if top else 8
                            remain=[8,4,4,0,12,8,8,4][i]
                            model(m,[i,size,remain],'พื้นที่เปิด '+str(remain)+' จาก '+str(size))
                            for key,v in [('free',remain),('wall',4*int(left)),('clot',4*int(right))]:
                                ck('grid '+key+str(i),pg.locator('[data-layer62='+key+']').count()==v)
                        elif m==2:
                            model(m,[i,int(i>=6),int(i in (5,7))],('ไม่มีจุดกระตุ้นในภาพ' if not top else ['ไม่พบทั้งจุกและร่างแห','พบร่างแห แต่ไม่มีจุก','พบจุก แต่ไม่มีร่างแห','พบทั้งจุกและร่างแห'][i-4]))
                            ck('clot '+str(i),layer('breach')==top and layer('plug')==(top and left) and layer('mesh')==(top and right))
                        else:
                            cap=[2,2,4,4,4,4,8,8][i];need=5 if right else 3;gap=[1,3,0,1,0,1,0,0][i]
                            model(m,[i,cap,need,gap],'ขาด O₂ '+str(gap)+' หน่วย' if gap else 'มี O₂ เพียงพอตามโจทย์')
                            ck('supply '+str(i),layer('deficit')==(need>cap) and layer('enough')==(need<=cap))
                        if i in ([3,5,7] if m==0 else [5,6,7]):shot(['fork','area','clot','oxygen'][m]+str(i))
                do('model0')
                ck('keep independent branches',layer('main1') and layer('A1') and layer('B1'))
                for m,key,initial in [(0,1,[7,1,1]),(1,3,[6,12,8]),(3,8,[5,4,5,1]),(2,4,[7,1,1])]:
                    do('model'+str(m));do('base')
                    obs=list(map(float,pg.locator('[data-values62]').get_attribute('data-values62').split('|')))
                    ck('reset model '+str(m),obs==initial)
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph62=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=2:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph62=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,1),(0,1,0),(2,2,1),(1,3,1),(0,4,1),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy62').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy62').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph62^=guess]:disabled').count()==3 and pg.locator('[data-ph62=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene62="'+str(target)+'"][data-phase62="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy62').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-c5_128')
                ck('wall link',pg.locator('[data-topic62=c5_128]').count()==1)
                do('edge-c5_129');shot('mechanism')
                do('inspect');ck('infarct',pg.locator('[data-scene62="5"]').count()==1)
                do('tab1');do('go-c5_129')
                ck('infarct panel',pg.evaluate("state.view==='dis5'&&state.edge==='c5_129'"))
                click('#detail [data-ab62=c5_129]')
                do('tab3')
                seq=[['ห้องล่างซ้าย', 'ลิ้นเอออร์ตา', 'โคนเอออร์ตา', 'หลอดเลือดแดงโคโรนารี', 'หลอดเลือดฝอยในกล้ามเนื้อหัวใจ'], ['หลอดเลือดฝอยในกล้ามเนื้อหัวใจ', 'หลอดเลือดดำเล็ก', 'หลอดเลือดดำหัวใจ', 'โคโรนารีไซนัส', 'หัวใจห้องบนขวา'], ['คราบสะสมที่ผนัง', 'ผิวคราบเสียหาย', 'เกล็ดเลือดและการแข็งตัวถูกกระตุ้น', 'ลิ่มเลือดขวางช่องหลอดเลือด', 'เลือดไปเลี้ยงส่วนปลายลดลง']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick5')
                    ck('distractor '+str(idx),pg.locator('[data-count62="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy62').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc62 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count62="'+str(j+1)+'"]').count()==1 and pg.locator('.taken62').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy62').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count62="0"]').count()==1)
                do('tab4')
                # The experiment shortcut was the last quiz position before leaving the module.
                ck('preserved experiment position',pg.locator('#rc62 [aria-current=step]').get_attribute('data-ph62')=='q4')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc62 [aria-current=step]').get_attribute('data-ph62')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph62')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why62').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic62]').dataset.topic62===B62.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally62').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally62').inner_text())
                do('exit');ck('explore',pg.evaluate("state.edge==='c5_129'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B62.links[id],box=$('detail').querySelector('.guide62');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab62===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B62.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
                })""",[w,ids])
                for view,(source,paths) in ROUTES.items():
                    pg.evaluate("([a,v])=>{select(a,v);if(!arrows)$('toggleEdges').click()}",[source,view])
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
                         const marker=p.getAttribute('marker-end'),tag=B62.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           !!marker&&rc32Semantic(E[id]).arrow&&marker==='url(#arr)'&&!!document.getElementById('arr')&&p.hasAttribute('stroke-dasharray')===(id==='c5_129')};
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
            results['checks']['unique screenshots']=len(screens)==len(set(screens))==75 and all((out/name).stat().st_size>0 for name in screens)
            results['checks']['separate model and atlas captures']=all(
                f'preview_B62_{w}_{label}.png' in screens
                for w,_,_ in VIEWS for label in ('clot5','atlas_clot5','atlas_dis5'))
            # Direct opening with the network disabled, without injecting the exam fixture.
            local=b.new_page(viewport=dict(width=1280,height=800))
            local.on('pageerror',lambda e:results['errors'].append(str(e)))
            local.context.set_offline(True)
            local.set_default_timeout(8000)
            local.goto((root/'index.html').resolve().as_uri(),wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph62=launch]').click()


            def offline(k):local.locator('button[data-ph62="'+k+'"]').click()
            offline('scene4');offline('phase1')
            results['checks']['file offline need']='ความต้องการ O₂ เพิ่ม' in local.locator('#stage62').text_content()
            offline('try');offline('need0')
            results['checks']['file offline oxygen']='มี O₂ เพียงพอตามโจทย์' in local.locator('#result62').text_content()
            offline('model0');offline('main0')
            results['checks']['file offline upstream']='เลือดไปไม่ถึงทั้งสองส่วน' in local.locator('#result62').text_content()
            offline('model1');offline('clot1')
            results['checks']['file offline area']='พื้นที่เปิด 4 จาก 12' in local.locator('#result62').text_content()
            offline('model2');offline('mesh0')
            results['checks']['file offline clot']=local.locator('[data-layer62=plug]').count()==1 and 'พบจุก แต่ไม่มีร่างแห' in local.locator('#result62').text_content()
            local.locator('button[data-ph62=tab2]').click()
            local.locator('button[data-ph62=case4]').click()
            local.locator('button[data-ph62=guess0]').click()
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy62').inner_text()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph62=launch]').click()
            local.locator('button[data-ph62=tab2]').click()
            local.locator('button[data-ph62=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy62').count()==0 and local.locator('button[data-ph62=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH62',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[36,36,30,54,36,45,96]
