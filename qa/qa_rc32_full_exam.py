from pathlib import Path
import json,re,time
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parent.parent
h=(R/'index.html').read_text()
Q=json.loads(re.search(r'<script id="questionBank10" type="application/json">([\s\S]*?)</script>',h).group(1))
now=int(time.time()*1000)
fixture={'schema':1,'events':[],'bookmarks':[],'draft':{'id':'qa-180','ids':[x['id'] for x in Q],'answers':{},'started':now,'deadline':now+1800000,'index':0}}
shim='<script>window.__store='+json.dumps({'human-biology-atlas-learning-v1':json.dumps(fixture)})+';Object.defineProperty(window,"localStorage",{configurable:true,value:{getItem:k=>window.__store[k]??null,setItem:(k,v)=>{window.__store[k]=String(v)},removeItem:k=>delete window.__store[k]}});</script>'
from qa_rc32_batch70 import verify as verify_batch70
verify_batch70(R,h,shim)
from qa_rc32_batch69 import verify as verify_batch69
verify_batch69(R,h,shim)
from qa_rc32_batch68 import verify as verify_batch68
verify_batch68(R,h,shim)
from qa_rc32_batch67 import verify as verify_batch67
verify_batch67(R,h,shim)
from qa_rc32_batch66 import verify as verify_batch66
verify_batch66(R,h,shim)
from qa_rc32_batch65 import verify as verify_batch65
verify_batch65(R,h,shim)
from qa_rc32_batch64 import verify as verify_batch64
verify_batch64(R,h,shim)
from qa_rc32_batch63 import verify as verify_batch63
verify_batch63(R,h,shim)
from qa_rc32_batch62 import verify as verify_batch62
verify_batch62(R,h,shim)
from qa_rc32_batch61 import verify as verify_batch61
verify_batch61(R,h,shim)
from qa_rc32_batch60 import verify as verify_batch60
verify_batch60(R,h,shim)
from qa_rc32_batch59 import verify as verify_batch59
verify_batch59(R,h,shim)
from qa_rc32_batch58 import verify as verify_batch58
verify_batch58(R,h,shim)
from qa_rc32_batch57 import verify as verify_batch57
verify_batch57(R,h,shim)
from qa_rc32_batch56 import verify as verify_batch56
verify_batch56(R,h,shim)
from qa_rc32_batch55 import verify as verify_batch55
verify_batch55(R,h,shim)
from qa_rc32_batch54 import verify as verify_batch54
verify_batch54(R,h,shim)
rows=[];graphs={};checks={}
with sync_playwright() as pw:
    b=pw.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1180,'height':820})
    errors=[]
    pg.on('pageerror',lambda e:errors.append(str(e)))
    dialogs=[]
    def accept_submit(dialog):
        dialogs.append(dialog.message)
        if dialog.type=='confirm' and dialog.message=='ส่งข้อสอบและดูเฉลย?': dialog.accept()
        else: dialog.dismiss()
    pg.on('dialog',accept_submit)
    pg.set_content(h.replace('<head>','<head>'+shim,1),wait_until='domcontentloaded')
    pg.locator('#startupNotice').wait_for(state='hidden',timeout=20000)
    pg.locator('[data-mode10=exam]').click()
    pg.locator('[data-action10=resumeExam]').click()
    for i,q in enumerate(Q):
        pg.locator('[data-exam-index="%d"]'%i).click()
        data=pg.evaluate("""()=>({prompt:document.querySelector('.questiontext').textContent,options:[...document.querySelectorAll('[data-exam-choice]')].map((b,i)=>b.textContent.slice(String(i+1).length+2)),visual:!!document.querySelector('#learnContent svg')})""")
        rows.append({'id':q['id'],'prompt_match':data['prompt']==q['prompt'],'options_match':data['options']==q['options'],'visual_match':data['visual']==bool(q.get('visual'))})
        pg.locator('[data-exam-choice="%d"]'%q['answer']).click()
        if q.get('visual'):
            el=pg.locator('#learnContent svg')
            el.screenshot(path=str(R/('qa/preview_exam_'+q['id']+'.png')))
            c=el.evaluate("""e=>[...e.querySelectorAll('polyline')].map(p=>p.getAttribute('points').split(' ').map(x=>x.split(',').map(Number)))""")
            if q['id']=='Q075':
                a=c[0];first=min(range(0,30),key=lambda j:a[j][1]);second=min(range(30,len(a)),key=lambda j:a[j][1]);ok=a[second][1]<a[first][1] and second-30<first
            elif q['id']=='Q111':
                a=c[0];peaks=[j for j in range(1,len(a)-1) if a[j][1]<a[j-1][1] and a[j][1]<a[j+1][1]];ok=len(peaks)==2 and abs(a[peaks[0]][1]-a[peaks[1]][1])<.001
            elif q['id']=='Q130':
                ok=len(c)==2 and all(c[1][j][1]>c[0][j][1] for j in range(20,81))
            elif q['id']=='Q142':
                a=c[0];peak=min(range(len(a)),key=lambda j:a[j][1]);ok=17<=peak<=23 and a[-1][1]>a[peak][1]
            else:ok=False
            graphs[q['id']]={'pass':ok,'curve_count':len(c)}
    draft=pg.evaluate("()=>Learning10.progress().draft")
    checks['all correct choices saved before submit']=bool(draft) and all(draft['answers'].get(q['id'])==q['answer'] for q in Q)
    pg.locator('[data-action10=finishExam]').click()
    events=pg.evaluate("()=>Learning10.progress().events.filter(e=>e.kind==='exam')")
    checks['submit confirmation explicitly accepted']=dialogs==['ส่งข้อสอบและดูเฉลย?']
    checks['all stored answer keys score correctly']=len(events)==180 and all(e['ok'] for e in events) and {e['qid']:e['choice'] for e in events}=={q['id']:q['answer'] for q in Q}
    checks['draft cleared after submit']=pg.evaluate("()=>Learning10.progress().draft===null")
    checks['persisted progress valid']=pg.evaluate("()=>Learning10.validate(JSON.parse(localStorage.getItem(Learning10.key)),true).events.length===180")
    print('EXAM EVENT DIAGNOSTICS',json.dumps({'before_submit':len(draft['answers']) if draft else 0,'after_submit':len(events),'correct':sum(e['ok'] for e in events),'dialogs':dialogs},ensure_ascii=False),flush=True)
    checks['all prompt option and visual presence matches']=all(all(r[k] for k in ('prompt_match','options_match','visual_match')) for r in rows)
    checks['all four rendered graph invariants']=len(graphs)==4 and all(g['pass'] for g in graphs.values())
    checks['no page errors']=not errors
    from qa_rc32_batch43 import check_distractors
    check_distractors(b,h,Q,fixture,R/'qa')
    b.close()
