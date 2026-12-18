"""Offline interaction checks for renal diagrams, route ordering and substance balance."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[0,1,2,0,2,1,0,1,2,1]
ROUTES={
 'renalcut':('duct',{22:'duct papillaren',9:'papillaren calyx',10:'calyx pelvis',2:'pelvis ureter'}),
 'urinary':('ureter',{2:'pelvis ureter',3:'ureter bladder',4:'bladder urethra'}),
 'renalunit':('glomerulus',{11:'afferent glomerulus',12:'glomerulus efferent',15:'glomerulus bowman',16:'bowman pct',17:'pct descending',18:'descending ascending',19:'ascending dct',20:'dct duct',23:'pct pericap',24:'pericap pct'}),
 'fluidbalance':('adhhigh',{89:'adhhigh aqp2',39:'aqp2 urineconc'}),
 'raasview':('aldo',{51:'aldo naret'})}
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],balance=[])
    def dump():(out/'RC32_BATCH48_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={f'r4_{i:03d}':v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    ids.update(r4_021=['duct','urine'],r4_038=['adh','aqp2'])
    with (root/'docs/RC32_BATCH47_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f)if r['group_ref']=='G10'}=={f'r4_{i:03d}'for i in [2,3,4,9,10,21,22]}
    assert len(ids)==21
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B48 starting',w,flush=True)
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
                def do(k):click('button[data-r48="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B48_{w}_{k}.png'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc48');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.cross48 text')].every(t=>{const a=t.getBBox();return a.x>=0&&a.y>=0&&a.x+a.width<=480&&a.y+a.height<=327})}"""))
                original=pg.evaluate("JSON.stringify(Learning10.progress())")
                pg.locator('#search').fill('ท่อไต')
                click('#organlist [data-organ=ureter]');click('#detail [data-go48=ureter]')
                ck('Thai search shortcut',pg.locator('[data-note48="003"]').count()==1)
                shot('tract')
                ck('ordered arrows between buttons',pg.evaluate("""()=>{
                   const cells=[...document.querySelectorAll('#rc48 .cell48')];
                   const boxes=cells.map(t=>t.querySelector('button').getBoundingClientRect());
                   return boxes.length===7 && cells.slice(0,-1).every((c,i)=>{
                     const a=boxes[i],b=boxes[i+1],arrow=['→','↓','←','↓','→','↓'][i];
                     return getComputedStyle(c,'::after').content.includes(arrow) && (arrow==='→'?b.left-a.right>=30:arrow==='←'?a.left-b.right>=30:b.top-a.bottom>=18);
                   });
                }"""))

                for i,k in enumerate(['022','009','010','002','003','004','004']):
                    do('step'+str(i))
                    ck('stage '+str(i),pg.locator('[data-note48="'+k+'"]').count()==1)
                do('product');ck('urine result','ผลลัพธ์' in pg.locator('#rc48').inner_text())
                do('arrange');do('ord4')
                ck('wrong step rejected','0 / 7' in pg.locator('#rc48').inner_text())
                do('ord0');do('ord1');do('undo')
                ck('undo','1 / 7'in pg.locator('#rc48').inner_text())
                for i in range(1,7):do('ord'+str(i))
                ck('seven stages',pg.locator('#rc48 .choice48 button:disabled').count()==7 and 'เรียงถูกครบ'in pg.locator('#order48').inner_text())
                shot('order');do('stop');do('step1');do('atlas009')
                ck('renalcut link',pg.evaluate("state.edge==='r4_009'&&state.view==='renalcut'&&Learning10.mode()==='explore'"))
                click('#detail [data-go48=r4_009]');do('tab1')
                for k in ['023','024','015']:
                    click('.cross48 g[data-r48=via'+k+']')
                    ck('activate flux '+k,pg.locator('[data-note48="'+k+'"]').count()==1)
                pg.locator('g[data-r48=via023]').press('Enter')
                ck('keyboard',pg.locator('[data-note48="023"]').count()==1)
                shot('transfer')
                for k in ['011','012','015','023','024','016','017','018','019','020','089','039','038','051']:
                    do('via'+k)
                    ck('topic '+k,pg.locator('[data-note48="'+k+'"]').count()==1)
                    if k=='019':shot('tubule')
                shot('hormones');do('hcomp')
                ck('paired ADH aldo',[pg.locator('#h47-'+str(i)).input_value()for i in [0,1]]==['2','9'])
                click('[data-lab47="exit"]')
                ck('resume from B47',pg.locator('[data-note48="051"]').count()==1)
                do('tab2')
                def balance(f,r,s):
                    got=pg.evaluate("""()=>({val:+$('answer48').textContent,inputs:[0,1,2].map(i=>+$('rate48-'+i).value),max:+$('rate48-1').max,
                    bars:[...document.querySelectorAll('#rateResult48 .scale48')].map(el=>[...el.children].map(n=>parseFloat(n.style.width)))})""")
                    total=f+s
                    ok=got['val']==f-r+s and got['inputs']==[f,r,s] and got['max']==total and len(got['bars'])==2
                    for i,parts in enumerate(got['bars']):
                        n=[f,r][i]
                        ok=ok and abs(sum(parts)-(100 if total else 0))<.001 and abs(parts[0]-(100*n/total if total else 0))<.001
                    results['balance'].append(dict(w=w,expected=[f,r,s],actual=got,ok=ok))
                for i,rates in enumerate([(100,70,5),(80,15,15),(80,0,30),(96,61,9),(100,100,0)]):
                    do('case'+str(i));balance(*rates)
                    if i==1:shot('equal')
                pg.locator('#rate48-0').press('Home');balance(0,0,0)
                ck('clamp notice','ปรับค่าดูดกลับ' in pg.locator('#rateResult48').inner_text())
                pg.locator('#rate48-2').press('End');pg.locator('#rate48-1').press('End');balance(0,100,100)
                pg.locator('#rate48-0').press('End');balance(200,100,100)
                pg.locator('#rate48-1').press('End');balance(200,300,100)
                do('case0');pg.locator('#rate48-1').press('ArrowRight');balance(100,71,5)
                shot('balance')
                do('tab3')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc48 [aria-current=step]').get_attribute('data-r48')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.answer48:disabled').count()==3 and pg.locator('.answer48.n48').count()==1 and pg.locator('.answer48.y48').get_attribute('data-r48')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why48').inner_text()and pg.locator('.answer48.y48[aria-pressed=true]').count()==1))
                    do('review')
                    if i>=8:ck('load exercise '+str(i),int(pg.locator('#answer48').inner_text())==[44,80][i-8])
                    do('tab3')
                    ck('keep answer '+str(i),pg.locator('.answer48.y48[aria-pressed=true]').count()==1)
                ck('full score','ถูก 10 ข้อ' in pg.locator('#tally48').inner_text());shot('quiz')
                do('again');ck('reset','0 / 10' in pg.locator('#tally48').inner_text())
                do('exit');ck('return selection',pg.evaluate("state.edge==='r4_009'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B48.links[id],box=$('detail').querySelector('.guide48');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.go48===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B48.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
                })""",[w,ids])
                for view,(source,paths) in ROUTES.items():
                    pg.evaluate("([a,v])=>{select(a,v);if(!arrows)$('toggleEdges').click()}",[source,view])
                    pg.locator('#atlas').scroll_into_view_if_needed()
                    shot(view,'#atlas')
                    if view=='urinary':
                        ck('front right below left',pg.evaluate("""()=>{const pair=[...document.querySelectorAll('#drawing [data-hit=kidney] path.shape')].map(t=>t.getBBox()).sort((a,b)=>a.x-b.x);
                         return pair.length===2&&pair[0].x+pair[0].width<pair[1].x&&pair[0].y>pair[1].y&&pair[0].y+pair[0].height>pair[1].y+pair[1].height}"""))
                    if view=='renalunit':
                        ck('ascending clear of collecting duct and vasa recta',pg.evaluate("""()=>{
                          const bbox=s=>document.querySelector('#drawing [data-hit='+s).getBBox();
                          const a=bbox('ascending] text.label'),d=bbox('duct] .shape'),v=bbox('vasarecta] .shape');
                          return a.x+a.width+3<d.x && a.x>v.x+v.width+3;
                        }"""))
                    for i,ab in paths.items():
                        id=f'r4_{i:03d}'
                        item=pg.evaluate("""([w,v,id,[a,b]])=>{
                         const g=document.querySelector('#edges [data-edge="'+id+'"]'),p=g.querySelector('.edgevisible'),len=p.getTotalLength(),mat=p.getScreenCTM();
                         const u=p.getPointAtLength(0),t=p.getPointAtLength(len),dist=(q,k)=>Math.hypot(q.x-anchors[k][0],q.y-anchors[k][1]);
                         const fwd=dist(u,a)+dist(t,b),rev=dist(u,b)+dist(t,a);
                         const pt=[.5,.28,.75,.14,.87].map(f=>p.getPointAtLength(f*len).matrixTransform(mat)).find(q=>document.elementFromPoint(q.x,q.y)?.closest('[data-edge]')===g);
                         const marker=p.getAttribute('marker-end'),tag=B48.links[id].tag,unique=['renalcut','urinary','renalunit'].includes(v);
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,ok:!!pt&&fwd<rev&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           marker==='url(#'+(unique?'m48'+tag:'arr')+')'&&!!document.getElementById(marker.slice(5,-1))};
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
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in ['links','svg','quiz','balance']for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH48',len(results['checks']),len(results['screens']),bad[:6],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in ['links','svg','quiz','balance']]==[63,60,30,30]
