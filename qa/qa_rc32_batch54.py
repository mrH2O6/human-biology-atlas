"""Water balance, collecting duct permeability, volume and concentration."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'fluidbalance':('water',{'r4_040':'osmollow adhlow','r4_041':'adhlow urinedilute','r4_091':'urinedilute water','r4_035':'osmolhigh osmoreceptor','r4_036':'osmoreceptor hypo','r4_088':'hypo adhhigh','r4_089':'adhhigh aqp2','r4_039':'aqp2 urineconc','r4_090':'urineconc water'})}
STAGES=[['ฐาน','ฐาน','ฐาน','ฐาน'],['ลด','ลด','เพิ่ม','ลด'],['เพิ่ม','เพิ่ม','ลด','เพิ่ม'],['ไม่พอ','ลด','เพิ่ม','ลด'],['สูง','ลด','เพิ่ม','ลด'],['สูง','ลด','เพิ่ม','ลด']]
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],ratios=[])
    def dump():(out/'RC32_BATCH54_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    ids.update(l1=['hypo','post'],l2=['post','adh'],l3=['adh','duct'],l5=['water','hypo'],r4_038=['adh','aqp2'],r4_032=['gradient','duct'])
    assert len(ids)==15
    with (root/'docs/RC32_BATCH53_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f) if r['group_ref']=='G17'}=={'r4_091'}
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B54 starting',w,flush=True)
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
                def do(k):click('button[data-ph54="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B54_{w}_{k}.png'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc54');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")


                for term,node in [('ปัสสาวะจาง','urinedilute'),('ฮอร์โมนต้านการขับปัสสาวะ','adh'),('ช่องน้ำท่อรวม','aqp2'),('ดุลน้ำ','water')]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                click('#organlist [data-organ=water]');click('#detail [data-ab54=water]')
                ck('water shortcut',pg.locator('[data-topic54=r4_091]').count()==1)
                do('tab0')
                for scene,expected in enumerate(STAGES):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        val=pg.evaluate("""([scene,phase,expected])=>{
                         const g=document.querySelector('[data-scene54]'),svg=g.querySelector('svg');
                         const displayed=[...g.querySelectorAll('[data-value54] b')].map(x=>x.textContent);
                         const channels=svg.querySelectorAll('[data-channel54]').length;
                         const water=[...svg.querySelectorAll('[data-return54]')].map(x=>{const p=x.querySelector('path'),start=p.getPointAtLength(0),end=p.getPointAtLength(p.getTotalLength());return [start.x,start.y,end.x,end.y]});
                         const correct=channels===[2,1,3,1,1,3][scene]&&water.length===[2,1,3,1,1,1][scene]&&water.every(([x,y,u,v])=>x<148&&u>330&&y===v)&&
                          svg.textContent.includes('บกพร่อง')===(scene===4)&&svg.textContent.includes('ลดลง')===(scene===5);
                         const baseline=scene>2||JSON.stringify(Learning10.simulations[2].calc({state:[1,0,2][scene]}).metrics.map(p=>p[1]))===JSON.stringify(displayed);
                         const ok=+g.dataset.scene54===scene&&+g.dataset.phase54===phase&&JSON.stringify(displayed)===JSON.stringify(expected)&&correct&&baseline&&
                            document.getElementById('stage54').textContent===B54.scenes[scene][6+phase];
                         return {scene,phase,expected,displayed,channels,water,baseline,ok}
                        }""",[scene,phase,expected])
                        results['observations'].append(dict(w=w,**val))
                        ck('model '+str([scene,phase]),val['ok'])
                        shot('state'+str(scene)+'_'+str(phase))
                for j,link in enumerate(['r4_038','l3','r4_032']):
                    click('g[data-ph54=part'+str(j)+']')
                    ck('hit '+str(j),pg.locator('#explain54 [data-ph54=go-'+link+']').count()==1)
                pg.locator('g[data-ph54=part0]').press('Enter')
                ck('keyboard select',pg.locator('#explain54 [data-ph54=go-r4_038]').count()==1)
                do('tab5')
                for i,a in enumerate([2,4,6,8]):
                    do('amt'+str(i))
                    for j,v in enumerate([100,200,400,800]):
                        do('vol'+str(j))
                        result=pg.evaluate("""([a,v])=>{
                          const q=document.querySelector('[data-ratio54]'),[left,right]=document.querySelectorAll('[data-beaker54]'),ratio=1000*a/v;
                          const ok=+left.dataset.beaker54===200&&left.querySelectorAll('circle').length===4&&+right.dataset.beaker54===v&&right.querySelectorAll('circle').length===a&&
                            +right.querySelector('rect').getAttribute('height')===v/4&&+q.dataset.ratio54===ratio&&q.textContent.includes(ratio+' mmol/L')&&q.textContent.includes(ratio===20?'เท่ากับ ก':ratio>20?'สูงกว่า ก':'ต่ำกว่า ก');
                          return {a,v,ratio,ok}
                        }""",[a,v])
                        results['ratios'].append(dict(w=w,**result));ck('ratio '+str([a,v]),result['ok'])
                for k,expected in [('same',20),('dilute',10),('double',20)]:
                    do(k);ck('preset '+k,pg.locator('[data-ratio54="'+str(expected)+'"]').count()==1);shot(k)
                do('ratioquiz');ck('ratio practice',pg.locator('[data-ph54=q5][aria-current=step]').count()==1)
                do('tab0');do('scene2');do('practice')
                ck('guided practice',pg.locator('button[data-ph54=case1][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,1,0),(0,2,0),(2,3,0),(1,4,0),(0,5,0),(2,2,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy54').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy54').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph54^=guess]:disabled').count()==3 and pg.locator('[data-ph54=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene54="'+str(target)+'"][data-phase54="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy54').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-r4_090')
                ck('reopen renal mechanism',pg.locator('[data-topic54=r4_090]').count()==1)
                do('edge-r4_091');shot('mechanism')
                do('inspect');ck('inspect water',pg.locator('[data-scene54="1"]').count()==1)
                do('tab1');do('go-r4_091')
                ck('feedback panel',pg.evaluate("state.view==='fluidbalance'&&state.edge==='r4_091'"))
                click('#detail [data-ab54=r4_091]')
                do('tab3')
                seq=[['พลาสมาเจือจางลง','ADH ลด','ดูดน้ำกลับลดลง','ขับปัสสาวะมากและจาง','พลาสมากลับใกล้ระดับเดิม'],['พลาสมาเข้มข้นขึ้น','ADH เพิ่ม','น้ำผ่านท่อรวมได้มากขึ้น','ดูดน้ำกลับเพิ่ม','ปัสสาวะน้อยและเข้มข้น'],['ไฮโพทาลามัสสร้าง ADH','ลำเลียงตามแอกซอน','ต่อมใต้สมองส่วนหลังปล่อย ADH','ADH จับตัวรับ V2','AQP2 เพิ่มที่เยื่อด้านช่องท่อ']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick5')
                    ck('distractor '+str(idx),pg.locator('[data-count54="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy54').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc54 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count54="'+str(j+1)+'"]').count()==1 and pg.locator('.taken54').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy54').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count54="0"]').count()==1)
                do('tab4')
                # The ratio shortcut was the last quiz position before leaving the module.
                ck('preserved ratio position',pg.locator('#rc54 [aria-current=step]').get_attribute('data-ph54')=='q5')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc54 [aria-current=step]').get_attribute('data-ph54')=='q'+str(i))
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph54')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why54').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic54]').dataset.topic54===B54.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally54').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally54').inner_text())
                do('exit');ck('explore',pg.evaluate("state.edge==='r4_091'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B54.links[id],box=$('detail').querySelector('.guide54');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab54===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B54.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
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
                         const marker=p.getAttribute('marker-end'),tag=B54.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           (marker==='url(#arr)'&&!!document.getElementById('arr'))};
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
            local.locator('button[data-ph54=launch]').click()


            local.locator('button[data-ph54=scene1]').click()
            local.locator('button[data-ph54=phase1]').click()
            results['checks']['file offline feedback']=local.locator('[data-scene54="1"][data-phase54="1"]').count()==1 and 'ขับน้ำส่วนเกิน' in local.locator('#stage54').text_content()
            local.locator('button[data-ph54=tab5]').click()
            local.locator('button[data-ph54=double]').click()
            results['checks']['file offline ratio']=local.locator('[data-ratio54="20"]').count()==1 and local.locator('[data-beaker54="400"] circle').count()==8
            local.locator('button[data-ph54=tab2]').click()
            local.locator('button[data-ph54=case4]').click()
            local.locator('button[data-ph54=guess0]').click()
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy54').inner_text()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph54=launch]').click()
            local.locator('button[data-ph54=tab2]').click()
            local.locator('button[data-ph54=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy54').count()==0 and local.locator('button[data-ph54=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','ratios']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH54',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[45,27,30,54,36,45,48]
