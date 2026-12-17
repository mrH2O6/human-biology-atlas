from pathlib import Path
import json,re
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parent.parent
h=(R/'index.html').read_text()
t=json.loads((R/'audit/rc32/FINAL_VERIFICATION_TRACKER.json').read_text())
ids=[r['id'] for r in t]
with sync_playwright() as pw:
    browser=pw.chromium.launch(args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1180,'height':820})
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content(h,wait_until='domcontentloaded')
    page.locator('#startupNotice').wait_for(state='hidden',timeout=20000)
    rows=page.evaluate("""ids=>{
      const rows=Object.fromEntries(ids.map(id=>[id,{id,seen:[],bothAnchors:[],sourceViews:[],targetViews:[],routes:[],detail:false}]));
      $('search').value='__qa_no_match__';renderList();
      if(!arrows)$('toggleEdges').click();
      function capture(){
        for(const id of ids){const e=E[id],r=rows[id],v=state.view;
          const add=(a,x)=>{if(!a.includes(x))a.push(x)};
          if(anchors[e.a])add(r.sourceViews,v);
          if(anchors[e.b])add(r.targetViews,v);
          if(anchors[e.a]&&anchors[e.b])add(r.bothAnchors,v);
          if(flowRoutes[id])add(r.routes,v);
          const g=document.querySelector('#edges [data-edge="'+id+'"]'),p=g?.querySelector('.edgevisible');
          if(p){
            const a=p.getPointAtLength(0),b=p.getPointAtLength(p.getTotalLength()),dist=(q,k)=>Math.hypot(q.x-k[0],q.y-k[1]),sem=rc32Semantic(e);
            const x={view:v,path:p.getAttribute('d'),label:g.getAttribute('aria-label'),semantic:g.dataset.semantic,styleMatch:g.dataset.semantic===sem.key&&p.hasAttribute('marker-end')===sem.arrow&&(!sem.dash||p.getAttribute('stroke-dasharray')===sem.dash),labelMatch:g.getAttribute('aria-label')===e.label,forward:dist(a,anchors[e.a])+dist(b,anchors[e.b]),reverse:dist(a,anchors[e.b])+dist(b,anchors[e.a])};
            if(!r.seen.some(z=>z.view===v&&z.path===x.path))r.seen.push(x);
          }
        }
      }
      for(const v of Object.keys(VIEWS)){
        changeView(v);capture();
        const endpoints=[...new Set(ids.flatMap(id=>[E[id].a,E[id].b]).filter(id=>anchors[id]||viewFor(id)===v))];
        for(const id of endpoints){select(id,v);capture();}
      }
      for(const id of ids){const e=E[id];select(e.a);capture();select(e.b);capture();showEdge(id);
        const el=document.querySelector('.edgebox');
        rows[id].detail=!!el&&el.querySelector('h3')?.textContent===e.label&&[...el.querySelectorAll('[data-organ]')].map(x=>x.dataset.organ).join('|')===e.a+'|'+e.b;
      }
      return Object.values(rows).map(r=>({...r,disposition:r.seen.length?'RENDERED_DIAGNOSTIC_ONLY':r.bothAnchors.length?'COLOCATED_NOT_RENDERED':'NO_SHARED_ANCHOR_IN_SWEEP',academic:'PENDING'}));
    }""",ids)
    # Collect actual selectable routes only. Never inject an SVG path.
    for row in rows:
        if row['id'] not in ('l12','s37','s40','s41','dg7_101'):continue
        for x in row['seen']:
            eid=row['id']
            found=page.evaluate("""([id,v,d])=>{
                changeView(v);
                for(const node of [E[id].a,E[id].b]){
                    select(node,v);
                    const p=document.querySelector('#edges [data-edge="'+id+'"] .edgevisible');
                    if(p && p.getAttribute('d')===d)return true;
                }
                return false;
            }""",[eid,x['view'],x['path']])
            if found:
                x['capture']='preview_b43_'+eid+'_'+x['view']+'.png'
                page.locator('#atlas').screenshot(path=str(R/'qa'/x['capture']))
    import csv
    with (R/'audit/rc32/PENDING_CONNECTION_QUEUE.csv').open(encoding='utf-8-sig') as f:
        queue=[[r['connection_id'],r['source_id'],r['target_id']] for r in csv.DictReader(f)]
    details=page.evaluate("""queue=>queue.map(([id,a,b])=>{
        showEdge(id);
        const el=document.querySelector('.edgebox');
        const displayed=[...el.querySelectorAll('[data-organ]')].map(x=>x.dataset.organ);
        return {id,a,b,ok:el.querySelector('h3')?.textContent===E[id].label && E[id].a===a && E[id].b===b && displayed.join('|')===a+'|'+b};
    })""",queue)
    (R/'qa/RC32_QUEUE_RESULTS.json').write_text(json.dumps(details,indent=2))
    # Match production detail text and reference targets. No scientific status change.
    panels=page.evaluate("""()=>{
        const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
        const nodes=DATA.nodes.map(n=>{
            select(n.id,'overview');
            const d=$('detail');
            return {id:n.id,ok:d.querySelector('h2')?.textContent===n.th &&
                d.querySelector('.english')?.textContent===n.en &&
                d.querySelector('.summary')?.textContent===n.summary &&
                same([...d.querySelectorAll('ul:first-of-type > li')].map(el=>el.textContent),n.points) &&
                d.querySelector('.pill')?.textContent.startsWith(n.tier)};
        });
        const links=DATA.links.map(e=>{
            showEdge(e.id);
            const d=document.querySelector('.edgebox'), sem=rc32Semantic(e);
            const refs=[...new Set(e.refs)].map(k=>DATA.refs[k][1]).filter(Boolean);
            const rel=sem?.arrow===false?' · ':' → ';
            const desc=[...d.querySelectorAll(':scope > p')].map(el=>el.textContent);
            return {id:e.id,ok:d.querySelector('h3')?.textContent===e.label &&
                desc.includes(e.desc) && desc.includes(name(e.a)+rel+name(e.b)) &&
                same([...d.querySelectorAll('[data-organ]')].map(el=>el.dataset.organ),[e.a,e.b]) &&
                same([...d.querySelectorAll('.sources a')].map(el=>el.getAttribute('href')),refs) &&
                (!sem||d.querySelector('.rc32-semantic')?.dataset.semantic===sem.key)};
        });
        return {nodes,links};
    }""")
    (R/'qa/RC32_PANEL_RESULTS.json').write_text(json.dumps(panels,indent=2))
    browser.close()
    for key,count in [('nodes',982),('links',929)]:
        failures=[r['id'] for r in panels[key] if not r.get('ok')]
        print('PANEL',key,len(panels[key]),'bad',failures[:20],flush=True)
        assert len(panels[key])==len({r['id'] for r in panels[key]})==count and not failures
    assert len(details)==len({r['id'] for r in details})==366 and all(r['ok'] for r in details)
counts={k:sum(r['disposition']==k for r in rows) for k in ['RENDERED_DIAGNOSTIC_ONLY','COLOCATED_NOT_RENDERED','NO_SHARED_ANCHOR_IN_SWEEP']}
bad=[r['id'] for r in rows if any(not x['styleMatch'] or not x['labelMatch'] for x in r['seen'])]
reverse=[r['id'] for r in rows if any(x['forward']>x['reverse'] for x in r['seen'])]
result={'counts':counts,'detail_pass':sum(r['detail'] for r in rows),'style_mismatch':bad,'reverse_heuristic':reverse,'page_errors':errors,'rows':rows,'limits':'Real production DOM sweep; unrendered edges classified, not verified. No forced rendering. Geometry heuristic only; manual anatomical review pending.'}
(R/'qa/RC32_SVG_COVERAGE_RESULTS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print('SVG COVERAGE',json.dumps({k:v for k,v in result.items() if k!='rows'},ensure_ascii=False),flush=True)
assert len(rows)==len(set(ids))==114 and all(r['detail'] for r in rows) and not bad and not errors
