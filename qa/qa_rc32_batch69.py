"""G35 respiratory control. Distinguish peripheral receptor location, afferents, drive, VA and gas balance."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,769,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'control6': ('medulla', {'r6_074': 'carotid6 periph6', 'r6_075': 'aorticbody6 periph6', 'r6_073': 'periph6 medulla', 'r6_071': 'co26 central6', 'r6_072': 'central6 medulla', 'r6_076': 'pons medulla', 'r6_077': 'medulla phrenic6', 'r6_078': 'phrenic6 dia6', 'r6_079': 'dia6 vent6', 'r6_080': 'vent6 co26'})}
EXPECTED=[[[0, 9], [1, 10]], [[0, 0, 0], [1, 1, 0], [2, 1, 0], [3, 1, 1]], [[0, 250, 8, 100, 2000, 1200], [1, 250, 8, 150, 2000, 800], [2, 250, 8, 200, 2000, 400], [3, 250, 12, 100, 3000, 1800], [4, 250, 12, 150, 3000, 1200], [5, 250, 12, 200, 3000, 600], [6, 250, 16, 100, 4000, 2400], [7, 250, 16, 150, 4000, 1600], [8, 250, 16, 200, 4000, 800], [9, 250, 24, 100, 6000, 3600], [10, 250, 24, 150, 6000, 2400], [11, 250, 24, 200, 6000, 1200], [12, 350, 8, 100, 2800, 2000], [13, 350, 8, 150, 2800, 1600], [14, 350, 8, 200, 2800, 1200], [15, 350, 12, 100, 4200, 3000], [16, 350, 12, 150, 4200, 2400], [17, 350, 12, 200, 4200, 1800], [18, 350, 16, 100, 5600, 4000], [19, 350, 16, 150, 5600, 3200], [20, 350, 16, 200, 5600, 2400], [21, 350, 24, 100, 8400, 6000], [22, 350, 24, 150, 8400, 4800], [23, 350, 24, 200, 8400, 3600], [24, 500, 8, 100, 4000, 3200], [25, 500, 8, 150, 4000, 2800], [26, 500, 8, 200, 4000, 2400], [27, 500, 12, 100, 6000, 4800], [28, 500, 12, 150, 6000, 4200], [29, 500, 12, 200, 6000, 3600], [30, 500, 16, 100, 8000, 6400], [31, 500, 16, 150, 8000, 5600], [32, 500, 16, 200, 8000, 4800], [33, 500, 24, 100, 12000, 9600], [34, 500, 24, 150, 12000, 8400], [35, 500, 24, 200, 12000, 7200], [36, 650, 8, 100, 5200, 4400], [37, 650, 8, 150, 5200, 4000], [38, 650, 8, 200, 5200, 3600], [39, 650, 12, 100, 7800, 6600], [40, 650, 12, 150, 7800, 6000], [41, 650, 12, 200, 7800, 5400], [42, 650, 16, 100, 10400, 8800], [43, 650, 16, 150, 10400, 8000], [44, 650, 16, 200, 10400, 7200], [45, 650, 24, 100, 15600, 13200], [46, 650, 24, 150, 15600, 12000], [47, 650, 24, 200, 15600, 10800]], [[0, 0.5, 0.5, 1.0], [1, 0.5, 1, 0.5], [2, 0.5, 2, 0.25], [3, 1, 0.5, 2.0], [4, 1, 1, 1.0], [5, 1, 2, 0.5], [6, 2, 0.5, 4.0], [7, 2, 1, 2.0], [8, 2, 2, 1.0]]]
ACTIONS=[[['site0'], ['site1']], [['input0'], ['input1'], ['input2'], ['input3']], [['tv0', 'rate0', 'dead0'], ['tv0', 'rate0', 'dead1'], ['tv0', 'rate0', 'dead2'], ['tv0', 'rate1', 'dead0'], ['tv0', 'rate1', 'dead1'], ['tv0', 'rate1', 'dead2'], ['tv0', 'rate2', 'dead0'], ['tv0', 'rate2', 'dead1'], ['tv0', 'rate2', 'dead2'], ['tv0', 'rate3', 'dead0'], ['tv0', 'rate3', 'dead1'], ['tv0', 'rate3', 'dead2'], ['tv1', 'rate0', 'dead0'], ['tv1', 'rate0', 'dead1'], ['tv1', 'rate0', 'dead2'], ['tv1', 'rate1', 'dead0'], ['tv1', 'rate1', 'dead1'], ['tv1', 'rate1', 'dead2'], ['tv1', 'rate2', 'dead0'], ['tv1', 'rate2', 'dead1'], ['tv1', 'rate2', 'dead2'], ['tv1', 'rate3', 'dead0'], ['tv1', 'rate3', 'dead1'], ['tv1', 'rate3', 'dead2'], ['tv2', 'rate0', 'dead0'], ['tv2', 'rate0', 'dead1'], ['tv2', 'rate0', 'dead2'], ['tv2', 'rate1', 'dead0'], ['tv2', 'rate1', 'dead1'], ['tv2', 'rate1', 'dead2'], ['tv2', 'rate2', 'dead0'], ['tv2', 'rate2', 'dead1'], ['tv2', 'rate2', 'dead2'], ['tv2', 'rate3', 'dead0'], ['tv2', 'rate3', 'dead1'], ['tv2', 'rate3', 'dead2'], ['tv3', 'rate0', 'dead0'], ['tv3', 'rate0', 'dead1'], ['tv3', 'rate0', 'dead2'], ['tv3', 'rate1', 'dead0'], ['tv3', 'rate1', 'dead1'], ['tv3', 'rate1', 'dead2'], ['tv3', 'rate2', 'dead0'], ['tv3', 'rate2', 'dead1'], ['tv3', 'rate2', 'dead2'], ['tv3', 'rate3', 'dead0'], ['tv3', 'rate3', 'dead1'], ['tv3', 'rate3', 'dead2']], [['prod0', 'va0'], ['prod0', 'va1'], ['prod0', 'va2'], ['prod1', 'va0'], ['prod1', 'va1'], ['prod1', 'va2'], ['prod2', 'va0'], ['prod2', 'va1'], ['prod2', 'va2']]]
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH69_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    assert len(ids)==10
    with (root/'docs/RC32_BATCH68_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f)if r['group_ref']=='G35'}=={'r6_075', 'r6_074', 'r6_076'}
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B69 starting',w,flush=True)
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
                def do(k):click('button[data-ph69="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B69_{w}_{k}.png'
                    assert name not in results['screens'], f'Duplicate Batch 69 capture {name}'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc69');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")

                for term,node,scene in [('เส้นรับคู่เก้า','carotid6',0),('กรดรอบเซลล์สมอง','central6',2),('เส้นรับคู่สิบ','aorticbody6',None)]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                    click('#organlist [data-organ='+node+']');click('#detail [data-ab69='+node+']')
                    if scene is not None:
                        ck('shortcut '+node,pg.locator('[data-scene69="'+str(scene)+'"]').count()==1)
                        do('exit')
                ck('aortic shortcut',pg.locator('[data-topic69=r6_075]').count()==1)
                do('tab0')
                for scene,target in enumerate([0,0,1,1,0,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene69]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place69]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage69').textContent;
                         const ok=+g.dataset.scene69===scene&&+g.dataset.phase69===phase&&nodes.length===3&&+active.dataset.place69===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&Number(svg.querySelector('[data-illustration69]').dataset.illustration69)===scene&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B69.scenes[scene][phase?'effect':'main'])&&text.includes(B69.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        layers=pg.locator('[data-scene69] [data-layer69]').evaluate_all("xs=>xs.map(t=>t.dataset.layer69)")
                        wanted=['site0','site1','stim1','stim2','central0','central1','brain0','brain1','volume','volume','balance','balance'][2*scene+phase]
                        ck('direction indicators '+str([scene,phase]),pg.locator('[data-scene69] [data-forward69]').count()==[1,0,1,1,0,0][scene])
                        ck('evolving picture '+str([scene,phase]),wanted in layers)
                        shot('scene'+str(scene)+'p'+str(phase))
                    for j in range(3):
                        sel='g[data-place69="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place69="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model69="'+str([0,1,1,0,2,3][scene])+'"]').count()==1)
                    ck('scene preset '+str(scene),int(pg.locator('[data-values69]').get_attribute('data-values69').split('|')[0])==[1,2,3,0,10,8][scene])
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model69]')
                    got=list(map(float,el.get_attribute('data-values69').split('|')))
                    ok=int(el.get_attribute('data-model69'))==m and len(got)==len(expected) and all(abs(a-b)<0.000001 for a,b in zip(got,expected)) and answer in pg.locator('#result69').text_content()
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                def layer(k):return pg.locator('[data-layer69='+k+']').count()==1
                def vals():return list(map(float,pg.locator('[data-values69]').get_attribute('data-values69').split('|')))
                def title():return pg.locator('#result69 h3').text_content()
                for m,commands in enumerate(ACTIONS):
                    do('model'+str(m))
                    last={}
                    for i,ks in enumerate(commands):
                        for cmd in ks:
                            if last.get(cmd[:-1])!=cmd:
                                do(cmd);last[cmd[:-1]]=cmd
                        exp=EXPECTED[m][i]
                        key=str([m,i])
                        texts=pg.locator('[data-model69] svg text').all_text_contents()
                        if m==0:
                            model(m,exp,['คาโรติดบอดี → คู่ IX → เมดัลลา','เอออร์ติกบอดี → คู่ X → เมดัลลา'][i])
                            ck('nerve '+key,layer('site'+str(i)) and ['Glossopharyngeal','Vagus'][i] in texts and ['คู่ IX','คู่ X'][i] in texts)
                        elif m==1:
                            model(m,exp,['ระดับอ้างอิง','ส่วนปลายเด่น','ส่วนปลายเด่น','ทั้งสองส่วน'][i]+' • '+('กระตุ้นเพิ่ม' if i else 'คงเดิม'))
                            ck('signal '+key,layer('stim'+str(i)) and texts[2]==('กระตุ้นเพิ่ม' if i else 'เท่าเดิม') and texts[4]==('pH เฉพาะที่ลด' if i==3 else 'เท่าเดิม'))
                        elif m==2:
                            e,a=exp[4]/1000,exp[5]/1000
                            model(m,exp,f'VE {e:g} • VA {a:g} L/min')
                            bars=pg.locator('[data-volume69] rect').evaluate_all("xs=>xs.map(x=>+x.getAttribute('width'))")
                            ck('bar widths '+key,len(bars)==2 and abs(bars[0]-16*e)<1e-6 and abs(bars[1]-16*a)<1e-6)
                            ck('labels '+key,layer('volume') and f'{e:g}' in texts and f'{a:g}' in texts and str(exp[5])+' mL/min' in texts[-1])
                        else:
                            model(m,exp,'PCO₂ ในถุงลม '+format(exp[-1],'g')+' เท่าของเดิม')
                            ck('ratio '+key,layer('balance') and [s for s in texts if s.endswith('×')]==[f'{v:g}×' for v in exp[1:]])
                        if i in [[0,1],[0,1,2,3],[0,10,28,47],[0,5,8]][m]:shot(['site','signal','volume','balance'][m]+str(i))

                do('model0');do('base');do('challenge')
                def locked():return pg.locator('button[data-ph69=grade]').is_disabled()
                ck('blind',locked() and 'Glossopharyngeal' not in pg.locator('[data-model69] svg').text_content() and '→' not in title())
                do('vote00');ck('incomplete',locked());do('vote12');shot('challenge')
                do('grade')
                ck('two correct','ถูก 2 / 2' in pg.locator('#result69').text_content() and 'คู่ IX' in title())
                do('again');do('vote02');do('vote11');do('site1')
                ck('clear votes',locked() and pg.locator('button[data-ph69^=vote][aria-pressed=true]').count()==0)
                do('vote01');do('vote12');do('grade')
                ck('one correct','ถูก 1 / 2' in pg.locator('#result69').text_content() and 'คู่ X' in title())
                do('display');do('base')
                ck('reset site',vals()==EXPECTED[0][0])
                do('model2');do('base');do('shallow')
                ck('shallow',vals()==EXPECTED[2][10] and 'VA 2.4' in title())
                do('model3');do('base');do('balance');ck('balance',vals()==EXPECTED[3][4])
                for m,key,i in [(0,0,0),(1,1,1),(2,7,28),(3,9,5)]:

                    do('model'+str(m));do('base')
                    ck('reset model '+str(m),vals()==EXPECTED[m][i])
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph69=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=3:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph69=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,1),(0,1,1),(2,2,1),(1,3,1),(0,4,1),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy69').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy69').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph69^=guess]:disabled').count()==3 and pg.locator('[data-ph69=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene69="'+str(target)+'"][data-phase69="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy69').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-r6_075');shot('mechanism')
                do('both');ck('paired experiment',pg.locator('[data-model69="0"]').count()==1)
                do('tab1');do('inspect');ck('aortic',pg.locator('[data-scene69="0"][data-phase69="1"]').count()==1)
                do('tab1');do('go-r6_075')
                ck('aortic map',pg.evaluate("state.view==='control6'&&state.edge==='r6_075'"))
                click('#detail [data-ab69=r6_075]')
                ck('aortic detail',pg.locator('[data-topic69=r6_075]').count()==1)
                do('tab3')
                seq=[['PaCO₂ สูงขึ้น', 'CO₂ ผ่านเข้าสู่สมอง', 'H⁺ รอบเซลล์สมองเพิ่ม', 'ตัวรับส่วนกลางตอบสนอง', 'วงจรหายใจเพิ่มคำสั่ง', 'VA เพิ่ม', 'PaCO₂ ลดลงจากค่าที่สูง'], ['PaO₂ ลดลงมาก', 'คาโรติดบอดี', 'เส้นประสาทคู่ IX', 'วงจรในเมดัลลา', 'เซลล์สั่งการในไขสันหลัง', 'ใยสั่งการเฟรนิก', 'กะบังลมหดตัว'], ['ลมเข้า 500 mL', 'ลบส่วนสูญเปล่า 150 mL', 'เหลือ 350 mL ต่อครั้ง', 'คูณ 12 ได้ 4,200 mL/min', 'แปลงเป็น 4.2 L/min']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick'+str(len(order)))
                    ck('distractor '+str(idx),pg.locator('[data-count69="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy69').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc69 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count69="'+str(j+1)+'"]').count()==1 and pg.locator('.taken69').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy69').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count69="0"]').count()==1)
                do('tab4')
                # The experiment shortcut was the last quiz position before leaving the module.
                ck('preserved experiment position',pg.locator('#rc69 [aria-current=step]').get_attribute('data-ph69')=='q9')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc69 [aria-current=step]').get_attribute('data-ph69')=='q'+str(i))
                    if i in (0,3,7,9):
                        ck('hidden answers '+str(i),layer({0:'site0',3:'site1',7:'volume',9:'balance'}[i]) and '?' in pg.locator('#rc69 svg').text_content() and pg.locator('#rc69 [data-volume69]').count()==0)
                        if i==7:shot('question')

                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph69')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why69').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic69]').dataset.topic69===B69.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally69').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally69').inner_text())
                do('exit');ck('explore',pg.evaluate("state.id==='aorticbody6'&&state.view==='control6'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B69.links[id],box=$('detail').querySelector('.guide69');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab69===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B69.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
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
                         const marker=p.getAttribute('marker-end'),tag=B69.links[id].tag;
                         const site=['r6_074','r6_075'].includes(id),feedback=id==='r6_080';
                         const dash=site?'4 4':feedback?'6 5':['r6_071','r6_079'].includes(id)?'9 4':null;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           rc32Semantic(E[id]).arrow===!site&&marker===(site?null:feedback?'url(#arr2)':'url(#arr)')&&
                           (site||!!document.getElementById(marker.slice(5,-1)))&&p.getAttribute('stroke-dasharray')===dash};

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
            results['checks']['unique screenshots']=len(screens)==len(set(screens))==99 and all((out/name).stat().st_size>0 for name in screens)
            results['checks']['separate model and atlas captures']=all(
                f'preview_B69_{w}_{label}.png' in screens
                for w,_,_ in VIEWS for label in ('site1','signal3','volume10','balance8','challenge','question','atlas_control6'))
            # Direct opening with the network disabled, without injecting the exam fixture.
            local=b.new_page(viewport=dict(width=1280,height=800))
            local.on('pageerror',lambda e:results['errors'].append(str(e)))
            local.context.set_offline(True)
            local.set_default_timeout(8000)
            local.goto((root/'index.html').resolve().as_uri(),wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph69=launch]').click()

            def offline(k):local.locator('button[data-ph69="'+k+'"]').click()
            offline('scene4');offline('phase1')
            results['checks']['file offline scene']='2.4 L/min' in local.locator('#stage69').text_content()
            offline('try')
            results['checks']['file offline ventilation']='VA 2.4' in local.locator('#result69').text_content()
            offline('model0');offline('challenge');offline('vote00');offline('vote12');offline('grade')
            results['checks']['file offline votes']='ถูก 2 / 2' in local.locator('#result69').text_content()
            offline('model1');offline('input3')
            results['checks']['file offline sensors']='ทั้งสองส่วน' in local.locator('#result69 h3').text_content()
            offline('model3');offline('balance')
            results['checks']['file offline balance']='1 เท่า' in local.locator('#result69 h3').text_content()

            offline('tab2');offline('case4');offline('guess0')
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy69').text_content()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph69=launch]').click()
            local.locator('button[data-ph69=tab2]').click()
            local.locator('button[data-ph69=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy69').count()==0 and local.locator('button[data-ph69=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH69',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[30,30,30,54,36,57,189]
