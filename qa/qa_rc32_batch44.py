"""Isolated production DOM checks for the Batch 44 learning panels and drills."""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright

KEYS='100 011 101 110 001 010 101 110 010 011 101 001 110 101 010'.split()
PATHS=['s10','e36','r4_006','dg7_112','i8_027']

def verify(root,html,shim):
    out=root/'qa'
    ledger=json.loads((root/'docs/RC32_BATCH43_FOLLOWUP.json').read_text())
    links=[r for r in ledger['connections'] if r['final']=='PENDING']
    data=dict(errors=[],checks={},screens=[],links=[],tests=[],lessons=[],notes=[])
    checks=data['checks']
    def dump():
        (out/'RC32_BATCH44_RESULTS.json').write_text(json.dumps(data,ensure_ascii=False,indent=1))
    with sync_playwright() as pw:
        browser=pw.chromium.launch(args=['--no-sandbox'])
        try:
            for width,height,touch in [(1440,960,False),(1024,768,True),(820,1180,True)]:
                p=browser.new_page(viewport={'width':width,'height':height},has_touch=touch)
                p.on('pageerror',lambda e:data['errors'].append(str(e)))
                p.set_default_timeout(6000)
                p.set_content(html.replace('<head>','<head>'+shim,1),wait_until='domcontentloaded')
                p.locator('#startupNotice').wait_for(state='hidden')
                p.context.set_offline(True)
                initial=p.evaluate("JSON.stringify(Learning10.progress())")
                def shot(tag,sel):
                    path=f'preview_B44_{width}_{tag}.png'
                    p.locator(sel).screenshot(path=str(out/path),animations='disabled')
                    data['screens'].append(path)
                def click(sel):
                    loc=p.locator(sel)
                    if touch:loc.tap()
                    else:loc.click()
                def ck(k,v):checks[f'{width} {k}']=bool(v)
                p.locator('#search').fill('เอนดอร์ฟิน')
                click('#organlist [data-organ="ant"]')
                ck('search TH',p.locator('.study44').count()==1 and 'POMC' in p.locator('.study44').text_content())
                p.locator('#search').fill('Endorphin')
                ck('search EN',p.locator('#organlist [data-organ=ant]').count()==1)
                if width==1440:
                    click('.study44 summary')
                    shot('endorphin','.study44')
                p.locator('#search').fill('__batch44_no_match__')
                data['lessons']+=p.evaluate("""w=>Object.entries(B44.lessons).map(([id,L])=>{
                    select(id);const el=document.querySelector('#detail .study44');
                    return {id,w,ok:!!el&&el.textContent.includes(L.core)&&el.textContent.includes(L.extra)&&
                    !!el.querySelector('a[href^="https://"]')&&el.scrollWidth<=el.clientWidth+2};
                })""",width)
                data['notes']+=p.evaluate("""w=>Object.keys(B44.annotations).map(id=>{
                    showEdge(id);const el=document.querySelector('.edgebox .study44');
                    return {id,w,ok:!!el&&el.textContent.includes(B44.annotations[id])};
                })""",width)
                click('[data-mode10=connection]')
                ck('directory',p.locator('#directory44 option').count()==53)
                p.select_option('#directory44','s10')
                click('[data-lab44=bridge]')
                ck('bridge opened',p.evaluate("state.edge==='s10'"))
                click('[data-bridge44=s10] [data-organ=thalamus]')
                ck('target navigation',p.evaluate("state.id==='thalamus' && !state.edge"))
                click('#back')
                ck('back',p.evaluate("state.edge==='s10'"))
                click('#toggleEdges')
                ck('hide',p.locator('.flow44').count()==0)
                click('#toggleEdges')
                ck('restore',p.locator('.flow44').count()==1)
                data['links']+=p.evaluate("""([w,links])=>links.map(r=>{
                    showEdge(r.id);
                    const el=document.querySelector('.flow44'),sem=rc32Semantic(E[r.id]);
                    if(!el)return {id:r.id,w,ok:false};
                    const btns=[...el.querySelectorAll('button')],mid=el.querySelector('.mid44'),arcs=[...el.querySelectorAll('svg')];
                    const good=btns.map(x=>x.dataset.organ).join('/')===r.a+'/'+r.b&&el.dataset.bridge44===r.id&&
                        el.dataset.relation44===sem.key&&arcs.length===2&&arcs.every(x=>x.children.length===(r.id==='i8_027'?1:2))&&
                        [...btns,mid,el].every(x=>x.scrollWidth<=x.clientWidth+2)&&
                        btns[0].getBoundingClientRect().bottom<mid.getBoundingClientRect().top&&
                        mid.getBoundingClientRect().bottom<btns[1].getBoundingClientRect().top&&
                        btns.every(x=>x.getBoundingClientRect().height>=43);
                    return {id:r.id,w,ok:good,a:r.a,b:r.b,relation:sem.key,arrow:sem.arrow,bridge:mid.textContent};
                })""",[width,links])
                for eid in (list(r['id'] for r in links) if width==1440 else PATHS):
                    p.evaluate("id=>{showEdge(id);$('detail').scrollTop=0}",eid)
                    shot(eid,'.flow44')
                click('[data-mode10=exam]')
                ck('timed draft intact',p.locator('[data-action10=resumeExam]').count()==1)
                if width==1440:shot('start','#learning')
                for k in range(3):
                    click(f'[data-set44="{k}"]')
                    ck(f'block early {k}',p.locator('[data-lab44=submit]').is_disabled())
                    for j in range(5):
                        ix=5*k+j
                        if j:click(f'.run44 [data-step44="{j}"]')
                        key=KEYS[ix]
                        qid='C%02d'%(ix+1)
                        if width==1440 or ix in [1,3,5,11]:
                            shot(qid,'#lab44' if width==1440 else '#learning')
                        shape=p.evaluate("""ix=>{
                            const q=B44.quiz[ix], el=$('lab44'),g=el.querySelector('.chart44');
                            const text=[...el.querySelectorAll('.part44 [id]')].map(x=>x.textContent);
                            let ok=document.querySelector('#learning').scrollWidth<=$('learning').clientWidth+2&&
                            q.parts.every((t,i)=>text[i]?.includes(t.text)) &&
                            [...el.querySelectorAll('.matrix44 tr')].length>1 &&
                            (!!q.chart===!!g);
                            if(g){
                                const lines=[...g.querySelectorAll('polyline')];
                                const max=Math.ceil(Math.max(...q.chart.series.flat())/4)*4;
                                ok=ok&&lines.length===q.chart.series.length&&lines.every((l,k)=>{
                                    const nums=q.chart.series[k];
                                    return nums.length===l.points.numberOfItems&&nums.every((n,j)=>{
                                        const pt=l.points.getItem(j);
                                        return Math.abs((239-pt.y)*max/(239-(lines.length===2?72:44))-n)<.01 &&
                                        Math.abs(pt.x-(48+340*j/(nums.length-1)))<.01;
                                    });
                                })&&[...g.querySelectorAll('text')].every(t=>t.getBBox().x>=0&&t.getBBox().x+t.getBBox().width<=418);
                            }
                            return {id:q.id,ok:!!ok,chart:!!g};
                        }""",ix)
                        flips=0 if width==1440 else (1 if width==1024 else (2 if j%2==0 else 3))
                        for n,d in enumerate(key):
                            click(f'[data-select44="{n}"][data-yes44="{int(d)^(n<flips)}"]')
                        if j==0:
                            click('.head44 [data-lab44=exit]');click('[data-lab44=resume]')
                            ck(f'resume {k}',p.locator('#lab44 [aria-pressed=true]').count()==3)
                        data['tests'].append(dict(shape,width=width,expected=qid,flips=flips))
                    click('[data-lab44=submit]')
                    expected={1440:'16.0',1024:'8.0',820:'0.0'}[width]
                    ck(f'score {k}',expected+' / 16' in p.locator('.score44').text_content())
                    if k==0:shot('score','#learning')
                    for j in range(5):
                        click(f'.run44 [data-step44="{j}"]')
                        rec=data['tests'][-5+j]
                        rec['feedback']=p.locator('.ok44').count()==3-rec['flips'] and p.locator('.no44').count()==rec['flips'] and p.locator('[data-select44]:disabled').count()==6
                    click('.head44 [data-lab44=exit]')
                ck('unchanged learning state',initial==p.evaluate('JSON.stringify(Learning10.progress())'))
                p.close()
                dump()
        finally:
            browser.close()
            dump()
    failures=[k for k,v in checks.items() if not v]+[r['id'] for key in ['links','lessons','notes','tests'] for r in data[key] if not r['ok'] or (key=='tests' and (not r['feedback'] or r['id']!=r['expected']))]
    print('BATCH44',len(data['links']),len(data['tests']),len(checks),'failures',failures,'errors',data['errors'],flush=True)
    assert not failures and not data['errors']
    assert [len(data[k]) for k in ['links','lessons','notes','tests']]==[159,30,18,45]
