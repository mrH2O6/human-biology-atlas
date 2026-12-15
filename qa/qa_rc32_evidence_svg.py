from pathlib import Path
import csv,json,re
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parent.parent
A=R/'audit'/'rc32'
h=(R/'index.html').read_text()
d=json.loads(re.search(r'<script id="dataset" type="application/json">([\s\S]*?)</script>',h).group(1))
E={x['id']:x for x in d['links']}
with (A/'TARGET_RUNTIME_REGISTER.csv').open(encoding='utf-8',newline='') as f:
    target={x['connection_id'] for x in csv.DictReader(f)}
paths=sorted(A.glob('ACADEMIC_EVIDENCE_BATCH_0[3-8]_*.json'))
records=[r for p in paths for r in json.loads(p.read_text())]
checks={}
checks['six batch files']=len(paths)==6
checks['exact 114 unique evidence IDs']=len(records)==114 and {r['id'] for r in records}==target and len(target)==114
followup=json.loads((A/'APPLIED_CHANGESET_RC32.json').read_text())[-1]
checks['historical evidence snapshots and n9 follow-up match']=followup['id']=='n9' and followup['after']==E['n9'] and all(r.get('runtime')==(followup['before'] if r['id']=='n9' else E[r['id']]) for r in records)
checks['pending final status preserved']=all(r['final_status']=='PENDING' for r in records)
checks['locator fields present']=all(r.get('textbook',{}).get('locator') and r.get('academic',{}).get('url') and r.get('academic',{}).get('locator') for r in records)
# Geometry is a diagnostic, not academic certification. Only inspect rendered paths.
with sync_playwright() as pw:
    browser=pw.chromium.launch(args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1180,'height':820})
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content(h,wait_until='domcontentloaded')
    page.locator('#startupNotice').wait_for(state='hidden',timeout=15000)
    result=page.evaluate("""ids=>{
      const wanted=new Set(ids), rows=[];
      $('search').value='__qa_no_match__';renderList();
      if(!arrows)$('toggleEdges').click();
      const dedup=new Set();
      function capture(v){
        for(const el of document.querySelectorAll('#edges [data-edge]')){
          const id=el.dataset.edge;if(!wanted.has(id))continue;
          const e=E[id], path=el.querySelector('.edgevisible');
          if(!path||!anchors[e.a]||!anchors[e.b])continue;
          const start=path.getPointAtLength(0),end=path.getPointAtLength(path.getTotalLength());
          const dist=(p,a)=>Math.hypot(p.x-a[0],p.y-a[1]);
          const da=dist(start,anchors[e.a]),db=dist(end,anchors[e.b]),rev=dist(start,anchors[e.b])+dist(end,anchors[e.a]);
          const key=[v,id,path.getAttribute('d')].join('|');if(dedup.has(key))continue;dedup.add(key);
          rows.push({id,view:v,selection:state.id,label:el.getAttribute('aria-label'),labelMatch:el.getAttribute('aria-label')===e.label,marker:path.getAttribute('marker-end'),sourceDistance:da,targetDistance:db,forwardCost:da+db,reverseCost:rev,orientationHeuristic:da+db<=rev?'FORWARD_OR_TIE':'REVIEW_REVERSE',visualCertification:'PENDING'});
        }

      }
      for(const v of Object.keys(VIEWS)){
        changeView(v);
        capture(v);
        // In selection-dependent views, attempt only endpoints whose two anchors
        // are present together, avoiding unrelated or hidden anatomy.
        const candidates=DATA.links.filter(e=>wanted.has(e.id)&&anchors[e.a]&&anchors[e.b]);
        const endpoints=[...new Set(candidates.flatMap(e=>[e.a,e.b]))];
        for(const id of endpoints){select(id,v);capture(v);}
      }
      return rows;
    }""",sorted(target))
    browser.close()
seen={r['id'] for r in result}
checks['SVG diagnostics executed without page errors']=not errors and bool(result)
checks['visible accessible labels match dataset']=all(r['labelMatch'] for r in result)
# Do not assert coverage or correct direction from heuristic alone.
report={'checks':checks,'rendered_occurrences':len(result),'unique_seen':len(seen),'not_seen_in_view_sweep':sorted(target-seen),'reverse_heuristic_flags':[r for r in result if r['orientationHeuristic']=='REVIEW_REVERSE'],'rows':result,'page_errors':errors,'limitations':'Default views plus selection of endpoints when both anchors present; missing IDs, routed paths, overlaps and biological relationship meanings need manual review. Distances are heuristic, not pass/fail of anatomy. No academic certification.'}
(R/'qa'/'RC32_EVIDENCE_SVG_RESULTS.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
for k,v in checks.items():print(k,v,flush=True)
print('SVG diagnostic occurrences',len(result),'unique IDs',len(seen),'reverse heuristic flags',len(report['reverse_heuristic_flags']),flush=True)
if not all(checks.values()):raise SystemExit(1)
