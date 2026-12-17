"""Batch 43. Production SVG, two contact modes and real exam submission."""
import json


def check_routes(browser, html, out):
    specs = [
        ('s35', 'skin', 'merkel', 'sensory', 'M308 196 L285 225 V505 Q285 540 250 540 H150 V565'),
        ('s36', 'skin', 'ruffini', 'sensory', 'M340 369 L380 395 V510 Q380 548 345 548 H185 V565'),
        ('s37', 'overview', 'sensory', 'spinal', 'M280 322 V340 Q280 350 270 350 H190 Q180 350 180 340 V323'),
        ('s41', 'overview', 'sensory', 'brain', 'M304 322 V355 Q304 369 290 369 H248 Q230 369 230 387 V406 Q230 422 214 422 H76 Q60 422 60 406 V323'),
    ]
    errors, rows, groups = [], [], []
    for width, height, touch in [(1440, 900, False), (1024, 768, True)]:
        page = browser.new_page(viewport={'width': width, 'height': height}, has_touch=touch)
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.set_content(html, wait_until='domcontentloaded')
        page.locator('#startupNotice').wait_for(state='hidden')
        for eid, view, source, target, expected in specs:
            page.evaluate("""([view, source]) => {
                changeView(view); select(source,view);
                if (!arrows) $('toggleEdges').click();
            }""", [view,source])
            page.locator('#atlas').scroll_into_view_if_needed()
            info = page.evaluate("""([id,view,a,b,d]) => {
                const skin = view === 'skin', atlas=$('atlas');
                const g=atlas.querySelector('#edges [data-edge="'+id+'"]');
                const p=g.querySelector('.edgevisible'), hit=g.querySelector('path:not(.edgevisible)');
                const length=p.getTotalLength(), at=x=>p.getPointAtLength(x);
                const mat=p.getScreenCTM(), screen=q=>q.matrixTransform(mat);
                const box=el=>{
                    const r=el.getBoundingClientRect(), inv=mat.inverse();
                    const tl=new DOMPoint(r.left,r.top).matrixTransform(inv);
                    const br=new DOMPoint(r.right,r.bottom).matrixTransform(inv);
                    return {left:tl.x,top:tl.y,right:br.x,bottom:br.y};
                };
                const shape=k=>box(atlas.querySelector('[data-hit="'+k+'"] .shape'));
                const start=at(0), tip=at(length), prev=at(length-5), s=shape(a), t=shape(b);
                const terminal=tip.y-prev.y, marker=atlas.querySelector('#arr');
                const obstacles=skin
                    ? [...atlas.querySelectorAll('[data-hit="pacinian"] ellipse,[data-hit="pacinian"] path:not(.leader)')]
                    : [...atlas.querySelectorAll('[data-hit] text')];
                const boxes=obstacles.map(box), label=box(g.querySelector('text'));
                const textBoxes=[label];
                if(skin) textBoxes.push(box([...atlas.querySelectorAll('#drawing text')].find(x=>x.textContent==='Hypodermis')));
                const distance=(q,r)=>Math.hypot(Math.max(r.left-q.x,0,q.x-r.right),Math.max(r.top-q.y,0,q.y-r.bottom));
                const motor=skin?null:shape('somatic');
                let gap=Infinity, textGap=Infinity, motorGap=Infinity;
                // Half-unit steps. The half-stroke correction covers the transparent hit area.
                const steps=Math.ceil(2*length);
                for(let i=0;i<=steps;i++){
                    const q=at(i*length/steps);
                    for(const r of boxes)gap=Math.min(gap,distance(q,r));
                    for(const r of textBoxes)textGap=Math.min(textGap,distance(q,r));
                    if(motor)motorGap=Math.min(motorGap,distance(q,{left:(motor.left+motor.right)/2,
                        right:motor.right,top:350,bottom:motor.top}));
                }
                const click=screen(at(length*.5));
                const checks={
                    path:p.getAttribute('d')===d && hit.getAttribute('d')===d,
                    endpoints:E[id].a===a && E[id].b===b && state.view===view,
                    marker:p.getAttribute('marker-end')==='url(#arr)' && marker.getAttribute('orient')==='auto'
                        && marker.querySelector('path').getAttribute('d')==='M0 0 L8 4 L0 8Z'
                        && !p.hasAttribute('marker-start'),
                    startsBelow:start.x>s.left && start.x<s.right && Math.abs(start.y-s.bottom)<4 && at(5).y>start.y,
                    target:tip.x>t.left && tip.x<t.right && Math.abs(tip.x-prev.x)<.1 &&
                        (skin ? terminal>4 && tip.y>=t.top && tip.y<t.bottom :
                         terminal< -4 && Math.abs(tip.y-t.bottom)<3),
                    avoids:skin ? boxes.length>=4 && gap-Number(hit.getAttribute('stroke-width'))/2>10 :
                         boxes.length>=10 && gap>10,
                    clearLabel:boxes.every(r=>r.right<label.left||r.left>label.right||r.bottom<label.top||r.top>label.bottom),
                    skinLabelClear:!skin||textGap>=4, motorGap:motorGap>=10,
                    semantic:g.dataset.semantic===(skin?'TRANSDUCTION':'NEURAL'),
                    midpoint:document.elementFromPoint(click.x,click.y)?.closest('[data-edge]')===g
                };
                return {id,view,checks,gap,textGap,motorGap:skin?null:motorGap,terminal,click:[click.x,click.y]};
            }""", [eid, view, source, target, expected])
            info.update(width=width,height=height,touch=touch)
            if touch:
                page.locator('#atlas').screenshot(path=str(out/f'preview_b43_{eid}_before_tap.png'))
                page.touchscreen.tap(*info['click'])
            else:
                page.mouse.click(*info['click'])
            info['checks']['activation'] = page.evaluate("""id=>state.edge===id &&
                document.querySelector('.edgebox h3')?.textContent===E[id].label""",eid)
            info['capture'] = f'preview_b43_{eid}_{width}.png'
            page.locator('#atlas').screenshot(path=str(out/info['capture']))
            info['checks']['toggle'] = page.evaluate("""([id,want])=>{
                const find=()=>document.querySelector('#edges [data-edge="'+id+'"] .edgevisible');
                $('toggleEdges').click();const off=!find();$('toggleEdges').click();
                return off&&find()?.getAttribute('d')===want;
            }""",[eid,expected])
            rows.append(info)
        page.evaluate("()=>{changeView('skin');select('sensory','skin')}")
        page.locator('#atlas').screenshot(path=str(out/f'preview_b43_skin_group_{width}.png'))
        group=page.evaluate("""specs=>{
            const ids=['s32','s33','s34','s35','s36'];
            const edges=ids.map(id=>document.querySelector('#edges [data-edge="'+id+'"]'));
            const rects=edges.map(g=>g.querySelector('text').getBBox());
            const records=edges.map((g,i)=>{
                const p=g.querySelector('.edgevisible'), end=p.getPointAtLength(p.getTotalLength());
                const r=rects[i];
                const distinct=rects.every((b,k)=>i===k||r.x+r.width<b.x||b.x+b.width<r.x||
                    r.y+r.height<b.y||b.y+b.height<r.y);
                const pacinian=document.querySelector('[data-hit="pacinian"] text').getBBox();
                let labelGap=Infinity;
                for(let j=0;j<=Math.ceil(p.getTotalLength());j++){
                    const q=p.getPointAtLength(j), b=pacinian;
                    labelGap=Math.min(labelGap,Math.hypot(Math.max(b.x-q.x,0,q.x-b.x-b.width),
                        Math.max(b.y-q.y,0,q.y-b.y-b.height)));
                }
                return {id:ids[i],x:end.x,y:end.y,distinct,labelGap,ok:labelGap>=4 &&
                    p.hasAttribute('marker-end')===(i!==0) && distinct &&
                    Math.abs(end.x-[48,84,118,150,185][i])<0.1 && Math.abs(end.y-565)<0.1 &&
                    (i<3 || p.getAttribute('d')===specs[i-3][4])};
            });
            return records;
        }""",specs)
        groups.append(dict(width=width,records=group))
        if not all(x['ok'] for x in group):
            errors.append('Grouped skin label or terminal collision at '+str(width))
        isolated=page.evaluate("""specs=>{
            changeView('senses');
            const other=document.querySelector('#edges [data-edge="s41"] .edgevisible');
            return !!other && specs.every(([id,v,a,b,d])=>!flowRoutes[id] &&
                ![...document.querySelectorAll('#edges .edgevisible')].some(p=>p.getAttribute('d')===d));
        }""",specs)
        if not isolated:
            errors.append('View leak at '+str(width))
        page.close()
    (out/'RC32_ROUTE_RESULTS.json').write_text(json.dumps(dict(rows=rows,groups=groups,errors=errors),indent=2))
    failures=[(r['id'],r['width'],k) for r in rows for k,v in r['checks'].items() if not v]
    print('ROUTES',len(rows),'FAIL',failures,errors,flush=True)
    assert not failures and not errors and len(rows)==8


