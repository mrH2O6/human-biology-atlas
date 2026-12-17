"""Production document: applied biology cases, legacy draft isolation, offline views."""
import json,csv
from playwright.sync_api import sync_playwright

KEYS='100 110 101 011 101 010 100 011 010 101 110 001 100 110 010'.split()
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
def verify(root,html,shim):
    base=root/'qa'
    log=dict(errors=[],checks={},lessons=[],diagrams=[],bank=[],notes=[],screens=[])
    def dump():
        (base/'RC32_BATCH45_RESULTS.json').write_text(json.dumps(log,ensure_ascii=False,indent=1))
    with (root/'docs/RC32_BATCH44_CONNECTIONS.csv').open(encoding='utf-8-sig') as f:
        ids=[r['id']for r in csv.DictReader(f) if r['status']=='PENDING']
    with (root/'docs/RC32_BATCH44_CONTENT_CHECKLIST.csv').open(encoding='utf-8-sig') as f:
        goals=sorted(r['outcome']for r in csv.DictReader(f) if r['coverage']!='MAPPED')
    assert len(ids)==37 and len(goals)==15
    with sync_playwright() as pw:
        browser=pw.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                p=browser.new_page(viewport={'width':w,'height':h},has_touch=touch)
                p.set_default_timeout(6000)
                p.on('pageerror',lambda e:log['errors'].append(str(e)))
                p.set_content(html.replace('<head>','<head>'+shim,1),wait_until='domcontentloaded')
                p.locator('#startupNotice').wait_for(state='hidden')
                p.context.set_offline(True)
                initial=p.evaluate('JSON.stringify(Learning10.progress())')
                def check(k,v):log['checks'][str(w)+' '+k]=bool(v)
                def hit(sel):
                    el=p.locator(sel)
                    if touch:el.tap()
                    else:el.click()
                def shot(tag,sel='#learning'):
                    path='preview_B45_'+str(w)+'_'+tag+'.png'
                    p.locator(sel).screenshot(path=str(base/path),animations='disabled')
                    log['screens'].append(path)
                check('goals',p.evaluate('B45.units.map(x=>x.goal).sort()')==goals)
                check('refs',p.evaluate('Object.values(B45.refs).every(x=>new URL(x).protocol==="https:")'))
                log['notes']+=p.evaluate("""([ids,w])=>ids.map(id=>{
                    showEdge(id);const el=document.querySelector('.detail45'),n=B45.notes[id];
                    if(!el||!n)return {id,w,ok:false};
                    el.open=true;
                    return {id,w,ok:el.textContent.includes(n.note)&&el.querySelectorAll('a').length===n.refs.length&&el.scrollWidth<=el.clientWidth+2};
                })""",[ids,w])
                p.locator('#search').fill('สไปโรแกรม')
                hit('#organlist [data-organ=spi6]')
                hit('#detail [data-focus45=L02]')
                check('from node',p.locator('#topic45').count()==1 and 'VC' in p.locator('#topic45').text_content())
                hit('#unit45 .head44 [data-lesson45=menu]')
                check('menu',p.locator('.lanes45 button').count()==15)
                if w==1440:shot('menu')
                for pos,key in enumerate(KEYS):
                    uid='L%02d'%(pos+1)
                    print('B45 CASE',w,uid,flush=True)
                    hit('.lanes45 [data-lesson45='+uid+']')
                    check(uid+' guard',p.locator('#grade45').is_disabled())
                    if w==1440 or pos in [1,3,7,10,12]:shot(uid)
                    shape=p.evaluate("""([id,w])=>{
                        const q=B45.units.find(x=>x.id===id),box=$('unit45'),g=box.querySelector('.chart44');
                        const choice=Array.from(box.querySelectorAll('.cho44'));
                        let ok=box.innerText.includes(q.name)&&box.textContent.includes(q.prompt)&&
                        $('learning').scrollWidth<=$('learning').clientWidth+2&&choice.length===6&&
                        choice.every(x=>x.getBoundingClientRect().height>=43)&&
                        q.parts.every((r,i)=>$('ask45-'+i).textContent.includes(r.text))&&
                        q.nodes.every(x=>!!box.querySelector('[data-open-node="'+x+'"]'))&&
                        q.refs.every(k=>Array.from(box.querySelectorAll('a')).some(x=>x.getAttribute('href')===B45.refs[k]));
                        if(q.chart){
                            const lines=Array.from(g.querySelectorAll('polyline')),mx=Math.ceil(Math.max(...q.chart.series.flat())/4)*4;
                            ok=ok&&lines.length===q.chart.series.length&&lines.every((l,i)=>l.points.numberOfItems===q.chart.xs.length&&
                            q.chart.series[i].every((v,j)=>Math.abs((239-l.points.getItem(j).y)*mx/(239-(lines.length===2?72:44))-v)<.02&&Math.abs(l.points.getItem(j).x-(48+340*j/(l.points.numberOfItems-1)))<.02));
                        }else ok=ok&&!g&&q.table.every(row=>row.every(s=>box.querySelector('table').textContent.includes(s)));
                        return {id,w,ok:!!ok,chart:!!g};
                    }""",[uid,w])
                    tabs=p.locator('[data-scene45]').count()
                    if tabs:
                        check(uid+' scenes',tabs==(2 if uid=='L06'else 3))
                        for k in range(tabs):
                            hit(f'[data-scene45="{k}"]')
                            good=p.evaluate("""i=>{
                              const svg=$('drawing45').querySelector('svg');
                              return $('drawing45').querySelector('[aria-pressed=true]').dataset.scene45===String(i)&&
                               Array.from(svg.querySelectorAll('text')).every(t=>{const r=t.getBBox();return r.x>=0&&r.x+r.width<=416});
                            }""",k)
                            log['diagrams'].append(dict(id=uid,w=w,step=k,ok=good))
                            if w==1440:shot(uid+'_'+str(k),'#drawing45')
                    if uid=='L04':
                        for end,expect in [('End','388'),('Home','98')]:
                            p.locator('#dist45').press(end)
                            check('spot '+end,p.locator('#spot45').get_attribute('cx')==expect)
                    if uid=='L08':
                        for j in range(28):
                            p.select_option('#horm45',str(j))
                            log['bank'].append(p.evaluate("""([i,w])=>{
                             const h=B45.hormones[i],el=$('bank45');
                             return {w,i,node:h.node,ok:!!N[h.node]&&el.textContent.includes(h.source)&&el.textContent.includes(h.effect)&&
                             el.querySelector('button').dataset.openNode===h.node&&el.querySelectorAll('a').length===new Set(h.refs.map(k=>B45.refs[k])).size&&el.scrollWidth<=el.clientWidth+2};
                            }""",[j,w]))
                        if w==1440:shot('bank','#bank45')
                    flips=0 if w==1440 else (1 if w==1024 else 2+pos%2)
                    for j,b in enumerate(key):
                        hit(f'[data-answer45="{j}"][data-bit45="{int(b)^(j<flips)}"]')
                        if j==0 and pos==0:
                            hit('#unit45 .head44 [data-lesson45=menu]');hit('.lanes45 [data-lesson45=L01]')
                            check('resume',p.locator('#unit45 .cho44[aria-pressed=true]').count()==1)
                    hit('#grade45')
                    score=['3.2','1.6','0','0'][flips]
                    shape['feedback']=p.locator('#unit45 .ok44').count()==3-flips and p.locator('#unit45 .no44').count()==flips and p.locator('#unit45 .cho44:disabled').count()==6 and score+' / 3.2' in p.locator('#result45').text_content()
                    log['lessons'].append(shape)
                    if pos==0:shot('feedback')
                    hit('#unit45 .head44 [data-lesson45=menu]')
                    dump()
                check('completed',p.locator('.graded45').count()==15)
                hit('.lanes45 [data-lesson45=L01]')
                hit('[data-lesson45=retry]')
                check('reset',p.locator('#grade45').is_disabled() and p.locator('.cho44[aria-pressed=true]').count()==0)
                hit('#unit45 .head44 [data-lesson45=menu]');hit('[data-lesson45=exit]')
                check('draft unchanged',p.locator('[data-action10=resumeExam]').count()==1 and initial==p.evaluate('JSON.stringify(Learning10.progress())'))
                p.close()
        finally:
            browser.close()
            dump()
    bad=[k for k,v in log['checks'].items() if not v]+[x for k in ['lessons','diagrams','bank','notes']for x in log[k]if not x['ok'] or not x.get('feedback',True)]
    print('BATCH45',len(log['checks']),len(log['screens']),bad,log['errors'],flush=True)
    assert not bad and not log['errors']
    assert [len(log[k])for k in ['lessons','diagrams','bank','notes']]==[45,60,84,111]
