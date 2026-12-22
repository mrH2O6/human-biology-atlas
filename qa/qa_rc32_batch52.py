"""Urinary flow, obstructed segments, infection sites and the difference between a relationship and a flow."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,2,0,1,0,2,1,2,0,1]
ROUTES={'renaldis':('stone',{'r4_083':'stone ureter','r4_084':'uti bladder','r4_085':'failure dialysis'})}
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[])
    def dump():(out/'RC32_BATCH52_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    ids.update(r4_001=['kidney','pelvis'],r4_002=['pelvis','ureter'],r4_003=['ureter','bladder'],r4_004=['bladder','urethra'],
      r4_007=['para','micturition'],r4_008=['bladder','micturition'],r4_009=['papillaren','calyx'],r4_010=['calyx','pelvis'],
      r4_015=['glomerulus','bowman'],r4_022=['duct','papillaren'])
    assert len(ids)==13
    with (root/'docs/RC32_BATCH51_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f) if r['group_ref']=='G15'}=={'r4_083','r4_084'}
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B52 starting',w,flush=True)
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
                def do(k):click('button[data-ph52="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B52_{w}_{k}.png'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc52');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")


                for term,node in [('กรวยไตอักเสบ','uti'),('hydronephrosis','stone'),('ไตวาย','failure'),('UTI','uti')]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                click('#organlist [data-organ=uti]');click('#detail [data-ab52=uti]')
                ck('site shortcut',pg.locator('[data-topic52=r4_084]').count()==1)
                do('tab0')
                for scene in range(6):
                    do('scene'+str(scene))
                    for side in [0,1]if scene in [1,2,5]else[0]:
                        if scene in [1,2,5]:do('side'+str(side))
                        for phase in [1]if scene==3 else[0,1]:
                            if scene!=3:do('phase'+str(phase))
                            val=pg.evaluate('''([scene,side,phase])=>{
                             const diagram=document.querySelector('[data-scene52]'),svg=diagram.querySelector('svg'),s=q=>svg.querySelector(q);
                             const ends=[0,1].map(n=>{
                               const g=s('[data-flow52="'+n+'"]'),p=g.querySelector('path'),end=p.getPointAtLength(p.getTotalLength()),start=p.getPointAtLength(0);
                               const branch=s('[data-branch52="'+n+'"]'),center=branch.querySelector('[data-ph52^=kid]').getBoundingClientRect();
                               return {pass:+g.dataset.through,start:start.y,end:end.y,mid:center.left+center.width/2,top:center.top,stone:!!branch.querySelector('[data-stone52]')};
                             });
                             const up=s('[data-up52]'),entry=s('[data-enter52]'),ascends=g=>{let p=g.querySelector('path');return p.getPointAtLength(0).y>p.getPointAtLength(p.getTotalLength()).y && p.getAttribute('stroke-dasharray')==='6 8'};
                             const outlet=s('[data-out52]').dataset.out52;
                             const ok=+diagram.dataset.scene52===scene && ends[0].mid<ends[1].mid && ends[0].top>ends[1].top &&
                              ends.every((e,j)=>e.stone===(j===side&&[1,2].includes(scene)) && e.pass===(scene===2&&side===j?0:1) && e.end>e.start && (e.pass?e.end>260:e.end<200)) &&
                              outlet===(scene===3?'blocked':phase?'open':'store') &&
                              (!!entry===(scene>=4)) && (!entry||ascends(entry)) && (!!up===(scene===5))&&(!up||(ascends(up)&&+up.dataset.up52===side));
                             return {scene,side,phase,ends,outlet,ok};
                            }''',[scene,side,phase])
                            results['observations'].append(dict(w=w,**val))
                            ck('model '+str([scene,side,phase]),val['ok'])
                            if (phase==0 or scene==3) and (side==0 or scene==2):shot('state'+str(scene)+'_'+str(side))
                do('scene0')
                for hit,link in [('kid0','001'),('kid1','001'),('tube0','002'),('tube1','002'),('part2','003'),('part3','004')]:
                    click('g[data-ph52='+hit+']')
                    ck('hit '+hit,pg.locator('#explain52 [data-ph52=go-r4_'+link+']').count()==1)
                pg.locator('g[data-ph52=kid0]').press('Enter')
                ck('keyboard select',pg.locator('#explain52 [data-ph52=go-r4_001]').count()==1)
                do('scene2');do('side1');do('practice')
                ck('guided practice',pg.locator('button[data-ph52=case2][aria-pressed=true]').count()==1)
                for i,(key,target,side) in enumerate([(1,1,1),(0,2,0),(2,2,1),(1,3,0),(0,5,1),(2,-1,0)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy52').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy52').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph52^=guess]:disabled').count()==3 and pg.locator('[data-ph52=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene52="'+str(target)+'"][data-side52="'+str(side)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy52').inner_text().startswith('ถูกต้อง'))
                do('edge-r4_085');do('edge-r4_084');shot('mechanism')
                do('go-r4_084')
                ck('site panel',pg.evaluate('''()=>state.view==='renaldis'&&state.edge==='r4_084'&&document.querySelector('.edgebox').textContent.includes(name('uti')+' · '+name('bladder')) && !document.querySelector('.edgebox').textContent.includes('โครงสร้าง A')'''))
                click('#detail [data-ab52=r4_084]')
                do('tab3')
                seq=[['กรวยไตขวา','ท่อไตขวา','กระเพาะปัสสาวะ','ท่อปัสสาวะ'],['ท่อรวม','ยอดพีระมิดไต','ถ้วยไต','กรวยไต','ท่อไต'],['ท่อปัสสาวะ','กระเพาะปัสสาวะ','ท่อไตซ้าย','ไตซ้าย']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick5')
                    ck('distractor '+str(idx),pg.locator('[data-count52="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy52').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc52 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count52="'+str(j+1)+'"]').count()==1 and pg.locator('.taken52').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy52').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count52="0"]').count()==1)
                do('tab4')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc52 [aria-current=step]').get_attribute('data-ph52')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph52')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why52').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic52]').dataset.topic52===B52.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally52').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally52').inner_text())
                do('exit');ck('explore',pg.evaluate("state.edge==='r4_084'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B52.links[id],box=$('detail').querySelector('.guide52');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab52===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B52.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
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
                         const marker=p.getAttribute('marker-end'),tag=B52.links[id].tag,site=id==='r4_084';
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           (site?marker===null&&p.getAttribute('stroke-dasharray')==='7 5':marker==='url(#arr)'&&!!document.getElementById('arr'))};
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
            local.locator('button[data-ph52=launch]').click()


            local.locator('button[data-ph52=scene2]').click()
            local.locator('button[data-ph52=side1]').click()
            results['checks']['file offline block']=local.locator('[data-flow52="1"][data-through="0"]').count()==1
            local.locator('button[data-ph52=tab2]').click()
            local.locator('button[data-ph52=case4]').click()
            local.locator('button[data-ph52=guess0]').click()
            results['checks']['file offline ascent']='ถูกต้อง' in local.locator('#caseWhy52').inner_text()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph52=launch]').click()
            local.locator('button[data-ph52=tab2]').click()
            local.locator('button[data-ph52=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy52').count()==0 and local.locator('button[data-ph52=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH52',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[39,9,30,54,51,39]
