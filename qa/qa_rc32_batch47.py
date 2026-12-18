"""On the unmodified production DOM except for the timed-history fixture in the parent suite."""
import json, csv
from playwright.sync_api import sync_playwright

IDS = 'e120 e121 e135 e122 e124 e125 e126 e117 e128 e129 e130 e131 e132 e133'.split()
VIEWS = [(1440,960,False),(1024,768,True),(820,1180,True)]
KEY = [0,1,2,0,1,2,1,0,2,0]
ISLET = {'e21':('alpha','glucagon'),'e22':('beta','insulin'),'e23':('delta','soma_islet'),'e104':('soma_islet','alpha'),'e105':('soma_islet','beta')}
def verify(root,html,shim):
    out=root/'qa'
    data=dict(checks={},errors=[],screens=[],cards=[],quiz=[],links=[],svg=[])
    def dump():
        (out/'RC32_BATCH47_RESULTS.json').write_text(json.dumps(data,ensure_ascii=False,indent=1))
    with (root/'docs/RC32_BATCH46_INITIAL_QUEUE.csv').open(encoding='utf-8-sig') as f:
        focus=[r['id'] for r in csv.DictReader(f)if 3<=int(r['group_ref'][1:])<=9]
    assert len(focus)==17 and set(focus)==(set(IDS)-{'e120','e121'})|{'e104','e105','e115','e116','e118'}
    ids=focus+['e21','e22','e23','e120','e121']
    with sync_playwright() as pw:
        b=pw.chromium.launch(args=['--no-sandbox'])
        try:
            for w,h,touch in VIEWS:
                pg=b.new_page(viewport={'width':w,'height':h},has_touch=touch)
                pg.on('pageerror',lambda e:data['errors'].append(str(e)))
                pg.set_default_timeout(6500)
                pg.set_content(html.replace('<head>','<head>'+shim,1),wait_until='domcontentloaded')
                pg.locator('#startupNotice').wait_for(state='hidden')
                pg.context.set_offline(True)
                initial=pg.evaluate('JSON.stringify(Learning10.progress())')
                def click(selector):
                    el=pg.locator(selector)
                    if touch:el.tap()
                    else:el.click()
                def do(k):click('[data-lab47="'+k+'"]')
                def ck(k,val):data['checks'][str(w)+' '+k]=bool(val)
                def shot(k,selector='#learning'):
                    f=f'preview_B47_{w}_{k}.png'
                    pg.locator(selector).screenshot(path=str(out/f),animations='disabled')
                    data['screens'].append(f)
                print('B47 start',w,flush=True)
                pg.locator('#search').fill('อินซูลิน')
                click('#organlist [data-organ=insulin]')
                click('#detail [data-go47=insulin]')
                ck('node shortcut',pg.locator('#h47-0').input_value()=='0' and pg.locator('#h47-1').input_value()=='1')
                shot('pair')
                for k in ['0-1','2-9','3-7','4-5','0-6']:
                    do('pick'+k)
                    ck('preset '+k,[pg.locator('#h47-'+str(i)).input_value()for i in [0,1]]==k.split('-'))
                    if k=='3-7' or (k=='2-9' and w==1440):shot(k)
                for i,edge in enumerate(IDS):
                    pg.select_option('#h47-0',str(i))
                    item=pg.evaluate("""([w,i,id])=>{
                       const c=$('pair47-0'),s=c.querySelector('svg'),v=B47.items[i],mode=i<7?'membrane':i===7?'transporter':'inside';
                       const valid=[...s.querySelectorAll('text')].every(t=>{const b=t.getBBox();return b.x>=0&&b.y>=0&&b.x+b.width<=421&&b.y+b.height<=255});
                       const nodes=[...c.querySelectorAll('[data-open-node]')];
                       return {w,id,mode,valid,ok:valid&&v.id===id&&E[id].a===v.node&&E[id].b===(i<7?'memrec':'intrarec')&&s.dataset.mode47===mode&&s.dataset.off47==='0'&&
                         c.querySelector('[data-rel47]').dataset.rel47===id&&c.textContent.includes(v.effect)&&c.textContent.includes(v.note)&&
                         [...c.querySelectorAll('a')].length===v.refs.length&&nodes.every(x=>N[x.dataset.openNode])&&
                         [...c.querySelectorAll('button')].every(x=>x.getBoundingClientRect().height>=43)&&
                         $('learning').scrollWidth<=$('learning').clientWidth+2&&c.scrollWidth<=c.clientWidth+2};
                    }""",[w,i,edge])
                    do('off0')
                    item['isolated']=pg.locator('#pair47-0 [data-off47="1"]').count()==pg.locator('#pair47-1 [data-off47="0"]').count()==1 and 'ลดลง' in pg.locator('#pair47-0 .main47').inner_text()
                    if i in (0,7) and w==1440:shot('blocked'+str(i),'#pair47-0')
                    do('on0')
                    item['restore']=pg.locator('#pair47-0 [data-off47="0"]').count()==1
                    data['cards'].append(item)
                do('pick0-1');do('off1');pg.select_option('#h47-1','7')
                ck('right reset',pg.locator('#pair47-1 [data-off47="0"][data-mode47=transporter]').count()==1)
                do('tab1');do('sitee105')
                ck('islet beta','บีตา หลั่งอินซูลินลดลง' in pg.locator('#rc47 .main47').inner_text())
                shot('islet')
                do('edge-e105')
                ck('jump to beta',pg.evaluate("state.edge==='e105'&&state.view==='isletview'&&Learning10.mode()==='explore'"))
                click('#detail [data-go47=e105]')
                do('sitee104')
                ck('islet alpha','แอลฟา หลั่งกลูคากอนลดลง' in pg.locator('#rc47 .main47').inner_text())
                do('tab2')
                for i,key in enumerate(KEY):
                    if i:do('next')
                    ck('question '+str(i),pg.locator('[aria-current=step]').get_attribute('data-lab47')=='q'+str(i))
                    wrong=[x for x in range(3) if x!=key]
                    for x in wrong:
                        do('ans'+str(x))
                        assert pg.locator('.ans47:disabled').count()==3 and pg.locator('.no47').count()==1 and pg.locator('.yes47').get_attribute('data-lab47')=='ans'+str(key)
                        if i==0 and x==wrong[0]:
                            do('review')
                            ck('review to card',pg.locator('#h47-0').input_value()=='0')
                            do('tab2')
                            ck('review retained',pg.locator('.no47').count()==1)
                        do('repeat')
                    do('ans'+str(key))
                    data['quiz'].append(dict(w=w,i=i,key=key,wrong=wrong,ok=pg.locator('.yes47[aria-pressed=true]').count()==1 and 'ถูกต้อง' in pg.locator('#why47').inner_text() and pg.evaluate("$('learning').scrollWidth<=$('learning').clientWidth+2")))
                ck('tally','ถูก 10 จาก 10 ข้อ' in pg.locator('#rc47').inner_text())
                shot('quiz');do('again');ck('restart','ทำแล้ว 0 / 10' in pg.locator('#tally47').inner_text())
                do('exit');ck('return',pg.evaluate("state.edge==='e105'&&Learning10.mode()==='explore'"))
                click('[data-mode10=exam]');click('[data-lesson45=L08]');pg.select_option('#horm45','13')
                click('[data-answer45="1"][data-bit45="1"]')
                do('lesson');ck('L08 selected hormone',pg.locator('#h47-0').input_value()=='0')
                do('exit')
                ck('L08 resume',pg.locator('#horm45').input_value()=='13' and pg.locator('.cho44[aria-pressed=true]').count()==1)
                click('[data-mode10=exam]');do('launch');do('exit')
                ck('no draft mutation',initial==pg.evaluate('JSON.stringify(Learning10.progress())')and pg.locator('[data-action10=resumeExam]').count()==1)
                click('[data-mode10=explore]')
                data['links']+=pg.evaluate("""([w,ids])=>ids.map(id=>{
                  select(E[id].a);showEdge(id);const n=B47.links[id],c=document.querySelector('#detail .guide47');
                  return {w,id,ok:!!c&&c.textContent.includes(n.note)&&c.querySelector('button').dataset.go47===id&&
                   n.refs.every(k=>[...c.querySelectorAll('a')].some(a=>a.getAttribute('href')===B47.refs[k].url))&&
                   [...document.querySelectorAll('.edgebox [data-organ]')].map(a=>a.dataset.organ).join('/')===E[id].a+'/'+E[id].b&&
                   c.scrollWidth<=c.clientWidth+2};
                })""",[w,ids])
                for view,source,paths in [('isletview','islet',ISLET),('mechanism','peptide',{'e115':('peptide','memrec'),'e116':('steroid','intrarec'),'e118':('memrec','camp')})]:
                    pg.evaluate("([v,a])=>{select(a,v);if(!arrows)$('toggleEdges').click()}",[view,source])
                    pg.locator('#atlas').scroll_into_view_if_needed()
                    shot(view,'#atlas')
                    if view=='isletview':
                        # Match the actual leader endpoints to the nearest cell boundaries, including repeated cell types.
                        labels=pg.evaluate("""()=>{
                          const leaders=document.querySelector('#drawing > path.leader');
                          if(!leaders)return [];
                          const pts=leaders.getAttribute('d').match(/[0-9]+/g).map(Number);
                          const cells=Array.from(document.querySelectorAll('#drawing [data-hit] circle'));
                          const captions=Array.from(document.querySelectorAll('#drawing > text.label'));
                          const found=[];
                          for(let i=0;i<pts.length;i+=4){
                            const [x,y,u,v]=pts.slice(i,i+4);
                            const gap=c=>Math.hypot(c.cx.baseVal.value-u,c.cy.baseVal.value-v)-c.r.baseVal.value;
                            const dist=t=>Math.hypot(t.x.baseVal[0].value-x,t.y.baseVal[0].value-y);
                            const cell=cells.slice().sort((a,b)=>gap(a)-gap(b))[0];
                            const lab=captions.slice().sort((a,b)=>dist(a)-dist(b))[0];
                            found.push([lab.textContent.toLowerCase(),cell.closest('[data-hit]').dataset.hit,Math.abs(gap(cell))<4,dist(lab)<20]);
                          }
                          return found;
                        }""")
                        ck('three islet leaders',labels==[[k,k,True,True]for k in ['alpha','beta','delta']])
                    for id,(a,dest) in paths.items():
                        r=pg.evaluate("""([w,id,a,dest])=>{
                          const g=document.querySelector('#edges [data-edge='+id+']'),p=g.querySelector('.edgevisible'),n=p.getTotalLength(),m=p.getScreenCTM();
                          const dist=(q,k)=>Math.hypot(q.x-anchors[k][0],q.y-anchors[k][1]),s=p.getPointAtLength(0),t=p.getPointAtLength(n);
                          const pt=[.5,.35,.7,.2,.8].map(x=>p.getPointAtLength(n*x).matrixTransform(m)).find(q=>document.elementFromPoint(q.x,q.y)?.closest('[data-edge]')===g);
                          const stop=['e104','e105'].includes(id),mark=p.getAttribute('marker-end');
                          return {id,w,a,dest,x:pt?.x,y:pt?.y,d:p.getAttribute('d'),mark,ok:!!pt&&E[id].a===a&&E[id].b===dest&&dist(s,a)+dist(t,dest)<dist(t,a)+dist(s,dest)&&
                            mark===(stop?'url(#stop47)':'url(#arr)')&&g.dataset.semantic===B47.links[id].tag&&(!stop||!!$('stop47'))};
                        }""",[w,id,a,dest])
                        if 'x' in r:
                            if touch:pg.touchscreen.tap(r['x'],r['y'])
                            else:pg.mouse.click(r['x'],r['y'])
                        r['activated']=pg.evaluate("id=>state.edge===id",id)
                        data['svg'].append(r)
                    click('#toggleEdges');ck(view+' hidden',pg.locator('#edges [data-edge]').count()==0)
                    click('#toggleEdges');ck(view+' restored',pg.locator('#edges [data-edge]').count()==len(paths))
                dump()
                pg.close()
        finally:
            dump()
            b.close()
    bad=[k for k,v in data['checks'].items() if not v]+[x for g in ['cards','quiz','links','svg']for x in data[g]if not all(x.get(k,True) for k in ['ok','restore','isolated','activated'])]
    print('BATCH47',len(data['checks']),len(data['screens']),bad[:6],data['errors'],flush=True)
    assert not bad and not data['errors']
    assert [len(data[k])for k in ['cards','quiz','links','svg']]==[42,30,66,24]
