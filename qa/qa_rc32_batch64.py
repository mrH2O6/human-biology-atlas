"""Human airway, clearance and flow direction."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'respview6':('nasal6',{'r6_014': 'nasal6 phary6', 'r6_015': 'phary6 lary6', 'r6_016': 'lary6 trach6', 'r6_017': 'trach6 bronch6', 'r6_018': 'bronch6 bronchio6', 'r6_019': 'bronchio6 alve6', 'r6_020': 'nose nasal6', 'r6_021': 'epi6 lary6', 'r6_022': 'trach6 cilia6'})}
EXPECTED=[[[0, 0, 1], [1, 4, 5], [2, 0, 1], [3, 4, 5], [4, 3, 2], [5, 7, 6], [6, 3, 2], [7, 7, 6]], [[0, 1, 0, 362], [1, 1, 0, 362], [2, 1, -1, 362], [3, 1, -1, 116], [4, -1, 0, 362], [5, -1, 0, 362], [6, -1, -1, 362], [7, -1, -1, 116]], [[0, 0, 0], [1, 0, 0], [2, 0, 0], [3, 0, 0], [4, 0, 0], [5, 0, 1], [6, 1, 0], [7, 1, 1]], [[0, 0], [1, 0], [2, 0], [3, 0], [4, 0], [5, 1], [6, 1], [7, 1]]]
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH64_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    assert len(ids)==9
    with (root/'docs/RC32_BATCH63_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f)if r['group_ref']=='G30'}==set(ids)-{'r6_021'}<=ids.keys()
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B64 starting',w,flush=True)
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
                def do(k):click('button[data-ph64="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B64_{w}_{k}.png'
                    assert name not in results['screens'], f'Duplicate Batch 64 capture {name}'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc64');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")


                for term,node,scene in [('กระดูกอ่อนรูปซี','trach6',2),('พัดเมือก','cilia6',4),('ทางแยกอาหาร','epi6',None)]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                    click('#organlist [data-organ='+node+']');click('#detail [data-ab64='+node+']')
                    if scene is not None:
                        ck('shortcut '+node,pg.locator('[data-scene64="'+str(scene)+'"]').count()==1)
                        do('exit')
                ck('epiglottis shortcut',pg.locator('[data-topic64=r6_021]').count()==1)
                do('tab0')
                for scene,target in enumerate([0,1,1,0,1,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene64]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place64]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage64').textContent;
                         const ok=+g.dataset.scene64===scene&&+g.dataset.phase64===phase&&nodes.length===3&&+active.dataset.place64===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&Number(svg.querySelector('[data-illustration64]').dataset.illustration64)===scene&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B64.scenes[scene][phase?'effect':'main'])&&text.includes(B64.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        layers=pg.locator('[data-scene64] [data-layer64]').evaluate_all("xs=>xs.map(t=>t.dataset.layer64)")
                        wanted=[['nose','mouth'],['breathe','swallow'],['inspire','expire'],['cartilage','smooth'],['moving','moving'],['terminal','respiratory']][scene][phase]
                        if scene==4:ck('dust shift '+str(phase),pg.locator('[data-dust64]').get_attribute('data-dust64')==('116' if phase else '362'))
                        ck('evolving picture '+str([scene,phase]),wanted in layers)
                        if phase==1:shot('scene'+str(scene))
                    for j in range(3):
                        sel='g[data-place64="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place64="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model64="'+str([0,0,2,3,1,3][scene])+'"]').count()==1)
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model64]')
                    got=list(map(float,el.get_attribute('data-values64').split('|')))
                    ok=int(el.get_attribute('data-model64'))==m and len(got)==len(expected) and all(abs(a-b)<0.000501 for a,b in zip(got,expected)) and answer in pg.locator('#result64').text_content()
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                def layer(k):return pg.locator('[data-layer64='+k+']').count()==1
                def directions():
                    return pg.locator('[data-model64] svg path[stroke-width="2.7"]').evaluate_all('''ps=>ps.map(p=>{const [x,y,u,v]=p.getAttribute('d').split(" m")[0].replace(/[ML]/g,'').split(' ').map(Number);return [Math.sign(u-x),Math.sign(v-y)]})''')
                nouns=['อากาศภายนอก','โพรงจมูก','คอหอย','กล่องเสียง','ท่อลม','หลอดลม','หลอดลมฝอย','ถุงลมปอด']
                for m,controls in enumerate([['reverse', 'oral', 'deep'], ['exhale', 'beat', 'late'], ['stem', 'right', 'left'], ['site']]):
                    do('model'+str(m))
                    for i,exp in enumerate(EXPECTED[m]):
                        if m==3:do('site'+str(i))
                        else:
                            for bit,key in zip(f'{i:03b}',controls):do(key+bit)
                        a,b1,c=map(int,f'{i:03b}')
                        if m==0:
                            words=nouns.copy()
                            if b1:words[1]='ช่องปาก'
                            model(m,exp,words[exp[1]])
                            ck('three arrows '+str(i),directions()==[[-1 if a else 1,0]]*3 and layer('outward'if a else'inward'))
                            for j in [0,1,2,3]:
                                do('point'+str(j));pos=c*4+j;dest=pos+(-1 if a else 1)
                                title=words[pos]+(' → '+words[dest]if dest in range(8)else ' • สุดเส้นทาง')
                                ck('focus '+str([i,j]),pg.locator('#result64 h3').text_content()==title and pg.locator('[data-ph64=point'+str(j)+'][aria-pressed=true]').count()==1)
                            if i==0:shot('larynx')
                            do('point'+str(3*a))
                        elif m==1:
                            model(m,exp,'ไม่มีการพัดเมือกด้วยซิเลีย' if not b1 else 'ลมและเมือกไปทางคอหอย' if a else 'ลมกับเมือกสวนทางกัน')
                            ck('mucus arrows '+str(i),directions()==[[-1 if a else 1,0]]+[[-1,0]]*b1)
                            x=pg.locator('[data-dust64]').get_attribute('data-dust64')
                            ck('mucus particle '+str(i),x==str(exp[-1]) and layer('moving'if b1 else'still'))
                            ck('actual dust '+str(i),pg.locator('[data-model64] circle[r="8"]').get_attribute('cx')==x)
                        elif m==2:
                            model(m,exp,'ลมใหม่'+(['ไม่ถึงปอดทั้งสองข้าง']*5+['ถึงปอดซ้ายเท่านั้น','ถึงปอดขวาเท่านั้น','ถึงปอดทั้งสองข้าง'])[i])
                            ck('branch patency '+str(i),directions()==[[0,1]]*a+[[-1,1]]*exp[1]+[[1,1]]*exp[2])
                        else:
                            model(m,exp,'เขตแลกเปลี่ยนแก๊ส'if i>=5 else 'เขตนำอากาศ')
                            ck('zone '+str(i),layer('respiratory'if i>=5 else 'terminal') and pg.locator('button[data-ph64=site'+str(i)+'][aria-pressed=true]').count()==1)
                        if i in [[0,3,5],[1,3,7],[3,5,7],[0,4,5]][m]:shot(['flow','mucus','branch','zone'][m]+str(i))
                do('model0')
                ck('preserve flow',layer('outward') and pg.locator('[data-ph64=oral1][aria-pressed=true]').count()==1)
                for a in (0,1):
                    for b1 in (0,1):
                        do('reverse'+str(a));do('oral'+str(b1));do('first')
                        words=nouns.copy()
                        if b1:words[1]='ช่องปาก'
                        if a:words.reverse()
                        for j in range(9):
                            current=pg.locator('#result64 h3').text_content()
                            ck('walk '+str([a,b1,j]),current.startswith(words[j%8]+' ') and (j==7)==('สุดเส้นทาง'in current))
                            do('walk')
                for m,key,i in [(0,0,0),(1,5,2),(3,7,4),(2,3,7)]:
                    do('model'+str(m));do('base')
                    obs=list(map(float,pg.locator('[data-values64]').get_attribute('data-values64').split('|')))
                    ck('reset model '+str(m),obs==EXPECTED[m][i])
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph64=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=2:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph64=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,1),(0,1,1),(2,2,1),(1,3,1),(0,4,1),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy64').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy64').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph64^=guess]:disabled').count()==3 and pg.locator('[data-ph64=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene64="'+str(target)+'"][data-phase64="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy64').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-r6_022');shot('mechanism')
                do('both');ck('paired experiment',pg.locator('[data-model64="1"]').count()==1)
                do('tab1');do('inspect');ck('clearance time',pg.locator('[data-scene64="4"][data-phase64="1"]').count()==1)
                do('tab1');do('go-r6_022')
                ck('clearance panel',pg.evaluate("state.air64&&state.view==='respview6'&&state.edge==='r6_022'"))
                click('#switchAir64')
                ck('original anatomy',pg.locator('[data-hit=lung6]').count()==1 and pg.locator('[data-hit=dia6]').count()==1)
                click('#back')
                ck('back to pathway',pg.evaluate("state.air64&&state.edge==='r6_022'"))
                click('#forward');click('#switchAir64')
                ck('return to map',pg.evaluate("state.air64&&state.view==='respview6'"))
                click('#drawing [data-hit=cilia6] rect')
                ck('hit retains map',pg.evaluate("state.air64&&state.id==='cilia6'"))
                click('#detail [data-ab64=cilia6]')
                do('tab3')
                seq=[['โพรงจมูก', 'คอหอย', 'กล่องเสียง', 'ท่อลม', 'หลอดลม', 'หลอดลมฝอย', 'ถุงลมปอด'], ['ถุงลมปอด', 'หลอดลมฝอย', 'หลอดลม', 'ท่อลม', 'กล่องเสียง', 'คอหอย', 'โพรงจมูก'], ['ฝุ่นติดเมือก', 'ซิเลียพัดเมือก', 'เมือกถึงคอหอย', 'กลืนเมือก', 'เข้าสู่หลอดอาหาร']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick'+str(len(order)))
                    ck('distractor '+str(idx),pg.locator('[data-count64="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy64').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc64 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count64="'+str(j+1)+'"]').count()==1 and pg.locator('.taken64').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy64').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count64="0"]').count()==1)
                do('tab4')
                # The experiment shortcut was the last quiz position before leaving the module.
                ck('preserved experiment position',pg.locator('#rc64 [aria-current=step]').get_attribute('data-ph64')=='q3')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc64 [aria-current=step]').get_attribute('data-ph64')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph64')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why64').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic64]').dataset.topic64===B64.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally64').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally64').inner_text())
                do('exit');ck('explore',pg.evaluate("state.id==='cilia6'&&state.air64&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B64.links[id],box=$('detail').querySelector('.guide64');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab64===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B64.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
                })""",[w,ids])
                for view,(source,paths) in ROUTES.items():
                    pg.evaluate("([a,v])=>{openAir64(true,a);if(!arrows)$('toggleEdges').click()}",[source,view])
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
                         const marker=p.getAttribute('marker-end'),tag=B64.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           rc32Semantic(E[id]).arrow===(Number(id.slice(-3))<20)&&marker===((Number(id.slice(-3))<20)?'url(#arr)':null)&&
                           !!document.getElementById('arr')&&p.hasAttribute('stroke-dasharray')===(Number(id.slice(-3))>=20)};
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
                f'preview_B64_{w}_{label}.png' in screens
                for w,_,_ in VIEWS for label in ('flow0','larynx','atlas_respview6'))
            # Direct opening with the network disabled, without injecting the exam fixture.
            local=b.new_page(viewport=dict(width=1280,height=800))
            local.on('pageerror',lambda e:results['errors'].append(str(e)))
            local.context.set_offline(True)
            local.set_default_timeout(8000)
            local.goto((root/'index.html').resolve().as_uri(),wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph64=launch]').click()


            def offline(k):local.locator('button[data-ph64="'+k+'"]').click()
            offline('scene4');offline('phase1')
            results['checks']['file offline scene']='คอหอย' in local.locator('#stage64').text_content()
            offline('try')
            results['checks']['file offline particle']=local.locator('[data-dust64]').get_attribute('data-dust64')=='116'
            offline('model0');offline('base')
            for j in range(4):offline('walk')
            results['checks']['file offline flow']='ท่อลม → หลอดลม' in local.locator('#result64').text_content()
            offline('model2');offline('right0')
            results['checks']['file offline branch']='ถึงปอดซ้ายเท่านั้น' in local.locator('#result64').text_content()
            offline('model3');offline('site5')
            results['checks']['file offline zone']='เขตแลกเปลี่ยนแก๊ส' in local.locator('#result64').text_content()
            offline('tab2');offline('case4');offline('guess0')
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy64').text_content()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph64=launch]').click()
            local.locator('button[data-ph64=tab2]').click()
            local.locator('button[data-ph64=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy64').count()==0 and local.locator('button[data-ph64=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH64',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[27,27,30,54,36,57,96]
