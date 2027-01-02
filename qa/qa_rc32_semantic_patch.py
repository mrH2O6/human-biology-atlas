from pathlib import Path
import json, time, re
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parent.parent
h=(R/'index.html').read_text()
patch=json.loads((R/'audit/rc32/SEMANTIC_PRESENTATION_PATCH.json').read_text())
classes={id:k for k,ids in patch['groups'].items() for id in ids}
results=[]
def ck(n,v):
    results.append({'test':n,'passed':bool(v)});print(n,bool(v),flush=True)
now=int(time.time()*1000)
legacy={'id':'legacy-q077','kind':'exam','node':'rightduct8','qid':'Q077','choice':3,'ok':True,'at':now-10000,'system':'i'}
fixture={'schema':1,'events':[legacy],'bookmarks':['rightduct8'],'draft':{'id':'rc32-q077','ids':['Q077'],'answers':{'Q077':3},'started':now-1000,'deadline':now+600000,'index':0}}
shim='<script>window.__store='+json.dumps({'human-biology-atlas-learning-v1':json.dumps(fixture)})+';Object.defineProperty(window,"localStorage",{configurable:true,value:{getItem:k=>window.__store[k]??null,setItem:(k,v)=>{window.__store[k]=String(v)},removeItem:k=>delete window.__store[k]}});</script>'
with sync_playwright() as pw:
    b=pw.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1180,'height':820})
    errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('dialog',lambda d:d.accept())
    pg.set_content(h.replace('<head>','<head>'+shim,1),wait_until='domcontentloaded')
    pg.locator('#startupNotice').wait_for(state='hidden',timeout=20000)
    ck('Legacy Q077 event and draft load',pg.evaluate("()=>Learning10.progress().events.some(e=>e.id==='legacy-q077'&&e.node==='rightduct8')&&Learning10.progress().draft.ids[0]==='Q077'"))
    pg.evaluate("()=>{$('search').value='__qa_no_match__';renderList()}")
    for id,k in classes.items():
        ck('Semantic detail '+id,pg.evaluate("""({id,k})=>{showEdge(id);const el=document.querySelector('.edgebox .rc32-semantic');return el?.dataset.semantic===k&&document.querySelector('.edgebox h3').textContent===E[id].label&&[...document.querySelectorAll('.edgebox [data-organ]')].map(x=>x.dataset.organ).join('|')===E[id].a+'|'+E[id].b}""",dict(id=id,k=k)))
    added={'s2':'OPTICAL','s3':'CAUSAL','s4':'CAUSAL','s5':'CAUSAL','s13':'NEURAL','s27':'STRUCTURE'}
    assert len(classes)==114 and set(added).isdisjoint(classes)
    endocrine47={**dict.fromkeys(['e104','e105'],'INHIBITION'),**dict.fromkeys(['e21','e22','e23'],'RELEASE'),'e118':'SIGNAL',
       **dict.fromkeys(['e115','e116','e117','e120','e121','e122','e124','e125','e126','e128','e129','e130','e131','e132','e133','e135'],'RECEPTOR')}
    assert len(endocrine47)==22 and not (endocrine47.keys()&(classes.keys()|added.keys()))
    renal48={'r4_%03d'%i:k for k,nums in {'URINE':[2,3,4,9,10,22],'PRODUCT':[21],'BLOOD':[11,12],'FILTER':[15],'FILTRATE':[16,17,18,19,20],'REABSORB':[23],'SECRETE':[24],'SIGNAL':[38],'CAUSAL':[39,51,89]}.items() for i in nums}
    assert len(renal48)==21 and not (renal48.keys()&(classes.keys()|added.keys()|endocrine47.keys()))
    ab49={k:v for v,items in {'REGULATE':'r4_058 r4_059 r4_064 r6_084','BUFFER':'r4_057 r6_083','COMPENSATE':'r4_060 r4_061 r4_062 r4_063','REACTION':'r6_064 r6_070','CATALYSIS':'r6_065','EXCHANGE':'r6_067','FLOW':'r6_066','NEURAL':'r6_072 r6_073 r6_076 r6_077 r6_078','FEEDBACK':'r6_080','CAUSAL':'r4_086 r6_071 r6_081 r6_082 r6_079'}.items()for k in items.split()}
    assert len(ab49)==26 and not(ab49.keys()&(classes.keys()|added.keys()|endocrine47.keys()|renal48.keys()))
    th50={k:v for v,items in {'NEURAL':'r4_065 r4_066 r4_067 r4_068 r4_069 r4_070','THERMAL':'r4_071 r4_072 r4_073 r4_074 v9_114','FEEDBACK':'r4_075 r4_076','PYROGEN':'r4_077 i8_130 i8_131','REGULATE':'i8_132','VASOMOTOR':'c5_080 c5_081','CLASS':'i8_129'}.items() for k in items.split()}
    assert len(th50)==20 and not(th50.keys()&(classes.keys()|added.keys()|endocrine47.keys()|renal48.keys()|ab49.keys()))
    nx51={'dg7_120':'REACTION','dg7_121':'N_CARRIER','r4_078':'REACTION','r4_079':'REACTION','r4_080':'N_DELIVERY','r4_081':'N_DELIVERY','r4_082':'N_DELIVERY','r4_034':'N_GRADIENT'}
    assert not(nx51.keys()&(classes.keys()|added.keys()|endocrine47.keys()|renal48.keys()|ab49.keys()|th50.keys()))
    ur52={'r4_083':'OBSTRUCTION','r4_084':'UTI_SITE','r4_085':'REPLACEMENT','r4_001':'URINE','r4_008':'STRETCH','r4_007':'NEURAL'}
    assert not(ur52.keys()&(classes.keys()|added.keys()|endocrine47.keys()|renal48.keys()|ab49.keys()|th50.keys()|nx51.keys()))
    ep53={'r4_087':'EPO_LIMIT','r6_089':'OXYGEN_SENSE','e32':'RELEASE','c5_084':'MARROW_SITE','c5_085':'RBC_OUTPUT','c5_086':'STRUCTURE'}
    assert not(ep53.keys()&(classes.keys()|added.keys()|endocrine47.keys()|renal48.keys()|ab49.keys()|th50.keys()|nx51.keys()|ur52.keys()))
    water54={'r4_040':'OSMO_DRIVE','r4_041':'CAUSAL','r4_091':'WATER_CORRECTION','r4_035':'OSMO_SENSE','r4_036':'NEURAL','r4_088':'REGULATE','r4_090':'WATER_CORRECTION','l1':'AXON_CARGO','l2':'RELEASE','l3':'HORMONE_TARGET','r4_032':'OSMOTIC_FORCE','l5':'FEEDBACK'}
    assert not(water54.keys()&(classes.keys()|added.keys()|endocrine47.keys()|renal48.keys()|ab49.keys()|th50.keys()|nx51.keys()|ur52.keys()|ep53.keys()))
    circ55={'c5_001': 'COMPARE55', 'c5_002': 'CLASS55', 'c5_003': 'CLASS55', 'c5_004': 'CLASS55', 'c5_005': 'CLASS55', 'c5_006': 'EXAMPLE55', 'c5_007': 'EXAMPLE55', 'c5_008': 'EXAMPLE55', 'c5_009': 'EXAMPLE55', 'r6_011': 'AIR55', 'c5_015': 'BLOOD', 'c5_016': 'BLOOD', 'c5_017': 'BLOOD', 'c5_018': 'BLOOD', 'c5_019': 'BLOOD'}
    assert not(circ55.keys()&(classes.keys()|added.keys()|endocrine47.keys()|renal48.keys()|ab49.keys()|th50.keys()|nx51.keys()|ur52.keys()|ep53.keys()|water54.keys()))
    ctrl56={'c5_046': 'NAV56', 'c5_056': 'NEURAL', 'c5_057': 'NEURAL', 'c5_058': 'NEURAL', 'e90': 'NEURAL', 'e19': 'RELEASE', 'e20': 'RELEASE', 'c5_059': 'HORMONE_TARGET', 'c5_047': 'ELECTRIC56', 'c5_048': 'ELECTRIC56', 'c5_049': 'ELECTRIC56', 'c5_114': 'CAUSAL', 'c5_110': 'MATH56', 'c5_111': 'MATH56', 'c5_108': 'MATH56', 'c5_109': 'MATH56'}
    assert not(ctrl56.keys()&(classes.keys()|added.keys()|endocrine47.keys()|renal48.keys()|ab49.keys()|th50.keys()|nx51.keys()|ur52.keys()|ep53.keys()|water54.keys()|circ55.keys()))
    flow57={'c5_078': 'RADIUS57', 'c5_079': 'AREA57', 'c5_112': 'PRESSURE57', 'c5_113': 'PRESSURE57', 'c5_115': 'STRETCH', 'c5_116': 'STRETCH', 'c5_117': 'NEURAL', 'c5_118': 'NEURAL', 'c5_119': 'NEURAL', 'c5_120': 'CAUSAL', 'c5_121': 'CAUSAL', 'c5_131': 'FEEDBACK', 'c5_132': 'FEEDBACK'}
    assert not(flow57.keys()&(classes.keys()|added.keys()|endocrine47.keys()|renal48.keys()|ab49.keys()|th50.keys()|nx51.keys()|ur52.keys()|ep53.keys()|water54.keys()|circ55.keys()|ctrl56.keys()))
    gas58={'r6_050': 'OGAS58', 'r6_051': 'CGAS58', 'r6_052': 'OGAS58', 'r6_053': 'CGAS58', 'r6_054': 'GRAD58', 'r6_055': 'GRAD58', 'c5_087': 'LOAD58', 'c5_088': 'UNLOAD58', 'c5_089': 'LEVEL58', 'c5_091': 'GLOBIN58', 'r6_058': 'SITE58', 'r6_056': 'LOAD58', 'r6_057': 'UNLOAD58', 'r6_059': 'READ58', 'r6_060': 'SHIFT58', 'r6_061': 'SHIFT58', 'r6_062': 'SHIFT58', 'r6_063': 'SHIFT58'}
    assert not(gas58.keys()&(classes.keys()|added.keys()|endocrine47.keys()|renal48.keys()|ab49.keys()|th50.keys()|nx51.keys()|ur52.keys()|ep53.keys()|water54.keys()|circ55.keys()|ctrl56.keys()|flow57.keys()))
    abo59={'c5_092': 'AGGL59', 'c5_093': 'AGGL59', 'c5_094': 'AGGL59', 'c5_095': 'RISK59', 'i8_094': 'SECRETE59', 'i8_095': 'BIND59', 'i8_097': 'AGGL59', 'i8_107': 'PLACENTA59', 'v9_115': 'PLACENTA59'}
    assert not(abo59.keys()&(classes.keys()|added.keys()|endocrine47.keys()|renal48.keys()|ab49.keys()|th50.keys()|nx51.keys()|ur52.keys()|ep53.keys()|water54.keys()|circ55.keys()|ctrl56.keys()|flow57.keys()|gas58.keys()))
    clot60={'c5_096': 'TRIGGER60', 'c5_097': 'TRIGGER60', 'c5_099': 'TRIGGER60', 'c5_098': 'BUILD60', 'c5_107': 'BOOST60', 'c5_100': 'ACT60', 'c5_101': 'CHANGE60', 'c5_106': 'BOOST60', 'c5_102': 'ACT60', 'c5_103': 'CHANGE60', 'c5_104': 'BUILD60', 'c5_105': 'BUILD60'}
    assert not(clot60.keys()&(classes.keys()|added.keys()|endocrine47.keys()|renal48.keys()|ab49.keys()|th50.keys()|nx51.keys()|ur52.keys()|ep53.keys()|water54.keys()|circ55.keys()|ctrl56.keys()|flow57.keys()|gas58.keys()|abo59.keys()))
    pressure61={'c5_122': 'START61', 'c5_123': 'UP61', 'c5_124': 'START61', 'c5_125': 'DOWN61', 'r4_042': 'START61', 'r4_044': 'SOURCE61', 'r4_045': 'SOURCE61', 'r4_046': 'ENZYME61', 'r4_047': 'SUB61', 'r4_048': 'SUB61', 'r4_049': 'ENZYME61', 'r4_050': 'START61', 'r4_052': 'UP61', 'r4_053': 'UP61', 'r4_054': 'NEG61', 'r4_055': 'UP61', 'r4_056': 'BRAKE61'}
    assert not(pressure61.keys()&(classes.keys()|added.keys()|endocrine47.keys()|renal48.keys()|ab49.keys()|th50.keys()|nx51.keys()|ur52.keys()|ep53.keys()|water54.keys()|circ55.keys()|ctrl56.keys()|flow57.keys()|gas58.keys()|abo59.keys()|clot60.keys()))
    coronary62={'c5_027': 'SUPPLY62', 'c5_028': 'SUPPLY62', 'c5_029': 'RETURN62', 'c5_030': 'RETURN62', 'c5_031': 'RETURN62', 'c5_128': 'NARROW62', 'c5_129': 'RISK62'}
    assert not(coronary62.keys()&(classes.keys()|added.keys()|endocrine47.keys()|renal48.keys()|ab49.keys()|th50.keys()|nx51.keys()|ur52.keys()|ep53.keys()|water54.keys()|circ55.keys()|ctrl56.keys()|flow57.keys()|gas58.keys()|abo59.keys()|clot60.keys()|pressure61.keys()))
    gas63={'r6_001': 'TYPE63', 'r6_002': 'TYPE63', 'r6_005': 'TYPE63', 'r6_003': 'TYPE63', 'r6_009': 'FLOW63', 'r6_004': 'TYPE63', 'r6_010': 'OPEN63', 'r6_006': 'TYPE63', 'r6_012': 'OPEN63', 'r6_013': 'VENT63', 'r6_007': 'TYPE63', 'r6_008': 'TYPE63'}
    assert len(gas63)==12 and not (gas63.keys() & set({**classes,**added,**endocrine47,**renal48,**ab49,**th50,**nx51,**ur52,**ep53,**water54,**circ55,**ctrl56,**flow57,**gas58,**abo59,**clot60,**pressure61,**coronary62}))
    air64={'r6_020': 'PART64', 'r6_014': 'IN64', 'r6_015': 'IN64', 'r6_021': 'GUARD64', 'r6_016': 'IN64', 'r6_017': 'IN64', 'r6_018': 'IN64', 'r6_019': 'IN64', 'r6_022': 'LINING64'}
    assert len(air64)==9 and not (air64.keys() & set({**classes,**added,**endocrine47,**renal48,**ab49,**th50,**nx51,**ur52,**ep53,**water54,**circ55,**ctrl56,**flow57,**gas58,**abo59,**clot60,**pressure61,**coronary62,**gas63}))
    sac65={'r6_023': 'COVER65', 'r6_024': 'UNIT65', 'r6_025': 'WALL65', 'r6_028': 'WALL65', 'r6_029': 'WALL65', 'r6_026': 'MAKE65', 'r6_027': 'LOWER65', 'r6_030': 'CLEAN65'}
    assert len(sac65)==8 and not (sac65.keys() & set({**classes,**added,**endocrine47,**renal48,**ab49,**th50,**nx51,**ur52,**ep53,**water54,**circ55,**ctrl56,**flow57,**gas58,**abo59,**clot60,**pressure61,**coronary62,**gas63,**air64}))
    pump66={'r6_031': 'DRIVE66', 'r6_032': 'DRIVE66', 'r6_033': 'CHANGE66', 'r6_034': 'DRIVE66', 'r6_035': 'DRIVE66', 'r6_036': 'CHANGE66', 'r6_037': 'CHANGE66'}
    assert len(pump66)==7 and ab49['r6_079']=='CAUSAL'
    cap67={'r6_038': 'PART67', 'r6_039': 'PART67', 'r6_040': 'PART67', 'r6_041': 'PART67', 'r6_042': 'PART67', 'r6_043': 'PART67', 'r6_044': 'PART67', 'r6_045': 'PART67', 'r6_046': 'PART67', 'r6_047': 'FACTOR67', 'r6_048': 'FACTOR67'}
    assert len(cap67)==11 and not set(cap67).intersection({**classes,**added,**endocrine47,**renal48,**ab49,**th50,**nx51,**ur52,**ep53,**water54,**circ55,**ctrl56,**flow57,**gas58,**abo59,**clot60,**pressure61,**coronary62,**gas63,**air64,**sac65,**pump66})
    oral76={'dg7_022': 'HELP76', 'dg7_023': 'RELEASE', 'dg7_024': 'HELP76', 'dg7_025': 'HELP76', 'dg7_027': 'COORD76', 'dg7_028': 'FLOW', 'dg7_029': 'DRIVE66'}
    gut75={f'dg7_{j:03d}':'FLOW' for j in range(7,21)}
    feed74={'dg7_001': 'COMPARE55', 'dg7_002': 'FLOW', 'dg7_003': 'FLOW', 'dg7_004': 'FLOW', 'dg7_005': 'FLOW', 'dg7_006': 'FLOW'}
    pleura73={'r6_092':'CAUSAL','r6_093':'HORMONE_TARGET'}
    work72={'r6_088':'CAUSAL','r6_090':'CAUSAL','r6_091':'CAUSAL'}
    disease71={'r6_085':'CAUSAL','r6_086':'CAUSAL','r6_087':'COMPETE71'}
    sites69={'r6_074':'SITE69','r6_075':'SITE69'}
    assert not set(sites69).intersection({**classes,**added,**endocrine47,**renal48,**ab49,**th50,**nx51,**ur52,**ep53,**water54,**circ55,**ctrl56,**flow57,**gas58,**abo59,**clot60,**pressure61,**coronary62,**gas63,**air64,**sac65,**pump66,**cap67})
    ck('114 priority plus 6 sensory, 22 endocrine, 21 renal, 26 acid-base and 20 thermoregulation plus 8 nitrogen , 6 urinary , 6 erythropoiesis , 12 water , 15 comparative circulation , 16 cardiac control , 13 hemodynamic , 18 gas transport , 9 blood group and immune , 12 hemostasis , 17 additional pressure and 7 coronary links plus 12 animal gas exchange , 9 airway and 8 lung and 7 additional breathing and 11 volume and 2 receptor locations and 3 respiratory mechanisms plus altitude, exercise and two pleural and bronchiolar links and 6 comparative digestion and 14 human digestive links and 7 oral additions',pg.evaluate("()=>Object.fromEntries(DATA.links.filter(e=>rc32Semantic(e)).map(e=>[e.id,rc32Semantic(e).key]))")=={**classes,**added,**endocrine47,**renal48,**ab49,**th50,**nx51,**ur52,**ep53,**water54,**circ55,**ctrl56,**flow57,**gas58,**abo59,**clot60,**pressure61,**coronary62,**gas63,**air64,**sac65,**pump66,**cap67,**sites69,**disease71,**work72,**pleura73,**feed74,**gut75,**oral76})
    # Check actual SVG DOM on every rendered edge in default and endpoint views.
    style=pg.evaluate("""()=>{const seen=new Set(),bad=[];function capture(){for(const g of document.querySelectorAll('#edges [data-edge]')){const e=E[g.dataset.edge],sem=rc32Semantic(e);if(!sem)continue;const p=g.querySelector('.edgevisible');seen.add(e.id);if(!p||g.dataset.semantic!==sem.key||p.hasAttribute('marker-end')!==sem.arrow||(sem.dash&&p.getAttribute('stroke-dasharray')!==sem.dash))bad.push(e.id+'@'+state.view)}}if(!arrows)$('toggleEdges').click();for(const v of Object.keys(VIEWS)){changeView(v);capture();const ends=[...new Set(DATA.links.filter(e=>rc32Semantic(e)&&anchors[e.a]&&anchors[e.b]).flatMap(e=>[e.a,e.b]))];for(const id of ends){select(id,v);capture()}}return {seen:[...seen],bad}}""")
    ck('Rendered semantic styles match overlay',bool(style['seen']) and not style['bad'])
    print('STYLE unique visible',len(style['seen']),'mismatches',style['bad'],flush=True)
    pg.locator('[data-mode10=exam]').click()
    pg.locator('[data-action10=resumeExam]').click()
    pg.locator('[data-action10=finishExam]').click()
    ck('Q077 exam review links correct thoracic duct',pg.locator('#learnContent [data-open-node=thoracic7]').count()==1 and pg.locator('#learnContent [data-open-node=rightduct8]').count()==0)
    ck('Q077 question identity and score unchanged',pg.evaluate("()=>{let q=Learning10.questions().find(x=>x.id==='Q077');let p=Learning10.progress();return q.node==='rightduct8'&&q.answer===3&&p.events.some(e=>e.id==='legacy-q077'&&e.ok)&&p.events.some(e=>e.qid==='Q077'&&e.id!=='legacy-q077'&&e.ok&&e.node==='rightduct8')}"))
    pg.locator('#learnContent [data-open-node=thoracic7]').click()
    ck('Q077 review click reaches thoracic duct',pg.evaluate("()=>state.id==='thoracic7'&&Learning10.mode()==='explore'"))
    # Independent semantic expectations for actual simulation output. These
    # assert selected directional/formula invariants, not full physiology.
    cases=[
    ('AP phase ordering',"""()=>{let s=Learning10.simulations[0];return [0,1,2,3,4].map(phase=>s.calc({phase}).metrics[1][1]).join('|')==='-70 mV|-55 mV|30 mV|-60 mV|-80 mV'}"""),
    ('Glucose opposite hormone responses',"""()=>{let s=Learning10.simulations[1];return s.calc({state:0}).metrics[0][1]==='ลด'&&s.calc({state:2}).metrics[0][1]==='เพิ่ม'&&s.calc({state:2}).metrics[1][1]==='ลด'}"""),
    ('ADH high osmolality raises water retention',"""()=>{let m=Learning10.simulations[2].calc({state:2}).metrics;return m[0][1]==='เพิ่ม'&&m[1][1]==='เพิ่ม'&&m[2][1]==='ลด'&&m[3][1]==='เพิ่ม'}"""),
    ('Thyroid negative feedback',"""()=>{let s=Learning10.simulations[3];return s.calc({state:2}).metrics.slice(0,2).every(x=>x[1]==='ลด')&&s.calc({state:0}).metrics.slice(0,2).every(x=>x[1]==='เพิ่ม')}"""),
    ('CO units formula',"""()=>Learning10.simulations[4].calc({hr:100,sv:70}).metrics[0][1]==='7.00 L/min'"""),
    ('Breathing pressure gradient',"""()=>{let s=Learning10.simulations[5];return s.calc({phase:2}).metrics[1][1]==='ต่ำกว่า'&&s.calc({phase:0}).metrics[1][1]==='สูงกว่า'&&s.calc({phase:1}).metrics[2][1]==='ไม่ไหล'}"""),
    ('Lung volume formulas',"""()=>Learning10.simulations[6].calc({tv:.5,irv:3,erv:1.1,rv:1.2}).metrics.map(x=>x[1]).join('|')==='4.6 L|5.8 L|2.3 L|3.5 L'"""),
    ('O2 right shift decreases saturation',"""()=>{let s=Learning10.simulations[7],f=shift=>parseFloat(s.calc({po:40,shift}).metrics[0][1]);return f(0)>f(1)&&f(1)>f(2)}"""),
    ('Enzyme illustrative optimum',"""()=>{let s=Learning10.simulations[8],f=ph=>parseFloat(s.calc({enzyme:0,ph,temp:37}).metrics[1][1]);return f(2)>f(7)&&f(2)===100}"""),
    ('Immune repeat response labels',"""()=>{let s=Learning10.simulations[9];return s.calc({repeat:0}).metrics[0][1]==='Primary'&&s.calc({repeat:1}).metrics[0][1]==='Primary + Secondary'}"""),
    ('Cycle phase labels',"""()=>{let s=Learning10.simulations[10];return s.calc({day:3}).metrics[0][1].includes('Menstruation')&&s.calc({day:14}).metrics[0][1]==='Periovulatory'&&s.calc({day:21}).metrics[0][1]==='Luteal'}"""),
    ('Sarcomere shortening constant A band',"""()=>{let s=Learning10.simulations[11],a=s.calc({c:0}).metrics,z=s.calc({c:100}).metrics;return a[1][1]===z[1][1]&&[0,2,3].every(i=>parseFloat(a[i][1])>parseFloat(z[i][1]))}""")]
    for name,fn in cases:ck(name,pg.evaluate(fn))
    ck('No page errors',not errors)
    b.close()
(R/'qa'/'RC32_SEMANTIC_PATCH_RESULTS.json').write_text(json.dumps({'checks':results,'rendered_style_coverage':style,'limits':'Selected simulation invariants and rendered styles only; not academic certification'},ensure_ascii=False,indent=2))
print('SEMANTIC PATCH TOTAL',len(results),'PASS',sum(x['passed'] for x in results),flush=True)
if not all(x['passed'] for x in results):raise SystemExit(1)
