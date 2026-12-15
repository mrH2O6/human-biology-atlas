from pathlib import Path
import zipfile, subprocess, hashlib, json
R=Path(__file__).resolve().parent.parent
D=Path('/tmp/rc32-delivery')
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
files=['index.html','sw.js','manifest.webmanifest','icon-192.png','icon-512.png']
def sha(b):return hashlib.sha256(b).hexdigest()
def verify(path,expected):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None, 'CRC failure'
        names=[n for n in z.namelist() if not n.endswith('/')]
        assert len(names)==len(set(names)) and set(names)==set(expected), 'archive file list differs'
        for n in names:
            assert not n.startswith('/') and '..' not in Path(n).parts
            assert z.read(n)==expected[n], 'bytes differ '+n
    return {'file':path.name,'sha256':sha(path.read_bytes()),'files':len(expected),'bytes':path.stat().st_size}
def git_file(n):return subprocess.check_output(['git','show',head+':'+n],cwd=R)
tracked=subprocess.check_output(['git','ls-tree','-r','--name-only','-z',head],cwd=R).decode().strip('\x00').split('\x00')
expected={n:git_file(n) for n in tracked}
res={'commit':head,'web':verify(D/'RC32_PARTIAL_CANDIDATE_Web.zip',{n:expected[n] for n in files}),'source':verify(D/'RC32_PARTIAL_CANDIDATE_Source.zip',expected),'status':'BYTE_MATCH_AND_CRC_PASS','limits':'CI-local ZIP validation, not independent post-upload download; not release approval.'}
(R/'qa/RC32_PACKAGE_INTEGRITY_RESULTS.json').write_text(json.dumps(res,indent=2))
print('PACKAGE INTEGRITY',json.dumps(res),flush=True)
