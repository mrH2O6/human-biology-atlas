"""Offline Sensory Lab. Test the production DOM with a pre-existing Exam draft.
Synthetic input exercises UI behavior only. No physiological results are inferred.
"""
import json
from playwright.sync_api import sync_playwright

ROUTES={
    's2':('lens','retina','OPTICAL','M209 320 H393'),
    's3':('ciliary','zonule','CAUSAL','M151 240 L183 251'),
    's4':('zonule','lens','CAUSAL','M179 389 L199 377'),
    's5':('iris','pupil','CAUSAL','M149 279 L153 313'),
    's27':('olfepi','olfneuron','STRUCTURE','M167 268 L57 412 Q9 450 9 476 V577 Q9 603 36 603 H149'),
    's28':('olfneuron','olfbulb','NEURAL','M165 498 Q171 449 168 410 V337 Q172 301 230 262 L225 208')}
PATHS={'s10':('optic','thalamus'),'s11':('thalamus','occipital'),'s12':('optic','midbrain'),'s13':('midbrain','iris')}
VIEWS=[(1440,960,False),(1024,768,True),(820,1180,True)]
def verify(root,html,shim):
    out=root/'qa'
    log=dict(checks={},errors=[],screens=[],paths=[],layouts=[])
    def dump():
        (out/'RC32_BATCH46_RESULTS.json').write_text(json.dumps(log,ensure_ascii=False,indent=1))
    with sync_playwright() as pw:
        browser=pw.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                p=browser.new_page(viewport={'width':w,'height':h},has_touch=touch)
                p.set_default_timeout(5500)
                p.on('pageerror',lambda e:log['errors'].append(str(e)))
                p.set_content(html.replace('<head>','<head>'+shim,1),wait_until='domcontentloaded')
                p.locator('#startupNotice').wait_for(state='hidden')
                p.context.set_offline(True)
                initial=p.evaluate('JSON.stringify(Learning10.progress())')
                def click(sel):
                    el=p.locator(sel)
                    if touch:el.tap()
                    else:el.click()
                def do(k):click('[data-s46="'+k+'"]')
                def ck(k,v):log['checks'][str(w)+' '+k]=bool(v)
                def shot(t,s='#learning'):
                    f=f'preview_B46_{w}_{t}.png'
                    p.locator(s).screenshot(path=str(out/f),animations='disabled')
                    log['screens'].append(f)
                def layout(k):
                    item=p.evaluate("""k=>{
                      const u=$('obs46'),l=$('learning'),svg=u.querySelector('svg');
                      const within=!svg||[...svg.querySelectorAll('text')].every(t=>{let b=t.getBBox();return b.x>=0&&b.x+b.width<=560});
                      const links=[...u.querySelectorAll('a')];
                      const height=Math.min(...[...u.querySelectorAll('button')].map(b=>b.getBoundingClientRect().height));
                      return {k,width:innerWidth,height,within,ok:height>=43&&within&&links.length>=3&&links.every(x=>x.protocol==='https:')&&
                       l.scrollWidth<=l.clientWidth+2&&u.scrollWidth<=u.clientWidth+2&&u.querySelectorAll('.tabs46 button[aria-pressed=true]').length===1};
                    }""",k)
                    log['layouts'].append(item)
                def quiz(i):
                    ans=[0,1,1,0,0][i]
                    do('quiz'+str(1-ans))
                    ck('negative '+str(i),'ลองทวน' in p.locator('.rec46 [role=status]').inner_text())
                    do('quiz'+str(ans))
                    ck('positive '+str(i),'ถูกต้อง' in p.locator('.rec46 [role=status]').inner_text())
                print('B46 START',w,flush=True)
                p.locator('#search').fill('จุดบอด')
                click('#organlist [data-organ=blindspot]')
                click('#detail [data-obs46="0"]')
                ck('right default',p.locator('#probe46').get_attribute('cx')=='160')
                do('plus')
                ck('increase',p.locator('#probe46').get_attribute('cx')=='162')
                do('dot0')
                p.locator('#dist46').press('End')
                ck('right end',p.locator('#probe46').get_attribute('cx')=='524')
                do('dot1');do('eye1');do('dot2')
                p.locator('#dist46').press('End')
                ck('left end',p.locator('#probe46').get_attribute('cx')=='36')
                p.locator('#dist46').press('Home')
                ck('left start',p.locator('#probe46').get_attribute('cx')=='482')
                do('minus');do('dot0')
                ck('clamped',p.locator('#value46').inner_text()=='30')
                ck('split',p.locator('.meter46 strong').all_text_contents()==['2','0'])
                do('undo');do('eye0')
                ck('undo + retained',p.locator('.log46 li').count()==3 and p.locator('.meter46 strong').all_text_contents()==['2','1'] and p.locator('#value46').inner_text()=='476')
                quiz(0);layout('dot');shot('dot');do('new')
                ck('clear',p.locator('.log46 li').count()==0 and p.locator('[data-s46=undo]').is_disabled())
                do('exit')
                ck('return node',p.evaluate("state.id==='blindspot'&&Learning10.mode()==='explore'"))
                click('#detail [data-focus45=L04]');click('[data-answer45="0"][data-bit45="0"]')
                do('from45');do('tab1');do('rings');do('tab2');p.wait_for_timeout(1150)
                ck('cancel on switch',p.locator('[data-s46=begin]').count()==1 and p.locator('#rings46').count()==0)
                do('tab1');do('rings')
                p.wait_for_function("()=>document.querySelectorAll('#rings46 g').length===2")
                rots=p.evaluate(r"""()=>[...document.querySelectorAll('#rings46 g')].map(x=>Number(x.getAttribute('transform').match(/rotate\((\d+)\)/)[1])/90)""")
                p.locator('[data-s46=dir00]').wait_for()
                ck('answer blocked',p.locator('[data-s46=answer]').is_disabled())
                do('dir0'+str(rots[0]));do('dir1'+str((rots[1]+1)%4))
                layout('rings')
                if w==1440:shot('guess')
                do('answer')
                ck('per-side scoring',p.locator('.meter46 strong').all_text_contents()==['1 / 1','0 / 1'])
                do('rings');do('skip')
                ck('skip',p.locator('.meter46 strong').all_text_contents()==['1 / 1','0 / 1'])
                quiz(1);shot('rings');do('new');do('exit')
                ck('L04 draft',p.locator('#unit45 .cho44[aria-pressed=true]').count()==1)
                do('from45');do('tab2');do('mm8');do('begin')
                tally={};first=p.locator('#instruction46').inner_text()
                do('touch1');do('unstep')
                ck('undo restores trial',p.locator('#instruction46').inner_text()==first)
                for i in range(12):
                    t=p.locator('#instruction46').inner_text()
                    tally[t]=tally.get(t,0)+1
                    do('touch2' if '2 จุด' in t else 'touch1')
                    if i==5:shot('touch')
                ck('balanced',len(tally)==4 and set(tally.values())=={3} and sum('8 มม.' in t for t in tally)==2)
                ck('counts',p.locator('.meter46').all_text_contents()[0].count('3/3')==2 and p.locator('.meter46').all_text_contents()[1].count('3/3')==2)
                quiz(2);layout('touch');do('new');do('tab3')
                for i,rx in [('0','24'),('1','40')]:
                    do('near'+i)
                    ck('lens '+i,p.locator('#lens46').get_attribute('rx')==rx and ('ลดลง' if i=='1' else 'เพิ่มขึ้น') in p.locator('.chain46').inner_text())
                    layout('lens'+i);shot('lens'+i)
                quiz(3);do('tab4');quiz(4)
                for id,(a,b) in dict(**PATHS,s3=('ciliary','zonule'),s4=('zonule','lens')).items():
                    do('tab4' if id in PATHS else 'tab3')
                    if id in PATHS:do('path'+str(int(id in ['s12','s13'])))
                    if id in ['s10','s12']:
                        layout(id);shot(id)
                    do('edge'+id)
                    ck('link '+id,p.evaluate("""([id,a,b])=>state.id===a&&state.edge===id&&E[id].b===b&&
                      [...document.querySelectorAll('.edgebox [data-organ]')].map(x=>x.dataset.organ).join('/')===a+'/'+b""",[id,a,b]))
                    if w==1440:shot(id+'detail','#detail')
                    click('[data-mode10=exam]');do('launch')
                do('exit')
                ck('exam isolation',p.locator('[data-action10=resumeExam]').count()==1 and initial==p.evaluate('JSON.stringify(Learning10.progress())'))
                click('[data-mode10=explore]')
                for id,(a,b,sem,expected) in ROUTES.items():
                    p.evaluate("""a=>{select(a);if(!arrows)$('toggleEdges').click()}""",a)
                    p.locator('#atlas').scroll_into_view_if_needed()
                    r=p.evaluate("""([id,a,b,sem,d])=>{
                      const g=document.querySelector('#edges [data-edge="'+id+'"]'),p=g.querySelector('.edgevisible');
                      const l=p.getTotalLength(),s=p.getPointAtLength(0),t=p.getPointAtLength(l);
                      const dist=(pt,key)=>Math.hypot(pt.x-anchors[key][0],pt.y-anchors[key][1]);
                      const f=dist(s,a)+dist(t,b),rev=dist(s,b)+dist(t,a);
                      const candidates=[.5,.3,.7,.1,.9].map(x=>p.getPointAtLength(x*l).matrixTransform(p.getScreenCTM()));
                      const q=candidates.find(x=>document.elementFromPoint(x.x,x.y)?.closest('[data-edge]')===g);
                      return {id,a,b,width:innerWidth,sem,d:p.getAttribute('d'),f,rev,x:q?.x,y:q?.y,ok:!!q&&E[id].a===a&&E[id].b===b&&g.dataset.semantic===sem&&f<rev&&
                        p.getAttribute('d')===d&&p.hasAttribute('marker-end')===(id!=='s27')&&g.getAttribute('aria-label')===E[id].label};
                    }""",[id,a,b,sem,expected])
                    if 'x' in r:
                        if touch:p.touchscreen.tap(r['x'],r['y'])
                        else:p.mouse.click(r['x'],r['y'])
                    r['activated']=p.evaluate('id=>state.edge===id',id)
                    log['paths'].append(r)
                    if w==1440 or id in ['s4','s27']:shot('path'+id,'#atlas')
                    dump()
                click('#toggleEdges');ck('hide',not p.locator('#edges [data-edge]').count())
                click('#toggleEdges');ck('show',p.locator('#edges [data-edge=s28]').count()==1)
                print('B46 DONE',w,flush=True)
                p.close()
        finally:
            browser.close()
            dump()
    bad=[k for k,v in log['checks'].items() if not v]+[x for x in log['layouts'] if not x['ok']]+[x for x in log['paths'] if not x['ok'] or not x['activated']]
    print('BATCH46',len(log['checks']),len(log['layouts']),len(log['paths']),bad,log['errors'],flush=True)
    assert not bad and not log['errors'] and len(log['paths'])==18 and len(log['layouts'])==21 and len(log['checks'])>=100
