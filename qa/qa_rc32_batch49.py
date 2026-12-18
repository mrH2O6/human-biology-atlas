"""Batch 49. Independent expectations for direction, individual scenarios, graph aliases and reasoning checks."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,0,2,1,0,2,1,0,2,1]
ROUTES={
 'acidbase':('acidbase',{'r4_057':'buffer acidbase','r4_058':'lungph buffer','r4_059':'renalph buffer','r4_060':'acidosis lungph','r4_061':'acidosis renalph','r4_062':'alkalosis lungph','r4_063':'alkalosis renalph'}),
 'carbon6':('co26',{'r6_064':'co26 bicar6','r6_065':'ca6 bicar6','r6_066':'bicar6 plasma5','r6_067':'bicar6 chlor6','r6_070':'bicar6 co26'}),
 'control6':('medulla',{'r6_071':'co26 central6','r6_072':'central6 medulla','r6_073':'periph6 medulla','r6_076':'pons medulla','r6_077':'medulla phrenic6','r6_078':'phrenic6 dia6','r6_079':'dia6 vent6','r6_080':'vent6 co26'})}
SCENARIOS=[
 ['r4_060','HCO₃⁻','↓','↓','ปอด','PaCO₂','↓'],
 ['r4_062','HCO₃⁻','↑','↑','ปอด','PaCO₂','↑'],
 ['r4_061','PaCO₂','↑','↓','ไต','HCO₃⁻','↑'],
 ['r4_063','PaCO₂','↓','↑','ไต','HCO₃⁻','↓']]
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],flux=[])
    def dump():(out/'RC32_BATCH49_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    ids.update(r4_064=['kidney','renalph'],r4_086=['failure','acidbase'],r6_081=['hypervent6','alkalosis'],r6_082=['hypovent6','acidosis'],r6_083=['co26','buffer'],r6_084=['kidney','bicar6'])
    assert len(ids)==26
    with (root/'docs/RC32_BATCH48_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert len(set(ids)&{r['id']for r in csv.DictReader(f)})==13
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B49 starting',w,flush=True)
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
                def do(k):click('button[data-ph49="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B49_{w}_{k}.png'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc49');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBBox();return a.x>=0&&a.y>=0&&a.x+a.width<=480&&a.y+a.height<=327})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")
                pg.locator('#search').fill('Acidosis')
                click('#organlist [data-organ=acidosis]');click('#detail [data-ab49=acidosis]')
                ck('English shortcut',pg.locator('[data-topic49=r4_060]').count()==1)
                do('tab0')
                for site in range(2):
                    do('site'+str(site))
                    for stage in range(3):
                        do('step'+str(stage))
                        part=pg.evaluate("""([w,site,stage])=>{
                          const paths=[...document.querySelectorAll('[data-flux49]')],dir=site?-1:1;
                          const vals=Object.fromEntries(paths.map(g=>{
                            const d=g.querySelector('path').getAttribute('d');
                            const p=d.match(/[0-9]+/g).map(Number);return [g.dataset.flux49,Math.sign(p[2]-p[0])];
                          }));
                          return {w,site,stage,vals,ok:vals.co2===dir&&vals.hco3===dir&&vals.cl===-dir&&vals.net===dir&&
                            document.querySelector('[data-step49="'+stage+'"]').getAttribute('opacity')==='1'&&$('step49').textContent.length>18};
                        }""",[w,site,stage])
                        results['flux'].append(part)
                        if stage==2:shot(['tissue','lung'][site])
                    do('advance');ck('other side '+str(site),pg.locator('[data-ph49=site'+str(1-site)+']').get_attribute('aria-pressed')=='true')
                do('tab1')
                for id in ['r4_057','r4_060','r4_064','r6_064','r6_071','r6_081','r6_073']:
                    do('edge-'+id);ck('group '+id,pg.locator('[data-topic49='+id+']').count()==1)
                do('edge-r6_076');shot('mechanism')
                do('go-r6_076')
                ck('jump to control',pg.evaluate("state.edge==='r6_076'&&state.view==='control6'&&Learning10.mode()==='explore'"))
                click('#detail [data-ab49=r6_076]');do('tab2')
                ck('scenario matrix',pg.evaluate('B49.cases.map(v=>[v.id,v.main,v.dir,v.ph,v.organ,v.second,v.shift])')==SCENARIOS)
                for i,(id,main,dr,ph,organ,second,shift) in enumerate(SCENARIOS):
                    do('case'+str(i))
                    ck('primary '+id,pg.locator('[data-trend49="'+ph+'"][data-reveal49="0"]').count()==1 and main+' '+dr in pg.locator('.fact49').inner_text())
                    if i==0:shot('predict')
                    for ans in [(i+j)%4 for j in (1,2,3,0)]:
                        do('guess'+str(ans))
                        message=pg.locator('#whycase49 strong').inner_text()
                        good=pg.evaluate("""ph=>{
                            const pts=[...document.querySelectorAll('.pic49 circle')].map(t=>+t.getAttribute('cy'));
                            const [a,b,c]=pts;
                            return pts.length===3&&(ph==='↓'?b>c&&c>a:b<c&&c<a);
                        }""",ph)
                        ok=good and (message.startswith('ถูกต้อง')==(i==ans)) and (organ+' · '+second+' '+shift in message) and pg.locator('[data-ph49^=guess]:disabled').count()==4 and pg.locator('[data-ph49=guess'+str(i)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,scenario=id,selection=ans,key=i,expected=organ+' '+second+shift,ok=ok))
                        if i!=ans:do('againcase')
                    shot('case'+str(i))
                    do('againcase');do('showcase')
                    ck('reveal '+id,'เฉลย' in pg.locator('#whycase49').inner_text())
                    do('go-'+id)
                    ck('route '+id,pg.evaluate("id=>state.view==='acidbase'&&state.edge===id",id))
                    click('#detail [data-ab49='+id+']');do('see'+str(i))
                    ck('resume '+id,pg.locator('#whycase49').count()==1)
                do('tab3')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc49 [aria-current=step]').get_attribute('data-ph49')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph49')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why49').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic49]').dataset.topic49===B49.quiz[i].id",i))
                    do('tab3')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally49').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally49').inner_text())
                do('exit');ck('explore',pg.evaluate("state.edge==='r4_063'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B49.links[id],box=$('detail').querySelector('.guide49');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab49===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B49.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
                })""",[w,ids])
                for view,(source,paths) in ROUTES.items():
                    pg.evaluate("([a,v])=>{select(a,v);if(!arrows)$('toggleEdges').click()}",[source,view])
                    pg.locator('#atlas').scroll_into_view_if_needed()
                    shot(view,'#atlas')

                    if view=='acidbase':
                        for id,*_ in SCENARIOS:
                            click('#drawing [data-case49='+id+']')
                            ck('case tile '+id,pg.evaluate('id=>state.edge===id&&state.id===E[id].a',id))
                        pg.evaluate("select('acidbase','acidbase')")
                    ck('inside SVG '+view,pg.evaluate("""()=>[...document.querySelectorAll('#drawing text')].every(t=>{let a=t.getBBox();return a.x>=-1&&a.x+a.width<501&&a.y>=0&&a.y+a.height<=701})"""))
                    for i,ab in paths.items():
                        id=i
                        item=pg.evaluate("""([w,v,id,[a,b]])=>{
                         const g=document.querySelector('#edges [data-edge="'+id+'"]'),p=g.querySelector('.edgevisible'),len=p.getTotalLength(),mat=p.getScreenCTM();
                         const u=p.getPointAtLength(0),t=p.getPointAtLength(len),dist=(q,k)=>Math.hypot(q.x-anchors[k][0],q.y-anchors[k][1]);
                         const alias=document.querySelector('#drawing [data-case49="'+id+'"] rect');
                         const box=alias?.getBBox(),start=box?[box.x+box.width/2,box.y+box.height/2]:anchors[a];
                         const from=q=>Math.hypot(q.x-start[0],q.y-start[1]);
                         const fwd=from(u)+dist(t,b),rev=from(t)+dist(u,b);
                         const pt=[.5,.28,.75,.14,.87].map(f=>p.getPointAtLength(f*len).matrixTransform(mat)).find(q=>document.elementFromPoint(q.x,q.y)?.closest('[data-edge]')===g);
                         const marker=p.getAttribute('marker-end'),tag=B49.links[id].tag,fb=['r6_070','r6_080'].includes(id);
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,ok:!!pt&&fwd<rev&&(id!=="r6_076"||u.x>t.x+32)&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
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
        finally:
            dump();b.close()

    bad=[k for k,v in results['checks'].items()if not v]+[i for g in ['links','svg','quiz','cases','flux']for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH49',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in ['links','svg','quiz','cases','flux']]==[78,60,30,48,18]
