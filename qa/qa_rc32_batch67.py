"""G33 spirograms, component arithmetic, minute ventilation and spirometry limits."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'volumes6':('tv6',{'r6_038': 'tv6 vc6', 'r6_039': 'irv6 vc6', 'r6_040': 'erv6 vc6', 'r6_041': 'vc6 tlc6', 'r6_042': 'rv6 tlc6', 'r6_043': 'tv6 ic6', 'r6_044': 'irv6 ic6', 'r6_045': 'erv6 frc6', 'r6_046': 'rv6 frc6', 'r6_047': 'tv6 minute6', 'r6_048': 'rate6 minute6'})}
EXPECTED=[[[0, 2300, 2800, 500], [1, 2800, 5800, 3000], [2, 1200, 2300, 1100], [3, 0, 1200, 1200], [4, 1200, 5800, 4600], [5, 0, 5800, 5800], [6, 2300, 5800, 3500], [7, 0, 2300, 2300], [8, 2400, 2900, 500], [9, 2900, 6000, 3100], [10, 1100, 2400, 1300], [11, 0, 1100, 1100], [12, 1100, 6000, 4900], [13, 0, 6000, 6000], [14, 2400, 6000, 3600], [15, 0, 2400, 2400]], [[0, 500, 3000, 1100, 1200, 4600, 5800, 3500, 2300], [1, 500, 3000, 1100, 1400, 4600, 6000, 3500, 2500], [2, 500, 3000, 900, 1200, 4400, 5600, 3500, 2100], [3, 500, 3000, 900, 1400, 4400, 5800, 3500, 2300], [4, 500, 2400, 1100, 1200, 4000, 5200, 2900, 2300], [5, 500, 2400, 1100, 1400, 4000, 5400, 2900, 2500], [6, 500, 2400, 900, 1200, 3800, 5000, 2900, 2100], [7, 500, 2400, 900, 1400, 3800, 5200, 2900, 2300], [8, 600, 3000, 1100, 1200, 4700, 5900, 3600, 2300], [9, 600, 3000, 1100, 1400, 4700, 6100, 3600, 2500], [10, 600, 3000, 900, 1200, 4500, 5700, 3600, 2100], [11, 600, 3000, 900, 1400, 4500, 5900, 3600, 2300], [12, 600, 2400, 1100, 1200, 4100, 5300, 3000, 2300], [13, 600, 2400, 1100, 1400, 4100, 5500, 3000, 2500], [14, 600, 2400, 900, 1200, 3900, 5100, 3000, 2100], [15, 600, 2400, 900, 1400, 3900, 5300, 3000, 2300]], [[0, 3500, -1100, 4600, -1, -1, -1], [1, 3500, -1100, 4600, 1200, 2300, 5800], [2, 3500, -1100, 4600, 1400, 2500, 6000], [3, 3600, -1300, 4900, -1, -1, -1], [4, 3600, -1300, 4900, 1200, 2500, 6100], [5, 3600, -1300, 4900, 1400, 2700, 6300]], [[0, 250, 12, 3.0], [1, 250, 24, 6.0], [2, 500, 12, 6.0], [3, 500, 24, 12.0], [4, 600, 12, 7.2], [5, 600, 24, 14.4]]]
ACTIONS=[[['set0', 'band0'], ['set0', 'band1'], ['set0', 'band2'], ['set0', 'band3'], ['set0', 'band4'], ['set0', 'band5'], ['set0', 'band6'], ['set0', 'band7'], ['set1', 'band0'], ['set1', 'band1'], ['set1', 'band2'], ['set1', 'band3'], ['set1', 'band4'], ['set1', 'band5'], ['set1', 'band6'], ['set1', 'band7']], [['vt0', 'ir0', 'er0', 'rv0'], ['vt0', 'ir0', 'er0', 'rv1'], ['vt0', 'ir0', 'er1', 'rv0'], ['vt0', 'ir0', 'er1', 'rv1'], ['vt0', 'ir1', 'er0', 'rv0'], ['vt0', 'ir1', 'er0', 'rv1'], ['vt0', 'ir1', 'er1', 'rv0'], ['vt0', 'ir1', 'er1', 'rv1'], ['vt1', 'ir0', 'er0', 'rv0'], ['vt1', 'ir0', 'er0', 'rv1'], ['vt1', 'ir0', 'er1', 'rv0'], ['vt1', 'ir0', 'er1', 'rv1'], ['vt1', 'ir1', 'er0', 'rv0'], ['vt1', 'ir1', 'er0', 'rv1'], ['vt1', 'ir1', 'er1', 'rv0'], ['vt1', 'ir1', 'er1', 'rv1']], [['series0', 'known0'], ['series0', 'known1'], ['series0', 'known2'], ['series1', 'known0'], ['series1', 'known1'], ['series1', 'known2']], [['tv0', 'hz0'], ['tv0', 'hz1'], ['tv1', 'hz0'], ['tv1', 'hz1'], ['tv2', 'hz0'], ['tv2', 'hz1']]]
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH67_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    assert len(ids)==11
    with (root/'docs/RC32_BATCH66_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f)if r['group_ref']=='G33'}==set(ids)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B67 starting',w,flush=True)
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
                def do(k):click('button[data-ph67="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B67_{w}_{k}.png'
                    assert name not in results['screens'], f'Duplicate Batch 67 capture {name}'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc67');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")


                for term,node,scene in [('ช่วงคลื่นปกติ','tv6',0),('กราฟสไปโรแกรม','spi6',4),('ลมสำรองออก','erv6',None)]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                    click('#organlist [data-organ='+node+']');click('#detail [data-ab67='+node+']')
                    if scene is not None:
                        ck('shortcut '+node,pg.locator('[data-scene67="'+str(scene)+'"]').count()==1)
                        do('exit')
                ck('ERV shortcut',pg.locator('[data-topic67=r6_040]').count()==1)
                do('tab0')
                for scene,target in enumerate([0,0,1,0,0,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene67]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place67]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage67').textContent;
                         const ok=+g.dataset.scene67===scene&&+g.dataset.phase67===phase&&nodes.length===3&&+active.dataset.place67===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&Number(svg.querySelector('[data-illustration67]').dataset.illustration67)===scene&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B67.scenes[scene][phase?'effect':'main'])&&text.includes(B67.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        layers=pg.locator('[data-scene67] [data-layer67]').evaluate_all("xs=>xs.map(t=>t.dataset.layer67)")
                        wanted='scene'+str(scene)+'p'+str(phase)
                        if scene!=5:ck('selected interval '+str([scene,phase]),pg.locator('[data-range67]').get_attribute('data-range67')==[['TV','IC'],['IRV','ERV'],['VC','TLC'],['FRC','RV'],['VC','VC']][scene][phase])
                        ck('evolving picture '+str([scene,phase]),wanted in layers)
                        shot('scene'+str(scene)+'p'+str(phase))
                    for j in range(3):
                        sel='g[data-place67="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place67="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model67="'+str([0,0,1,0,2,3][scene])+'"]').count()==1)
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model67]')
                    got=list(map(float,el.get_attribute('data-values67').split('|')))
                    ok=int(el.get_attribute('data-model67'))==m and len(got)==len(expected) and all(abs(a-b)<0.000501 for a,b in zip(got,expected)) and answer in pg.locator('#result67').text_content()
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                def layer(k):return pg.locator('[data-layer67='+k+']').count()==1
                def vals():return list(map(float,pg.locator('[data-values67]').get_attribute('data-values67').split('|')))
                def title():return pg.locator('#result67 h3').text_content()
                for m,commands in enumerate(ACTIONS):
                    do('model'+str(m))
                    last={}
                    for i,ks in enumerate(commands):
                        for cmd in ks:
                            if last.get(cmd[:-1])!=cmd:
                                do(cmd);last[cmd[:-1]]=cmd
                        exp=EXPECTED[m][i]
                        key=str([m,i])
                        texts=pg.locator('[data-model67] svg text').all_text_contents()
                        if m==0:
                            name=['TV','IRV','ERV','RV','VC','TLC','IC','FRC'][i%8]
                            model(m,exp,name+' = '+str(exp[3])+' mL')
                            ck('graph endpoints '+key,str(exp[1]) in texts and str(exp[2]) in texts and name in texts)
                            y,h=pg.locator('[data-range67] rect').evaluate("a=>[+a.getAttribute('y'),+a.getAttribute('height')]")
                            ck('band position '+key,abs(y-188+.026*exp[2])<.001 and abs(h-exp[3]*.026)<.001)
                            axes=pg.locator('[data-level67] circle').evaluate_all("xs=>xs.map(x=>Math.round((188-x.getAttribute('cy'))/.026))")
                            ck('levels '+key,axes==[[2300,2800,5800,1200],[2400,2900,6000,1100]][i//8])
                        elif m==1:
                            model(m,exp,f'VC = {exp[5]} mL • TLC = {exp[6]} mL')
                            ck('outputs '+key,all(str(x) in texts for x in exp[5:]))
                            rects=pg.locator('[data-cell67]').evaluate_all("xs=>xs.map(x=>[x.dataset.cell67,Math.round(x.querySelector('rect').getAttribute('width')*20)])")
                            ck('components '+key,all(sum(t for k,t in rects if k.split('-')[0]==tag)==x for x,tag in zip(exp[5:],['VC','TLC','IC','FRC'])))
                            ck('widths '+key,len(rects)==11 and all(v==exp[['','TV','IRV','ERV','RV'].index(k.split('-')[1])]for k,v in rects))
                        elif m==2:
                            model(m,exp,f'VC = {exp[3]} mL')
                            txt=pg.locator('#result67').text_content()
                            ck('reference '+key,'เทียบ A = 0'in texts and all(str(x)in texts for x in [0,500,exp[1],exp[2]]))
                            ck('unknown RV '+key,('ยังหา RV, FRC และ TLC ไม่ได้'in txt)==(exp[4]<0))
                            ck('with RV '+key,(f'FRC = {exp[5]} mL • TLC = {exp[6]} mL'in txt)==(exp[4]>0))
                            curve=pg.locator('[data-curve67] path').get_attribute('d')
                            if i%3==0:base_curve=curve
                            ck('same trace '+key,curve==base_curve)
                        else:
                            model(m,exp,'ลมรวม '+format(exp[3],'g')+' L/min')
                            bars=pg.locator('[data-layer67=minute] rect').evaluate_all("xs=>xs.map(x=>+x.getAttribute('height'))")
                            ck('rate and TV '+key,bars==[exp[1]/5]*exp[2])
                            ck('product in mL '+key,str(exp[1]*exp[2])+' mL/min' in pg.locator('#result67').text_content())
                        if i in [[0,4,7,12],[0,1,15],[0,1,5],[1,2,5]][m]:shot(['graph','sum','zero','minute'][m]+str(i))
                do('model0');do('base')
                for i in range(8):
                    ck('walk '+str(i),vals()==EXPECTED[0][i]);do('walk')
                ck('wrap',vals()==EXPECTED[0][0])
                do('swap');ck('sample changed',vals()==EXPECTED[0][8])
                do('model1');ck('preserve totals',vals()==EXPECTED[1][15])
                for m,shortcut,i in [(2,'mask',3),(2,'revealrv',4),(3,'quick',1),(3,'deep',2)]:
                    do('model'+str(m));do(shortcut)
                    ck('shortcut '+shortcut,vals()==EXPECTED[m][i])
                for m,key,i in [(0,5,0),(1,6,0),(2,7,0),(3,9,2)]:
                    do('model'+str(m));do('base')
                    ck('reset model '+str(m),vals()==EXPECTED[m][i])
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph67=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=3:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph67=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,1),(0,1,1),(2,2,1),(1,3,1),(0,4,1),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy67').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy67').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph67^=guess]:disabled').count()==3 and pg.locator('[data-ph67=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene67="'+str(target)+'"][data-phase67="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy67').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-r6_042');shot('mechanism')
                do('both');ck('paired experiment',pg.locator('[data-model67="0"]').count()==1)
                do('tab1');do('inspect');ck('RV',pg.locator('[data-scene67="4"][data-phase67="1"]').count()==1)
                do('tab1');do('go-r6_042')
                ck('volume map',pg.evaluate("state.cap67&&state.view==='volumes6'&&state.edge==='r6_042'"))
                click('#switchCap67')
                ck('original spirogram',pg.locator('[data-hit=tv6]').count()==1 and pg.locator('[data-hit=irv6]').count()==1)
                click('#back')
                ck('back to pathway',pg.evaluate("state.cap67&&state.edge==='r6_042'"))
                click('#forward');click('#switchCap67')
                ck('return to map',pg.evaluate("state.cap67&&state.view==='volumes6'"))
                click('#drawing [data-hit=rv6] rect')
                ck('hit retains map',pg.evaluate("state.cap67&&state.id==='rv6'"))
                click('#detail [data-ab67=rv6]')
                do('tab3')
                seq=[['เริ่มที่ FRC', 'สูด TV เข้า', 'ถึงยอดคลื่นปกติ', 'ผ่อนลมกลับถึง FRC', 'สูด IC เข้า', 'ถึง TLC', 'เป่าออกถึง RV'], ['ช่วง RV', 'ช่วง ERV', 'ระดับ FRC', 'ช่วง TV', 'ระดับปลายลมเข้าปกติ', 'ช่วง IRV', 'ระดับ TLC'], ['เลือกยอด C', 'อ่าน 5,800 mL', 'เลือกจุดต่ำ D', 'ลบ 1,200 mL', 'ได้ VC 4,600 mL']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick'+str(len(order)))
                    ck('distractor '+str(idx),pg.locator('[data-count67="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy67').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc67 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count67="'+str(j+1)+'"]').count()==1 and pg.locator('.taken67').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy67').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count67="0"]').count()==1)
                do('tab4')
                # The experiment shortcut was the last quiz position before leaving the module.
                ck('preserved experiment position',pg.locator('#rc67 [aria-current=step]').get_attribute('data-ph67')=='q9')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc67 [aria-current=step]').get_attribute('data-ph67')=='q'+str(i))
                    if i in (0,3,5,7):
                        ck('question trace '+str(i),pg.locator('#rc67 [data-level67]').count()==4 and pg.locator('#rc67 [data-range67]').count()==0)
                        if i==7:shot('question')
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph67')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why67').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic67]').dataset.topic67===B67.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally67').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally67').inner_text())
                do('exit');ck('explore',pg.evaluate("state.id==='rv6'&&state.cap67&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B67.links[id],box=$('detail').querySelector('.guide67');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab67===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B67.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
                })""",[w,ids])
                for view,(source,paths) in ROUTES.items():
                    pg.evaluate("([a,v])=>{openCap67(true,a);if(!arrows)$('toggleEdges').click()}",[source,view])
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
                         const marker=p.getAttribute('marker-end'),tag=B67.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           rc32Semantic(E[id]).arrow===true&&marker==='url(#arr)'&&
                           !!document.getElementById('arr')&&p.hasAttribute('stroke-dasharray')===(['r6_047','r6_048'].includes(id))};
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
            results['checks']['unique screenshots']=len(screens)==len(set(screens))==96 and all((out/name).stat().st_size>0 for name in screens)
            results['checks']['separate model and atlas captures']=all(
                f'preview_B67_{w}_{label}.png' in screens
                for w,_,_ in VIEWS for label in ('graph12','minute2','question','atlas_volumes6'))
            # Direct opening with the network disabled, without injecting the exam fixture.
            local=b.new_page(viewport=dict(width=1280,height=800))
            local.on('pageerror',lambda e:results['errors'].append(str(e)))
            local.context.set_offline(True)
            local.set_default_timeout(8000)
            local.goto((root/'index.html').resolve().as_uri(),wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph67=launch]').click()


            def offline(k):local.locator('button[data-ph67="'+k+'"]').click()
            offline('scene4');offline('phase1')
            results['checks']['file offline scene']='5,800 mL' in local.locator('#stage67').text_content()
            offline('try')
            results['checks']['file offline RV']='TLC = 5800 mL' in local.locator('#result67').text_content()
            offline('model0');offline('set1');offline('band4')
            results['checks']['file offline VC']='VC = 4900 mL' in local.locator('#result67').text_content()
            offline('model1');offline('rv1')
            results['checks']['file offline sum']='TLC = 6000 mL' in local.locator('#result67').text_content()
            offline('model3');offline('quick')
            results['checks']['file offline volume']='6 L/min' in local.locator('#result67 h3').text_content()
            offline('tab2');offline('case4');offline('guess0')
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy67').text_content()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph67=launch]').click()
            local.locator('button[data-ph67=tab2]').click()
            local.locator('button[data-ph67=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy67').count()==0 and local.locator('button[data-ph67=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH67',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[33,33,30,54,36,57,132]
