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
    checks['no page errors']=not errors
    b.close()
result={'checks':checks,'lung_legend':lung_legend,'lung_grid':lung_grid,'cardiac_rounding':rounding,'simulations':sims,'errors':errors,'limits':'Chromium actual UI and sample/default/endpoints, not biological certification or exhaustive slider combinations.'}
(R/'qa/RC32_CLOSURE_RESULTS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print('CLOSURE QA',len(checks),'PASS',sum(checks.values()),'FAIL',[k for k,v in checks.items() if not v],flush=True)
assert all(checks.values())
