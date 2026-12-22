"""Nitrogen trail, quantitative reasoning, comparison of excretory structures, SVG and offline QA."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'waste':('nitrogenwaste',{
 'dg7_120':'aa7 aaN7','dg7_121':'aaN7 ureacycle','r4_078':'ammonia ureacycle','r4_079':'ureacycle urea',
 'r4_080':'urea kidney','r4_081':'uricacid kidney','r4_082':'creatinine kidney'})}
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],steps=[],pairs=[])
    def dump():(out/'RC32_BATCH51_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    ids.update(r4_034=['urearecycle','gradient'],r4_015=['glomerulus','bowman'],r4_023=['pct','pericap'],r4_024=['pericap','pct'],
       r4_021=['duct','urine'],r4_002=['pelvis','ureter'],r4_003=['ureter','bladder'],r4_004=['bladder','urethra'])
    assert len(ids)==15
    with (root/'docs/RC32_BATCH50_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        groups={r['id']:r['group_ref'] for r in csv.DictReader(f) if r['group_ref'] in ['G14','G50']}
        assert set(groups)=={'dg7_118','dg7_119','dg7_120','dg7_121','r4_078','r4_079'}
        assert groups.keys()&ids.keys()=={'dg7_120','dg7_121','r4_078','r4_079'}
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B51 starting',w,flush=True)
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
                def do(k):click('button[data-ph51="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B51_{w}_{k}.png'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc51');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")

                pg.locator('#search').fill('Nitrogenous wastes')
                click('#organlist [data-organ=nitrogenwaste]');click('#detail [data-ab51=nitrogenwaste]')
                ck('English shortcut',pg.locator('[data-topic51=dg7_120]').count()==1)
                do('tab0')
                for i,k in enumerate(['dg7_120','dg7_121','r4_079','r4_080','r4_015','r4_004']):
                    click('g[data-ph51=step'+str(i)+']')
                    ok=pg.locator('[data-stage51="'+str(i)+'"] [data-ph51=go-'+k+']').count()==1 and pg.locator('g[data-ph51=step'+str(i)+'][aria-pressed=true]').count()==1
                    results['steps'].append(dict(w=w,i=i,id=k,ok=ok))
                    ck('step '+str(i),ok)
                    if i in [2,4,5]:shot('trail'+str(i))
                do('backstep');ck('previous step',pg.locator('[data-stage51="4"]').count()==1)
                pg.locator('g[data-ph51=step3]').press('Enter')
                ck('keyboard select',pg.locator('[data-stage51="3"]').count()==1)
                do('advance');do('advance');do('advance')
                ck('enter balance',pg.locator('[data-case51="0"]').count()==1)
                do('tab0');do('go-r4_004')
                ck('urethra route',pg.evaluate("state.edge==='r4_004' && state.view==='urinary'"))
                click('#detail [data-ab51=r4_004]')
                for k in ['dg7_120','r4_015','r4_002','r4_034']:
                    do('edge-'+k);ck('group '+k,pg.locator('[data-topic51='+k+']').count()==1)
                do('edge-r4_082');shot('mechanism')
                do('go-r4_082');ck('waste view',pg.evaluate("state.edge==='r4_082' && state.view==='waste'"))
                click('#detail [data-ab51=r4_082]')
                do('tab2')
                for i,(key,amount,conc,values) in enumerate([(0,20,10,[60,40,0,2]),(2,80,40,[100,20,0,2]),(2,80,40,[100,40,20,2]),(1,60,15,[100,40,0,4]),(0,60,15,[100,40,0,4])]):
                    do('case'+str(i))
                    ck('no leak '+str(i),pg.locator('#caseWhy51').count()==0)
                    ck('flux '+str(i),pg.evaluate('''v=>JSON.stringify([...document.querySelectorAll('[data-transfer51]')].map(g=>[g.dataset.transfer51,+g.lastElementChild.textContent]))===JSON.stringify([['in',v[0]],['out',v[1]],['in',v[2]]]) && $('rc51').textContent.includes('ปริมาตรปัสสาวะ '+v[3]+' หน่วย')''',values))
                    for j in [x for x in range(3) if x!=key]+[key]:
                        do('guess'+str(j))
                        msg=pg.locator('#caseWhy51').inner_text()
                        ok=msg.startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph51^=guess]:disabled').count()==3 and pg.locator('[data-ph51=guess'+str(key)+'].ok49').count()==1 and f'= {amount}' in msg and f'= {conc}' in msg
                        results['cases'].append(dict(w=w,case=i,inputs=values,selection=j,key=key,amount=amount,concentration=conc,ok=ok))
                        ck('choice '+str(i)+' '+str(j),ok)
                        if j!=key:do('retrycase')
                    shot('case'+str(i))
                do('edge-r4_021');do('go-r4_021')
                ck('urine detail',pg.evaluate("state.edge==='r4_021' && Learning10.mode()==='explore'"))
                click('#detail [data-ab51=r4_021]');do('tab2')
                ck('remember answer',pg.locator('#caseWhy51').inner_text().startswith('ถูกต้อง'))
                do('tab3')
                for i,name in enumerate(['NH₃','CO(NH₂)₂','Uric acid']):
                    do('waste'+str(i))
                    ck('chemical '+str(i),name in pg.locator('#rc51').inner_text())
                for i,key in enumerate([0,0,1,2,3,4]):
                    do('animal'+str(i))
                    for j in [(key+1)%5,key]:
                        do('pair'+str(j))
                        ok=pg.locator('#pairWhy51').inner_text().startswith('ถูกต้อง' if j==key else 'ดูคำตอบ') and pg.locator('[data-ph51=pair'+str(key)+'].ok49').count()==1 and pg.locator('[data-ph51^=pair]:disabled').count()==5
                        ck('pair '+str(i)+' '+str(j),ok)
                        results['pairs'].append(dict(w=w,i=i,key=key,selection=j,ok=ok))
                        if j!=key:do('rematch')
                    if i==4:shot('compare')
                do('tab4')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc51 [aria-current=step]').get_attribute('data-ph51')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph51')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why51').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>i===7?!!document.querySelector('[data-ph51=animal2][aria-pressed=true]'):i===6?!!document.querySelector('[data-ph51=waste2][aria-pressed=true]'):document.querySelector('[data-topic51]').dataset.topic51===B51.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally51').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally51').inner_text())
                do('exit');ck('explore',pg.evaluate("state.edge==='r4_021'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B51.links[id],box=$('detail').querySelector('.guide51');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab51===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B51.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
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
                         const marker=p.getAttribute('marker-end'),tag=B51.links[id].tag,fb=false;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           marker==='url(#'+(fb?'arr2':'arr')+')'&&!!document.getElementById(marker.slice(5,-1))};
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
            local.locator('button[data-ph51=launch]').click()

            local.locator('g[data-ph51=step2]').click()
            results['checks']['file offline liver']=local.locator('[data-stage51="2"] [data-ph51=go-r4_079]').count()==1
            local.locator('button[data-ph51=tab2]').click()
            local.locator('button[data-ph51=case4]').click()
            local.locator('button[data-ph51=guess0]').click()
            results['checks']['file offline concentration']='ถูกต้อง' in local.locator('#caseWhy51').inner_text()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph51=launch]').click()
            local.locator('button[data-ph51=tab2]').click()
            local.locator('button[data-ph51=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy51').count()==0 and local.locator('button[data-ph51=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','steps','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH51',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[45,21,30,45,18,36]
