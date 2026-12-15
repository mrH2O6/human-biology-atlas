from pathlib import Path
import json, re, subprocess, shutil, tempfile, threading, functools
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent.parent
BASE='885126978e29b850682fbe7f5021b4a9a932c433'
results=[]
def check(name, fn):
    try:
        ok=bool(fn()); results.append(dict(test=name,passed=ok))
    except Exception as e:
        results.append(dict(test=name,passed=False,error=str(e)))
    print(results[-1],flush=True)
    (ROOT/'qa'/'NATIVE_RESULTS.json').write_text(json.dumps(results,indent=2))
def gitfile(path):
    return subprocess.check_output(['git','show',f'{BASE}:{path}'],cwd=ROOT)
with tempfile.TemporaryDirectory() as td:
    root=Path(td)
    files=['index.html','sw.js','manifest.webmanifest','icon-192.png','icon-512.png']
    for p in files:(root/p).write_bytes(gitfile(p))
    server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(SimpleHTTPRequestHandler,directory=str(root)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    url=f'http://127.0.0.1:{server.server_port}/'
    try:
        with sync_playwright() as pw:
            b=pw.chromium.launch()
            ctx=b.new_context(service_workers='allow')
            pg=ctx.new_page()
            errors=[]
            pg.on('pageerror',lambda e:errors.append(str(e)))
            pg.goto(url)
            pg.locator('#startupNotice').wait_for(state='hidden',timeout=20000)
            pg.evaluate("navigator.serviceWorker.ready")
            pg.wait_for_function("!!navigator.serviceWorker.controller",timeout=20000)
            check('RC3 native service worker controls page',lambda:pg.evaluate("!!navigator.serviceWorker.controller"))
            pg.evaluate("select('brain')")
            pg.locator('#bookmark10').click()
            pg.locator('[data-mode10=recall]').click()
            pg.locator('[data-action10=reveal]').click()
            pg.locator('[data-rate="2"]').click()
            pg.locator('[data-mode10=exam]').click()
            pg.locator('#examCount').select_option('5')
            pg.locator('[data-action10=startExam]').click()
            pg.locator('[data-exam-choice="0"]').click()
            before=pg.evaluate("Learning10.progress()")
            key=pg.evaluate("Learning10.key")
            raw=pg.evaluate("(k)=>localStorage.getItem(k)",key)
            check('Native RC3 learning fixture stored',lambda:bool(raw) and len(before['events'])>0 and 'brain' in before['bookmarks'] and before['draft'] is not None)
            for p in files: shutil.copyfile(ROOT/p,root/p)
            pg.evaluate("async()=>{const r=await navigator.serviceWorker.getRegistration();await r.update()}")
            pg.wait_for_function("async()=> (await caches.keys()).includes('human-biology-atlas-v1.0-rc3.1') && !(await caches.keys()).includes('human-biology-atlas-v1.0-rc3')",timeout=30000)
            pg.reload()
            pg.locator('#startupNotice').wait_for(state='hidden',timeout=20000)
            check('RC3.1 delivered after service worker update',lambda:'RC3.1' in pg.title())
            check('Native progress and draft preserved after upgrade',lambda:pg.evaluate("Learning10.progress()")==before and pg.evaluate("(k)=>localStorage.getItem(k)",key)==raw)
            check('RC3.1 cache active',lambda:pg.evaluate("async()=> (await caches.keys()).includes('human-biology-atlas-v1.0-rc3.1')"))
            ctx.set_offline(True)
            pg.close()
            pg=ctx.new_page()
            pg.on('pageerror',lambda e:errors.append(str(e)))
            pg.goto(url,wait_until='domcontentloaded')
            pg.locator('#startupNotice').wait_for(state='hidden',timeout=20000)
            check('Cold offline navigation',lambda:'RC3.1' in pg.title() and pg.evaluate("DATA.nodes.length===982 && DATA.links.length===929"))
            check('Native persisted progress offline',lambda:pg.evaluate("Learning10.progress()")==before)
            check('Offline interactive selection',lambda:pg.evaluate("()=>{select('brain');return state.id==='brain' && !!document.querySelector('#detail h2')}"))
            check('No uncaught page errors',lambda:not errors)
            b.close()
    except Exception as e:
        check('Native test suite completed',lambda: (_ for _ in ()).throw(e))
    finally: server.shutdown()
if not results or not all(x['passed'] for x in results):raise SystemExit(1)
