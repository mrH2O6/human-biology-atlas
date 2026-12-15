from pathlib import Path
import csv, json, subprocess
R=Path(__file__).resolve().parent.parent
BASE='168cf9c479beb6c8943d1e7d1697b5b58f8f8099'
def read(p):
    with (R/p).open(newline='',encoding='utf-8') as f: return list(csv.DictReader(f))
p='audit/recovery/PENDING_CONNECTION_QUEUE_RECONCILED.csv'
source=[r for r in read(p) if r['priority_for_next_pass'].startswith('2 ')]
audit=read('audit/rc32/PRIORITY2_SEMANTIC_AUDIT.csv')
results=[]
def check(n,v):
    results.append(dict(test=n,passed=bool(v)))
    print(n,v)
check('114 unique Priority 2 IDs',len(source)==len(audit)==len({r['connection_id'] for r in audit})==114)
check('Original Priority 2 fields identical',len(source)==len(audit) and all(all(y.get(k)==v for k,v in x.items()) for x,y in zip(source,audit)))
check('No final certification',all(r['rc32_release_status']=='PENDING' for r in audit))
check('Partial and untouched states only',all(r['rc32_status'] in ('KEY_POINT_REVIEWED_PARTIAL','NOT_YET_REVIEWED') for r in audit))
check('Baseline app and recovery registers unchanged',not subprocess.check_output(['git','diff','--name-only',BASE,'HEAD','--','index.html','sw.js','manifest.webmanifest','icon-192.png','icon-512.png','audit/recovery'],cwd=R).strip())
(R/'qa/RC32_CHECKPOINT_RESULTS.json').write_text(json.dumps(results,indent=2))
if not all(r['passed'] for r in results): raise SystemExit(1)
