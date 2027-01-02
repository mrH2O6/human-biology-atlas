from pathlib import Path
import csv,json,re,subprocess
R=Path(__file__).resolve().parent.parent
BASE='168cf9c479beb6c8943d1e7d1697b5b58f8f8099'
def read(p): 
    with (R/p).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def old(p):return subprocess.check_output(['git','show',BASE+':'+p],cwd=R).decode()
def extract(h,id):return json.loads(re.search(r'<script id="'+id+r'" type="application/json">([\s\S]*?)</script>',h).group(1))
h=(R/'index.html').read_text(); b=old('index.html'); d=extract(h,'dataset'); a=extract(b,'dataset')
changes=json.loads((R/'audit/rc32/APPLIED_CHANGESET_RC32.json').read_text())
applied={x['id'] for x in changes}
assert len(applied)==14
results=[]
def ck(n,v):
    results.append(dict(test=n,passed=bool(v)));print(n,v,flush=True)
p=read('audit/recovery/PENDING_CONNECTION_QUEUE_RECONCILED.csv')
ids={x['connection_id'] for x in p if x['priority_for_next_pass'].startswith('2 ')}
t=read('audit/rc32/TARGET_AUDIT.csv')
o=read('audit/rc32/SECONDARY_CHECKPOINT_OVERLAY.csv')
ck('982 unchanged nodes',len(d['nodes'])==982 and d['nodes']==a['nodes'])
ck('929 immutable IDs endpoints kind order',len(d['links'])==929 and [(x['id'],x['a'],x['b'],x['kind']) for x in d['links']]==[(x['id'],x['a'],x['b'],x['kind']) for x in a['links']])
ck('Only fourteen planned edges changed',{x['id'] for x,y in zip(d['links'],a['links']) if x!=y}==applied)
ck('Exact before and after for fourteen edges',all(next(e for e in a['links'] if e['id']==x['id'])==x['before'] and next(e for e in d['links'] if e['id']==x['id'])==(x['after'] if x['id'] in applied else x['before']) for x in changes))
ck('Original references retained',all(d['refs'].get(k)==v for k,v in a['refs'].items()))
ck('All reference IDs resolve',all(k in d['refs'] for x in d['nodes']+d['links'] for k in x['refs']))
exam_patch=json.loads((R/'audit/rc32/RC32_EXAM_WORDING_PATCH.json').read_text())
expected_q=extract(b,'questionBank10')
for change in exam_patch['changes']:
    row=next(x for x in expected_q if x['id']==change['id'])
    assert row[change['field']]==change['before']
    row[change['field']]=change['after']
ck('180 questions unchanged except exact wording fixes',extract(h,'questionBank10')==expected_q and len(expected_q)==180)
ck('Exam scoring identity preserved',[(x['id'],x['node'],x['system'],len(x['options']),x['answer']) for x in expected_q]==[(x['id'],x['node'],x['system'],len(x['options']),x['answer']) for x in extract(b,'questionBank10')])
ck('Only Q044 correct-option wording changed',[(x['id'],i) for x,y in zip(expected_q,extract(b,'questionBank10')) for i,(v,w) in enumerate(zip(x['options'],y['options'])) if v!=w]==[('Q044',1)])
def runtime_shell(s):
    s=re.sub(r'(<script id="dataset" type="application/json">)[\s\S]*?(</script>)',r'\1DATASET\2',s)
    return s.replace('V1.0-RC3.2','V1.0-RC3.1')
patch=json.loads((R/'audit/rc32/SEMANTIC_PRESENTATION_PATCH.json').read_text())
pre=subprocess.check_output(['git','show',patch['base_commit']+':index.html'],cwd=R).decode()
expected=pre
for old_text,new_text in patch['patches']:
    assert expected.count(old_text)==1, 'Patch precondition: '+old_text[:100]
    expected=expected.replace(old_text,new_text,1)
follow=json.loads((R/'audit/rc32/RC32_010_FOLLOWUP_PATCH.json').read_text())
for old_text,new_text in follow['patches']:
    assert expected.count(old_text)==1, 'Followup patch precondition: '+old_text[:100]
    expected=expected.replace(old_text,new_text,1)
