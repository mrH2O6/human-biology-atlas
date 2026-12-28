"""Lung anatomy, transfer, surface pressure and cell roles."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'alveoli6':('alve6',{'r6_023': 'lung6 pleura6', 'r6_024': 'lung6 alve6', 'r6_025': 'typeone6 mem6', 'r6_026': 'typetwo6 surf6', 'r6_027': 'surf6 alve6', 'r6_028': 'alve6 mem6', 'r6_029': 'mem6 lung5', 'r6_030': 'macro6 alve6'})}
EXPECTED=[[[0, 40, 40, 0], [1, 40, 100, -60], [2, 100, 40, 60], [3, 100, 100, 0], [4, 40, 40, 0], [5, 40, 46, -6], [6, 46, 40, 6], [7, 46, 46, 0]], [[0, 1, 1, 1, 1], [1, 1, 1, 2, 0.5], [2, 1, 2, 1, 2], [3, 1, 2, 2, 1], [4, 0.5, 1, 1, 0.5], [5, 0.5, 1, 2, 0.25], [6, 0.5, 2, 1, 1], [7, 0.5, 2, 2, 0.5]], [[0, 1, 1, 1], [1, 1, 2, 2], [2, 1, 0.5, 0.5], [3, 1, 1, 1], [4, 0.5, 1, 2], [5, 0.5, 2, 4], [6, 0.5, 0.5, 1], [7, 0.5, 1, 2]], [[0, 36], [1, 67], [2, 80], [3, 94], [4, 108], [5, 132], [6, 148], [7, 178]]]
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH65_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    assert len(ids)==8
    with (root/'docs/RC32_BATCH64_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f)if r['group_ref']=='G31'}==set(ids)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B65 starting',w,flush=True)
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
                def do(k):click('button[data-ph65="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B65_{w}_{k}.png'
                    assert name not in results['screens'], f'Duplicate Batch 65 capture {name}'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc65');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")


                for term,node,scene in [('กลีบปอด','lung6',0),('กำแพงอากาศเลือด','mem6',4),('เซลล์ฝุ่น','macro6',None)]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                    click('#organlist [data-organ='+node+']');click('#detail [data-ab65='+node+']')
                    if scene is not None:
                        ck('shortcut '+node,pg.locator('[data-scene65="'+str(scene)+'"]').count()==1)
                        do('exit')
                ck('macrophage shortcut',pg.locator('[data-topic65=r6_030]').count()==1)
                do('tab0')
                for scene,target in enumerate([0,0,1,1,1,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene65]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place65]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage65').textContent;
                         const ok=+g.dataset.scene65===scene&&+g.dataset.phase65===phase&&nodes.length===3&&+active.dataset.place65===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&Number(svg.querySelector('[data-illustration65]').dataset.illustration65)===scene&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B65.scenes[scene][phase?'effect':'main'])&&text.includes(B65.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        layers=pg.locator('[data-scene65] [data-layer65]').evaluate_all("xs=>xs.map(t=>t.dataset.layer65)")
                        wanted=[['lobes','pleura'],['sac','dust'],['typeI','typeII'],['lowT','highT'],['down','up'],['fick','fick']][scene][phase]
                        if scene==5:ck('rate bar '+str(phase),pg.locator('[data-layer65=fick] rect[y="136"]').last.get_attribute('width')==('36.5' if phase else '73'))
                        ck('evolving picture '+str([scene,phase]),wanted in layers)
                        if phase==1:shot('scene'+str(scene))
                    for j in range(3):
                        sel='g[data-place65="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place65="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model65="'+str([3,3,3,2,0,1][scene])+'"]').count()==1)
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model65]')
                    got=list(map(float,el.get_attribute('data-values65').split('|')))
                    ok=int(el.get_attribute('data-model65'))==m and len(got)==len(expected) and all(abs(a-b)<0.000501 for a,b in zip(got,expected)) and answer in pg.locator('#result65').text_content()
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                def layer(k):return pg.locator('[data-layer65='+k+']').count()==1
                def directions():
                    return pg.locator('[data-model65] svg path[stroke-width="2.7"]').evaluate_all('''ps=>ps.map(p=>{const [x,y,u,v]=p.getAttribute('d').split(" m")[0].replace(/[ML]/g,'').split(' ').map(Number);return [Math.sign(u-x),Math.sign(v-y)]})''')
                def vals():return list(map(float,pg.locator('[data-values65]').get_attribute('data-values65').split('|')))
                def title():return pg.locator('#result65 h3').text_content()
                names=['อากาศ','ฟิล์มของเหลว','เซลล์ชนิด I','เยื่อฐาน','เยื่อบุหลอดเลือด','พลาสมา','เยื่อเม็ดเลือดแดง','ฮีโมโกลบิน']
                for m,controls in enumerate([['co', 'air', 'vein'], ['half', 'gradient', 'thick'], ['ta', 'tb', 'small'], ['site']]):
                    do('model'+str(m))
                    for i,exp in enumerate(EXPECTED[m]):
                        if m==3:do('site'+str(i))
                        else:
                            for bit,key in zip(f'{i:03b}',controls):do(key+bit)
                        a,l,c=map(int,f'{i:03b}')
                        key=str([m,i])
                        texts=pg.locator('[data-model65] svg text').all_text_contents()
                        if m==0:
                            d=exp[-1];tag='down'if d>0 else 'up' if d<0 else 'equal'
                            model(m,exp,'ถุงลม → เลือด'if d>0 else 'เลือด → ถุงลม' if d<0 else 'ไม่มีการแพร่สุทธิ')
                            ck('gas arrows '+key,directions()==([[0,1]]if d>0 else [[0,-1]]if d<0 else []))
                            ck('gas layer '+key,layer(tag)and ('CO₂' if a else 'O₂')in texts)
                            ck('gas values '+key,[t for t in texts if t.endswith('mmHg')][:2]==[str(v)+' mmHg' for v in exp[1:3]])
                        elif m==1:
                            model(m,exp,'อัตราการแพร่ '+format(exp[-1],'g')+' เท่าของเดิม')
                            ck('rate direction '+key,directions()==[[0,1]]*(2-a))
                            ck('rate geometry '+key,[float(t)for t in pg.locator('[data-layer65=fick] rect').evaluate_all("rs=>rs.map(r=>r.getAttribute('width'))")]==[202*exp[1]]*3+[146,73,146,73*exp[4]])
                            ck('thickness '+key,float(pg.locator('[data-layer65=fick] rect').nth(1).get_attribute('height'))==15*exp[3])
                        elif m==2:
                            model(m,exp,'แรงดันจากผิวเท่ากัน' if exp[3]==1 else 'B สูงกว่า A'if exp[3]>1 else 'A สูงกว่า B')
                            ck('relative values '+key,[t for t in texts if t.startswith('ΔP')]==['ΔP = '+format(v,'g')+' เท่า'for v in exp[1:3]])
                            ck('radius '+key,pg.locator('[data-layer65=laplace] ellipse').evaluate_all("rs=>rs.map(r=>+r.getAttribute('rx'))")==[61,30.5 if c else 61])
                        else:
                            model(m,exp,str(i+1)+' / 8 · '+names[i])
                            ck('depth '+key,layer('site'+str(i))and int(pg.locator('[data-depth65]').get_attribute('data-depth65'))==exp[1])
                            ck('actual point '+key,int(pg.locator('[data-depth65] circle[r="6"]').get_attribute('cy'))==exp[1])
                            ck('selected layer '+key,pg.locator('[data-ph65=site'+str(i)+'][aria-pressed=true]').count()==1)
                        if i in [[2,3,5],[0,1,5],[1,3,7],[0,4,5,7]][m]:shot(['gas','rate','surface','wall'][m]+str(i))
                do('model3');do('base')
                ck('previous disabled',pg.locator('[data-ph65=prevLayer]').is_disabled())
                for j in range(8):
                    ck('walk '+str(j),vals()==EXPECTED[3][j]and names[j]in title())
                    do('walk')
                ck('wrap',vals()==EXPECTED[3][0])
                do('site7')
                for j in range(7):
                    do('prevLayer');ck('reverse '+str(j),vals()==EXPECTED[3][6-j])
                do('model0');ck('preserve gas',vals()==EXPECTED[0][7])
                for m,shortcut,i in [(0,'oxygen',2),(0,'carbon',5),(1,'quarter',5),(2,'match',3)]:
                    do('model'+str(m));do(shortcut)
                    ck('shortcut '+shortcut,vals()==EXPECTED[m][i])
                for m,key,i in [(0,5,2),(1,6,0),(2,7,0),(3,9,0)]:
                    do('model'+str(m));do('base')
                    ck('reset model '+str(m),vals()==EXPECTED[m][i])
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph65=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=3:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph65=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,1),(0,1,1),(2,2,1),(1,3,1),(0,4,1),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy65').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy65').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph65^=guess]:disabled').count()==3 and pg.locator('[data-ph65=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene65="'+str(target)+'"][data-phase65="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy65').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-r6_025');do('edge-r6_029');shot('mechanism')
                do('both');ck('paired experiment',pg.locator('[data-model65="3"]').count()==1)
                do('tab1');do('inspect');ck('capillary CO2',pg.locator('[data-scene65="4"][data-phase65="1"]').count()==1)
                do('tab1');do('go-r6_029')
                ck('capillary panel',pg.evaluate("state.sac65&&state.view==='alveoli6'&&state.edge==='r6_029'"))
                click('#switchSac65')
                ck('original anatomy',pg.locator('[data-hit=alve6]').count()==1 and pg.locator('[data-hit=typeone6]').count()==1)
                click('#back')
                ck('back to pathway',pg.evaluate("state.sac65&&state.edge==='r6_029'"))
                click('#forward');click('#switchSac65')
                ck('return to map',pg.evaluate("state.sac65&&state.view==='alveoli6'"))
                click('#drawing [data-hit=mem6] rect')
                ck('hit retains map',pg.evaluate("state.sac65&&state.id==='mem6'"))
                click('#detail [data-ab65=mem6]')
                do('tab3')
                seq=[['ช่องถุงลม', 'ฟิล์มของเหลว', 'เซลล์ชนิด I', 'เยื่อฐาน', 'เยื่อบุหลอดเลือดฝอย', 'พลาสมา', 'เม็ดเลือดแดง'], ['เม็ดเลือดแดง', 'พลาสมา', 'เยื่อบุหลอดเลือดฝอย', 'เยื่อฐาน', 'เซลล์ชนิด I', 'ฟิล์มของเหลว', 'ช่องถุงลม'], ['เซลล์ชนิด II', 'หลั่ง surfactant', 'สารแผ่ที่ผิว', 'แรงตึงผิวลด', 'ลดโอกาสแฟบ']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick'+str(len(order)))
                    ck('distractor '+str(idx),pg.locator('[data-count65="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy65').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc65 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count65="'+str(j+1)+'"]').count()==1 and pg.locator('.taken65').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy65').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count65="0"]').count()==1)
                do('tab4')
                # The experiment shortcut was the last quiz position before leaving the module.
                ck('preserved experiment position',pg.locator('#rc65 [aria-current=step]').get_attribute('data-ph65')=='q9')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc65 [aria-current=step]').get_attribute('data-ph65')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph65')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why65').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic65]').dataset.topic65===B65.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally65').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally65').inner_text())
                do('exit');ck('explore',pg.evaluate("state.id==='mem6'&&state.sac65&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B65.links[id],box=$('detail').querySelector('.guide65');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab65===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B65.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
                })""",[w,ids])
                for view,(source,paths) in ROUTES.items():
                    pg.evaluate("([a,v])=>{openSac65(true,a);if(!arrows)$('toggleEdges').click()}",[source,view])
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
                         const marker=p.getAttribute('marker-end'),tag=B65.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           rc32Semantic(E[id]).arrow===([26,27].includes(Number(id.slice(-3))))&&marker===(([26,27].includes(Number(id.slice(-3))))?'url(#arr)':null)&&
                           !!document.getElementById('arr')&&p.hasAttribute('stroke-dasharray')===(![26,27].includes(Number(id.slice(-3))))};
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
                f'preview_B65_{w}_{label}.png' in screens
                for w,_,_ in VIEWS for label in ('gas2','wall7','atlas_alveoli6'))
            # Direct opening with the network disabled, without injecting the exam fixture.
            local=b.new_page(viewport=dict(width=1280,height=800))
            local.on('pageerror',lambda e:results['errors'].append(str(e)))
            local.context.set_offline(True)
            local.set_default_timeout(8000)
            local.goto((root/'index.html').resolve().as_uri(),wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph65=launch]').click()


            def offline(k):local.locator('button[data-ph65="'+k+'"]').click()
            offline('scene4');offline('phase1')
            results['checks']['file offline scene']='เลือดขาเข้า' in local.locator('#stage65').text_content()
            offline('try')
            results['checks']['file offline gas']=local.locator('[data-values65]').get_attribute('data-values65')=='5|40|46|-6'
            offline('model1');offline('quarter')
            results['checks']['file offline rate']='0.25 เท่า' in local.locator('#result65').text_content()
            offline('model2');offline('match')
            results['checks']['file offline surface']='แรงดันจากผิวเท่ากัน' in local.locator('#result65').text_content()
            offline('model3');offline('site6');offline('walk')
            results['checks']['file offline trace']='ฮีโมโกลบิน' in local.locator('#result65 h3').text_content()
            offline('tab2');offline('case4');offline('guess0')
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy65').text_content()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph65=launch]').click()
            local.locator('button[data-ph65=tab2]').click()
            local.locator('button[data-ph65=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy65').count()==0 and local.locator('button[data-ph65=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH65',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[24,24,30,54,36,57,96]