def check_distractors(browser, html, questions, fixture, out):
    """Score all four wrong choices per item through resumed drafts and UI submit."""
    rejected={q['id']:[] for q in questions}
    errors=[]
    for shift in range(1,5):
        choices={q['id']:(q['answer']+shift)%5 for q in questions}
        draft=dict(fixture['draft'],id='qa-negative-'+str(shift),answers=choices)
        stored={'human-biology-atlas-learning-v1':json.dumps(dict(fixture,draft=draft))}
        shim=('<script>window.__store='+json.dumps(stored)+';'
              'Object.defineProperty(window,"localStorage",{configurable:true,value:{'
              'getItem:k=>window.__store[k]??null,setItem:(k,v)=>{window.__store[k]=String(v)},'
              'removeItem:k=>delete window.__store[k]}});</script>')
        page=browser.new_page()
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('dialog',lambda d:d.accept() if d.message=='ส่งข้อสอบและดูเฉลย?' else d.dismiss())
        page.set_content(html.replace('<head>','<head>'+shim,1),wait_until='domcontentloaded')
        page.locator('#startupNotice').wait_for(state='hidden')
        for selector in ('[data-mode10=exam]','[data-action10=resumeExam]','[data-action10=finishExam]'):
            page.locator(selector).click()
        events=page.evaluate("Learning10.progress().events.filter(e=>e.kind==='exam')")
        assert len(events)==len(questions)
        for event in events:
            qid=event['qid']
            if event['ok'] is False and event['choice']==choices[qid]:
                rejected[qid].append(event['choice'])
        page.close()
    (out/'RC32_DISTRACTOR_RESULTS.json').write_text(json.dumps(dict(rejected=rejected,errors=errors),indent=2))
    assert not errors and len(rejected)==180 and all(
        len(rejected[q['id']])==4 and set(rejected[q['id']])==set(range(5))-{q['answer']} for q in questions)
    print('DISTRACTOR SCORING 720/720',flush=True)
