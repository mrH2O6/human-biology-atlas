"""G34 independent O2 and CO2 gradients, dry-gas examples and diffusion rate ratios."""
from playwright.sync_api import sync_playwright
import csv,json
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
KEY=[1,0,2,1,2,0,1,2,0,1]
ROUTES={'exchange6': ('partial6', {'r6_050': 'alve6 lung5', 'r6_051': 'lung5 alve6', 'r6_052': 'tissues5 o26', 'r6_053': 'co26 tissues5', 'r6_054': 'partial6 external6', 'r6_055': 'partial6 internal6'})}
EXPECTED=[[[0, 40, 40, 40, 40, 0, 0, 0, 0], [1, 40, 40, 40, 45, 0, -5, 0, -1], [2, 40, 40, 45, 40, 0, 5, 0, 1], [3, 40, 40, 45, 45, 0, 0, 0, 0], [4, 40, 70, 40, 40, -30, 0, -1, 0], [5, 40, 70, 40, 45, -30, -5, -1, -1], [6, 40, 70, 45, 40, -30, 5, -1, 1], [7, 40, 70, 45, 45, -30, 0, -1, 0], [8, 40, 100, 40, 40, -60, 0, -1, 0], [9, 40, 100, 40, 45, -60, -5, -1, -1], [10, 40, 100, 45, 40, -60, 5, -1, 1], [11, 40, 100, 45, 45, -60, 0, -1, 0], [12, 70, 40, 40, 40, 30, 0, 1, 0], [13, 70, 40, 40, 45, 30, -5, 1, -1], [14, 70, 40, 45, 40, 30, 5, 1, 1], [15, 70, 40, 45, 45, 30, 0, 1, 0], [16, 70, 70, 40, 40, 0, 0, 0, 0], [17, 70, 70, 40, 45, 0, -5, 0, -1], [18, 70, 70, 45, 40, 0, 5, 0, 1], [19, 70, 70, 45, 45, 0, 0, 0, 0], [20, 70, 100, 40, 40, -30, 0, -1, 0], [21, 70, 100, 40, 45, -30, -5, -1, -1], [22, 70, 100, 45, 40, -30, 5, -1, 1], [23, 70, 100, 45, 45, -30, 0, -1, 0], [24, 100, 40, 40, 40, 60, 0, 1, 0], [25, 100, 40, 40, 45, 60, -5, 1, -1], [26, 100, 40, 45, 40, 60, 5, 1, 1], [27, 100, 40, 45, 45, 60, 0, 1, 0], [28, 100, 70, 40, 40, 30, 0, 1, 0], [29, 100, 70, 40, 45, 30, -5, 1, -1], [30, 100, 70, 45, 40, 30, 5, 1, 1], [31, 100, 70, 45, 45, 30, 0, 1, 0], [32, 100, 100, 40, 40, 0, 0, 0, 0], [33, 100, 100, 40, 45, 0, -5, 0, -1], [34, 100, 100, 45, 40, 0, 5, 0, 1], [35, 100, 100, 45, 45, 0, 0, 0, 0]], [[0, 40, 40, 40, 40, 0, 0, 0, 0], [1, 40, 40, 40, 45, 0, -5, 0, -1], [2, 40, 40, 45, 40, 0, 5, 0, 1], [3, 40, 40, 45, 45, 0, 0, 0, 0], [4, 40, 70, 40, 40, -30, 0, -1, 0], [5, 40, 70, 40, 45, -30, -5, -1, -1], [6, 40, 70, 45, 40, -30, 5, -1, 1], [7, 40, 70, 45, 45, -30, 0, -1, 0], [8, 40, 100, 40, 40, -60, 0, -1, 0], [9, 40, 100, 40, 45, -60, -5, -1, -1], [10, 40, 100, 45, 40, -60, 5, -1, 1], [11, 40, 100, 45, 45, -60, 0, -1, 0], [12, 70, 40, 40, 40, 30, 0, 1, 0], [13, 70, 40, 40, 45, 30, -5, 1, -1], [14, 70, 40, 45, 40, 30, 5, 1, 1], [15, 70, 40, 45, 45, 30, 0, 1, 0], [16, 70, 70, 40, 40, 0, 0, 0, 0], [17, 70, 70, 40, 45, 0, -5, 0, -1], [18, 70, 70, 45, 40, 0, 5, 0, 1], [19, 70, 70, 45, 45, 0, 0, 0, 0], [20, 70, 100, 40, 40, -30, 0, -1, 0], [21, 70, 100, 40, 45, -30, -5, -1, -1], [22, 70, 100, 45, 40, -30, 5, -1, 1], [23, 70, 100, 45, 45, -30, 0, -1, 0], [24, 100, 40, 40, 40, 60, 0, 1, 0], [25, 100, 40, 40, 45, 60, -5, 1, -1], [26, 100, 40, 45, 40, 60, 5, 1, 1], [27, 100, 40, 45, 45, 60, 0, 1, 0], [28, 100, 70, 40, 40, 30, 0, 1, 0], [29, 100, 70, 40, 45, 30, -5, 1, -1], [30, 100, 70, 45, 40, 30, 5, 1, 1], [31, 100, 70, 45, 45, 30, 0, 1, 0], [32, 100, 100, 40, 40, 0, 0, 0, 0], [33, 100, 100, 40, 45, 0, -5, 0, -1], [34, 100, 100, 45, 40, 0, 5, 0, 1], [35, 100, 100, 45, 45, 0, 0, 0, 0]], [[0, 21, 760, 159.6], [1, 21, 600, 126.0], [2, 21, 500, 105.0], [3, 0.04, 760, 0.304], [4, 0.04, 600, 0.24], [5, 0.04, 500, 0.2]], [[0, 1.0, 0, 1, 0.0], [1, 1.0, 0, 2, 0.0], [2, 1.0, 1, 1, 1.0], [3, 1.0, 1, 2, 0.5], [4, 1.0, 2, 1, 2.0], [5, 1.0, 2, 2, 1.0], [6, 0.5, 0, 1, 0.0], [7, 0.5, 0, 2, 0.0], [8, 0.5, 1, 1, 0.5], [9, 0.5, 1, 2, 0.25], [10, 0.5, 2, 1, 1.0], [11, 0.5, 2, 2, 0.5]]]
ACTIONS=[[['al0', 'ar0', 'cl0', 'cr0'], ['al0', 'ar0', 'cl0', 'cr1'], ['al0', 'ar0', 'cl1', 'cr0'], ['al0', 'ar0', 'cl1', 'cr1'], ['al0', 'ar1', 'cl0', 'cr0'], ['al0', 'ar1', 'cl0', 'cr1'], ['al0', 'ar1', 'cl1', 'cr0'], ['al0', 'ar1', 'cl1', 'cr1'], ['al0', 'ar2', 'cl0', 'cr0'], ['al0', 'ar2', 'cl0', 'cr1'], ['al0', 'ar2', 'cl1', 'cr0'], ['al0', 'ar2', 'cl1', 'cr1'], ['al1', 'ar0', 'cl0', 'cr0'], ['al1', 'ar0', 'cl0', 'cr1'], ['al1', 'ar0', 'cl1', 'cr0'], ['al1', 'ar0', 'cl1', 'cr1'], ['al1', 'ar1', 'cl0', 'cr0'], ['al1', 'ar1', 'cl0', 'cr1'], ['al1', 'ar1', 'cl1', 'cr0'], ['al1', 'ar1', 'cl1', 'cr1'], ['al1', 'ar2', 'cl0', 'cr0'], ['al1', 'ar2', 'cl0', 'cr1'], ['al1', 'ar2', 'cl1', 'cr0'], ['al1', 'ar2', 'cl1', 'cr1'], ['al2', 'ar0', 'cl0', 'cr0'], ['al2', 'ar0', 'cl0', 'cr1'], ['al2', 'ar0', 'cl1', 'cr0'], ['al2', 'ar0', 'cl1', 'cr1'], ['al2', 'ar1', 'cl0', 'cr0'], ['al2', 'ar1', 'cl0', 'cr1'], ['al2', 'ar1', 'cl1', 'cr0'], ['al2', 'ar1', 'cl1', 'cr1'], ['al2', 'ar2', 'cl0', 'cr0'], ['al2', 'ar2', 'cl0', 'cr1'], ['al2', 'ar2', 'cl1', 'cr0'], ['al2', 'ar2', 'cl1', 'cr1']], [['bl0', 'br0', 'dl0', 'dr0'], ['bl0', 'br0', 'dl0', 'dr1'], ['bl0', 'br0', 'dl1', 'dr0'], ['bl0', 'br0', 'dl1', 'dr1'], ['bl0', 'br1', 'dl0', 'dr0'], ['bl0', 'br1', 'dl0', 'dr1'], ['bl0', 'br1', 'dl1', 'dr0'], ['bl0', 'br1', 'dl1', 'dr1'], ['bl0', 'br2', 'dl0', 'dr0'], ['bl0', 'br2', 'dl0', 'dr1'], ['bl0', 'br2', 'dl1', 'dr0'], ['bl0', 'br2', 'dl1', 'dr1'], ['bl1', 'br0', 'dl0', 'dr0'], ['bl1', 'br0', 'dl0', 'dr1'], ['bl1', 'br0', 'dl1', 'dr0'], ['bl1', 'br0', 'dl1', 'dr1'], ['bl1', 'br1', 'dl0', 'dr0'], ['bl1', 'br1', 'dl0', 'dr1'], ['bl1', 'br1', 'dl1', 'dr0'], ['bl1', 'br1', 'dl1', 'dr1'], ['bl1', 'br2', 'dl0', 'dr0'], ['bl1', 'br2', 'dl0', 'dr1'], ['bl1', 'br2', 'dl1', 'dr0'], ['bl1', 'br2', 'dl1', 'dr1'], ['bl2', 'br0', 'dl0', 'dr0'], ['bl2', 'br0', 'dl0', 'dr1'], ['bl2', 'br0', 'dl1', 'dr0'], ['bl2', 'br0', 'dl1', 'dr1'], ['bl2', 'br1', 'dl0', 'dr0'], ['bl2', 'br1', 'dl0', 'dr1'], ['bl2', 'br1', 'dl1', 'dr0'], ['bl2', 'br1', 'dl1', 'dr1'], ['bl2', 'br2', 'dl0', 'dr0'], ['bl2', 'br2', 'dl0', 'dr1'], ['bl2', 'br2', 'dl1', 'dr0'], ['bl2', 'br2', 'dl1', 'dr1']], [['gas0', 'atm0'], ['gas0', 'atm1'], ['gas0', 'atm2'], ['gas1', 'atm0'], ['gas1', 'atm1'], ['gas1', 'atm2']], [['area0', 'dp0', 'th0'], ['area0', 'dp0', 'th1'], ['area0', 'dp1', 'th0'], ['area0', 'dp1', 'th1'], ['area0', 'dp2', 'th0'], ['area0', 'dp2', 'th1'], ['area1', 'dp0', 'th0'], ['area1', 'dp0', 'th1'], ['area1', 'dp1', 'th0'], ['area1', 'dp1', 'th1'], ['area1', 'dp2', 'th0'], ['area1', 'dp2', 'th1']]]
def verify(root,html,shim):
    out=root/'qa'
    results=dict(checks={},screens=[],errors=[],links=[],svg=[],quiz=[],cases=[],observations=[],paths=[],pairs=[])
    def dump():(out/'RC32_BATCH68_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=1))
    ids={i:v.split()for _,paths in ROUTES.values()for i,v in paths.items()}
    assert len(ids)==6
    with (root/'docs/RC32_BATCH67_INITIAL_QUEUE.csv').open(encoding='utf-8-sig')as f:
        assert {r['id']for r in csv.DictReader(f)if r['group_ref']=='G34'}==set(ids)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                print('B68 starting',w,flush=True)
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
                def do(k):click('button[data-ph68="'+k+'"]')
                def shot(k,q='#learning'):
                    name=f'preview_B68_{w}_{k}.png'
                    assert name not in results['screens'], f'Duplicate Batch 68 capture {name}'
                    pg.locator(q).screenshot(path=str(out/name),animations='disabled')
                    results['screens'].append(name)
                    if q=='#learning':
                        ck('layout '+k, pg.evaluate("""()=>{const el=$('rc68');return $('learning').scrollWidth<=$('learning').clientWidth+2 && el.scrollWidth<=el.clientWidth+2 &&
                        [...el.querySelectorAll('button')].filter(t=>t.offsetHeight).every(t=>t.getBoundingClientRect().height>=43 && t.scrollWidth<=t.clientWidth+2) &&
                        [...el.querySelectorAll('.pic49 text')].every(t=>{const a=t.getBoundingClientRect(),v=t.ownerSVGElement.getBoundingClientRect();return a.left>=v.left && a.right<=v.right && a.top>=v.top && a.bottom<=v.bottom})}"""))

                original=pg.evaluate("JSON.stringify(Learning10.progress())")


                for term,node,scene in [('อากาศฝั่งถุงลม','alve6',0),('ความหนาเยื่อ','mem6',5),('การแพร่ที่เนื้อเยื่อ','internal6',None)]:
                    pg.locator('#search').fill(term)
                    ck('alias '+term,pg.locator('#organlist [data-organ='+node+']').count()==1)
                    click('#organlist [data-organ='+node+']');click('#detail [data-ab68='+node+']')
                    if scene is not None:
                        ck('shortcut '+node,pg.locator('[data-scene68="'+str(scene)+'"]').count()==1)
                        do('exit')
                ck('tissue shortcut',pg.locator('[data-topic68=r6_055]').count()==1)
                do('tab0')
                for scene,target in enumerate([0,0,1,1,0,2]):
                    do('scene'+str(scene))
                    for phase in [0,1]:
                        do('phase'+str(phase))
                        item=pg.evaluate("""([scene,phase,target])=>{
                         const g=document.querySelector('[data-scene68]'),svg=g.querySelector('svg'),nodes=[...svg.querySelectorAll('g[data-place68]')];
                         const pos=nodes.map(el=>{const t=el.querySelector('rect');return [+t.getAttribute('x'),+t.getAttribute('y')]});
                         const active=svg.querySelector('g[aria-pressed=true]');
                         const text=document.querySelector('#stage68').textContent;
                         const ok=+g.dataset.scene68===scene&&+g.dataset.phase68===phase&&nodes.length===3&&+active.dataset.place68===target&&pos[0][0]<pos[1][0]&&pos[1][0]<pos[2][0]&&pos.every(v=>v[1]===222)&&Number(svg.querySelector('[data-illustration68]').dataset.illustration68)===scene&&
                          nodes.every(n=>n.getAttribute('role')==='button'&&n.getAttribute('tabindex')==='0')&&text.includes(B68.scenes[scene][phase?'effect':'main'])&&text.includes(B68.scenes[scene].route);
                         return {scene,phase,target,pos,ok}
                        }""",[scene,phase,target])
                        results['observations'].append(dict(w=w,**item))
                        ck('state '+str([scene,phase]),item['ok'])
                        layers=pg.locator('[data-scene68] [data-layer68]').evaluate_all("xs=>xs.map(t=>t.dataset.layer68)")
                        wanted='scene'+str(scene)+'p'+str(phase)
                        ck('visible arrows '+str([scene,phase]),pg.locator('[data-scene68] [data-arrow68]').count()==[[2,2,1,1,0,0],[0,0,2,2,0,0]][phase][scene])
                        ck('evolving picture '+str([scene,phase]),wanted in layers)
                        shot('scene'+str(scene)+'p'+str(phase))
                    for j in range(3):
                        sel='g[data-place68="'+str(j)+'"]'
                        click(sel+' rect')
                        ck('select '+str([scene,j]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    for j,key in [(1,'Enter'),(0,'Space')]:
                        sel='g[data-place68="'+str(j)+'"]'
                        pg.locator(sel).press(key);ck('keyboard '+str([scene,key]),pg.locator(sel+'[aria-pressed=true]').count()==1)
                    do('try')
                    ck('launch experiment '+str(scene),pg.locator('[data-model68="'+str([0,1,0,1,2,3][scene])+'"]').count()==1)
                    do('tab0')
                do('tab5')
                def model(m,expected,answer):
                    el=pg.locator('[data-model68]')
                    got=list(map(float,el.get_attribute('data-values68').split('|')))
                    ok=int(el.get_attribute('data-model68'))==m and len(got)==len(expected) and all(abs(a-b)<0.000001 for a,b in zip(got,expected)) and answer in pg.locator('#result68').text_content()
                    ck('model '+str([m]+expected[:2]),ok)
                    results['pairs'].append(dict(w=w,model=m,expected=expected,values=got,ok=ok))
                def layer(k):return pg.locator('[data-layer68='+k+']').count()==1
                def vals():return list(map(float,pg.locator('[data-values68]').get_attribute('data-values68').split('|')))
                def title():return pg.locator('#result68 h3').text_content()
                for m,commands in enumerate(ACTIONS):
                    do('model'+str(m))
                    last={}
                    for i,ks in enumerate(commands):
                        for cmd in ks:
                            if last.get(cmd[:-1])!=cmd:
                                do(cmd);last[cmd[:-1]]=cmd
                        exp=EXPECTED[m][i]
                        key=str([m,i])
                        texts=pg.locator('[data-model68] svg text').all_text_contents()
                        if m<2:
                            side=['ถุงลม','เนื้อเยื่อ'][m]
                            def direction(v):return ['เลือด → '+side,'ไม่มีการแพร่สุทธิ',side+' → เลือด'][v+1]
                            model(m,exp,'O₂ '+direction(exp[-2])+' • CO₂ '+direction(exp[-1]))
                            arrows=pg.locator('[data-model68] [data-arrow68]').evaluate_all('''xs=>xs.map(x=>{const a=x.getAttribute("d").match(/M([0-9]+) [0-9]+ H([0-9]+)/);return [+x.dataset.arrow68,Math.sign(+a[2]-a[1])]})''')
                            ck('direction '+key,arrows==[[j,v] for j,v in enumerate(exp[-2:])if v])
                            ck('pressures '+key,[v for v in texts if v.isdigit()]==list(map(str,exp[1:5])) and texts.count('=')==exp[-2:].count(0))
                        elif m==2:
                            name='PCO₂' if i>=3 else 'PO₂'
                            label=name+' = '+format(exp[-1],'g')+' mmHg'
                            model(m,exp,label)
                            ck('partial '+key,label in texts and str(exp[2])+' mmHg'in texts and str(exp[1])+'%'in texts)
                        else:
                            model(m,exp,'อัตราสุทธิ '+format(exp[-1],'g')+' เท่า')
                            bars=pg.locator('[data-rate68] rect').evaluate_all("xs=>xs.map(x=>+x.getAttribute('width'))")
                            ck('ratio '+key,bars==[131.5]+([exp[-1]*131.5] if exp[-1] else []))
                        if i in [[0,9,13,25],[3,10,18],[0,1,3],[0,4,9]][m]:shot(['lung','tissue','air','rate'][m]+str(i))
                do('model0');do('base');do('challenge')
                def locked():return pg.locator('button[data-ph68=grade]').is_disabled()
                ck('blind',locked() and pg.locator('[data-arrow68]').count()==0 and '→' not in title())
                do('vote02');ck('incomplete',locked());do('vote10');shot('challenge')
                do('grade')
                ck('two correct','ถูก 2 / 2' in pg.locator('#result68').text_content() and pg.locator('[data-arrow68]').count()==2)
                do('again');do('vote02');do('vote11');do('ar2')
                ck('clear votes',locked() and pg.locator('button[data-ph68^=vote][aria-pressed=true]').count()==0)
                do('vote01');do('vote12');do('grade')
                ck('one correct','ถูก 1 / 2' in pg.locator('#result68').text_content() and pg.locator('[data-arrow68]').count()==1)
                do('display');do('base');do('flip')
                ck('only oxygen reversed',vals()==EXPECTED[0][9])
                do('equal');ck('balance',vals()==EXPECTED[0][0] and pg.locator('[data-arrow68]').count()==0)
                do('model3');do('quarter');ck('quarter',vals()==EXPECTED[3][9])
                do('offset');ck('offset',vals()==EXPECTED[3][10])
                for m,key,i in [(0,5,25),(1,6,10),(2,7,0),(3,9,2)]:
                    do('model'+str(m));do('base')
                    ck('reset model '+str(m),vals()==EXPECTED[m][i])
                    do('calcquiz');ck('exercise '+str(m),pg.locator('[data-ph68=q'+str(key)+'][aria-current=step]').count()==1)
                    if m!=3:do('tab5')
                do('tab0');do('scene3');do('practice')
                ck('guided practice',pg.locator('button[data-ph68=case3][aria-pressed=true]').count()==1)
                for i,(key,target,phase) in enumerate([(1,0,1),(0,1,1),(2,2,1),(1,3,1),(0,4,1),(2,5,1)]):
                    do('case'+str(i));ck('question '+str(i),pg.locator('#caseWhy68').count()==0)
                    for j in [x for x in range(3)if x!=key]+[key]:
                        do('guess'+str(j))
                        ok=pg.locator('#caseWhy68').inner_text().startswith('ถูกต้อง' if j==key else 'เฉลย') and pg.locator('[data-ph68^=guess]:disabled').count()==3 and pg.locator('[data-ph68=guess'+str(key)+'].ok49').count()==1
                        results['cases'].append(dict(w=w,case=i,selection=j,key=key,ok=ok))
                        ck('case '+str([i,j]),ok)
                        if j!=key:do('retrycase')
                    if i in [2,5]:shot('case'+str(i))
                    if target>=0:
                        do('reveal')
                        ck('reveal '+str(i),pg.locator('[data-scene68="'+str(target)+'"][data-phase68="'+str(phase)+'"]').count()==1)
                        do('tab2')
                        ck('keep case '+str(i),pg.locator('#caseWhy68').inner_text().startswith('ถูกต้อง'))
                do('tab1');do('edge-r6_055');shot('mechanism')
                do('both');ck('paired experiment',pg.locator('[data-model68="1"]').count()==1)
                do('tab1');do('inspect');ck('tissue',pg.locator('[data-scene68="3"][data-phase68="0"]').count()==1)
                do('tab1');do('go-r6_055')
                ck('tissue map',pg.evaluate("state.view==='exchange6'&&state.edge==='r6_055'"))
                click('#detail [data-ab68=r6_055]')
                ck('tissue detail',pg.locator('[data-topic68=r6_055]').count()==1)
                do('tab3')
                seq=[['อากาศในถุงลม', 'เยื่อแลกเปลี่ยนแก๊ส', 'เลือดฝอยปอด', 'หัวใจซีกซ้าย', 'เลือดฝอยร่างกาย', 'ของเหลวระหว่างเซลล์', 'ภายในเซลล์'], ['ภายในเซลล์', 'ของเหลวระหว่างเซลล์', 'เลือดฝอยร่างกาย', 'หัวใจซีกขวา', 'เลือดฝอยปอด', 'เยื่อแลกเปลี่ยนแก๊ส', 'อากาศในถุงลม'], ['เลือก CO₂', 'อ่านค่าเนื้อเยื่อ 45', 'ลบค่าเลือด 40', 'ได้ +5 mmHg', 'สุทธิจากเนื้อเยื่อสู่เลือด']]
                for idx,order in enumerate(seq):
                    do('path'+str(idx));do('pick'+str(len(order)))
                    ck('distractor '+str(idx),pg.locator('[data-count68="0"]').count()==1 and 'ยังไม่ใช่' in pg.locator('#routeWhy68').inner_text())
                    for j,word in enumerate(order):
                        button=pg.get_by_role('button',name=word,exact=True).and_(pg.locator('#rc68 .pick49 button'))
                        if touch:button.tap()
                        else:button.click()
                        ok=pg.locator('[data-count68="'+str(j+1)+'"]').count()==1 and pg.locator('.taken68').last.inner_text().endswith(word)
                        ck('path '+str([idx,j]),ok)
                        results['paths'].append(dict(w=w,idx=idx,j=j,word=word,ok=ok))
                    ck('order complete '+str(idx),' → '.join(order) in pg.locator('#routeWhy68').inner_text())
                    if idx==2:shot('route')
                    do('redo');ck('redo '+str(idx),pg.locator('[data-count68="0"]').count()==1)
                do('tab4')
                # The experiment shortcut was the last quiz position before leaving the module.
                ck('preserved experiment position',pg.locator('#rc68 [aria-current=step]').get_attribute('data-ph68')=='q9')
                do('q0')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('index '+str(i),pg.locator('#rc68 [aria-current=step]').get_attribute('data-ph68')=='q'+str(i))
                    if i in (0,3,5,6):
                        ck('hidden arrows '+str(i),pg.locator('#rc68 [data-layer68=gas0]').count()==1 and pg.locator('#rc68 [data-arrow68]').count()==0)
                        if i==6:shot('question')
                    wrong=[x for x in range(3)if x!=key]
                    for option in wrong:
                        do('ans'+str(option))
                        assert pg.locator('.ans49:disabled').count()==3 and pg.locator('.ans49.no49').count()==1 and pg.locator('.ans49.ok49').get_attribute('data-ph68')=='ans'+str(key)
                        do('retry')
                    do('ans'+str(key))
                    results['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok='ถูกต้อง'in pg.locator('#why68').inner_text()and pg.locator('.ans49.ok49[aria-pressed=true]').count()==1))
                    do('review')
                    ck('review '+str(i),pg.evaluate("i=>document.querySelector('[data-topic68]').dataset.topic68===B68.quiz[i].id",i))
                    do('tab4')
                    ck('keep '+str(i),pg.locator('.ans49.ok49[aria-pressed=true]').count()==1)
                ck('score','ถูก 10 ข้อ' in pg.locator('#tally68').inner_text());shot('quiz')
                do('reset');ck('reset','0 / 10' in pg.locator('#tally68').inner_text())
                do('exit');ck('explore',pg.evaluate("state.id==='partial6'&&state.view==='exchange6'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('saved exam intact',pg.evaluate("JSON.stringify(Learning10.progress())")==original and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                results['links']+=pg.evaluate("""([w,ids])=>Object.entries(ids).map(([id,[a,b]])=>{
                  select(a);showEdge(id);const l=B68.links[id],box=$('detail').querySelector('.guide68');
                  return {id,w,a,b,ok:E[id].a===a&&E[id].b===b&&box.textContent.includes(l.note)&&box.querySelector('button').dataset.ab68===id&&
                    l.refs.every(k=>[...box.querySelectorAll('a')].some(t=>t.getAttribute('href')===B68.refs[k].url))&&rc32Semantic(E[id]).key===l.tag};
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
                         const marker=p.getAttribute('marker-end'),tag=B68.links[id].tag;
                         return {w,v,id,a,b,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),marker,fwd,rev,crosses,ok:!!pt&&fwd<rev&&!crosses&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===tag&&
                           rc32Semantic(E[id]).arrow===true&&marker===(['r6_051','r6_053'].includes(id)?'url(#arrRed5)':['r6_050','r6_052'].includes(id)?'url(#arrBlue5)':'url(#arr)')&&
                           !!document.getElementById(marker.slice(5,-1))&&p.hasAttribute('stroke-dasharray')===(['r6_054','r6_055'].includes(id))};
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
                f'preview_B68_{w}_{label}.png' in screens
                for w,_,_ in VIEWS for label in ('lung25','tissue10','air3','rate9','challenge','question','atlas_exchange6'))
            # Direct opening with the network disabled, without injecting the exam fixture.
            local=b.new_page(viewport=dict(width=1280,height=800))
            local.on('pageerror',lambda e:results['errors'].append(str(e)))
            local.context.set_offline(True)
            local.set_default_timeout(8000)
            local.goto((root/'index.html').resolve().as_uri(),wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph68=launch]').click()


            def offline(k):local.locator('button[data-ph68="'+k+'"]').click()
            offline('scene4');offline('phase1')
            results['checks']['file offline scene']='0.304 mmHg' in local.locator('#stage68').text_content()
            offline('try')
            results['checks']['file offline gas']='0.304 mmHg' in local.locator('#result68').text_content()
            offline('model0');offline('challenge');offline('vote02');offline('vote10');offline('grade')
            results['checks']['file offline votes']='ถูก 2 / 2' in local.locator('#result68').text_content()
            offline('model1');offline('equal')
            results['checks']['file offline tissue']=local.locator('#result68 h3').text_content().count('ไม่มีการแพร่สุทธิ')==2
            offline('model3');offline('quarter')
            results['checks']['file offline rate']='0.25 เท่า' in local.locator('#result68 h3').text_content()
            offline('tab2');offline('case4');offline('guess0')
            results['checks']['file offline prediction']='ถูกต้อง' in local.locator('#caseWhy68').text_content()
            local.reload(wait_until='domcontentloaded')
            local.locator('#startupNotice').wait_for(state='hidden')
            local.locator('[data-mode10=exam]').click()
            local.locator('button[data-ph68=launch]').click()
            local.locator('button[data-ph68=tab2]').click()
            local.locator('button[data-ph68=case4]').click()
            results['checks']['file offline reload']=local.locator('#caseWhy68').count()==0 and local.locator('button[data-ph68=guess0]:enabled').count()==1
            local.close()
        finally:
            dump();b.close()
    groups=['links','svg','quiz','cases','observations','paths','pairs']
    bad=[k for k,v in results['checks'].items()if not v]+[i for g in groups for i in results[g]if not i['ok']or not i.get('activated',True)]
    print('BATCH68',len(results['checks']),len(results['screens']),bad[:8],results['errors'],flush=True)
    assert not bad and not results['errors']
    assert [len(results[k])for k in groups]==[18,18,30,54,36,57,270]
