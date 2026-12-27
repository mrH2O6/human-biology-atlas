"""Animal gas exchange. Distinguish classification, airflow, ventilation and diffusion."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'animal6':('animal6',{'r6_001': 'animal6 diffskin6', 'r6_002': 'animal6 worm6', 'r6_003': 'animal6 gill6', 'r6_004': 'animal6 insect6', 'r6_005': 'animal6 frog6', 'r6_006': 'animal6 bird6', 'r6_007': 'animal6 mamm6', 'r6_008': 'animal6 book6', 'r6_009': 'gill6 counterg6', 'r6_010': 'insect6 spiracle6', 'r6_011': 'spiracle6 tracheole6', 'r6_012': 'bird6 airsac6', 'r6_013': 'airsac6 parab6'})}
EXPECTED=[[[0, 80.0, 20.0, 61.0, 39.0, 54.1, 45.9, 51.5, 48.5, 48.5], [1, 80.0, 50.0, 70.5, 59.5, 67.0, 63.0, 65.7, 64.3, 64.3], [2, 110.0, 20.0, 81.6, 48.4, 71.1, 58.9, 67.2, 62.8, 62.8], [3, 110.0, 50.0, 91.0, 69.0, 84.1, 75.9, 81.5, 78.5, 78.5], [4, 80.0, 56.0, 68.0, 44.0, 56.0, 32.0, 44.0, 20.0, 56.0], [5, 80.0, 68.0, 74.0, 62.0, 68.0, 56.0, 62.0, 50.0, 68.0], [6, 110.0, 74.0, 92.0, 56.0, 74.0, 38.0, 56.0, 20.0, 74.0], [7, 110.0, 86.0, 98.0, 74.0, 86.0, 62.0, 74.0, 50.0, 86.0]], [[0, 1], [1, 0.5], [2, 2], [3, 1], [4, 2], [5, 1], [6, 4], [7, 2]], [[0, 0, 0], [1, 0, 0], [2, 0, 0], [3, 0, 0], [4, 0, 0], [5, 0, 1], [6, 1, 0], [7, 1, 1]], [[0, 30, 30, 0], [1, 30, 50, -20], [2, 50, 30, 20], [3, 50, 50, 0], [4, 30, 30, 0], [5, 30, 50, -20], [6, 50, 30, 20], [7, 50, 50, 0]]]
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH63_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    assert len(ids)==13
    with (root/'docs/RC32_BATCH62_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f)if r['group_ref']=='G29'}==set(ids)-{'r6_006','r6_012','r6_013'}<=ids.keys()
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B63 starting',w,flush=True)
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
                def do(k):click('button[data-ph63="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B63_{w}_{k}.png'
                    assert name not in results['screens'], f'Duplicate Batch 63 capture {name}'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc63');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")


                for term,node,scene in [('แผ่นเหงือก','gill6',1),('แมลงหายใจ','insect6',2),('สวนทางเหงือกปลา','counterg6',None)]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                    click('#organlist [data-organ='+node+']');click('#detail [data-ab63='+node+']')
                    if scene is not None:
                        ck('shortcut '+node,pg.locator('[data-scene63="'+str(scene)+'"]').count()==1)
                        do('exit')
                ck('countercurrent shortcut',pg.locator('[data-topic63=r6_009]').count()==1)
                do('tab0')
                for scene,target in enumerate([0,2,1,0,1,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene63]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place63]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage63').textContent;
                         const ok=+g.dataset.scene63===scene&&+g.dataset.phase63===phase&&nodes.length===3&&+active.dataset.place63===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&Number(svg.querySelector('[data-illustration63]').dataset.illustration63)===scene&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B63.scenes[scene][phase?'effect':'main'])&&text.includes(B63.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        layers=pg.locator('[data-scene63] [data-layer63]').evaluate_all("xs=>xs.map(t=>t.dataset.layer63)")
                        wanted=[['direct','capillary'],['parallel','opposite'],['open','closed'],['larva','adult'],['inhale','exhale'],['alveolus','pages']][scene][phase]
                        ck('evolving picture '+str([scene,phase]),wanted in layers)
                        if phase==1:shot('scene'+str(scene))
                    for j in range(3):
                        sel='g[data-place63="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place63="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model63="'+str([1,0,2,3,3,3][scene])+'"]').count()==1)
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model63]')
                    got=list(map(float,el.get_attribute('data-values63').split('|')))
                    ok=int(el.get_attribute('data-model63'))==m and len(got)==len(expected) and all(abs(a-b)<0.000501 for a,b in zip(got,expected)) and answer in pg.locator('#result63').text_content()
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                def layer(k):return pg.locator('[data-layer63='+k+']').count()==1
                for m,controls in enumerate([['back', 'water', 'blood'], ['area', 'grad', 'thick'], ['port', 'upper', 'lower'], ['gas', 'air', 'cap']]):
                    do('model'+str(m))
                    for i,exp in enumerate(EXPECTED[m]):
                        for bit,key in zip(f'{i:03b}',controls):do(key+bit)
                        top=i>=4;left=i in [2,3,6,7];right=i%2
                        if m==0:
                            model(m,exp,'PO₂ ของเลือดขาออก '+str(exp[-1]).removesuffix('.0')+' mmHg')
                            ck('flow '+str(i),layer('opposite' if top else 'parallel'))
                            xy=pg.locator('[data-pair63]').evaluate_all('xs=>xs.map(x=>x.dataset.pair63.split("|").map(Number))')
                            ck('paired '+str(i),xy==[[j,*exp[2*j+1:2*j+3]] for j in range(4)])
                            for j in [3,2,1,0]:
                                do('point'+str(j))
                                delta=round(exp[1+2*j]-exp[2+2*j],1)
                                msg=pg.locator('#result63').text_content()
                                ck('station '+str([i,j]),delta>0 and 'จุด '+str(j+1)+' • น้ำ' in msg and ' = '+str(delta).removesuffix('.0')+' mmHg' in msg and pg.locator('[data-ph63=point'+str(j)+'][aria-pressed=true]').count()==1)
                                if i==6 and j==3:shot('point4')
                        elif m==1:
                            model(m,exp,'อัตราแพร่ '+str(exp[1])+' เท่า')
                            ck('area '+str(i),layer('barrier') and pg.locator('[data-layer63=barrier] path').count()==(2+2*left)*(1+top))
                        elif m==2:
                            model(m,exp,(['ไม่มีทางเปิดถึง A หรือ B']*5+['มีทางเปิดถึง B เท่านั้น','มีทางเปิดถึง A เท่านั้น','มีทางเปิดถึงทั้ง A และ B'])[i])
                            ck('trachea '+str(i),layer('open' if top else 'closed') and layer('upper'+str(exp[1])) and layer('lower'+str(exp[2])))
                        else:
                            model(m,exp,['ไม่มีการแพร่สุทธิ','เลือด → ถุงลม','ถุงลม → เลือด','ไม่มีการแพร่สุทธิ'][i%4])
                            ck('gas '+str(i),layer(['equal','toAir','toBlood','equal'][i%4]) and ('CO₂'if top else 'O₂') in pg.locator('[data-model63] svg').text_content())
                        if i in [[2,6,7],[0,5,6],[3,5,7],[2,5,7]][m]:shot(['gill','rate','insect','gas'][m]+str(i))
                do('model0')
                ck('keep independent water',layer('opposite') and pg.locator('[data-ph63=blood1][aria-pressed=true]').count()==1)
                for m,key,i in [(0,1,6),(1,3,0),(3,8,2),(2,4,7)]:
                    do('model'+str(m));do('base')
                    obs=list(map(float,pg.locator('[data-values63]').get_attribute('data-values63').split('|')))
                    ck('reset model '+str(m),obs==EXPECTED[m][i])
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph63=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=2:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph63=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,1),(0,1,1),(2,2,1),(1,3,1),(0,4,1),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy63').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy63').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph63^=guess]:disabled').count()==3 and pg.locator('[data-ph63=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene63="'+str(target)+'"][data-phase63="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy63').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-r6_003')
                ck('gill link',pg.locator('[data-topic63=r6_003]').count()==1)
                do('edge-r6_009');shot('mechanism')
                do('inspect');ck('countercurrent',pg.locator('[data-scene63="1"][data-phase63="1"]').count()==1)
                do('tab1');do('go-r6_009')
                ck('countercurrent panel',pg.evaluate("state.view==='animal6'&&state.edge==='r6_009'"))
                click('#detail [data-ab63=r6_009]')
                do('tab3')
                seq=[['น้ำระหว่างแผ่นเหงือก', 'เยื่อบางของแผ่นเหงือก', 'เลือดฝอยในเหงือก', 'เลือดฝอยในกล้ามเนื้อ', 'เซลล์กล้ามเนื้อ'], ['อากาศภายนอก', 'รูหายใจ', 'ท่อลม', 'ท่อลมฝอย', 'เซลล์เนื้อเยื่อ'], ['อากาศรอบตัว', 'ชั้นความชื้น', 'ผิวหนังบาง', 'เลือดฝอยใต้ผิว', 'เนื้อเยื่อที่เลือดไปเลี้ยง']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick5')
                    ck('distractor '+str(idx),pg.locator('[data-count63="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy63').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc63 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count63="'+str(j+1)+'"]').count()==1 and pg.locator('.taken63').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy63').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count63="0"]').count()==1)
                do('tab4')
                # The experiment shortcut was the last quiz position before leaving the module.
                ck('preserved experiment position',pg.locator('#rc63 [aria-current=step]').get_attribute('data-ph63')=='q4')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc63 [aria-current=step]').get_attribute('data-ph63')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph63')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why63').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic63]').dataset.topic63===B63.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally63').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally63').inner_text())
                do('exit');ck('explore',pg.evaluate("state.edge==='r6_009'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B63.links[id],box=$('detail').querySelector('.guide63');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab63===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B63.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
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
                         const marker=p.getAttribute('marker-end'),tag=B63.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           rc32Semantic(E[id]).arrow===['r6_011','r6_013'].includes(id)&&marker===(['r6_011','r6_013'].includes(id)?'url(#arr)':null)&&
                           !!document.getElementById('arr')&&p.hasAttribute('stroke-dasharray')===(Number(id.slice(-3))<=8)};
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
                f'preview_B63_{w}_{label}.png' in screens
                for w,_,_ in VIEWS for label in ('gill6','point4','atlas_animal6'))
            # Direct opening with the network disabled, without injecting the exam fixture.
            local=b.new_page(viewport=dict(width=1280,height=800))
            local.on('pageerror',lambda e:results['errors'].append(str(e)))
            local.context.set_offline(True)
            local.set_default_timeout(8000)
            local.goto((root/'index.html').resolve().as_uri(),wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph63=launch]').click()


            def offline(k):local.locator('button[data-ph63="'+k+'"]').click()
            offline('scene1');offline('phase1')
            results['checks']['file offline scene']='เลือดเข้าจากขวา' in local.locator('#stage63').text_content()
            offline('try');offline('point3')
            results['checks']['file offline gill']='จุด 4 • น้ำ − เลือด = 56 − 20 = 36' in local.locator('#result63').text_content()
            offline('model1');offline('thick1')
            results['checks']['file offline rate']='อัตราแพร่ 0.5' in local.locator('#result63').text_content()
            offline('model2');offline('upper0')
            results['checks']['file offline insect']='มีทางเปิดถึง B เท่านั้น' in local.locator('#result63').text_content()
            offline('model3');offline('gas1');offline('cap1')
            results['checks']['file offline equal']='ไม่มีการแพร่สุทธิ' in local.locator('#result63').text_content()
            local.locator('button[data-ph63=tab2]').click()
            local.locator('button[data-ph63=case4]').click()
            local.locator('button[data-ph63=guess0]').click()
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy63').inner_text()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph63=launch]').click()
            local.locator('button[data-ph63=tab2]').click()
            local.locator('button[data-ph63=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy63').count()==0 and local.locator('button[data-ph63=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH63',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[39,39,30,54,36,45,96]
