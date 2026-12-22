"""Thermoregulation. Expected mechanism, set point, arrow geometry and questions tested independently."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,2,0,2,0,1,0,2,1,1]
ROUTES={'thermo':('thermo',{
 'r4_065':'hot hypo','r4_066':'cold hypo','r4_067':'hypo sweat','r4_068':'hypo vasodilation',
 'r4_069':'hypo vasoconstriction','r4_070':'hypo shivering','r4_071':'sweat heatloss','r4_072':'vasodilation heatloss',
 'r4_073':'vasoconstriction heatgain','r4_074':'shivering heatgain','r4_075':'heatloss hot','r4_076':'heatgain cold','r4_077':'fever hypo'})}
# order here is set point, actual temperature, choice index
SCENARIOS=[(0,1,0),(0,-1,1),(2,1,1),(2,2,2),(0,2,0)]
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],skin=[])
    def dump():(out/'RC32_BATCH50_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    ids.update(c5_080=['vasodilation','arteriole5'],c5_081=['vasoconstriction','arteriole5'],i8_129=['cytokine8','pyrogen8'],i8_130=['pyrogen8','pge8'],i8_131=['pge8','hypo'],i8_132=['hypo','fever'],v9_114=['exercise9','thermo'])
    assert len(ids)==20
    with (root/'docs/RC32_BATCH49_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert len(set(ids)&{r['id']for r in csv.DictReader(f)})==6
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B50 starting',w,flush=True)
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
                def do(k):click('button[data-ph50="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B50_{w}_{k}.png'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc50');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBBox();return a.x>=0&&a.y>=0&&a.x+a.width<=480&&a.y+a.height<=t.ownerSVGElement.viewBox.baseVal.height})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")
                pg.locator('#search').fill('Thermoregulation')
                click('#organlist [data-organ=thermo]');click('#detail [data-ab50=thermo]')
                ck('English shortcut',pg.locator('[data-topic50=r4_065]').count()==1)
                do('tab0')
                for site,(evap,r,steps,title) in enumerate([
                    ('favored',30,[65,68,71,75],'dry'),('limited',30,[65,68,71,75],'humid'),('low',11,[66,69,70,76],'cold')]):
                    do('site'+str(site))
                    for i,link in enumerate(steps):
                        do('step'+str(i))
                        eid='r4_0'+str(link)
                        ok=pg.evaluate("""([s,e,r,k])=>{
                           const lab=document.querySelector('[data-skin50]'),svg=lab.querySelector('svg');
                           return lab.dataset.skin50==s && lab.dataset.evap===e && lab.dataset.shiver===(s===2?'1':'0') &&
                            Number(svg.querySelector('[data-lumen50]').getAttribute('r'))===r &&
                            $('detailStep50').textContent.includes(B50.links[k].note) &&
                            !!document.querySelector('[data-ph50="go-'+k+'"]');
                         }""",[site,evap,r,eid])
                        results['skin'].append(dict(w=w,site=site,part=i,edge=eid,ok=ok))
                        ck('skin '+title+str(i),ok)
                        if i==2:shot(title)
                do('go-r4_076')
                ck('return from skin',pg.evaluate("state.edge==='r4_076' && state.view==='thermo'"))
                click('#detail [data-ab50=r4_076]')
                for k in ['r4_065','r4_067','r4_071','r4_077','c5_080']:
                    do('edge-'+k);ck('group '+k,pg.locator('[data-topic50='+k+']').count()==1)
                do('edge-r4_077');do('edge-i8_131');shot('mechanism')
                do('go-i8_131')
                ck('PGE2 detail',pg.evaluate("state.edge==='i8_131' && Learning10.mode()==='explore'"))
                click('#detail [data-ab50=i8_131]');do('tab2')
                for i,(target,actual,key) in enumerate(SCENARIOS):
                    do('case'+str(i))
                    ck('set point graph '+str(i),pg.evaluate("""([i,s,t])=>{
                       const chart=document.querySelector('[data-level50]');
                       const dots=[...chart.querySelectorAll('circle')].map(c=>Number(c.getAttribute('cy')));
                       const comp=t>s?'สูงกว่าจุดตั้ง':t<s?'ต่ำกว่าจุดตั้ง':'ใกล้จุดตั้ง';
                       return dots.length===2&&dots[0]===139-t*36&&dots[1]===139-s*36&&
                         chart.dataset.level50===comp&&B50.cases[i].set===s&&B50.cases[i].actual===t&&!$('caseWhy50');
                    }""",[i,target,actual]))
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        message=pg.locator('#caseWhy50').inner_text()
                        ok=message.startswith('ถูกต้อง' if j==key else 'เฉลย')and pg.locator('[data-ph50^=guess]:disabled').count()==3 and pg.locator('[data-ph50=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,i=i,setpoint=target,actual=actual,selection=j,key=key,ok=ok))
                        ck('choice '+str(i)+' '+str(j),ok)
                        if j!=key:do('retrycase')
                    shot('case'+str(i))
                do('case2')
                ck('remember answer',pg.locator('#caseWhy50').inner_text().startswith('ถูกต้อง'))
                do('edge-r4_077');do('go-r4_077')
                ck('fever alias','สัญญาณก่อไข้' in pg.locator('#detail .edgebox .info50').inner_text())
                ck('fever endpoints',pg.evaluate("""()=>[...document.querySelectorAll('.edgebox > p')].some(t=>t.textContent===name('fever')+' → '+name('hypo'))"""))
                click('#detail [data-ab50=r4_077]')
                do('tab3')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc50 [aria-current=step]').get_attribute('data-ph50')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph50')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why50').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic50]').dataset.topic50===B50.quiz[i].id",i))
                    do('tab3')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally50').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally50').inner_text())
                do('exit');ck('explore',pg.evaluate("state.edge==='r4_077'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B50.links[id],box=$('detail').querySelector('.guide50');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab50===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B50.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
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
                         const marker=p.getAttribute('marker-end'),tag=B50.links[id].tag,fb=['r4_075','r4_076'].includes(id);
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
            local.locator('button[data-ph50=launch]').click()
            local.locator('button[data-ph50=site2]').click()
            results['checks']['file offline cold']=local.locator('[data-skin50="2"][data-shiver="1"]').count()==1
            local.locator('#rc50 .nav49 button[data-ph50=tab2]').click()
            local.locator('button[data-ph50=case2]').click()
            local.locator('button[data-ph50=guess1]').click()
            results['checks']['file offline fever']='ถูกต้อง' in local.locator('#caseWhy50').inner_text()
            local.close()
        finally:
            dump();b.close()

    bad=[k for k,v in results['checks'].items()if not v]+[i for g in ['links','svg','quiz','cases','skin']for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH50',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in ['links','svg','quiz','cases','skin']]==[60,39,30,45,36]