closure=json.loads((R/'audit/rc32/RC32_CLOSURE_PATCH.json').read_text())
for old_text,new_text in closure['patches']:
    assert expected.count(old_text)==1, 'Closure patch precondition: '+old_text[:100]
    expected=expected.replace(old_text,new_text,1)
for old_text,new_text in exam_patch['patches']:
    assert expected.count(old_text)==1
    expected=expected.replace(old_text,new_text,1)
batch44=json.loads((R/'audit/rc32/RC32_BATCH44_PATCH.json').read_text())
for old_text,new_text in batch44['patches']:
    assert expected.count(old_text)==1
    expected=expected.replace(old_text,new_text,1)
batch45=json.loads((R/'audit/rc32/RC32_BATCH45_PATCH.json').read_text())
for old_text,new_text in batch45['patches']:
    assert expected.count(old_text)==1
    expected=expected.replace(old_text,new_text,1)
ck('In-page offline readiness requires this cache',"keys.includes('human-biology-atlas-v1.0-rc3.2-semantic52')" in h)
batch46=json.loads((R/'audit/rc32/RC32_BATCH46_PATCH.json').read_text())
for old_text,new_text in batch46['patches']:
    assert expected.count(old_text)==1
    expected=expected.replace(old_text,new_text,1)
b47=json.loads((R/'audit/rc32/RC32_BATCH47_PATCH.json').read_text())
for before,after in b47['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b48=json.loads((R/'audit/rc32/RC32_BATCH48_PATCH.json').read_text())
for before,after in b48['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b49=json.loads((R/'audit/rc32/RC32_BATCH49_PATCH.json').read_text())
for before,after in b49['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b50=json.loads((R/'audit/rc32/RC32_BATCH50_PATCH.json').read_text())
for before,after in b50['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b51=json.loads((R/'audit/rc32/RC32_BATCH51_PATCH.json').read_text())
for before,after in b51['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b52=json.loads((R/'audit/rc32/RC32_BATCH52_PATCH.json').read_text())
for before,after in b52['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b53=json.loads((R/'audit/rc32/RC32_BATCH53_PATCH.json').read_text())
for before,after in b53['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b54=json.loads((R/'audit/rc32/RC32_BATCH54_PATCH.json').read_text())
for before,after in b54['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b55=json.loads((R/'audit/rc32/RC32_BATCH55_PATCH.json').read_text())
for before,after in b55['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b56=json.loads((R/'audit/rc32/RC32_BATCH56_PATCH.json').read_text())
for before,after in b56['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b57=json.loads((R/'audit/rc32/RC32_BATCH57_PATCH.json').read_text())
for before,after in b57['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b58=json.loads((R/'audit/rc32/RC32_BATCH58_PATCH.json').read_text())
for before,after in b58['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b59=json.loads((R/'audit/rc32/RC32_BATCH59_PATCH.json').read_text())
for before,after in b59['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b60=json.loads((R/'audit/rc32/RC32_BATCH60_PATCH.json').read_text())
for before,after in b60['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b61=json.loads((R/'audit/rc32/RC32_BATCH61_PATCH.json').read_text())
for before,after in b61['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b62=json.loads((R/'audit/rc32/RC32_BATCH62_PATCH.json').read_text())
for before,after in b62['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b63=json.loads((R/'audit/rc32/RC32_BATCH63_PATCH.json').read_text())
for before,after in b63['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b64=json.loads((R/'audit/rc32/RC32_BATCH64_PATCH.json').read_text())
for before,after in b64['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b65=json.loads((R/'audit/rc32/RC32_BATCH65_PATCH.json').read_text())
for before,after in b65['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b66=json.loads((R/'audit/rc32/RC32_BATCH66_PATCH.json').read_text())
for before,after in b66['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b67=json.loads((R/'audit/rc32/RC32_BATCH67_PATCH.json').read_text())
for before,after in b67['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b68=json.loads((R/'audit/rc32/RC32_BATCH68_PATCH.json').read_text())
for before,after in b68['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b69=json.loads((R/'audit/rc32/RC32_BATCH69_PATCH.json').read_text())
for before,after in b69['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b70=json.loads((R/'audit/rc32/RC32_BATCH70_PATCH.json').read_text())
for before,after in b70['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b71=json.loads((R/'audit/rc32/RC32_BATCH71_PATCH.json').read_text())
for before,after in b71['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b72=json.loads((R/'audit/rc32/RC32_BATCH72_PATCH.json').read_text())
for before,after in b72['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b73=json.loads((R/'audit/rc32/RC32_BATCH73_PATCH.json').read_text())
for before,after in b73['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b74=json.loads((R/'audit/rc32/RC32_BATCH74_PATCH.json').read_text())
for before,after in b74['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b75=json.loads((R/'audit/rc32/RC32_BATCH75_PATCH.json').read_text())
for before,after in b75['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
b76=json.loads((R/'audit/rc32/RC32_BATCH76_PATCH.json').read_text())
for before,after in b76['patches']:
    assert expected.count(before)==1
    expected=expected.replace(before,after,1)
ck('Exact approved-scope presentation and controlled follow-up deltas',h==expected)
ck('Prior runtime shell unchanged except version',runtime_shell(pre)==runtime_shell(b))
ck('114 unique semantic classification IDs',len([i for group in patch['groups'].values() for i in group])==114 and {i for group in patch['groups'].values() for i in group}==ids)
ck('Original recovery files byte-identical',not subprocess.check_output(['git','diff','--name-only',BASE,'HEAD','--','audit/recovery'],cwd=R).strip())
ck('Priority 2 exact set in both overlays',len(ids)==len(t)==len(o)==114 and {x['connection_id'] for x in t}=={x['connection_id'] for x in o}==ids)
ck('All original final status pending',all(x['final_status']=='PENDING' for x in t))
ck('RC3.2 cache and title','human-biology-atlas-v1.0-rc3.2-semantic52' in (R/'sw.js').read_text() and '<title>Human Biology Atlas • V1.0-RC3.2</title>' in h)
ck('Old service worker identical except cache version',(R/'sw.js').read_text().replace('v1.0-rc3.2-semantic52','v1.0-rc3.1')==old('sw.js'))
ck('Original PWA identity and assets unchanged',not subprocess.check_output(['git','diff','--name-only',BASE,'HEAD','--','manifest.webmanifest','icon-192.png','icon-512.png'],cwd=R).strip())
# Independent runtime-register validation (historical columns are never rewritten)
full=read('audit/rc32/CONNECTION_RUNTIME_REGISTER.csv')
target=read('audit/rc32/TARGET_RUNTIME_REGISTER.csv')
claims=read('audit/rc32/CONNECTION_RUNTIME_CLAIMS.csv')
E={x['id']:x for x in d['links']}
def row_ok(x):
    e=E[x['connection_id']]
    return (x['runtime_label'],x['runtime_description'],x['runtime_reference_ids'],x['runtime_reference_urls'],x['runtime_change_state'],x['runtime_final_academic_status'])==(e['label'],e['desc'],';'.join(e['refs']),';'.join(d['refs'][k][1] for k in e['refs']),'IMPLEMENTED_PARTIAL' if e['id'] in applied else 'UNCHANGED','PENDING')
ck('Runtime register exact 929 unique IDs',len(full)==len({x['connection_id'] for x in full})==929 and {x['connection_id'] for x in full}==set(E))
ck('Runtime register text and references exact',all(row_ok(x) for x in full))
ck('Priority 2 runtime register exact 114 rows',len(target)==114 and {x['connection_id'] for x in target}==ids and all(row_ok(x) for x in target))
ck('Priority 2 runtime rows identical to full register',{x['connection_id']:x for x in target}=={x['connection_id']:x for x in full if x['connection_id'] in ids})
ck('Runtime claims exact 1858 unique fields',len(claims)==1858 and {(x['connection_id'],x['field']) for x in claims}=={(i,f) for i in E for f in ('label','description')})
ck('Runtime claims actual text and statuses',all(x['runtime_text']==E[x['connection_id']]['label' if x['field']=='label' else 'desc'] and x['runtime_reference_ids']==';'.join(E[x['connection_id']]['refs']) and x['runtime_change_state']==('IMPLEMENTED_PARTIAL' if x['connection_id'] in applied else 'UNCHANGED') and x['final_academic_status']=='PENDING' for x in claims))
(R/'qa/RC32_STATIC_RESULTS.json').write_text(json.dumps(results,indent=2))
(R/'qa/dataset.json').write_text(json.dumps(d,ensure_ascii=False))
(R/'qa/index.html').write_text(h)
if not all(x['passed'] for x in results):raise SystemExit(1)
