from pathlib import Path
import csv, json, re, subprocess
ROOT=Path(__file__).resolve().parent.parent
QA=ROOT/'qa'
A=ROOT/'audit'/'recovery'
def extract(text,id):
    return json.loads(re.search(r'<script id="'+id+r'" type="application/json">([\s\S]*?)</script>',text).group(1))
h=(ROOT/'index.html').read_text()
d=extract(h,'dataset')
base=subprocess.check_output(['git','show','885126978e29b850682fbe7f5021b4a9a932c433:index.html'],cwd=ROOT).decode()
b=extract(base,'dataset')
results=[]
def ck(label,value):
    results.append({'test':label,'pass':bool(value)})
    print(label,value,flush=True)
def rows(name):
    with (A/name).open(newline='') as f: return list(csv.DictReader(f))
nodes=rows('NODE_AUDIT_RECONCILED.csv')
claims=rows('CURRENT_FULL_CLAIM_INVENTORY_RECONCILED.csv')
edges=rows('CONNECTION_AUDIT_RECONCILED.csv')
pending=rows('PENDING_CONNECTION_QUEUE_RECONCILED.csv')
ec=rows('CONNECTION_CLAIM_INVENTORY_RECONCILED.csv')
specific=rows('RC31_PENDING_SPECIFIC_EVIDENCE.csv')
ck('982 nodes identical',b['nodes']==d['nodes'] and len(d['nodes'])==982)
ck('929 ID endpoints kinds order identical',len(d['links'])==929 and [(e['id'],e['a'],e['b'],e['kind']) for e in b['links']]==[(e['id'],e['a'],e['b'],e['kind']) for e in d['links']])
ck('180 questions unchanged',extract(base,'questionBank10')==extract(h,'questionBank10') and len(extract(h,'questionBank10'))==180)
ck('24 changed connections',sum(x!=y for x,y in zip(b['links'],d['links']))==24)
ck('References resolve',all(k in d['refs'] for e in d['links']+d['nodes'] for k in e['refs']))
ck('Original references retained',all(d['refs'].get(k)==v for k,v in b['refs'].items()))
ck('Connection register',len(edges)==929 and {e['connection_id'] for e in edges}=={e['id'] for e in d['links']})
ck('Node register',len(nodes)==982 and {n['id'] for n in nodes}=={n['id'] for n in d['nodes']})
ck('Current node claims',len(claims)==6159 and len({(c['node_id'],c['field']) for c in claims})==6159)
ck('Connection claims',len(ec)==1858 and len({(c['connection_id'],c['field']) for c in ec})==1858)
ck('Pending queue exact set',len(pending)==480 and {e['connection_id'] for e in pending}=={e['connection_id'] for e in edges if e['semantic_status']=='PENDING_SEMANTIC_REVIEW'})
ck('Specific evidence pending',len(specific)==19)
ck('All final statuses remain pending',all(e['final_status']=='PENDING' for e in edges))
ck('Storage key retained',re.search(r"const storeKey='([^']+)'",base).group(1)==re.search(r"const storeKey='([^']+)'",h).group(1))
ck('Cache version RC3.1',"human-biology-atlas-v1.0-rc3.1" in (ROOT/'sw.js').read_text())
(QA/'STATIC_RECOVERY_RESULTS.json').write_text(json.dumps(results,indent=2))
(QA/'dataset.json').write_text(json.dumps(d,ensure_ascii=False))
(QA/'index.html').write_text(h)
if not all(x['pass'] for x in results):raise SystemExit(1)
