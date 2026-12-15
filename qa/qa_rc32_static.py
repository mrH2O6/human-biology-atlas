from pathlib import Path
import csv,json,re,subprocess
R=Path(__file__).resolve().parent.parent
BASE='168cf9c479beb6c8943d1e7d1697b5b58f8f8099'
def read(p): 
    with (R/p).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def old(p):return subprocess.check_output(['git','show',BASE+':'+p],cwd=R).decode()
def extract(h,id):return json.loads(re.search(r'<script id="'+id+r'" type="application/json">([\s\S]*?)</script>',h).group(1))
h=(R/'index.html').read_text(); b=old('index.html'); d=extract(h,'dataset'); a=extract(b,'dataset')
changes=json.loads((R/'audit/rc32/CONNECTION_CHANGESET_RC32.json').read_text())
applied={'n1','s11','s32','e34','e35','e36','e37','c5_037'}
results=[]
def ck(n,v):
    results.append(dict(test=n,passed=bool(v)));print(n,v,flush=True)
p=read('audit/recovery/PENDING_CONNECTION_QUEUE_RECONCILED.csv')
ids={x['connection_id'] for x in p if x['priority_for_next_pass'].startswith('2 ')}
t=read('audit/rc32/TARGET_AUDIT.csv')
o=read('audit/rc32/SECONDARY_CHECKPOINT_OVERLAY.csv')
ck('982 unchanged nodes',len(d['nodes'])==982 and d['nodes']==a['nodes'])
ck('929 immutable IDs endpoints kind order',len(d['links'])==929 and [(x['id'],x['a'],x['b'],x['kind']) for x in d['links']]==[(x['id'],x['a'],x['b'],x['kind']) for x in a['links']])
ck('Only eight planned edges changed',{x['id'] for x,y in zip(d['links'],a['links']) if x!=y}==applied)
ck('Exact before and after for eight edges',all(next(e for e in a['links'] if e['id']==x['id'])==x['before'] and next(e for e in d['links'] if e['id']==x['id'])==(x['after'] if x['id'] in applied else x['before']) for x in changes))
ck('Original references retained',all(d['refs'].get(k)==v for k,v in a['refs'].items()))
ck('All reference IDs resolve',all(k in d['refs'] for x in d['nodes']+d['links'] for k in x['refs']))
ck('180 exam questions unchanged',extract(h,'questionBank10')==extract(b,'questionBank10') and len(extract(h,'questionBank10'))==180)
def runtime_shell(s):
    s=re.sub(r'(<script id="dataset" type="application/json">)[\s\S]*?(</script>)',r'\1DATASET\2',s)
    return s.replace('V1.0-RC3.2','V1.0-RC3.1')
ck('Runtime shell and learning functions unchanged except version',runtime_shell(h)==runtime_shell(b))
ck('Original recovery files byte-identical',not subprocess.check_output(['git','diff','--name-only',BASE,'HEAD','--','audit/recovery'],cwd=R).strip())
ck('Priority 2 exact set in both overlays',len(ids)==len(t)==len(o)==114 and {x['connection_id'] for x in t}=={x['connection_id'] for x in o}==ids)
ck('All original final status pending',all(x['final_status']=='PENDING' for x in t))
ck('RC3.2 cache and title','human-biology-atlas-v1.0-rc3.2' in (R/'sw.js').read_text() and '<title>Human Biology Atlas • V1.0-RC3.2</title>' in h)
ck('Old service worker identical except cache version',(R/'sw.js').read_text().replace('v1.0-rc3.2','v1.0-rc3.1')==old('sw.js'))
ck('Original PWA identity and assets unchanged',not subprocess.check_output(['git','diff','--name-only',BASE,'HEAD','--','manifest.webmanifest','icon-192.png','icon-512.png'],cwd=R).strip())
(R/'qa/RC32_STATIC_RESULTS.json').write_text(json.dumps(results,indent=2))
(R/'qa/dataset.json').write_text(json.dumps(d,ensure_ascii=False))
(R/'qa/index.html').write_text(h)
if not all(x['passed'] for x in results):raise SystemExit(1)
