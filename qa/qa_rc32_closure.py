from pathlib import Path
import json
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parent.parent
h=(R/'index.html').read_text()
checks={}
sims=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1180,'height':820})
    errors=[]
    pg.on('pageerror',lambda e:errors.append(str(e)))
    pg.set_content(h,wait_until='domcontentloaded')
    pg.locator('#startupNotice').wait_for(state='hidden',timeout=20000)
    pg.evaluate("()=>changeView('synapse')")
    pg.locator('#atlas').screenshot(path=str(R/'qa/preview_rc32_synapse.png'))
    for id in ['n12','n13']:
        e=pg.locator('#edges [data-edge='+id+']')
        e.focus()
        e.press('Enter')
        checks[id]=pg.evaluate("(id)=>state.edge===id&&document.querySelector('.rc32-semantic').dataset.semantic==='CAUSAL'&&!document.querySelector('.rc32-view-note')",id)
    pg.evaluate("()=>{changeView('eye');showEdge('s10')}")
    checks['cross view notice']=pg.locator('.rc32-view-note').inner_text()=='ความสัมพันธ์นี้แสดงในรายละเอียด ไม่ใช่เส้นกายวิภาคในมุมมองนี้'
    pg.locator('#toggleEdges').click()
    checks['arrows off notice']=pg.locator('.rc32-view-note').inner_text()=='ปิดการแสดงลูกศรอยู่'
    pg.locator('[data-mode10=simulation]').click()
    for i in range(12):
        pg.locator('#simIndex').select_option(str(i))
        result=pg.evaluate("""i=>{let s=Learning10.simulations[i],vs=Object.fromEntries(s.controls.map(c=>[c[0],c[5]])),defaults=s.calc(vs),lo=s.calc(Object.fromEntries(s.controls.map(c=>[c[0],c[2]]))),hi=s.calc(Object.fromEntries(s.controls.map(c=>[c[0],c[3]])));return {title:s.title,defaults:defaults.metrics,low:lo.metrics,high:hi.metrics,finite:![defaults,lo,hi].some(r=>JSON.stringify(r).match(/NaN|Infinity|undefined/)),note:defaults.note}}""",i)
        sims.append(result)
        checks['simulation finite '+result['title']]=result['finite']
        pg.locator('#simOutput').screenshot(path=str(R/('qa/preview_rc32_sim_%02d.png'%i)))
    pg.locator('#simIndex').select_option('9')
    pg.locator('[data-sim=repeat]').fill('0')
    checks['immune primary note']=pg.locator('#simOutput .subtle').inner_text().endswith('ได้รับ antigen ที่วัน 0 เท่านั้น')
    pg.locator('[data-sim=repeat]').fill('1')
    checks['immune repeat note']=pg.locator('#simOutput .subtle').inner_text().endswith('ได้รับ antigen เดิมที่วัน 0 และ 30')
    pg.locator('#simIndex').select_option('5')
    checks['breathing open airway caveat']='ทางเดินหายใจเปิด' in pg.locator('#simOutput .subtle').inner_text()
    rounding=pg.evaluate("""()=>{const s=Learning10.simulations[4],fail=[];let count=0;for(let hr=40;hr<=190;hr++)for(let sv=30;sv<=140;sv++){const n=hr*sv, cents=Math.floor((n+5)/10),expected=Math.floor(cents/100)+'.'+String(cents%100).padStart(2,'0')+' L/min',actual=s.calc({hr,sv}).metrics[0][1];count++;if(actual!==expected)fail.push({hr,sv,actual,expected});}return {count,fail}}""")
    checks['Cardiac output exact decimal rounding all 16761 slider pairs']=rounding['count']==16761 and not rounding['fail']
    print('CO DECIMAL GRID',rounding['count'],'FAIL',len(rounding['fail']),flush=True)
    pg.locator('#simIndex').select_option('6')
    lung_legend=[]
    for state in [{'tv':.2,'irv':1,'erv':.3,'rv':.5},{'tv':.5,'irv':3,'erv':1.1,'rv':1.2},{'tv':1,'irv':4,'erv':2,'rv':2.5}]:
        for key,val in state.items(): pg.locator('[data-sim='+key+']').fill(str(val))
        boxes=pg.locator('#simOutput .volume-legend').evaluate_all("es=>es.map(e=>{let b=e.getBBox();return {text:e.textContent,x:b.x,y:b.y,w:b.width,h:b.height}})")
        ok=len(boxes)==4 and all(a['y']+a['h']<b['y'] for a,b in zip(boxes,boxes[1:])) and all(a['x']+a['w']<340 for a in boxes)
        lung_legend.append({'state':state,'boxes':boxes,'pass':ok})
    checks['Lung volume legend nonoverlap and bounds at low/default/high']=all(x['pass'] for x in lung_legend)
    lung_grid=pg.evaluate("""()=>{const s=Learning10.simulations[6];let count=0,fail=0;for(let a=2;a<=10;a++)for(let b=10;b<=40;b++)for(let c=3;c<=20;c++)for(let d=5;d<=25;d++){let m=s.calc({tv:a/10,irv:b/10,erv:c/10,rv:d/10}).metrics,e=[a+b+c,a+b+c+d,c+d,a+b].map(x=>(x/10).toFixed(1)+' L');count++;if(m.some((v,i)=>v[1]!==e[i]))fail++;}return {count,fail}}""")
    checks['Lung volume exact independent capacity grid']=lung_grid['count']==105462 and lung_grid['fail']==0
    print('LUNG GRID',lung_grid,flush=True)
    pg.locator('#simIndex').select_option('5')
    breath_states=[]
    for phase in range(4):
        pg.locator('[data-sim=phase]').fill(str(phase))
        state=pg.evaluate("""i=>{const m=Learning10.simulations[5].calc({phase:i});const g=document.querySelector('#simOutput svg');return {phase:i,metrics:m.metrics,rendered:document.querySelector('#simOutput').innerText,flow:g.dataset.airflow,ry:+g.querySelector('.breath-lung').getAttribute('ry'),arrow:g.querySelectorAll('.breath-flow').length,diaphragm:g.querySelector('.breath-diaphragm').getAttribute('d')}}""",phase)
        breath_states.append(state)
        pg.locator('#simOutput svg').screenshot(path=str(R/('qa/preview_rc32_breath_%d.png'%phase)))
    checks['Breathing four states pressure and airflow']=[x['metrics'][1][1] for x in breath_states]==['สูงกว่า','เท่ากัน','ต่ำกว่า','เท่ากัน'] and [x['flow'] for x in breath_states]==['out','none','in','none'] and [x['arrow'] for x in breath_states]==[1,0,1,0]
    checks['Breathing endpoints different volume and diaphragm']=breath_states[1]['ry']<breath_states[3]['ry'] and breath_states[1]['diaphragm']!=breath_states[3]['diaphragm'] and all(all(v in x['rendered'] for _,v in x['metrics']) for x in breath_states)
    oxygen_grid=pg.evaluate("""()=>{let s=Learning10.simulations[7],n=0,fail=0,prev=[-1,-1,-1];for(let p=0;p<=100;p++){let vals=[];for(let k=0;k<3;k++){let m=parseFloat(s.calc({po:p,shift:k}).metrics[0][1]);let expected=p===0?0:100/(1+([20,26.6,34][k]/p)**2.7);if(Math.abs(m-expected)>.05000001||m<prev[k])fail++;prev[k]=m;vals.push(m);n++}if(!(vals[0]>=vals[1]&&vals[1]>=vals[2]))fail++}return {n,fail}}""")
    checks['Oxygen curve grid and affinity order 303 states']=oxygen_grid=={'n':303,'fail':0}
    muscle_grid=pg.evaluate("""()=>{let s=Learning10.simulations[11],n=0,fail=0;for(let c=0;c<=100;c++){let a=s.calc({c}).metrics.map(x=>parseFloat(x[1]));let length=2800-8*c,expected=[length/1000,1.4,(length-1400)/1000,(length-1900)/1000];if(a.some((v,i)=>Math.abs(v-expected[i])>.005000001))fail++;n++}return {n,fail}}""")
    checks['Muscle sarcomere geometry grid 101 states']=muscle_grid=={'n':101,'fail':0}
    pg.locator('#simIndex').select_option('10')
    cycle_states=[]
    for day in range(1,29):
        pg.locator('[data-sim=day]').fill(str(day))
        state=pg.evaluate("""d=>{const svg=document.querySelector('#simOutput svg'),curves=[...svg.querySelectorAll('polyline')].map(e=>e.getAttribute('points').split(' ').map(p=>p.split(',').map(Number)));return {day:d,values:curves.map(c=>(245-c[(d-1)*10][1])/2.1),cursor:[...svg.querySelectorAll('path')].at(-1).getAttribute('d'),text:document.querySelector('#simOutput').innerText}}""",day)
        cycle_states.append(state)
        if day in [1,14,21,24,28]: pg.locator('#simOutput').screenshot(path=str(R/('qa/preview_rc32_cycle_%d.png'%day)))
    checks['Cycle cursor 28 days and late luteal FSH rebound']=all(abs(float(x['cursor'].split()[0][1:])-(55+(x['day']-1)/27*480))<1e-6 for x in cycle_states) and all(cycle_states[i]['values'][1]<cycle_states[i+1]['values'][1] for i in range(23,27)) and cycle_states[27]['values'][3]<cycle_states[20]['values'][3] and abs(cycle_states[0]['values'][1]-cycle_states[27]['values'][1])<3
    import math
    enzyme_values=pg.evaluate("""()=>{let s=Learning10.simulations[8],a=[];for(let e=0;e<3;e++)for(let ph=10;ph<=120;ph++)for(let t=0;t<=70;t++)a.push(parseInt(s.calc({enzyme:e,ph:ph/10,temp:t}).metrics[1][1]));return a}""")
    expected_enzyme=[math.floor(100*math.exp(-((ph/10-[2,7,8][e])**2)/5-((t-37)**2)/(100 if t>37 else 450))+.5) for e in range(3) for ph in range(10,121) for t in range(71)]
    enzyme_grid={'count':len(enzyme_values),'mismatch':sum(a!=b for a,b in zip(enzyme_values,expected_enzyme)),'bounded':all(0<=a<=100 for a in enzyme_values)}
    checks['Enzyme independent numerical grid']=enzyme_grid=={'count':23643,'mismatch':0,'bounded':True}
    pg.locator('#simIndex').select_option('8')
    enzyme_ui=[]
    for e in range(3):
        for ph,t in [(1,0),([2,7,8][e],37),(12,70)]:
            for key,val in [('enzyme',e),('ph',ph),('temp',t)]: pg.locator('[data-sim='+key+']').fill(str(val))
            item=pg.evaluate("""()=>({text:document.querySelector('#simOutput').innerText,point:document.querySelector('#simOutput svg circle')?.getAttribute('cy'),curve:document.querySelector('#simOutput svg polyline')?.getAttribute('points')})""")
            score=expected_enzyme[(e*111+round(ph*10)-10)*71+t]
            enzyme_ui.append({'enzyme':e,'ph':ph,'temp':t,'pass':f'{score}%' in item['text'] and item['point'] is not None and item['curve'] is not None})
            pg.locator('#simOutput').screenshot(path=str(R/('qa/preview_rc32_enzyme_%d_%d_%d.png'%(e,ph,t))))
    checks['Enzyme representative UI and limitations']=all(x['pass'] for x in enzyme_ui) and 'ไม่ใช่อัตราปฏิกิริยาที่วัดจริง' in item['text']
    pg.locator('[data-mode10=explore]').click()
    pg.evaluate("()=>{changeView('synapse');if(!arrows)$('toggleEdges').click();showEdge('n9')}")
    pg.locator('#atlas').wait_for(state='visible',timeout=10000)
    n9=pg.evaluate("""()=>({edge:E.n9,detail:document.querySelector('.edgebox').innerText,semantic:document.querySelector('.rc32-semantic').dataset.semantic,path:document.querySelector('[data-edge=n9] .edgevisible')?.getAttribute('d')})""")
    checks['n9 causal wording and visible route']=n9['edge']['label']=='กระตุ้น vesicle fusion' and 'cytosol' in n9['detail'] and 'ไม่ใช่ Ca²⁺ ไหลเข้า vesicle' in n9['detail'] and n9['semantic']=='CAUSAL' and bool(n9['path'])
    pg.locator('#atlas').screenshot(path=str(R/'qa/preview_rc32_n9_fixed.png'))
    pg.evaluate("()=>{changeView('neuron');go({...state,id:'soma'});if(!arrows)$('toggleEdges').click();showEdge('n6')}")
    ais=pg.evaluate("""()=>{let p=document.querySelector('[data-edge=n6] .edgevisible');return {label:document.querySelector('.ais-label')?.textContent,segment:document.querySelector('.ais-highlight')?.getAttribute('d'),path:p?.getAttribute('d'),marker:p?.getAttribute('marker-end'),semantic:document.querySelector('.rc32-semantic')?.dataset.semantic,detail:document.querySelector('.edgebox')?.innerText,anchors:[anchors.soma,anchors.axon]}}""")
    checks['n6 initial segment visible and causal']=ais['label']=='Initial segment' and ais['segment']=='M250 264 V288' and ais['path']=='M250 222 Q220 241.5 250 261' and ais['marker']=='url(#arr)' and ais['semantic']=='CAUSAL' and 'threshold' in ais['detail']
    pg.locator('#atlas').screenshot(path=str(R/'qa/preview_rc32_n6_initial_segment.png'))
    pg.evaluate("()=>{changeView('eye');go({...state,id:'cornea'});if(!arrows)$('toggleEdges').click();showEdge('s1')}")
    optical=pg.evaluate("""()=>{const p=document.querySelector('[data-edge=s1] .edgevisible');let a=p?.getPointAtLength(63);return {path:p?.getAttribute('d'),marker:p?.getAttribute('marker-end'),semantic:document.querySelector('.rc32-semantic')?.dataset.semantic,detail:document.querySelector('.edgebox')?.innerText,anchors:[anchors.cornea,anchors.pupil,anchors.lens],point:[a?.x,a?.y]}}""")
    checks['s1 axial optical path through pupil']=optical['path']=='M90 320 H185' and optical['marker']=='url(#arr)' and optical['semantic']=='OPTICAL' and optical['point']==optical['anchors'][1] and 'รูม่านตา' in optical['detail']
    pg.locator('#atlas').screenshot(path=str(R/'qa/preview_rc32_s1_optical.png'))
    skin_routes={}
    for eid,source,wanted in [('s35','merkel','M308 196 L285 225 V505 Q285 540 250 540 H150 V565'),('s36','ruffini','M340 369 L380 395 V510 Q380 548 345 548 H185 V565')]:
        pg.evaluate("([id,source])=>{changeView('skin');go({...state,id:source});if(!arrows)$('toggleEdges').click();showEdge(id)}",[eid,source])
        info=pg.evaluate("""([id,source])=>{const p=document.querySelector('[data-edge='+id+'] .edgevisible');if(!p)return null;const n=p.getTotalLength();let clearance=Infinity;for(let i=0;i<=400;i++){const q=p.getPointAtLength(n*i/400);clearance=Math.min(clearance,Math.hypot(Math.max(174-q.x,0,q.x-236),Math.max(407-q.y,0,q.y-515)));}const a=p.getPointAtLength(0),b=p.getPointAtLength(n),s=anchors[source],t=anchors.sensory;return {path:p.getAttribute('d'),marker:p.getAttribute('marker-end'),semantic:document.querySelector('.rc32-semantic')?.dataset.semantic,source:E[id].a,target:E[id].b,clearance,forward:Math.hypot(a.x-s[0],a.y-s[1])+Math.hypot(b.x-t[0],b.y-t[1]),reverse:Math.hypot(b.x-s[0],b.y-s[1])+Math.hypot(a.x-t[0],a.y-t[1])}}""",[eid,source])
        # Use actual rendered geometry as well as the frozen reference box.
        geometry=pg.evaluate("""id=>{
            const p=document.querySelector('[data-edge='+id+'] .edgevisible');
            const parts=[...document.querySelectorAll('[data-hit="pacinian"] ellipse, [data-hit="pacinian"] path:not(.leader)')];
            const boxes=parts.map(el=>el.getBBox());
            const n=p.getTotalLength(), tip=p.getPointAtLength(n), prev=p.getPointAtLength(n-5);
            const target=document.querySelector('[data-hit="sensory"] rect').getBBox();
            let gap=1e6;
            for(let i=0;i<=Math.ceil(n);i++){
                const q=p.getPointAtLength(i);
                for(const b of boxes)gap=Math.min(gap,Math.hypot(Math.max(b.x-q.x,0,q.x-b.x-b.width),Math.max(b.y-q.y,0,q.y-b.y-b.height)));
            }
            return {parts:parts.length,gap,enters:tip.y>prev.y && Math.abs(tip.x-prev.x)<0.1 &&
                tip.x>target.x && tip.x<target.x+target.width && tip.y>=target.y && tip.y<target.y+target.height};
        }""",eid)
        checks[eid+' live Pacinian clearance']=geometry['parts']>=4 and geometry['gap']>=10
        checks[eid+' terminal direction into sensory tile']=geometry['enters']
        info['geometry']=geometry
        skin_routes[eid]=info
        checks[eid+' route avoids Pacinian and points to sensory']=bool(info and info['path']==wanted and info['marker']=='url(#arr)' and info['semantic']=='TRANSDUCTION' and info['source']==source and info['target']=='sensory' and info['clearance']>=10 and info['forward']<info['reverse'])
        pg.locator('#atlas').screenshot(path=str(R/('qa/preview_rc32_'+eid+'_route.png')))
    checks['no page errors']=not errors
    from qa_rc32_batch43 import check_routes
    check_routes(b,h,R/'qa')
    b.close()
result={'skin_routes':skin_routes,'checks':checks,'optical':optical,'ais':ais,'cycle_states':cycle_states,'enzyme_grid':enzyme_grid,'enzyme_ui':enzyme_ui,'n9':n9,'breath_states':breath_states,'oxygen_grid':oxygen_grid,'muscle_grid':muscle_grid,'lung_legend':lung_legend,'lung_grid':lung_grid,'cardiac_rounding':rounding,'simulations':sims,'errors':errors,'limits':'Chromium actual UI and sample/default/endpoints, not biological certification or exhaustive slider combinations.'}
(R/'qa/RC32_CLOSURE_RESULTS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print('CLOSURE QA',len(checks),'PASS',sum(checks.values()),'FAIL',[k for k,v in checks.items() if not v],flush=True)
assert all(checks.values())