result={'checks':checks,'rows':rows,'graphs':graphs,'errors':errors,'limits':'Technical rendering and scoring plus selected graph shape invariants, not scientific distractor or manual visual certification.'}
(R/'qa/RC32_FULL_EXAM_RESULTS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print('FULL EXAM QA',json.dumps({'questions':len(rows),'options':len(rows)*5,'graphs':graphs,'checks':checks}),flush=True)
assert all(checks.values())

from qa_rc32_batch44 import verify as verify_batch44
verify_batch44(R,h,shim)

from qa_rc32_batch45 import verify as verify_batch45
verify_batch45(R,h,shim)

from qa_rc32_batch46 import verify as verify_batch46
verify_batch46(R,h,shim)

from qa_rc32_batch47 import verify as verify_batch47
verify_batch47(R,h,shim)

from qa_rc32_batch48 import verify as verify_batch48
verify_batch48(R,h,shim)

from qa_rc32_batch49 import verify as verify_batch49
verify_batch49(R,h,shim)

from qa_rc32_batch50 import verify as verify_batch50
verify_batch50(R,h,shim)

from qa_rc32_batch51 import verify as verify_batch51
verify_batch51(R,h,shim)

from qa_rc32_batch52 import verify as verify_batch52
verify_batch52(R,h,shim)

from qa_rc32_batch53 import verify as verify_batch53
verify_batch53(R,h,shim)
