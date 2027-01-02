// Offline unit/regression runner. A small in-memory element adapter, not a browser.
// node qa/qa_rc32_local46.cjs [output directory] [index.html] [Batch51 index.html]
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const out=process.argv[2]||path.join(__dirname,'output46'), app=process.argv[3]||path.join(__dirname,'../index.html');
fs.mkdirSync(out,{recursive:true});
const html=fs.readFileSync(app,'utf8');
const report={scope:'Node VM with event and element doubles. No browser layout, touch hardware, service worker network or psychophysics.',checks:[],nodes:[],edges:[],views:[],quiz:[],routes:[],sim:[]};
function check(k,x){assert(x,k);report.checks.push(k)}
const read=(h,id)=>h.split('<script id="'+id+'" type="application/json">')[1].split('</script>')[0];
const bank=JSON.parse(read(html,'questionBank10'));
const fixture=(shift=0)=>({schema:1,bookmarks:['lens','optic'],events:[{id:'old',kind:'recall',at:Date.now()-50000,node:'lens',rating:2,ok:true}],draft:{id:'sample',started:Date.now()-10000,deadline:Date.now()+1200000,index:0,ids:bank.map(q=>q.id),answers:Object.fromEntries(bank.map(q=>[q.id,(q.answer+shift)%5]))}});
function run(h,shift=0){
 const data=new Map(),timers=[];
 const get=k=>{if(!data.has(k))data.set(k,new Elem(k));return data.get(k)};
 class Elem{
  constructor(id,attrs=''){this.id=id;this.attributes={};this.listeners={};this.style={};this.dataset={};this.textContent='';this._html='';this.classList={toggle(){},add(){},remove(){}};this.value='';this.isConnected=true;
   for(const m of attrs.matchAll(/([\w-]+)="([^"]*)"/g))this.setAttribute(m[1],m[2]);
   this.disabled=/\sdisabled(?:\s|>|$)/.test(attrs);
  }
  set value(v){this._v=this.id==='dist46'?String(Math.min(476,Math.max(30,+v))):v}
  get value(){return this._v}
  set innerHTML(s){this._html=s;
   if(this.id==='learnContent'){
    if(data.has('rings46'))data.get('rings46').isConnected=false;
    for(const key of ['obs46','rings46','probe46','dist46','lens46','value46'])data.delete(key);
    for(const m of s.matchAll(/<[^>]*\sid="([\w-]+)"[^>]*>/g))data.set(m[1],new Elem(m[1],m[0]));
   }
  }
  get innerHTML(){return this._html}
  setAttribute(k,v){this.attributes[k]=String(v);if(k==='value')this.value=v;if(k.startsWith('data-'))this.dataset[k.slice(5).replace(/-([a-z])/g,(_,a)=>a.toUpperCase())]=String(v)}
  getAttribute(k){return this.attributes[k]??null}
  hasAttribute(k){return k in this.attributes}
  addEventListener(k,f){(this.listeners[k]??=[]).push(f)}
  emit(k,t=this){for(const f of this.listeners[k]||[])f({target:t,preventDefault(){}})}
  querySelectorAll(){return []}
  querySelector(s){if(this.id==='learnContent'&&s.includes('data-s46'))return new Elem('temp');return null}
  matches(s){return s.split(',').some(x=>x==='button'||x==='svg'||this.hasAttribute(x.replace(/[\[\]]/g,'')))}
  closest(s){return this.matches(s)?this:null}
  focus(){}scrollIntoView(){}
 }
 let history=JSON.stringify(fixture(shift)),writes=0;
 const doc=get('document');doc.getElementById=k=>k==='obs46'&&!data.has(k)?null:get(k);
 doc.querySelector=s=>s==='.workspace'?get('workspace'):s.includes('#edges')&&get('edges').innerHTML.includes(s.split(' ').pop().slice(1,-1))?{}:null;
 for(const key of ['dataset','questionBank10'])get(key).textContent=read(h,key);
 get('tierFilter').value='ALL';
 const c=vm.createContext({console,URL,Blob,document:doc,location:{protocol:'file:'},navigator:{},localStorage:{getItem:()=>history,setItem:(k,v)=>{history=v;writes++}},MutationObserver:class{observe(){}},addEventListener(){},setInterval(){},clearInterval(){},setTimeout:(fn,ms)=>timers.push([fn,ms]),confirm:()=>true,alert(){}});
 c.window=c;
 const test=js=>vm.runInContext(js,c);
 for(const m of h.matchAll(/<script>([\s\S]*?)<\/script>/g))test(m[1]);
 const content=()=>get('learnContent').innerHTML;
 function push(id,attr,val){
  const spec=attr+'="'+val+'"';
  const body=get(id).innerHTML;
  const match=[...body.matchAll(/<button\b[^>]*>/g)].find(m=>m[0].includes(spec));
  if(!match&&id!=='learnNav')throw new Error('Unrendered button '+spec+' in '+body.slice(0,110));
  const b=new Elem('button',match?match[0]:spec);b.parentElement=new Elem('parent');
  if(!b.disabled)get(id).emit('click',b);return !b.disabled;
 }
 const tap=k=>push('learnContent','data-s46',k),mode=k=>push('learnNav','data-mode10',k),action=k=>push('learnContent','data-action10',k);
 return {c,get,test,timers,content,push,tap,mode,action,writes:()=>writes};
}
const {c,get,test,timers,content,push,tap,mode,action,writes}=run(html);
const progress=()=>JSON.stringify(c.Learning10.progress());
const original=progress();
check('loaded original exam draft and history',JSON.parse(original).draft?.ids.length===180&&JSON.parse(original).events.length===1);
check('file indicator',get('offlineStatus').textContent.includes('LOCAL'));
check('startup completed',get('startupNotice').hidden&&get('drawing').innerHTML.includes('data-hit="brain"'));
mode('exam');tap('launch');
const probe=()=>+get('probe46').getAttribute('cx');
check('right orientation',probe()===160);
tap('plus');check('right increment',probe()===162);
tap('dot0');get('dist46').value='476';get('learnContent').emit('input',get('dist46'));tap('plus');
check('right limit',probe()===524);
tap('dot1');tap('eye1');check('independent left position',probe()===400);
get('dist46').value='30';get('learnContent').emit('input',get('dist46'));tap('minus');
check('left limit',probe()===482);
tap('dot2');check('three reports',(content().match(/<li>/g)||[]).length===3);tap('undo');tap('eye0');
check('restored right',probe()===524&&content().includes('<strong>2</strong>')&&content().includes('<strong>1</strong>'));
tap('new');check('clear all',probe()===160&&!content().includes('<li>'));
const write=(f,v)=>fs.writeFileSync(path.join(out,f),v);
const snap=k=>write(k+'.html',content());
for(const [i,ans]of [0,1,1,0,0].entries()){
 tap('tab'+i);tap('quiz'+(1-ans));check('explain wrong '+i,content().includes('ลองทวนอีกครั้ง'));
 tap('quiz'+ans);check('explain right '+i,content().includes('<b>ถูกต้อง</b>'));
 check('sources '+i,(content().match(/href="https:/g)||[]).length>=3);
 snap('tab'+i);
}
tap('tab1');tap('rings');tap('tab2');timers.shift()[0]();
check('no timer leak after changing tab',content().includes('data-s46="begin"')&&!content().includes('rings46'));
tap('tab1');
function show(){
 tap('rings');const pre=timers.shift();assert.equal(pre[1],850);pre[0]();
 const stim=get('rings46').innerHTML;
 const key=[...stim.matchAll(/rotate\((\d+)\)/g)].map(m=>+m[1]/90);
 assert.equal(key.length,2);const post=timers.shift();assert.equal(post[1],190);post[0]();return {key,stim};
}
for(let i=0;i<16;i++){
 const {key,stim}=show();assert(!tap('answer'));
 if(!i){write('stim.svg','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 158"><rect width="560" height="158" fill="#091923"/>'+stim+'</svg>');snap('dirs')}
 tap('dir0'+key[0]);assert(!tap('answer'));tap('dir1'+(key[1]+1)%4);tap('answer');
}
check('16 random orientation pairs',content().includes('16 / 16')&&content().includes('0 / 16'));
show();tap('skip');check('skip unchanged',content().includes('16 / 16'));
tap('new');check('vision reset',content().includes('0 / 0'));
tap('tab2');
for(const mm of [3,5,8]){
 tap('mm'+mm);tap('begin');
 const step=()=>content().match(/id="instruction46">([^<]+)/)[1];
 const old=step();tap('touch2');tap('unstep');assert.equal(old,step());
 const counts={};
 for(let i=0;i<12;i++){
  const k=step();counts[k]=(counts[k]||0)+1;
  if(i===6)snap('progress'+mm);
  if(k.includes('2 จุด'))assert(k.includes('ห่าง '+mm+' มม.'));
  tap(k.includes('1 จุด')?'touch1':'touch2');
 }
 check('balanced & scored '+mm,Object.keys(counts).length===4&&Object.values(counts).every(n=>n===3)&&(content().match(/3\/3/g)||[]).length===4);
 tap('unstep');tap(step().includes('1 จุด')?'touch2':'touch1');
 check('correct last observation '+mm,content().includes('2/3'));
 tap('new');
}
tap('tab3');tap('near0');check('distant',get('lens46').getAttribute('rx')==='24'&&content().includes('เพิ่มขึ้น'));snap('far');
tap('near1');check('near',get('lens46').getAttribute('rx')==='40'&&content().includes('ลดลง'));snap('near');
tap('tab4');tap('path1');snap('reflex');
for(const id of ['s10','s11','s12','s13','s3','s4']){
 tap(['s3','s4'].includes(id)?'tab3':'tab4');
 if(!['s3','s4'].includes(id))tap(['s10','s11'].includes(id)?'path0':'path1');
 tap('edge'+id);
 check('jump '+id,c.Learning10.mode()==='explore'&&test('state.edge==="'+id+'"&&state.id===E[state.edge].a')&&get('detail').innerHTML.includes(test('E[state.edge].desc')));
 push('detail','data-obs46',id==='s3'||id==='s4'?'3':'4');
 check('return via link '+id,content().includes('id="obs46"'));tap('exit');
 mode('exam');tap('launch');
}
tap('back');push('learnContent','data-answer45','0');push('learnContent','data-s46','from45');tap('exit');
check('L04 return restores response',content().includes('ตอบแล้ว 1 / 3'));
test("select('blindspot')");mode('explore');push('detail','data-obs46','0');tap('exit');
check('return Atlas',c.Learning10.mode()==='explore'&&test('state.id==="blindspot"'));
check('zero progress writes',writes()===0&&original===progress());
get('search').value='fovea';get('search').emit('input');
check('English search',get('organlist').innerHTML.includes('data-organ="fovea"'));
get('search').value='จุดบอด';get('search').emit('input');
check('Thai search',get('organlist').innerHTML.includes('data-organ="blindspot"'));
test("select('zonule');select('lens');nav(-1)");check('prior organ',test("state.id==='zonule'"));
test("nav(1)");check('forward',test("state.id==='lens'"));
get('toggleEdges').onclick();check('hide arrows',!get('edges').innerHTML);
get('toggleEdges').onclick();check('show arrows',get('edges').innerHTML.includes('data-edge="s2"'));
// Exercise Batch 47 via the same production JS harness. Keep original Batch 46 cases active.
const button=k=>push('learnContent','data-lab47',k);
const labBefore=progress();
mode('exam');button('launch');
check('receptor launch',content().includes('id="rc47"')&&content().includes('RTK')&&content().includes('cAMP'));
for(let i=0;i<14;i++){
 const field=get('h47-0');field.value=String(i);get('learnContent').emit('change',field);
 const first=content().split('id="pair47-1"')[0];
 const kind=i<7?'membrane':i===7?'transporter':'inside';
 check('select '+i,first.includes('data-mode47="'+kind+'"')&&first.includes('data-off47="0"'));
 button('off0');check('block '+i,content().includes('data-off47="1"')&&content().includes('data-off47="0"'));button('on0');
}
button('tab1');button('sitee105');check('local inhibition',content().includes('เซลล์บีตา หลั่งอินซูลินลดลง'));
button('edge-e105');check('islet return',test("state.edge==='e105'&&state.view==='isletview'")&&get('edges').innerHTML.includes('url(#stop47)'));
push('detail','data-go47','e105');button('tab2');
for(const [j,k] of [0,1,2,0,1,2,1,0,2,0].entries()){
 button('q'+j);button('ans'+((k+1)%3));assert(content().includes('คำตอบที่ถูกคือ'));
 assert(!button('ans'+k));button('repeat');button('ans'+k);
 check('hormone question '+j,content().includes('<strong>ถูกต้อง</strong>'));
}
check('complete endocrine set',content().includes('ถูก 10 จาก 10 ข้อ'));button('again');button('exit');
check('new exercises independent',original===progress()&&labBefore===progress()&&writes()===0);
// Renal exercises and numerical invariants, using the actual event handlers.
mode('exam');
const rx=k=>push('learnContent','data-r48',k);
rx('launch');check('renal entry',content().includes('id="rc48"'));
for(let i=0;i<7;i++){rx('step'+i);check('route '+i,content().includes('data-note48="'+['022','009','010','002','003','004','004'][i]+'"'))}
rx('product');check('outcome',content().includes('data-note48="021"'));
rx('arrange');rx('ord3');check('order wrong keeps first slot',content().includes('0 / 7')&&content().includes('เริ่มจากท่อ'));
rx('ord0');rx('undo');check('order undo',content().includes('0 / 7'));
for(let i=0;i<7;i++)rx('ord'+i);
check('route complete',content().includes('เรียงถูกครบ 7'));rx('stop');
rx('tab1');
for(const seq of [['015','023','024','011','012'],['016','017','018','019','020'],['089','039','051','038']]){
 for(const id of seq){rx('via'+id);check('renal detail '+id,content().includes('data-note48="'+id+'"'))}
}
rx('hcomp');check('link renal to paired study',content().includes('id="rc47"')&&content().includes('Aldosterone')&&content().includes('ADH'));button('exit');check('renal resume',content().includes('data-note48="038"'));
rx('tab2');for(let [i,e]of [35,80,110,44,0].entries()){rx('case'+i);check('case '+i,content().includes('id="answer48">'+e+'<'))}
function rate(i,n){const f=get('rate48-'+i);f.value=String(n);get('learnContent').emit('input',f)}
let tried=0;
for(let f of [0,1,50,96,100,200])for(let s of [0,1,9,80,100])for(let r of [0,1,5,61,90,180,225,300]){
 rate(1,0);rate(0,f);rate(2,s);rate(1,Math.min(r,f+s));
 const k=get('rateResult48').innerHTML;assert(k.includes('id="answer48">'+Math.max(0,f+s-r)+'<'));assert(!/NaN|Infinity/.test(k));tried++
}
check('balanced 240 mass transfers',tried===240);
rate(0,0);rate(2,0);check('lowered input clamps reabsorption',+get('rate48-1').value===0&&get('rateResult48').innerHTML.includes('ปรับค่าดูดกลับ'));
rx('tab3');
for(let [i,k]of [0,1,2,0,2,1,0,1,2,1].entries()){
 rx('q'+i);rx('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!rx('ans'+k));rx('retry');rx('ans'+k);
 check('urinary question '+i,content().includes('<strong>ถูกต้อง</strong>'));
 rx('review');assert(!content().includes('id="why48"'));rx('tab3');assert(content().includes('id="why48"'));
}
check('complete 10 renal questions',content().includes('10 / 10 · ถูก 10 ข้อ'));
rx('again');rx('exit');check('renal independent',progress()===original&&writes()===0);
// Batch 49. All four expected responses and ten independent keys.
mode('exam');
const ph=k=>push('learnContent','data-ph49',k);
ph('launch');check('entry acid-base',content().includes('id="rc49"'));
for (const i of [0,1]){
 ph('site'+i);
 for(const j of [0,1,2]){
  ph('step'+j);
  for(const [gas,dir]of [['co2',1],['hco3',1],['cl',-1]]){
   check('RBC '+[i,j,gas].join(' '),content().includes('data-flux49="'+gas+'" data-dir="'+(i?-dir:dir)+'"'));
  }
  assert(content().includes('data-step49="'+j+'" opacity="1"'));
 }
 ph('advance');assert(content().includes('data-step49="0" opacity="1"'));
}
ph('tab2');
for(const [i,[id,side]]of [['060','↓'],['062','↑'],['061','↓'],['063','↑']].entries()){
 ph('case'+i);check('primary '+i,content().includes('data-trend49="'+side+'" data-reveal49="0"'));
 for(let j=0;j<4;j++){
  ph('guess'+j);check('mechanism '+i+'/'+j,content().includes(j===i?'ถูกต้อง':'ลองดูทิศอีกครั้ง')&&content().includes('go-r4_'+id));
  assert(!ph('guess'+i));ph('againcase');
 }
 ph('showcase');assert(content().includes('id="whycase49"'));ph('againcase');
}
ph('case0');ph('guess0');ph('go-r4_060');check('acid compensation arrow',test("state.edge==='r4_060'&&state.view==='acidbase'"));
push('detail','data-ab49','r4_060');check('jump back to topic',content().includes('data-topic49="r4_060"'));ph('see0');check('maintain answer',content().includes('ถูกต้อง'));
ph('tab3');
for(const [i,k]of [1,0,2,1,0,2,1,0,2,1].entries()){
 ph('q'+i);ph('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!ph('ans'+k));ph('retry');ph('ans'+k);
 check('acid question '+i,content().includes('<strong>ถูกต้อง</strong>'));ph('review');assert(content().includes('data-topic49="'));ph('tab3');assert(content().includes('id="why49"'));
}
check('acid quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));ph('reset');ph('exit');
check('acid independent',progress()===original&&writes()===0);
// Batch 50. Distinguish a change in set point from a change in current temperature.
mode('exam');
const heat=k=>push('learnContent','data-ph50',k);
heat('launch');check('temperature lab',content().includes('id="rc50"'));
for(const [s,e] of ['favored','limited','low'].entries()){
 heat('site'+s);check('skin '+s,content().includes('data-evap="'+e+'"')&&content().includes('data-lumen50="" cx="350" cy="177" r="'+(s===2?'11':'30')+'"'));
 for(const [i,x]of(s===2?[66,69,70,76]:[65,68,71,75]).entries()){
  heat('step'+i);check('flow '+s+'/'+i,content().includes('go-r4_0'+x));
 }
}
heat('tab2');
for(const [i,k]of [0,1,1,2,0].entries()){
 heat('case'+i);
 for(let j=0;j<3;j++){
  heat('guess'+j);check('set point '+i+'/'+j,content().includes('id="caseWhy50"')&&content().includes(j===k?'ถูกต้อง':'เฉลย'));
  assert(!heat('guess'+k));heat('retrycase');
 }
}
heat('case2');heat('guess1');heat('edge-r4_077');heat('go-r4_077');
check('pyrogen route',test("state.edge==='r4_077'&&state.view==='thermo'"));
push('detail','data-ab50','r4_077');check('back to topic',content().includes('data-topic50="r4_077"'));heat('tab2');check('remember case',content().includes('ถูกต้อง'));
heat('tab3');
for(const [i,k]of [1,2,0,2,0,1,0,2,1,1].entries()){
 heat('q'+i);heat('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!heat('ans'+k));heat('retry');heat('ans'+k);
 check('thermo question '+i,content().includes('<strong>ถูกต้อง</strong>'));heat('review');assert(content().includes('data-topic50="'));heat('tab3');assert(content().includes('id="why50"'));
}
check('thermo quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));heat('reset');heat('exit');
check('thermo independent',progress()===original&&writes()===0);
// B51. Fixed independent key, solute balance, animal structures and panel navigation.
mode('exam');
const nx=k=>push('learnContent','data-ph51',k);
nx('launch');check('nitrogen start',content().includes('id="rc51"')&&content().includes('data-stage51="0"'));
for(const [i,id]of ['dg7_120','dg7_121','r4_079','r4_080','r4_015','r4_004'].entries()){
 check('track '+i,content().includes('data-stage51="'+i+'"')&&content().includes('data-ph51="go-'+id+'"'));
 nx('advance');
}
for(const [i,[key,e,v]]of [[0,20,10],[2,80,40],[2,80,40],[1,60,15],[0,60,15]].entries()){
 nx('case'+i);
 for(let j=0;j<3;j++){
  nx('guess'+j);
  check('balance '+i+'/'+j,content().includes('<strong>'+(j===key?'ถูกต้อง':'เฉลย'))&&content().includes('= <b>'+e+'</b>')&&content().includes('= <b>'+v+'</b>'));
  assert(!nx('guess0'));if(j!==2)nx('retrycase');
 }
}
nx('edge-r4_021');nx('go-r4_021');check('return to duct',test('state.edge')==='r4_021');
push('detail','data-ab51','r4_021');check('back to nitrogen',content().includes('data-topic51="r4_021"'));nx('tab2');check('keep balance',content().includes('id="caseWhy51"'));
nx('tab3');
for(const [i,k]of [0,0,1,2,3,4].entries()){
 nx('animal'+i);
 for(let j=0;j<5;j++){
  nx('pair'+j);check('species '+i+'/'+j,content().includes('id="pairWhy51"')&&content().includes('<strong>'+(k===j?'ถูกต้อง':'ดูคำตอบ')));
  assert(!nx('pair1'));if(j!==4)nx('rematch');
 }
}
nx('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 nx('q'+i);nx('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!nx('ans'+k));nx('retry');nx('ans'+k);
 check('nitrogen question '+i,content().includes('<strong>ถูกต้อง</strong>'));nx('review');
 assert(content().includes(i===6||i===7?'data-match51="':'data-topic51="'));nx('tab4');assert(content().includes('id="why51"'));
}
check('nitrogen quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));nx('reset');nx('exit');
check('nitrogen independent',progress()===original&&writes()===0);
// B52. Independent checks of topology, phase, retained responses, and non-flow relationships.
mode('exam');
const tract52=k=>push('learnContent','data-ph52',k);
tract52('launch');check('urinary start',content().includes('id="rc52"')&&content().includes('data-scene52="0"'));
for(let i=0;i<6;i++){
 tract52('scene'+i);
 for(const side of [1,2,5].includes(i)?[0,1]:[0]){
  if([1,2,5].includes(i))tract52('side'+side);
  for(const phase of i===3?[1]:[0,1]){
   if(i!==3)tract52('phase'+phase);
   const m=content();
   check('outlet '+[i,side,phase],m.includes('data-out52="'+(i===3?'blocked':phase?'open':'store')+'"'));
   for(const s of [0,1])assert(m.includes('data-flow52="'+s+'" data-through="'+(i===2&&s===side?0:1)+'"'));
   check('infection '+[i,side,phase],m.includes('data-enter52="1"')===(i===4||i===5)&&m.includes('data-up52="'+side+'"')===(i===5));
   assert(m.includes('data-stone52="1"')===(i===1||i===2));
  }
 }
}
for(const [j,id] of ['r4_001','r4_002','r4_003','r4_004'].entries()){
 tract52('part'+j);check('urinary part '+j,content().includes('data-ph52="go-'+id+'"'));
}
tract52('edge-r4_084');tract52('go-r4_084');
check('infection site no arrow',test('state.view')==='renaldis'&&test('state.edge')==='r4_084'&&!test('rc32Semantic(E.r4_084).arrow'));
push('detail','data-ab52','r4_084');check('UTI site returns',content().includes('data-topic52="r4_084"'));tract52('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 tract52('case'+i);
 for(let j=0;j<3;j++){
  tract52('guess'+j);check('urinary case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!tract52('guess'+j));if(j!==2)tract52('retrycase');
 }
}
tract52('tab3');
for(const [i,n]of [4,5,4].entries()){
 tract52('path'+i);tract52('pick5');check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count52="0"'));
 for(let j=0;j<n;j++){tract52('pick'+j);check('path '+[i,j],content().includes('data-count52="'+(j+1)+'"'));assert(!tract52('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));tract52('redo');
}
tract52('tab4');
for(const [i,k]of [1,2,0,1,0,2,1,2,0,1].entries()){
 tract52('q'+i);tract52('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!tract52('ans'+k));tract52('retry');tract52('ans'+k);
 check('urinary question '+i,content().includes('<strong>ถูกต้อง</strong>'));tract52('review');assert(content().includes('data-topic52="'));tract52('tab4');assert(content().includes('id="why52"'));
}
check('urinary quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));tract52('reset');tract52('exit');
check('urinary independent',progress()===original&&writes()===0);
// B53. Reference expectations are independent of the embedded scene records.
mode('exam');
const renal53=k=>push('learnContent','data-ph53',k);
renal53('launch');check('pH and EPO start',content().includes('id="rc53"')&&content().includes('data-scene53="0"'));
for(const [i,pair] of [['ใกล้เดิม','ใกล้เดิม'],['ลดลง','ขยับขึ้น'],['ลดลง','ขยับขึ้น'],['เพิ่มขึ้น','ขยับลง'],['ลดลง','ขยับขึ้น'],['ยังไม่เพิ่ม','ทยอยเพิ่ม'],['เพิ่มขึ้น','ยังคงอยู่'],['ยังไม่สรุป','อาจลดลง']].entries()){
 renal53('scene'+i);
 for(const j of [0,1]){
  renal53('phase'+j);const m=content();
  check('B53 state '+[i,j],m.includes('data-scene53="'+i+'" data-phase53="'+j+'"'));
  check('B53 timing '+[i,j],m.includes('>'+(i<5?'pH เลือด · ':'')+pair[j]+'</text>'));
  check('B53 feedback '+[i,j],m.includes('data-feedback53=')===(i>=5)&&m.includes('data-control53="kidney"')===(i<5));
  if(i>=5)check('B53 signal '+[i,j],m.includes('data-signal53="'+(i===7||i===6&&j?'limited':'active')+'"'));
 }
 for(const [part,id] of (i<5?['r4_058','r4_059','r4_057']:['e32','e110','c5_086']).entries()){
  renal53('part'+part);check('B53 point '+[i,part],content().includes('data-ph53="go-'+id+'"'));
 }
}
renal53('practice');check('B53 anemia question',content().includes('data-ph53="q9" class="" aria-current="step"'));
renal53('tab1');
for(const k of ['r4_086','r4_087']){
 renal53('edge-'+k);renal53('go-'+k);
 check('B53 atlas '+k,test('state.view')==='renaldis'&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 push('detail','data-ab53',k);check('B53 return '+k,content().includes('data-topic53="'+k+'"'))
}
renal53('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 renal53('case'+i);
 for(let j=0;j<3;j++){
  renal53('guess'+j);check('B53 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!renal53('guess'+j));if(j!==2)renal53('retrycase');
 }
}
renal53('tab3');
for(const [i,n]of [5,5,5].entries()){
 renal53('path'+i);renal53('pick5');check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count53="0"'));
 for(let j=0;j<n;j++){renal53('pick'+j);check('path '+[i,j],content().includes('data-count53="'+(j+1)+'"'));assert(!renal53('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));renal53('redo');
}
renal53('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 renal53('q'+i);renal53('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!renal53('ans'+k));renal53('retry');renal53('ans'+k);
 check('B53 question '+i,content().includes('<strong>ถูกต้อง</strong>'));renal53('review');assert(content().includes('data-topic53="'));renal53('tab4');assert(content().includes('id="why53"'));
}
check('B53 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));renal53('reset');renal53('exit');
check('B53 independent',progress()===original&&writes()===0);
// B54. Independent normal, low ADH, resistant, and reduced-gradient conditions.
mode('exam');
const renal54=k=>push('learnContent','data-ph54',k);
renal54('launch');check('ADH start',content().includes('id="rc54"')&&content().includes('data-scene54="0"'));
const direction54=[['ฐาน','ฐาน','ฐาน','ฐาน'],['ลด','ลด','เพิ่ม','ลด'],['เพิ่ม','เพิ่ม','ลด','เพิ่ม'],['ไม่พอ','ลด','เพิ่ม','ลด'],['สูง','ลด','เพิ่ม','ลด'],['สูง','ลด','เพิ่ม','ลด']];
for(const [i,values] of direction54.entries()){
 renal54('scene'+i);
 for(const phase of [0,1]){
  renal54('phase'+phase);
  const m=content();
  check('B54 scene '+[i,phase],m.includes('data-scene54="'+i+'" data-phase54="'+phase+'"'));
  check('B54 directions '+[i,phase],JSON.stringify([...m.matchAll(/data-value54="\d">[^<]*<b>([^<]*)<\/b>/g)].map(v=>v[1]))===JSON.stringify(values));
  check('B54 AQP2 '+[i,phase],(m.match(/data-channel54=/g)||[]).length===[2,1,3,1,1,3][i]);
  check('B54 water '+[i,phase],(m.match(/data-return54=/g)||[]).length===[2,1,3,1,1,1][i]);
 }
 for(const [part,id] of ['r4_038','l3','r4_032'].entries()){
  renal54('part'+part);check('B54 point '+[i,part],content().includes('data-ph54="go-'+id+'"'));
 }
}
renal54('tab5');
for(const [i,amount] of [2,4,6,8].entries()){
 renal54('amt'+i);
 for(const [j,volume] of [100,200,400,800].entries()){
  renal54('vol'+j);const c=amount*1000/volume;
  check('B54 solute '+[amount,volume],content().includes('data-ratio54="'+c+'"')&&content().includes('ข '+(c===20?'เท่ากับ ก':c<20?'ต่ำกว่า ก':'สูงกว่า ก')));
  check('B54 amount markers '+[amount,volume],(content().match(/data-unit54=/g)||[]).length===4+amount);
 }
}
for(const [act,expected] of [['same',20],['dilute',10],['double',20]]){
 renal54(act);check('B54 preset '+act,content().includes('data-ratio54="'+expected+'"'));
}
renal54('ratioquiz');check('B54 ratio quiz',content().includes('data-ph54="q5" class="" aria-current="step"'));
renal54('tab1');
for(const k of ['r4_091','r4_090']){
 renal54('edge-'+k);renal54('go-'+k);
 check('B54 atlas '+k,test('state.view')==='fluidbalance'&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 push('detail','data-ab54',k);check('B54 return '+k,content().includes('data-topic54="'+k+'"'));
}
renal54('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 renal54('case'+i);
 for(let j=0;j<3;j++){
  renal54('guess'+j);check('B54 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!renal54('guess'+j));if(j!==2)renal54('retrycase');
 }
}
renal54('tab3');
for(const [i,n]of [5,5,5].entries()){
 renal54('path'+i);renal54('pick5');check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count54="0"'));
 for(let j=0;j<n;j++){renal54('pick'+j);check('path '+[i,j],content().includes('data-count54="'+(j+1)+'"'));assert(!renal54('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));renal54('redo');
}
renal54('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 renal54('q'+i);renal54('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!renal54('ans'+k));renal54('retry');renal54('ans'+k);
 check('B54 question '+i,content().includes('<strong>ถูกต้อง</strong>'));renal54('review');assert(content().includes('data-topic54="'));renal54('tab4');assert(content().includes('id="why54"'));
}
check('B54 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));renal54('reset');renal54('exit');
check('B54 independent',progress()===original&&writes()===0);
// Comparative circulation. All path steps and ordered pairs.
mode('exam');
const circ55=k=>push('learnContent','data-ph55',k);
circ55('launch');check('Circulation start',content().includes('id="rc55"')&&content().includes('data-scene55="3"'));
for(const [i,count] of [3,4,3,4,6,6,6,6].entries()){
 circ55('scene'+i);
 for(let j=0;j<count;j++){
  const m=content();
  check('B55 stage '+[i,j],m.includes('data-scene55="'+i+'" data-phase55="'+j+'"'));
  check('B55 flow '+[i,j],(m.match(/data-flow55=/g)||[]).length===count-Number(i===0||i===2));
  check('B55 chambers '+[i,j],(m.match(/data-place55=/g)||[]).length===count-Number(i===4||i===5));
  circ55('advance');
 }
 check('B55 loop '+i,content().includes('data-phase55="0"')&&!circ55('backstep'));
 circ55('advance');circ55('backstep');assert(content().includes('data-phase55="0"'));
}
circ55('tab5');
for(let i=0;i<8;i++){
 circ55('left'+i);
 for(let j=0;j<8;j++){
  circ55('right'+j);check('B55 pair '+[i,j],content().includes('data-pair55="'+i+'-'+j+'"')&&(content().match(/data-diff55=/g)||[]).length===4);
 }
}
circ55('reptpair');circ55('openB');check('Crocodile',content().includes('data-scene55="6"'));
circ55('pair');circ55('openB');check('Lizard',content().includes('data-scene55="5"'));
circ55('tab5');circ55('fishpair');circ55('openA');check('Fish',content().includes('data-scene55="3"'));
circ55('tab5');circ55('pairquiz');check('Pair practice',content().includes('data-ph55="q4" class="" aria-current="step"'));
circ55('tab1');
for(const k of ['c5_004','c5_005']){
 circ55('edge-'+k);circ55('go-'+k);
 check('B55 atlas '+k,test('state.view')==='circover'&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 push('detail','data-ab55',k);check('B55 return '+k,content().includes('data-topic55="'+k+'"'));
}
circ55('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 circ55('case'+i);
 for(let j=0;j<3;j++){
  circ55('guess'+j);check('B55 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!circ55('guess'+j));if(j!==2)circ55('retrycase');
 }
}
circ55('tab3');
for(const [i,n]of [5,5,5].entries()){
 circ55('path'+i);circ55('pick5');check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count55="0"'));
 for(let j=0;j<n;j++){circ55('pick'+j);check('path '+[i,j],content().includes('data-count55="'+(j+1)+'"'));assert(!circ55('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));circ55('redo');
}
circ55('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 circ55('q'+i);circ55('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!circ55('ans'+k));circ55('retry');circ55('ans'+k);
 check('B55 question '+i,content().includes('<strong>ถูกต้อง</strong>'));circ55('review');assert(content().includes('data-topic55="'));circ55('tab4');assert(content().includes('id="why55"'));
}
check('B55 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));circ55('reset');circ55('exit');
check('B55 independent',progress()===original&&writes()===0);
// Autonomic control, heart conduction and output.
mode('exam');
const ctrl56=k=>push('learnContent','data-ph56',k);
ctrl56('launch');check('B56 start',content().includes('id="rc56"')&&content().includes('data-scene56="0"'));
for(let i=0;i<6;i++){
 ctrl56('scene'+i);
 for(let j=0;j<2;j++){
  ctrl56('phase'+j);
  check('B56 state '+[i,j],content().includes('data-scene56="'+i+'" data-phase56="'+j+'"')&&content().includes(test('B56.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place56=/g)||[]).length===3);
 }
}
ctrl56('tab5');
for(const [i,h]of [60,75,90,110].entries()){
 ctrl56('hr'+i);
 for(const [j,d] of [100,106,120,140].entries()){
  ctrl56('edv'+j);
  for(const [k,s]of [35,50,60,70].entries()){
   ctrl56('esv'+k);
   const co=h*(d-s);
   check('B56 calculation '+[h,d,s],content().includes('data-co56="'+co+'" data-sv56="'+(d-s)+'"')&&content().includes((Math.floor((co+5)/10)/100).toFixed(2)+' L/min'));
  }
 }
}
for(const [k,v] of [['base','5.25 L/min · เท่าค่าตั้งต้น'],['fast','6.30 L/min · เพิ่มขึ้น 20%'],['both','5.04 L/min · ลดลง 4%']]){
 ctrl56(k);check('B56 example '+k,content().includes(v));
}
ctrl56('calcquiz');check('B56 percentage',content().includes('data-ph56="q4" class="" aria-current="step"'));
ctrl56('tab1');
for(const k of ['c5_046','n19','n20','c5_059']){
 ctrl56('edge-'+k);ctrl56('go-'+k);
 check('B56 atlas '+k,test('state.view')==='autonomic'&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 push('detail','data-ab56',k);check('B56 return '+k,content().includes('data-topic56="'+k+'"'));
}
ctrl56('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 ctrl56('case'+i);
 for(let j=0;j<3;j++){
  ctrl56('guess'+j);check('B56 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!ctrl56('guess'+j));if(j!==2)ctrl56('retrycase');
 }
}
ctrl56('tab3');
for(const [i,n]of [5,5,5].entries()){
 ctrl56('path'+i);ctrl56('pick5');check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count56="0"'));
 for(let j=0;j<n;j++){ctrl56('pick'+j);check('path '+[i,j],content().includes('data-count56="'+(j+1)+'"'));assert(!ctrl56('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));ctrl56('redo');
}
ctrl56('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 ctrl56('q'+i);ctrl56('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!ctrl56('ans'+k));ctrl56('retry');ctrl56('ans'+k);
 check('B56 question '+i,content().includes('<strong>ถูกต้อง</strong>'));ctrl56('review');assert(content().includes('data-topic56="'));ctrl56('tab4');assert(content().includes('id="why56"'));
}
check('B56 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));ctrl56('reset');ctrl56('exit');
check('B56 independent',progress()===original&&writes()===0);
// Systemic flow and pressure. Compare independent arithmetic with the rendered controls.
mode('exam');
const flow57=k=>push('learnContent','data-ph57',k);
flow57('launch');check('B57 start',content().includes('id="rc57"')&&content().includes('data-scene57="0"'));
for(let i=0;i<6;i++){
 flow57('scene'+i);
 for(let j=0;j<2;j++){
  flow57('phase'+j);
  check('B57 state '+[i,j],content().includes('data-scene57="'+i+'" data-phase57="'+j+'"')&&content().includes(test('B57.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place57=/g)||[]).length===3);
 }
 flow57('try');check('B57 scene to experiment '+i,content().includes('data-model57="'+[0,1,0,2,2,2][i]+'"'));flow57('tab0');
}
flow57('tab5');
const result57=(model,want)=>{
 const values=content().match(/data-values57="([^"]+)"/)[1].split('|').map(Number);
 check('B57 model '+model+' '+want.slice(0,2),content().includes('data-model57="'+model+'"')&&values.length===want.length&&want.every((v,i)=>Math.abs(v-values[i])<.000501));
};
flow57('model0');
for(const [i,n]of [1,2,4,8].entries()){
 flow57('n'+i);
 for(const [j,q] of [2,4,6,8].entries()){
  flow57('q'+j);result57(0,[n,q,n/2,2*q/n]);assert.equal((content().match(/data-branch57=/g)||[]).length,n);
 }
}
flow57('base');result57(0,[4,4,2,2]);
flow57('model1');
for(const [i,r]of [.5,.75,1,1.25,1.5].entries()){
 flow57('r'+i);
 for(let j=0;j<2;j++){
  flow57('lock'+j);
  const a=r*r;
  result57(1,[r,j,1/(a*a),j?1:a*a,j?1/(a*a):1,j?1/a:a]);
 }
}
flow57('base');result57(1,[1,0,1,1,1,1]);
flow57('model2');
for(const [i,co]of [4,5,6,7].entries()){
 flow57('co'+i);
 for(const [j,svr] of [12,14,16,18].entries()){
  flow57('svr'+j);result57(2,[co,svr,co*svr,co*svr+4]);
 }
}
flow57('base');result57(2,[5,16,80,84]);
for(const [i,k]of [4,8,9].entries()){
 flow57('model'+i);flow57('calcquiz');check('B57 exercise '+i,content().includes('data-ph57="q'+k+'" class="" aria-current="step"'));flow57('tab5');
}
flow57('tab1');
for(const k of ['c5_078','c5_079','c5_112','c5_132']){
 flow57('edge-'+k);flow57('go-'+k);
 check('B57 atlas '+k,test('state.view')===(k<'c5_100'?'vessels5':'bp5')&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 push('detail','data-ab57',k);check('B57 return '+k,content().includes('data-topic57="'+k+'"'));
}
flow57('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow57('case'+i);
 for(let j=0;j<3;j++){
  flow57('guess'+j);check('B57 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow57('guess'+j));if(j!==2)flow57('retrycase');
 }
}
flow57('tab3');
for(const [i,n]of [5,5,5].entries()){
 flow57('path'+i);flow57('pick5');check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count57="0"'));
 for(let j=0;j<n;j++){flow57('pick'+j);check('path '+[i,j],content().includes('data-count57="'+(j+1)+'"'));assert(!flow57('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow57('redo');
}
flow57('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow57('q'+i);flow57('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow57('ans'+k));flow57('retry');flow57('ans'+k);
 check('B57 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow57('review');assert(content().includes('data-topic57="'));flow57('tab4');assert(content().includes('id="why57"'));
}
check('B57 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow57('reset');flow57('exit');
check('B57 independent',progress()===original&&writes()===0);
// Gas exchange and Hb. Compare independent arithmetic with the rendered controls.
mode('exam');
const flow58=k=>push('learnContent','data-ph58',k);
flow58('launch');check('B58 start',content().includes('id="rc58"')&&content().includes('data-scene58="0"'));
for(let i=0;i<6;i++){
 flow58('scene'+i);
 for(let j=0;j<2;j++){
  flow58('phase'+j);
  check('B58 state '+[i,j],content().includes('data-scene58="'+i+'" data-phase58="'+j+'"')&&content().includes(test('B58.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place58=/g)||[]).length===3);
 }
 flow58('try');check('B58 scene to experiment '+i,content().includes('data-model58="'+[1,0,1,1,0,2][i]+'"'));flow58('tab0');
}
flow58('tab5');
const result58=(model,want)=>{
 const values=content().match(/data-values58="([^"]+)"/)[1].split('|').map(Number);
 check('B58 model '+model+' '+want.slice(0,2),content().includes('data-model58="'+model+'"')&&values.length===want.length&&want.every((v,i)=>Math.abs(v-values[i])<.000501));
};
flow58('model0');
for(const [i,n]of [2,4,6,8].entries()){
 flow58('count'+i);
 for(const [j,v] of [25,50,75,100].entries()){
  flow58('sat'+j);result58(0,[n,v,4*n,n*v/25]);assert.equal((content().match(/data-bound58="1"/g)||[]).length,n*v/25+12);
 }
}
flow58('base');result58(0,[4,75,16,12]);
flow58('model1');
for(const [i,p] of [20,26.6,40,60,100].entries()){
 flow58('po'+i);
 for(const [j,f] of [20,26.6,34].entries()){
  flow58('shift'+j);const sat=f=>100*p**2.7/(p**2.7+f**2.7);
  result58(1,[p,f,sat(f),sat(26.6)]);
 }
}
flow58('base');
flow58('model2');
for(const [i,hb]of [8,10,12,15].entries()){
 flow58('hb'+i);
 for(const [j,co] of [4,5,6,7].entries()){
  flow58('co'+j);const bound=hb*13132/10000;
  result58(2,[hb,co,bound,bound+.3,(bound+.3)*co*10]);
 }
}
flow58('base');result58(2,[15,5,19.698,19.998,999.9]);
for(const [i,k]of [4,8,9].entries()){
 flow58('model'+i);flow58('calcquiz');check('B58 exercise '+i,content().includes('data-ph58="q'+k+'" class="" aria-current="step"'));flow58('tab5');
}
flow58('tab1');
for(const k of ['r6_050','r6_051','r6_052','r6_053','r6_054','r6_055','c5_087','c5_088','c5_089','c5_091']){
 flow58('edge-'+k);flow58('go-'+k);
 check('B58 atlas '+k,test('state.view')==='exchange6'&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 push('detail','data-ab58',k);check('B58 return '+k,content().includes('data-topic58="'+k+'"'));
}
flow58('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow58('case'+i);
 for(let j=0;j<3;j++){
  flow58('guess'+j);check('B58 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow58('guess'+j));if(j!==2)flow58('retrycase');
 }
}
flow58('tab3');
for(const [i,n]of [5,5,5].entries()){
 flow58('path'+i);flow58('pick5');check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count58="0"'));
 for(let j=0;j<n;j++){flow58('pick'+j);check('path '+[i,j],content().includes('data-count58="'+(j+1)+'"'));assert(!flow58('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow58('redo');
}
flow58('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow58('q'+i);flow58('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow58('ans'+k));flow58('retry');flow58('ans'+k);
 check('B58 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow58('review');assert(content().includes('data-topic58="'));flow58('tab4');assert(content().includes('id="why58"'));
}
check('B58 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow58('reset');flow58('exit');
check('B58 independent',progress()===original&&writes()===0);
// ABO, RhD and IgG. Check typed outcomes against a fixed table.
mode('exam');
const flow59=k=>push('learnContent','data-ph59',k);
flow59('launch');check('B59 start',content().includes('id="rc59"')&&content().includes('data-scene59="0"'));
for(let i=0;i<6;i++){
 flow59('scene'+i);
 for(let j=0;j<2;j++){
  flow59('phase'+j);
  check('B59 state '+[i,j],content().includes('data-scene59="'+i+'" data-phase59="'+j+'"')&&content().includes(test('B59.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place59=/g)||[]).length===3);
 }
 flow59('try');check('B59 scene to experiment '+i,content().includes('data-model59="'+[0,0,0,1,2,3][i]+'"'));flow59('tab0');
}
flow59('tab5');
const result59=(model,want)=>{
 const values=content().match(/data-values59="([^"]+)"/)[1].split('|').map(Number);
 check('B59 model '+model+' '+want.slice(0,2),content().includes('data-model59="'+model+'"')&&values.length===want.length&&want.every((v,i)=>Math.abs(v-values[i])<.000501));
};
flow59('model0');
for(let i=0;i<8;i++){
 flow59('a'+Math.floor(i/4));flow59('b'+(Math.floor(i/2)%2));flow59('d'+i%2);
 result59(0,[i,0,[0,0,2,2,1,1,3,3][i],i%2]);
}
flow59('base');result59(0,[5,0,1,1]);
const abo59=[[0,0,0,0],[1,0,1,0],[2,2,0,0],[3,2,1,0]];
for(const m of [1,2]){
 flow59('model'+m);
 const n=m===1?8:4;
 for(let i=0;i<n;i++){
  flow59((m===1?'donor':'pg')+i);
  for(let j=0;j<n;j++){
   flow59((m===1?'recipient':'pr')+j);
   result59(m,[i,j,m===1?abo59[i>>1][j>>1]:abo59[j][i],Number(m===1&&i%2===1&&j%2===0)]);
  }
 }
 flow59('base');result59(m,m===1?[0,3,0,0]:[0,1,1,0]);
}
flow59('model1');result59(1,[0,3,0,0]);
flow59('model3');
for(let i=0;i<2;i++){flow59('immune'+i);for(let j=0;j<2;j++){flow59('fetus'+j);result59(3,[i,j,i*j])}}
flow59('base');result59(3,[1,1,1]);
for(const [i,k]of [2,4,5,9].entries()){
 flow59('model'+i);flow59('calcquiz');check('B59 exercise '+i,content().includes('data-ph59="q'+k+'" class="" aria-current="step"'));flow59('tab5');
}
flow59('tab1');
for(const k of ['c5_092','c5_093','c5_094','c5_095']){
 flow59('edge-'+k);flow59('go-'+k);
 check('B59 atlas '+k,test('state.view')==='abo5'&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 push('detail','data-ab59',k);check('B59 return '+k,content().includes('data-topic59="'+k+'"'));
}
flow59('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow59('case'+i);
 for(let j=0;j<3;j++){
  flow59('guess'+j);check('B59 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow59('guess'+j));if(j!==2)flow59('retrycase');
 }
}
flow59('tab3');
for(const [i,n]of [5,5,5].entries()){
 flow59('path'+i);flow59('pick5');check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count59="0"'));
 for(let j=0;j<n;j++){flow59('pick'+j);check('path '+[i,j],content().includes('data-count59="'+(j+1)+'"'));assert(!flow59('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow59('redo');
}
flow59('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow59('q'+i);flow59('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow59('ans'+k));flow59('retry');flow59('ans'+k);
 check('B59 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow59('review');assert(content().includes('data-topic59="'));flow59('tab4');assert(content().includes('id="why59"'));
}
check('B59 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow59('reset');flow59('exit');
check('B59 independent',progress()===original&&writes()===0);
// Hemostasis. Separate binary mechanism tests from the sequence of events.
mode('exam');
const flow60=k=>push('learnContent','data-ph60',k);
flow60('launch');check('B60 start',content().includes('id="rc60"')&&content().includes('data-scene60="0"'));
for(let i=0;i<6;i++){
 flow60('scene'+i);
 for(let j=0;j<2;j++){
  flow60('phase'+j);
  check('B60 state '+[i,j],content().includes('data-scene60="'+i+'" data-phase60="'+j+'"')&&content().includes(test('B60.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place60=/g)||[]).length===3);
 }
 flow60('try');check('B60 scene to experiment '+i,content().includes('data-model60="'+[0,0,1,2,2,3][i]+'"'));flow60('tab0');
}
flow60('tab5');
const result60=(model,want)=>{
 const values=content().match(/data-values60="([^"]+)"/)[1].split('|').map(Number);
 check('B60 model '+model+' '+want.slice(0,2),content().includes('data-model60="'+model+'"')&&values.length===want.length&&want.every((v,i)=>Math.abs(v-values[i])<.000501));
};
flow60('model0');
for(let s=0;s<6;s++){
 if(s)flow60('later');
 result60(0,[s,0,+[3,4].includes(s),+(s===4),+(s===5)]);
}
assert(!flow60('later'));flow60('earlier');result60(0,[4,0,1,1,0]);
flow60('base');result60(0,[0,0,0,0,0]);assert(!flow60('earlier'));
for(let m=1;m<=3;m++){
 flow60('model'+m);
 let controls=[[],['seed','release','respond'],['pro','enzyme','substrate'],['plug','mesh','lysis']][m];
 for(let n=0;n<8;n++){
  const bits=n.toString(2).padStart(3,'0');
  controls.forEach((k,i)=>flow60(k+bits[i]));
  result60(m,m===3?[n,0,+[2,6].includes(n),+(n===6),+[3,7].includes(n)]:[n,0,+(n>=6),+(n===7)]);
 }
 flow60('base');result60(m,m===3?[6,0,1,1,0]:[7,0,1,1]);
}
for(const [i,k]of [1,3,4,9].entries()){
 flow60('model'+i);flow60('calcquiz');check('B60 exercise '+i,content().includes('data-ph60="q'+k+'" class="" aria-current="step"'));flow60('tab5');
}
flow60('tab1');
for(const i of [96,97,99,98,107,100,101,106,102,103,104,105]){
 let k='c5_'+String(i).padStart(3,'0');
 flow60('edge-'+k);flow60('go-'+k);
 check('B60 atlas '+k,test('state.view')==='clot5'&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 push('detail','data-ab60',k);check('B60 return '+k,content().includes('data-topic60="'+k+'"'));
}
flow60('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow60('case'+i);
 for(let j=0;j<3;j++){
  flow60('guess'+j);check('B60 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow60('guess'+j));if(j!==2)flow60('retrycase');
 }
}
flow60('tab3');
for(const [i,n]of [5,5,5].entries()){
 flow60('path'+i);flow60('pick5');check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count60="0"'));
 for(let j=0;j<n;j++){flow60('pick'+j);check('path '+[i,j],content().includes('data-count60="'+(j+1)+'"'));assert(!flow60('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow60('redo');
}
flow60('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow60('q'+i);flow60('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow60('ans'+k));flow60('retry');flow60('ans'+k);
 check('B60 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow60('review');assert(content().includes('data-topic60="'));flow60('tab4');assert(content().includes('id="why60"'));
}
check('B60 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow60('reset');flow60('exit');
check('B60 independent',progress()===original&&writes()===0);
// RAAS and ANP. Independent expectations for local causal effects.
mode('exam');
const flow61=k=>push('learnContent','data-ph61',k);
flow61('launch');check('B61 start',content().includes('id="rc61"')&&content().includes('data-scene61="0"'));
for(let i=0;i<6;i++){
 flow61('scene'+i);
 for(let j=0;j<2;j++){
  flow61('phase'+j);
  check('B61 state '+[i,j],content().includes('data-scene61="'+i+'" data-phase61="'+j+'"')&&content().includes(test('B61.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place61=/g)||[]).length===3);
 }
 flow61('try');check('B61 scene to experiment '+i,content().includes('data-model61="'+[0,1,2,2,3,0][i]+'"'));flow61('tab0');
}
flow61('tab5');
const result61=(model,want)=>{
 const values=content().match(/data-values61="([^"]+)"/)[1].split('|').map(Number);
 check('B61 model '+model+' '+want.slice(0,2),content().includes('data-model61="'+model+'"')&&values.length===want.length&&want.every((v,i)=>Math.abs(v-values[i])<.000501));
};
for(let m=0;m<=3;m++){
 flow61('model'+m);
 let controls=[['low','stretch','osm'],['agt','ren','ace'],['ang','cortex','tubule'],['fill','gland','renal']][m];
 for(let n=0;n<8;n++){
  const bits=n.toString(2).padStart(3,'0');
  controls.forEach((k,i)=>flow61(k+bits[i]));
  const chain=[n,+(n>=6),+(n===7)];
  result61(m,m===0?[n,+(n>=4),+([2,3,6,7].includes(n)),n%2]:m===2?[n,+(n>=4),...chain.slice(1)]:chain);
 }
 flow61('base');result61(m,[[4,1,0,0],[7,1,1],[7,1,1,1],[7,1,1]][m]);
}
for(const [i,k]of [1,3,4,8].entries()){
 flow61('model'+i);flow61('calcquiz');check('B61 exercise '+i,content().includes('data-ph61="q'+k+'" class="" aria-current="step"'));flow61('tab5');
}
flow61('tab1');
for(const k of ['c5_122', 'c5_123', 'c5_124', 'c5_125', 'r4_042', 'r4_044', 'r4_045', 'r4_046', 'r4_047', 'r4_048', 'r4_049', 'r4_050', 'r4_051', 'r4_052', 'r4_053', 'r4_054', 'r4_055', 'r4_056']){
 flow61('edge-'+k);flow61('go-'+k);
 check('B61 atlas '+k,test('state.view')==='raasview'&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 push('detail','data-ab61',k);check('B61 return '+k,content().includes('data-topic61="'+k+'"'));
}
flow61('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow61('case'+i);
 for(let j=0;j<3;j++){
  flow61('guess'+j);check('B61 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow61('guess'+j));if(j!==2)flow61('retrycase');
 }
}
flow61('tab3');
for(const [i,n]of [5,5,5].entries()){
 flow61('path'+i);flow61('pick5');check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count61="0"'));
 for(let j=0;j<n;j++){flow61('pick'+j);check('path '+[i,j],content().includes('data-count61="'+(j+1)+'"'));assert(!flow61('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow61('redo');
}
flow61('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow61('q'+i);flow61('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow61('ans'+k));flow61('retry');flow61('ans'+k);
 check('B61 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow61('review');assert(content().includes('data-topic61="'));flow61('tab4');assert(content().includes('id="why61"'));
}
check('B61 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow61('reset');flow61('exit');
check('B61 independent',progress()===original&&writes()===0);
// Coronary models. Independent expectations for local causal effects.
mode('exam');
const flow62=k=>push('learnContent','data-ph62',k);
flow62('launch');check('B62 start',content().includes('id="rc62"')&&content().includes('data-scene62="0"'));
for(let i=0;i<6;i++){
 flow62('scene'+i);
 for(let j=0;j<2;j++){
  flow62('phase'+j);
  check('B62 state '+[i,j],content().includes('data-scene62="'+i+'" data-phase62="'+j+'"')&&content().includes(test('B62.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place62=/g)||[]).length===3);
 }
 flow62('try');check('B62 scene to experiment '+i,content().includes('data-model62="'+[0,0,1,2,3,3][i]+'"'));flow62('tab0');
}
flow62('tab5');
const result62=(model,want)=>{
 const values=content().match(/data-values62="([^"]+)"/)[1].split('|').map(Number);
 check('B62 model '+model+' '+want.slice(0,2),content().includes('data-model62="'+model+'"')&&values.length===want.length&&want.every((v,i)=>Math.abs(v-values[i])<.000501));
};
for(let m=0;m<=3;m++){
 flow62('model'+m);
 let controls=[['main', 'left', 'right'], ['size', 'wall', 'clot'], ['damage', 'plate', 'mesh'], ['flow', 'unit', 'need']][m];
 for(let n=0;n<8;n++){
  const bits=n.toString(2).padStart(3,'0');
  controls.forEach((k,i)=>flow62(k+bits[i]));
  const base=n>=4?12:8,open=base-4*([2,3,6,7].includes(n)?1:0)-4*(n%2);
  const cap=[2,2,4,4,4,4,8,8][n],need=n%2?5:3;
  result62(m,m===1?[n,base,open]:m===3?[n,cap,need,Math.max(0,need-cap)]:[n,+(n>=6),+(n===5||n===7)]);
 }
 flow62('base');result62(m,[[7,1,1],[6,12,8],[7,1,1],[5,4,5,1]][m]);
}
for(const [i,k]of [1,3,4,8].entries()){
 flow62('model'+i);flow62('calcquiz');check('B62 exercise '+i,content().includes('data-ph62="q'+k+'" class="" aria-current="step"'));flow62('tab5');
}
flow62('tab1');
for(const k of ['c5_027', 'c5_028', 'c5_029', 'c5_030', 'c5_031', 'c5_128', 'c5_129', 'c5_098', 'c5_102', 'c5_103', 'c5_104', 'c5_105']){
 flow62('edge-'+k);flow62('go-'+k);
 check('B62 atlas '+k,test('state.view')===([98,102,103,104,105].includes(Number(k.slice(3)))?'clot5':'dis5')&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 push('detail','data-ab62',k);check('B62 return '+k,content().includes('data-topic62="'+k+'"'));
}
flow62('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow62('case'+i);
 for(let j=0;j<3;j++){
  flow62('guess'+j);check('B62 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow62('guess'+j));if(j!==2)flow62('retrycase');
 }
}
flow62('tab3');
for(const [i,n]of [5,5,5].entries()){
 flow62('path'+i);flow62('pick5');check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count62="0"'));
 for(let j=0;j<n;j++){flow62('pick'+j);check('path '+[i,j],content().includes('data-count62="'+(j+1)+'"'));assert(!flow62('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow62('redo');
}
flow62('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow62('q'+i);flow62('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow62('ans'+k));flow62('retry');flow62('ans'+k);
 check('B62 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow62('review');assert(content().includes('data-topic62="'));flow62('tab4');assert(content().includes('id="why62"'));
}
check('B62 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow62('reset');flow62('exit');
check('B62 independent',progress()===original&&writes()===0);
// Animal gas exchange. Four-point reference values computed separately.
mode('exam');
const flow63=k=>push('learnContent','data-ph63',k);
flow63('launch');check('B63 start',content().includes('id="rc63"')&&content().includes('data-scene63="0"'));
for(let i=0;i<6;i++){
 flow63('scene'+i);
 for(let j=0;j<2;j++){
  flow63('phase'+j);
  check('B63 state '+[i,j],content().includes('data-scene63="'+i+'" data-phase63="'+j+'"')&&content().includes(test('B63.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place63=/g)||[]).length===3);
 }
 flow63('try');check('B63 scene to experiment '+i,content().includes('data-model63="'+[1,0,2,3,3,3][i]+'"'));flow63('tab0');
}
flow63('tab5');
const result63=(model,want)=>{
 const values=content().match(/data-values63="([^"]+)"/)[1].split('|').map(Number);
 check('B63 model '+model+' '+want.slice(0,2),content().includes('data-model63="'+model+'"')&&values.length===want.length&&want.every((v,i)=>Math.abs(v-values[i])<.000501));
};
for(let m=0;m<=3;m++){
 flow63('model'+m);
 const controls=[["back","water","blood"],["area","grad","thick"],["port","upper","lower"],["gas","air","cap"]][m];
 for(let n=0;n<8;n++){
  const bits=n.toString(2).padStart(3,'0');
  controls.forEach((k,i)=>flow63(k+bits[i]));
  result63(m,[[[0,80.0,20.0,61.0,39.0,54.1,45.9,51.5,48.5,48.5],[1,80.0,50.0,70.5,59.5,67.0,63.0,65.7,64.3,64.3],[2,110.0,20.0,81.6,48.4,71.1,58.9,67.2,62.8,62.8],[3,110.0,50.0,91.0,69.0,84.1,75.9,81.5,78.5,78.5],[4,80.0,56.0,68.0,44.0,56.0,32.0,44.0,20.0,56.0],[5,80.0,68.0,74.0,62.0,68.0,56.0,62.0,50.0,68.0],[6,110.0,74.0,92.0,56.0,74.0,38.0,56.0,20.0,74.0],[7,110.0,86.0,98.0,74.0,86.0,62.0,74.0,50.0,86.0]],[[0,1],[1,0.5],[2,2],[3,1],[4,2],[5,1],[6,4],[7,2]],[[0,0,0],[1,0,0],[2,0,0],[3,0,0],[4,0,0],[5,0,1],[6,1,0],[7,1,1]],[[0,30,30,0],[1,30,50,-20],[2,50,30,20],[3,50,50,0],[4,30,30,0],[5,30,50,-20],[6,50,30,20],[7,50,50,0]]][m][n]);
  if(m===0){
   for(const j of [3,1,2,0]){
    flow63('point'+j);
    const a=content().match(/data-values63="([^"]+)"/)[1].split('|').map(Number);
    const diff=Number((a[1+j*2]-a[2+j*2]).toFixed(1));
    check('B63 paired reading '+[n,j],content().includes('จุด '+(j+1)+' • น้ำ − เลือด')&&content().includes(' = '+diff+' mmHg')&&diff>0);
   }
  }
 }
 flow63('base');result63(m,[[6,110.0,74.0,92.0,56.0,74.0,38.0,56.0,20.0,74.0],[0,1],[7,1,1],[2,50,30,20]][m]);
}
for(const [i,k]of [1,3,4,8].entries()){
 flow63('model'+i);flow63('calcquiz');check('B63 exercise '+i,content().includes('data-ph63="q'+k+'" class="" aria-current="step"'));flow63('tab5');
}
flow63('tab1');
for(const k of ["r6_001","r6_002","r6_005","r6_003","r6_009","r6_004","r6_010","r6_011","r6_006","r6_012","r6_013","r6_007","r6_008"]){
 flow63('edge-'+k);flow63('go-'+k);
 check('B63 atlas '+k,test('state.view')==='animal6'&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 const g=get('edges').innerHTML.split('data-edge="'+k+'"')[1].split('</g>')[0];
 check('B63 arrow '+k,g.includes('marker-end')===['r6_011','r6_013'].includes(k)&&g.includes('stroke-dasharray')===(Number(k.slice(-3))<=8));
 push('detail','data-ab63',k);check('B63 return '+k,content().includes('data-topic63="'+k+'"'));
}
flow63('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow63('case'+i);
 for(let j=0;j<3;j++){
  flow63('guess'+j);check('B63 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow63('guess'+j));if(j!==2)flow63('retrycase');
 }
}
flow63('tab3');
for(const [i,n]of [5,5,5].entries()){
 flow63('path'+i);flow63('pick5');check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count63="0"'));
 for(let j=0;j<n;j++){flow63('pick'+j);check('path '+[i,j],content().includes('data-count63="'+(j+1)+'"'));assert(!flow63('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow63('redo');
}
flow63('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow63('q'+i);flow63('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow63('ans'+k));flow63('retry');flow63('ans'+k);
 check('B63 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow63('review');assert(content().includes('data-topic63="'));flow63('tab4');assert(content().includes('id="why63"'));
}
check('B63 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow63('reset');flow63('exit');
check('B63 independent',progress()===original&&writes()===0);
// G30 human airway and mucus transport.
mode('exam');
const flow64=k=>push('learnContent','data-ph64',k);
flow64('launch');check('B64 start',content().includes('id="rc64"')&&content().includes('data-scene64="0"'));
for(let i=0;i<6;i++){
 flow64('scene'+i);
 for(let j=0;j<2;j++){
  flow64('phase'+j);
  check('B64 state '+[i,j],content().includes('data-scene64="'+i+'" data-phase64="'+j+'"')&&content().includes(test('B64.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place64=/g)||[]).length===3);
 }
 flow64('try');check('B64 scene to experiment '+i,content().includes('data-model64="'+[0,0,2,3,1,3][i]+'"'));flow64('tab0');
}
flow64('tab5');
const result64=(model,want)=>{
 const values=content().match(/data-values64="([^"]+)"/)[1].split('|').map(Number);
 check('B64 model '+model+' '+want.slice(0,2),content().includes('data-model64="'+model+'"')&&values.length===want.length&&want.every((v,i)=>Math.abs(v-values[i])<.000501));
};
for(let m=0;m<=3;m++){
 flow64('model'+m);
 const controls=[["reverse","oral","deep"],["exhale","beat","late"],["stem","right","left"],["site"]][m];
 for(let n=0;n<8;n++){
  const bits=n.toString(2).padStart(3,'0');
  controls.forEach((k,i)=>flow64(k+(m===3?n:bits[i])));
  result64(m,[[[0,0,1],[1,4,5],[2,0,1],[3,4,5],[4,3,2],[5,7,6],[6,3,2],[7,7,6]],[[0,1,0,362],[1,1,0,362],[2,1,-1,362],[3,1,-1,116],[4,-1,0,362],[5,-1,0,362],[6,-1,-1,362],[7,-1,-1,116]],[[0,0,0],[1,0,0],[2,0,0],[3,0,0],[4,0,0],[5,0,1],[6,1,0],[7,1,1]],[[0,0],[1,0],[2,0],[3,0],[4,0],[5,1],[6,1],[7,1]]][m][n]);
  if(m===0){
   for(const j of [3,1,2,0]){
    flow64('point'+j);
    const pos=n%2*4+j, next=pos+(n>3?-1:1);result64(0,[n,pos,next>=0&&next<=7?next:-1]);
   }
  }
 }
 flow64('base');result64(m,[[0,0,1],[2,1,-1,362],[7,1,1],[4,0]][m]);
}
flow64('model0');
for(const v of [0,1]){
 flow64('reverse'+v);flow64('first');
 for(let j=0;j<8;j++){
  const p=v?7-j:j;result64(0,[4*v+(p>3?1:0),p,j<7?p+(v?-1:1):-1]);flow64('walk');
 }
}
for(const [i,k]of [0,5,3,7].entries()){
 flow64('model'+i);flow64('calcquiz');check('B64 exercise '+i,content().includes('data-ph64="q'+k+'" class="" aria-current="step"'));flow64('tab5');
}
flow64('tab1');
for(const k of ["r6_020","r6_014","r6_015","r6_021","r6_016","r6_017","r6_018","r6_019","r6_022"]){
 flow64('edge-'+k);flow64('go-'+k);
 check('B64 atlas '+k,test("state.air64&&state.view==='respview6'")&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 const g=get('edges').innerHTML.split('data-edge="'+k+'"')[1].split('</g>')[0];
 check('B64 arrow '+k,g.includes('marker-end')===(Number(k.slice(-3))<20)&&g.includes('stroke-dasharray')===(Number(k.slice(-3))>=20));
 push('detail','data-ab64',k);check('B64 return '+k,content().includes('data-topic64="'+k+'"'));
}
flow64('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow64('case'+i);
 for(let j=0;j<3;j++){
  flow64('guess'+j);check('B64 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow64('guess'+j));if(j!==2)flow64('retrycase');
 }
}
flow64('tab3');
for(const [i,n]of [7,7,5].entries()){
 flow64('path'+i);flow64('pick'+n);check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count64="0"'));
 for(let j=0;j<n;j++){flow64('pick'+j);check('path '+[i,j],content().includes('data-count64="'+(j+1)+'"'));assert(!flow64('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow64('redo');
}
flow64('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow64('q'+i);flow64('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow64('ans'+k));flow64('retry');flow64('ans'+k);
 check('B64 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow64('review');assert(content().includes('data-topic64="'));flow64('tab4');assert(content().includes('id="why64"'));
}
check('B64 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow64('reset');flow64('exit');
check('B64 independent',progress()===original&&writes()===0);
// G31 lung structure and diffusion.
mode('exam');
const flow65=k=>push('learnContent','data-ph65',k);
flow65('launch');check('B65 start',content().includes('id="rc65"')&&content().includes('data-scene65="0"'));
for(let i=0;i<6;i++){
 flow65('scene'+i);
 for(let j=0;j<2;j++){
  flow65('phase'+j);
  check('B65 state '+[i,j],content().includes('data-scene65="'+i+'" data-phase65="'+j+'"')&&content().includes(test('B65.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place65=/g)||[]).length===3);
 }
 flow65('try');check('B65 scene to experiment '+i,content().includes('data-model65="'+[3,3,3,2,0,1][i]+'"'));flow65('tab0');
}
flow65('tab5');
const result65=(model,want)=>{
 const values=content().match(/data-values65="([^"]+)"/)[1].split('|').map(Number);
 check('B65 model '+model+' '+want.slice(0,2),content().includes('data-model65="'+model+'"')&&values.length===want.length&&want.every((v,i)=>Math.abs(v-values[i])<.000501));
};
for(let m=0;m<=3;m++){
 flow65('model'+m);
 const controls=[["co","air","vein"],["half","gradient","thick"],["ta","tb","small"],["site"]][m];
 for(let n=0;n<8;n++){
  const bits=n.toString(2).padStart(3,'0');
  controls.forEach((k,i)=>flow65(k+(m===3?n:bits[i])));
  result65(m,[[[0,40,40,0],[1,40,100,-60],[2,100,40,60],[3,100,100,0],[4,40,40,0],[5,40,46,-6],[6,46,40,6],[7,46,46,0]],[[0,1,1,1,1],[1,1,1,2,0.5],[2,1,2,1,2],[3,1,2,2,1],[4,0.5,1,1,0.5],[5,0.5,1,2,0.25],[6,0.5,2,1,1],[7,0.5,2,2,0.5]],[[0,1,1,1],[1,1,2,2],[2,1,0.5,0.5],[3,1,1,1],[4,0.5,1,2],[5,0.5,2,4],[6,0.5,0.5,1],[7,0.5,1,2]],[[0,36],[1,67],[2,80],[3,94],[4,108],[5,132],[6,148],[7,178]]][m][n]);
 }
 flow65('base');result65(m,[[2,100,40,60],[0,1,1,1,1],[0,1,1,1],[0,36]][m]);
}
flow65('model0');flow65('carbon');result65(0,[5,40,46,-6]);flow65('oxygen');result65(0,[2,100,40,60]);
flow65('model1');flow65('quarter');result65(1,[5,.5,1,2,.25]);
flow65('model2');flow65('match');result65(2,[3,1,1,1]);
flow65('model3');flow65('base');
for(const [n,y]of [36,67,80,94,108,132,148,178].entries()){result65(3,[n,y]);flow65('walk')}
result65(3,[0,36]);
for(const [i,k]of [5,6,7,9].entries()){
 flow65('model'+i);flow65('calcquiz');check('B65 exercise '+i,content().includes('data-ph65="q'+k+'" class="" aria-current="step"'));flow65('tab5');
}
flow65('tab1');
for(const k of ["r6_023","r6_024","r6_025","r6_028","r6_029","r6_026","r6_027","r6_030"]){
 flow65('edge-'+k);flow65('go-'+k);
 check('B65 atlas '+k,test("state.sac65&&state.view==='alveoli6'")&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 const g=get('edges').innerHTML.split('data-edge="'+k+'"')[1].split('</g>')[0];
 check('B65 arrow '+k,g.includes('marker-end')===[26,27].includes(Number(k.slice(-3)))&&g.includes('stroke-dasharray')===![26,27].includes(Number(k.slice(-3))));
 push('detail','data-ab65',k);check('B65 return '+k,content().includes('data-topic65="'+k+'"'));
}
flow65('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow65('case'+i);
 for(let j=0;j<3;j++){
  flow65('guess'+j);check('B65 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow65('guess'+j));if(j!==2)flow65('retrycase');
 }
}
flow65('tab3');
for(const [i,n]of [7,7,5].entries()){
 flow65('path'+i);flow65('pick'+n);check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count65="0"'));
 for(let j=0;j<n;j++){flow65('pick'+j);check('path '+[i,j],content().includes('data-count65="'+(j+1)+'"'));assert(!flow65('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow65('redo');
}
flow65('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow65('q'+i);flow65('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow65('ans'+k));flow65('retry');flow65('ans'+k);
 check('B65 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow65('review');assert(content().includes('data-topic65="'));flow65('tab4');assert(content().includes('id="why65"'));
}
check('B65 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow65('reset');flow65('exit');
check('B65 independent',progress()===original&&writes()===0);
mode('exam');
const flow66=k=>push('learnContent','data-ph66',k);
flow66('launch');check('B66 start',content().includes('id="rc66"')&&content().includes('data-scene66="0"'));
for(let i=0;i<6;i++){
 flow66('scene'+i);
 for(let j=0;j<2;j++){
  flow66('phase'+j);
  check('B66 state '+[i,j],content().includes('data-scene66="'+i+'" data-phase66="'+j+'"')&&content().includes(test('B66.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place66=/g)||[]).length===3);
 }
 flow66('try');check('B66 scene to experiment '+i,content().includes('data-model66="'+[0,0,1,2,0,3][i]+'"'));flow66('tab0');
}
flow66('tab5');
const result66=(model,want)=>{
 const values=content().match(/data-values66="([^"]+)"/)[1].split('|').map(Number);
 check('B66 model '+model+' '+want.slice(0,2),content().includes('data-model66="'+model+'"')&&values.length===want.length&&want.every((v,i)=>Math.abs(v-values[i])<.000501));
};
const vectors66=[[[0,0,0,0],[1,50,-1,1],[2,100,0,0],[3,50,1,-1]],[[0,-1,1,1.0],[1,-1,2,0.5],[2,-1,3,0.3333333333333333],[3,0,1,0.0],[4,0,2,0.0],[5,0,3,0.0],[6,1,1,-1.0],[7,1,2,-0.5],[8,1,3,-0.3333333333333333]],[[0,-1,-5,4],[1,-1,-8,7],[2,0,-5,5],[3,0,-8,8],[4,1,-5,6],[5,1,-8,9]],[[0,250,12,100,3.0,1.8],[1,250,12,150,3.0,1.2],[2,250,24,100,6.0,3.6],[3,250,24,150,6.0,2.4],[4,500,12,100,6.0,4.8],[5,500,12,150,6.0,4.2],[6,500,24,100,12.0,9.6],[7,500,24,150,12.0,8.4]]], actions66=[[["step0"],["step1"],["step2"],["step3"]],[["pa0","res0"],["pa0","res1"],["pa0","res2"],["pa1","res0"],["pa1","res1"],["pa1","res2"],["pa2","res0"],["pa2","res1"],["pa2","res2"]],[["pb0","pl0"],["pb0","pl1"],["pb1","pl0"],["pb1","pl1"],["pb2","pl0"],["pb2","pl1"]],[["tv0","hz0","dead0"],["tv0","hz0","dead1"],["tv0","hz1","dead0"],["tv0","hz1","dead1"],["tv1","hz0","dead0"],["tv1","hz0","dead1"],["tv1","hz1","dead0"],["tv1","hz1","dead1"]]];
 for(let m=0;m<4;m++){
  flow66('model'+m);
  for(const [n,k]of actions66[m].entries()){
   k.forEach(flow66);result66(m,vectors66[m][n]);
  }
  flow66('base');result66(m,vectors66[m][[0,0,2,5][m]]);
 }
 flow66('model0');
 for(const n of [0,1,2,3,0]){result66(0,vectors66[0][n]);flow66('walk')}
 flow66('backstep');result66(0,vectors66[0][0]);
 flow66('model1');flow66('reverse');result66(1,vectors66[1][6]);flow66('equal');result66(1,vectors66[1][3]);
 flow66('model2');flow66('endin');result66(2,vectors66[2][3]);flow66('endout');result66(2,vectors66[2][2]);
 flow66('model3');flow66('quick');result66(3,vectors66[3][3]);flow66('deep');result66(3,vectors66[3][5]);
 for(const [i,k]of [5,6,7,9].entries()){
 flow66('model'+i);flow66('calcquiz');check('B66 exercise '+i,content().includes('data-ph66="q'+k+'" class="" aria-current="step"'));flow66('tab5');
}
flow66('tab1');
for(const k of ["r6_031","r6_032","r6_033","r6_034","r6_035","r6_036","r6_037","r6_079"]){
 flow66('edge-'+k);flow66('go-'+k);
 check('B66 atlas '+k,test("state.pump66&&state.view==='breath6'")&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 const g=get('edges').innerHTML.split('data-edge="'+k+'"')[1].split('</g>')[0];
 check('B66 arrow '+k,g.includes('marker-end')===true&&g.includes('stroke-dasharray')===(k==='r6_079'));
 push('detail','data-ab66',k);check('B66 return '+k,content().includes('data-topic66="'+k+'"'));
}
flow66('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow66('case'+i);
 for(let j=0;j<3;j++){
  flow66('guess'+j);check('B66 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow66('guess'+j));if(j!==2)flow66('retrycase');
 }
}
flow66('tab3');
for(const [i,n]of [7,7,5].entries()){
 flow66('path'+i);flow66('pick'+n);check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count66="0"'));
 for(let j=0;j<n;j++){flow66('pick'+j);check('path '+[i,j],content().includes('data-count66="'+(j+1)+'"'));assert(!flow66('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow66('redo');
}
flow66('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow66('q'+i);flow66('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow66('ans'+k));flow66('retry');flow66('ans'+k);
 check('B66 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow66('review');assert(content().includes('data-topic66="'));flow66('tab4');assert(content().includes('id="why66"'));
}
check('B66 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow66('reset');flow66('exit');
check('B66 independent',progress()===original&&writes()===0);
mode('exam');
const flow67=k=>push('learnContent','data-ph67',k);
flow67('launch');check('B67 start',content().includes('id="rc67"')&&content().includes('data-scene67="0"'));
for(let i=0;i<6;i++){
 flow67('scene'+i);
 for(let j=0;j<2;j++){
  flow67('phase'+j);
  check('B67 state '+[i,j],content().includes('data-scene67="'+i+'" data-phase67="'+j+'"')&&content().includes(test('B67.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place67=/g)||[]).length===3);
 }
 flow67('try');check('B67 scene to experiment '+i,content().includes('data-model67="'+[0,0,1,0,2,3][i]+'"'));flow67('tab0');
}
flow67('tab5');
const result67=(model,want)=>{
 const values=content().match(/data-values67="([^"]+)"/)[1].split('|').map(Number);
 check('B67 model '+model+' '+want.slice(0,2),content().includes('data-model67="'+model+'"')&&values.length===want.length&&want.every((v,i)=>Math.abs(v-values[i])<.000501));
};
const vectors67=[[[0,2300,2800,500],[1,2800,5800,3000],[2,1200,2300,1100],[3,0,1200,1200],[4,1200,5800,4600],[5,0,5800,5800],[6,2300,5800,3500],[7,0,2300,2300],[8,2400,2900,500],[9,2900,6000,3100],[10,1100,2400,1300],[11,0,1100,1100],[12,1100,6000,4900],[13,0,6000,6000],[14,2400,6000,3600],[15,0,2400,2400]],[[0,500,3000,1100,1200,4600,5800,3500,2300],[1,500,3000,1100,1400,4600,6000,3500,2500],[2,500,3000,900,1200,4400,5600,3500,2100],[3,500,3000,900,1400,4400,5800,3500,2300],[4,500,2400,1100,1200,4000,5200,2900,2300],[5,500,2400,1100,1400,4000,5400,2900,2500],[6,500,2400,900,1200,3800,5000,2900,2100],[7,500,2400,900,1400,3800,5200,2900,2300],[8,600,3000,1100,1200,4700,5900,3600,2300],[9,600,3000,1100,1400,4700,6100,3600,2500],[10,600,3000,900,1200,4500,5700,3600,2100],[11,600,3000,900,1400,4500,5900,3600,2300],[12,600,2400,1100,1200,4100,5300,3000,2300],[13,600,2400,1100,1400,4100,5500,3000,2500],[14,600,2400,900,1200,3900,5100,3000,2100],[15,600,2400,900,1400,3900,5300,3000,2300]],[[0,3500,-1100,4600,-1,-1,-1],[1,3500,-1100,4600,1200,2300,5800],[2,3500,-1100,4600,1400,2500,6000],[3,3600,-1300,4900,-1,-1,-1],[4,3600,-1300,4900,1200,2500,6100],[5,3600,-1300,4900,1400,2700,6300]],[[0,250,12,3.0],[1,250,24,6.0],[2,500,12,6.0],[3,500,24,12.0],[4,600,12,7.2],[5,600,24,14.4]]], actions67=[[["set0","band0"],["set0","band1"],["set0","band2"],["set0","band3"],["set0","band4"],["set0","band5"],["set0","band6"],["set0","band7"],["set1","band0"],["set1","band1"],["set1","band2"],["set1","band3"],["set1","band4"],["set1","band5"],["set1","band6"],["set1","band7"]],[["vt0","ir0","er0","rv0"],["vt0","ir0","er0","rv1"],["vt0","ir0","er1","rv0"],["vt0","ir0","er1","rv1"],["vt0","ir1","er0","rv0"],["vt0","ir1","er0","rv1"],["vt0","ir1","er1","rv0"],["vt0","ir1","er1","rv1"],["vt1","ir0","er0","rv0"],["vt1","ir0","er0","rv1"],["vt1","ir0","er1","rv0"],["vt1","ir0","er1","rv1"],["vt1","ir1","er0","rv0"],["vt1","ir1","er0","rv1"],["vt1","ir1","er1","rv0"],["vt1","ir1","er1","rv1"]],[["series0","known0"],["series0","known1"],["series0","known2"],["series1","known0"],["series1","known1"],["series1","known2"]],[["tv0","hz0"],["tv0","hz1"],["tv1","hz0"],["tv1","hz1"],["tv2","hz0"],["tv2","hz1"]]];
 for(let m=0;m<4;m++){
  flow67('model'+m);
  for(const [n,k]of actions67[m].entries()){
   k.forEach(flow67);result67(m,vectors67[m][n]);
  }
  flow67('base');result67(m,vectors67[m][[0,0,0,2][m]]);
 }
 flow67('model0');
 for(let n=0;n<8;n++){result67(0,vectors67[0][n]);flow67('walk')}
 flow67('swap');result67(0,vectors67[0][8]);
 flow67('model2');flow67('revealrv');result67(2,vectors67[2][1]);flow67('mask');result67(2,vectors67[2][0]);
 flow67('model3');flow67('quick');result67(3,vectors67[3][1]);flow67('deep');result67(3,vectors67[3][2]);
 for(const [i,k]of [5,6,7,9].entries()){
 flow67('model'+i);flow67('calcquiz');check('B67 exercise '+i,content().includes('data-ph67="q'+k+'" class="" aria-current="step"'));flow67('tab5');
}
flow67('tab1');
for(const k of ["r6_038","r6_039","r6_040","r6_041","r6_042","r6_043","r6_044","r6_045","r6_046","r6_047","r6_048"]){
 flow67('edge-'+k);flow67('go-'+k);
 check('B67 atlas '+k,test("state.cap67&&state.view==='volumes6'")&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 const g=get('edges').innerHTML.split('data-edge="'+k+'"')[1].split('</g>')[0];
 check('B67 arrow '+k,g.includes('marker-end')===true&&g.includes('stroke-dasharray')===['r6_047','r6_048'].includes(k));
 push('detail','data-ab67',k);check('B67 return '+k,content().includes('data-topic67="'+k+'"'));
}
flow67('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow67('case'+i);
 for(let j=0;j<3;j++){
  flow67('guess'+j);check('B67 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow67('guess'+j));if(j!==2)flow67('retrycase');
 }
}
flow67('tab3');
for(const [i,n]of [7,7,5].entries()){
 flow67('path'+i);flow67('pick'+n);check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count67="0"'));
 for(let j=0;j<n;j++){flow67('pick'+j);check('path '+[i,j],content().includes('data-count67="'+(j+1)+'"'));assert(!flow67('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow67('redo');
}
flow67('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow67('q'+i);flow67('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow67('ans'+k));flow67('retry');flow67('ans'+k);
 check('B67 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow67('review');assert(content().includes('data-topic67="'));flow67('tab4');assert(content().includes('id="why67"'));
}
check('B67 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow67('reset');flow67('exit');
check('B67 independent',progress()===original&&writes()===0);
mode('exam');
const flow68=k=>push('learnContent','data-ph68',k);
flow68('launch');check('B68 start',content().includes('id="rc68"')&&content().includes('data-scene68="0"'));
for(let i=0;i<6;i++){
 flow68('scene'+i);
 for(let j=0;j<2;j++){
  flow68('phase'+j);
  check('B68 state '+[i,j],content().includes('data-scene68="'+i+'" data-phase68="'+j+'"')&&content().includes(test('B68.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place68=/g)||[]).length===3);
 }
 flow68('try');check('B68 scene to experiment '+i,content().includes('data-model68="'+[0,1,0,1,2,3][i]+'"'));flow68('tab0');
}
flow68('tab5');
const result68=(model,want)=>{
 const values=content().match(/data-values68="([^"]+)"/)[1].split('|').map(Number);
 check('B68 model '+model+' '+want.slice(0,2),content().includes('data-model68="'+model+'"')&&values.length===want.length&&want.every((v,i)=>Math.abs(v-values[i])<.000501));
};
const vectors68=[[[0,40,40,40,40,0,0,0,0],[1,40,40,40,45,0,-5,0,-1],[2,40,40,45,40,0,5,0,1],[3,40,40,45,45,0,0,0,0],[4,40,70,40,40,-30,0,-1,0],[5,40,70,40,45,-30,-5,-1,-1],[6,40,70,45,40,-30,5,-1,1],[7,40,70,45,45,-30,0,-1,0],[8,40,100,40,40,-60,0,-1,0],[9,40,100,40,45,-60,-5,-1,-1],[10,40,100,45,40,-60,5,-1,1],[11,40,100,45,45,-60,0,-1,0],[12,70,40,40,40,30,0,1,0],[13,70,40,40,45,30,-5,1,-1],[14,70,40,45,40,30,5,1,1],[15,70,40,45,45,30,0,1,0],[16,70,70,40,40,0,0,0,0],[17,70,70,40,45,0,-5,0,-1],[18,70,70,45,40,0,5,0,1],[19,70,70,45,45,0,0,0,0],[20,70,100,40,40,-30,0,-1,0],[21,70,100,40,45,-30,-5,-1,-1],[22,70,100,45,40,-30,5,-1,1],[23,70,100,45,45,-30,0,-1,0],[24,100,40,40,40,60,0,1,0],[25,100,40,40,45,60,-5,1,-1],[26,100,40,45,40,60,5,1,1],[27,100,40,45,45,60,0,1,0],[28,100,70,40,40,30,0,1,0],[29,100,70,40,45,30,-5,1,-1],[30,100,70,45,40,30,5,1,1],[31,100,70,45,45,30,0,1,0],[32,100,100,40,40,0,0,0,0],[33,100,100,40,45,0,-5,0,-1],[34,100,100,45,40,0,5,0,1],[35,100,100,45,45,0,0,0,0]],[[0,40,40,40,40,0,0,0,0],[1,40,40,40,45,0,-5,0,-1],[2,40,40,45,40,0,5,0,1],[3,40,40,45,45,0,0,0,0],[4,40,70,40,40,-30,0,-1,0],[5,40,70,40,45,-30,-5,-1,-1],[6,40,70,45,40,-30,5,-1,1],[7,40,70,45,45,-30,0,-1,0],[8,40,100,40,40,-60,0,-1,0],[9,40,100,40,45,-60,-5,-1,-1],[10,40,100,45,40,-60,5,-1,1],[11,40,100,45,45,-60,0,-1,0],[12,70,40,40,40,30,0,1,0],[13,70,40,40,45,30,-5,1,-1],[14,70,40,45,40,30,5,1,1],[15,70,40,45,45,30,0,1,0],[16,70,70,40,40,0,0,0,0],[17,70,70,40,45,0,-5,0,-1],[18,70,70,45,40,0,5,0,1],[19,70,70,45,45,0,0,0,0],[20,70,100,40,40,-30,0,-1,0],[21,70,100,40,45,-30,-5,-1,-1],[22,70,100,45,40,-30,5,-1,1],[23,70,100,45,45,-30,0,-1,0],[24,100,40,40,40,60,0,1,0],[25,100,40,40,45,60,-5,1,-1],[26,100,40,45,40,60,5,1,1],[27,100,40,45,45,60,0,1,0],[28,100,70,40,40,30,0,1,0],[29,100,70,40,45,30,-5,1,-1],[30,100,70,45,40,30,5,1,1],[31,100,70,45,45,30,0,1,0],[32,100,100,40,40,0,0,0,0],[33,100,100,40,45,0,-5,0,-1],[34,100,100,45,40,0,5,0,1],[35,100,100,45,45,0,0,0,0]],[[0,21,760,159.6],[1,21,600,126.0],[2,21,500,105.0],[3,0.04,760,0.304],[4,0.04,600,0.24],[5,0.04,500,0.2]],[[0,1.0,0,1,0.0],[1,1.0,0,2,0.0],[2,1.0,1,1,1.0],[3,1.0,1,2,0.5],[4,1.0,2,1,2.0],[5,1.0,2,2,1.0],[6,0.5,0,1,0.0],[7,0.5,0,2,0.0],[8,0.5,1,1,0.5],[9,0.5,1,2,0.25],[10,0.5,2,1,1.0],[11,0.5,2,2,0.5]]], actions68=[[["al0","ar0","cl0","cr0"],["al0","ar0","cl0","cr1"],["al0","ar0","cl1","cr0"],["al0","ar0","cl1","cr1"],["al0","ar1","cl0","cr0"],["al0","ar1","cl0","cr1"],["al0","ar1","cl1","cr0"],["al0","ar1","cl1","cr1"],["al0","ar2","cl0","cr0"],["al0","ar2","cl0","cr1"],["al0","ar2","cl1","cr0"],["al0","ar2","cl1","cr1"],["al1","ar0","cl0","cr0"],["al1","ar0","cl0","cr1"],["al1","ar0","cl1","cr0"],["al1","ar0","cl1","cr1"],["al1","ar1","cl0","cr0"],["al1","ar1","cl0","cr1"],["al1","ar1","cl1","cr0"],["al1","ar1","cl1","cr1"],["al1","ar2","cl0","cr0"],["al1","ar2","cl0","cr1"],["al1","ar2","cl1","cr0"],["al1","ar2","cl1","cr1"],["al2","ar0","cl0","cr0"],["al2","ar0","cl0","cr1"],["al2","ar0","cl1","cr0"],["al2","ar0","cl1","cr1"],["al2","ar1","cl0","cr0"],["al2","ar1","cl0","cr1"],["al2","ar1","cl1","cr0"],["al2","ar1","cl1","cr1"],["al2","ar2","cl0","cr0"],["al2","ar2","cl0","cr1"],["al2","ar2","cl1","cr0"],["al2","ar2","cl1","cr1"]],[["bl0","br0","dl0","dr0"],["bl0","br0","dl0","dr1"],["bl0","br0","dl1","dr0"],["bl0","br0","dl1","dr1"],["bl0","br1","dl0","dr0"],["bl0","br1","dl0","dr1"],["bl0","br1","dl1","dr0"],["bl0","br1","dl1","dr1"],["bl0","br2","dl0","dr0"],["bl0","br2","dl0","dr1"],["bl0","br2","dl1","dr0"],["bl0","br2","dl1","dr1"],["bl1","br0","dl0","dr0"],["bl1","br0","dl0","dr1"],["bl1","br0","dl1","dr0"],["bl1","br0","dl1","dr1"],["bl1","br1","dl0","dr0"],["bl1","br1","dl0","dr1"],["bl1","br1","dl1","dr0"],["bl1","br1","dl1","dr1"],["bl1","br2","dl0","dr0"],["bl1","br2","dl0","dr1"],["bl1","br2","dl1","dr0"],["bl1","br2","dl1","dr1"],["bl2","br0","dl0","dr0"],["bl2","br0","dl0","dr1"],["bl2","br0","dl1","dr0"],["bl2","br0","dl1","dr1"],["bl2","br1","dl0","dr0"],["bl2","br1","dl0","dr1"],["bl2","br1","dl1","dr0"],["bl2","br1","dl1","dr1"],["bl2","br2","dl0","dr0"],["bl2","br2","dl0","dr1"],["bl2","br2","dl1","dr0"],["bl2","br2","dl1","dr1"]],[["gas0","atm0"],["gas0","atm1"],["gas0","atm2"],["gas1","atm0"],["gas1","atm1"],["gas1","atm2"]],[["area0","dp0","th0"],["area0","dp0","th1"],["area0","dp1","th0"],["area0","dp1","th1"],["area0","dp2","th0"],["area0","dp2","th1"],["area1","dp0","th0"],["area1","dp0","th1"],["area1","dp1","th0"],["area1","dp1","th1"],["area1","dp2","th0"],["area1","dp2","th1"]]];
 for(let m=0;m<4;m++){
  flow68('model'+m);
  for(const [n,k]of actions68[m].entries()){
   k.forEach(flow68);result68(m,vectors68[m][n]);
  }
  flow68('base');result68(m,vectors68[m][[25,10,0,2][m]]);
 }
 flow68('model0');
 flow68('challenge');check('B68 no reveal',!content().includes('data-arrow68=')&&!flow68('grade'));
 flow68('vote02');flow68('vote10');flow68('grade');check('B68 independent grades',content().includes('ถูก 2 / 2')&&content().includes('data-arrow68="1"'));
 flow68('again');flow68('vote01');flow68('ar2');assert(!flow68('grade'));flow68('display');flow68('equal');result68(0,vectors68[0][32]);
 flow68('base');flow68('flip');result68(0,vectors68[0][9]);
 flow68('model3');flow68('quarter');result68(3,vectors68[3][9]);flow68('offset');result68(3,vectors68[3][10]);
 for(const [i,k]of [5,6,7,9].entries()){
 flow68('model'+i);flow68('calcquiz');check('B68 exercise '+i,content().includes('data-ph68="q'+k+'" class="" aria-current="step"'));flow68('tab5');
}
flow68('tab1');
for(const k of ["r6_050","r6_051","r6_052","r6_053","r6_054","r6_055"]){
 flow68('edge-'+k);flow68('go-'+k);
 check('B68 atlas '+k,test("state.view==='exchange6'")&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 const g=get('edges').innerHTML.split('data-edge="'+k+'"')[1].split('</g>')[0];
 check('B68 arrow '+k,g.includes('marker-end')===true&&g.includes('stroke-dasharray')===['r6_054','r6_055'].includes(k));
 push('detail','data-ab68',k);check('B68 return '+k,content().includes('data-topic68="'+k+'"'));
}
flow68('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow68('case'+i);
 for(let j=0;j<3;j++){
  flow68('guess'+j);check('B68 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow68('guess'+j));if(j!==2)flow68('retrycase');
 }
}
flow68('tab3');
for(const [i,n]of [7,7,5].entries()){
 flow68('path'+i);flow68('pick'+n);check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count68="0"'));
 for(let j=0;j<n;j++){flow68('pick'+j);check('path '+[i,j],content().includes('data-count68="'+(j+1)+'"'));assert(!flow68('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow68('redo');
}
flow68('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow68('q'+i);flow68('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow68('ans'+k));flow68('retry');flow68('ans'+k);
 check('B68 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow68('review');assert(content().includes('data-topic68="'));flow68('tab4');assert(content().includes('id="why68"'));
}
check('B68 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow68('reset');flow68('exit');
check('B68 independent',progress()===original&&writes()===0);
mode('exam');
const flow69=k=>push('learnContent','data-ph69',k);
flow69('launch');check('B69 start',content().includes('id="rc69"')&&content().includes('data-scene69="0"'));
for(let i=0;i<6;i++){
 flow69('scene'+i);
 for(let j=0;j<2;j++){
  flow69('phase'+j);
  check('B69 state '+[i,j],content().includes('data-scene69="'+i+'" data-phase69="'+j+'"')&&content().includes(test('B69.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place69=/g)||[]).length===3);
 }
 flow69('try');check('B69 scene to experiment '+i,content().includes('data-model69="'+[0,1,1,0,2,3][i]+'"'));flow69('tab0');
}
flow69('tab5');
const result69=(model,want)=>{
 const values=content().match(/data-values69="([^"]+)"/)[1].split('|').map(Number);
 check('B69 model '+model+' '+want.slice(0,2),content().includes('data-model69="'+model+'"')&&values.length===want.length&&want.every((v,i)=>Math.abs(v-values[i])<.000501));
};
const vectors69=[[[0,9],[1,10]],[[0,0,0],[1,1,0],[2,1,0],[3,1,1]],[[0,250,8,100,2000,1200],[1,250,8,150,2000,800],[2,250,8,200,2000,400],[3,250,12,100,3000,1800],[4,250,12,150,3000,1200],[5,250,12,200,3000,600],[6,250,16,100,4000,2400],[7,250,16,150,4000,1600],[8,250,16,200,4000,800],[9,250,24,100,6000,3600],[10,250,24,150,6000,2400],[11,250,24,200,6000,1200],[12,350,8,100,2800,2000],[13,350,8,150,2800,1600],[14,350,8,200,2800,1200],[15,350,12,100,4200,3000],[16,350,12,150,4200,2400],[17,350,12,200,4200,1800],[18,350,16,100,5600,4000],[19,350,16,150,5600,3200],[20,350,16,200,5600,2400],[21,350,24,100,8400,6000],[22,350,24,150,8400,4800],[23,350,24,200,8400,3600],[24,500,8,100,4000,3200],[25,500,8,150,4000,2800],[26,500,8,200,4000,2400],[27,500,12,100,6000,4800],[28,500,12,150,6000,4200],[29,500,12,200,6000,3600],[30,500,16,100,8000,6400],[31,500,16,150,8000,5600],[32,500,16,200,8000,4800],[33,500,24,100,12000,9600],[34,500,24,150,12000,8400],[35,500,24,200,12000,7200],[36,650,8,100,5200,4400],[37,650,8,150,5200,4000],[38,650,8,200,5200,3600],[39,650,12,100,7800,6600],[40,650,12,150,7800,6000],[41,650,12,200,7800,5400],[42,650,16,100,10400,8800],[43,650,16,150,10400,8000],[44,650,16,200,10400,7200],[45,650,24,100,15600,13200],[46,650,24,150,15600,12000],[47,650,24,200,15600,10800]],[[0,0.5,0.5,1.0],[1,0.5,1,0.5],[2,0.5,2,0.25],[3,1,0.5,2.0],[4,1,1,1.0],[5,1,2,0.5],[6,2,0.5,4.0],[7,2,1,2.0],[8,2,2,1.0]]], actions69=[[["site0"],["site1"]],[["input0"],["input1"],["input2"],["input3"]],[["tv0","rate0","dead0"],["tv0","rate0","dead1"],["tv0","rate0","dead2"],["tv0","rate1","dead0"],["tv0","rate1","dead1"],["tv0","rate1","dead2"],["tv0","rate2","dead0"],["tv0","rate2","dead1"],["tv0","rate2","dead2"],["tv0","rate3","dead0"],["tv0","rate3","dead1"],["tv0","rate3","dead2"],["tv1","rate0","dead0"],["tv1","rate0","dead1"],["tv1","rate0","dead2"],["tv1","rate1","dead0"],["tv1","rate1","dead1"],["tv1","rate1","dead2"],["tv1","rate2","dead0"],["tv1","rate2","dead1"],["tv1","rate2","dead2"],["tv1","rate3","dead0"],["tv1","rate3","dead1"],["tv1","rate3","dead2"],["tv2","rate0","dead0"],["tv2","rate0","dead1"],["tv2","rate0","dead2"],["tv2","rate1","dead0"],["tv2","rate1","dead1"],["tv2","rate1","dead2"],["tv2","rate2","dead0"],["tv2","rate2","dead1"],["tv2","rate2","dead2"],["tv2","rate3","dead0"],["tv2","rate3","dead1"],["tv2","rate3","dead2"],["tv3","rate0","dead0"],["tv3","rate0","dead1"],["tv3","rate0","dead2"],["tv3","rate1","dead0"],["tv3","rate1","dead1"],["tv3","rate1","dead2"],["tv3","rate2","dead0"],["tv3","rate2","dead1"],["tv3","rate2","dead2"],["tv3","rate3","dead0"],["tv3","rate3","dead1"],["tv3","rate3","dead2"]],[["prod0","va0"],["prod0","va1"],["prod0","va2"],["prod1","va0"],["prod1","va1"],["prod1","va2"],["prod2","va0"],["prod2","va1"],["prod2","va2"]]];
 for(let m=0;m<4;m++){
  flow69('model'+m);
  for(const [n,k]of actions69[m].entries()){
   k.forEach(flow69);result69(m,vectors69[m][n]);
  }
  flow69('base');result69(m,vectors69[m][[0,1,28,5][m]]);
 }
 flow69('model0');
 flow69('challenge');check('B69 no reveal',!content().includes('Glossopharyngeal')&&!flow69('grade'));
 flow69('vote00');flow69('vote12');flow69('grade');check('B69 independent grades',content().includes('ถูก 2 / 2')&&content().includes('Glossopharyngeal'));
 flow69('again');flow69('vote01');flow69('site1');assert(!flow69('grade'));flow69('display');result69(0,vectors69[0][1]);
 flow69('model2');flow69('shallow');result69(2,vectors69[2][10]);
 flow69('model3');flow69('balance');result69(3,vectors69[3][4]);
 for(const [i,k]of [0,1,7,9].entries()){
 flow69('model'+i);flow69('calcquiz');check('B69 exercise '+i,content().includes('data-ph69="q'+k+'" class="" aria-current="step"'));flow69('tab5');
}
flow69('tab1');
for(const k of ["r6_074","r6_075","r6_073","r6_071","r6_072","r6_076","r6_077","r6_078","r6_079","r6_080"]){
 flow69('edge-'+k);flow69('go-'+k);
 check('B69 atlas '+k,test("state.view==='control6'")&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 const g=get('edges').innerHTML.split('data-edge="'+k+'"')[1].split('</g>')[0];
 check('B69 arrow '+k,g.includes('marker-end')===!['r6_074','r6_075'].includes(k)&&g.includes('stroke-dasharray')===['r6_074','r6_075','r6_071','r6_079','r6_080'].includes(k));
 push('detail','data-ab69',k);check('B69 return '+k,content().includes('data-topic69="'+k+'"'));
}
flow69('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow69('case'+i);
 for(let j=0;j<3;j++){
  flow69('guess'+j);check('B69 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow69('guess'+j));if(j!==2)flow69('retrycase');
 }
}
flow69('tab3');
for(const [i,n]of [7,7,5].entries()){
 flow69('path'+i);flow69('pick'+n);check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count69="0"'));
 for(let j=0;j<n;j++){flow69('pick'+j);check('path '+[i,j],content().includes('data-count69="'+(j+1)+'"'));assert(!flow69('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow69('redo');
}
flow69('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow69('q'+i);flow69('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow69('ans'+k));flow69('retry');flow69('ans'+k);
 check('B69 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow69('review');assert(content().includes('data-topic69="'));flow69('tab4');assert(content().includes('id="why69"'));
}
check('B69 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow69('reset');flow69('exit');
check('B69 independent',progress()===original&&writes()===0);
mode('exam');
const flow70=k=>push('learnContent','data-ph70',k);
flow70('launch');check('B70 start',content().includes('id="rc70"')&&content().includes('data-scene70="0"'));
for(let i=0;i<6;i++){
 flow70('scene'+i);
 for(let j=0;j<2;j++){
  flow70('phase'+j);
  check('B70 state '+[i,j],content().includes('data-scene70="'+i+'" data-phase70="'+j+'"')&&content().includes(test('B70.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place70=/g)||[]).length===3);
 }
 flow70('try');check('B70 scene to experiment '+i,content().includes('data-model70="'+[0,3,1,1,2,2][i]+'"'));flow70('tab0');
}
flow70('tab5');
const result70=(model,want)=>{
 const values=content().match(/data-values70="([^"]+)"/)[1].split('|').map(Number);
 check('B70 model '+model+' '+want.slice(0,2),content().includes('data-model70="'+model+'"')&&values.length===want.length&&want.every((v,i)=>Math.abs(v-values[i])<.000501));
};
const vectors70=[[[0,80,80,1,1],[1,80,100,0,2],[2,80,120,0,2],[3,100,80,2,0],[4,100,100,1,1],[5,100,120,0,2],[6,120,80,2,0],[7,120,100,2,0],[8,120,120,1,1]],[[0,2,0],[1,0,2],[2,0,0],[3,2,2]],[[0,1,2],[1,1,0],[2,0,0],[3,0,2]],[[0,18,30,20.0,7.401],[1,18,40,15.0,7.2761],[2,18,50,12.0,7.1792],[3,24,30,26.6667,7.526],[4,24,40,20.0,7.401],[5,24,50,16.0,7.3041],[6,30,30,33.3333,7.6229],[7,30,40,25.0,7.4979],[8,30,50,20.0,7.401]]], actions70=[[["prod0","va0"],["prod0","va1"],["prod0","va2"],["prod1","va0"],["prod1","va1"],["prod1","va2"],["prod2","va0"],["prod2","va1"],["prod2","va2"]],[["change0"],["change1"],["change2"],["change3"]],[["cause0"],["cause1"],["cause2"],["cause3"]],[["bicar0","pc0"],["bicar0","pc1"],["bicar0","pc2"],["bicar1","pc0"],["bicar1","pc1"],["bicar1","pc2"],["bicar2","pc0"],["bicar2","pc1"],["bicar2","pc2"]]];
 for(let m=0;m<4;m++){
  flow70('model'+m);
  for(const [n,k]of actions70[m].entries()){
   k.forEach(flow70);result70(m,vectors70[m][n]);
  }
  flow70('base');result70(m,vectors70[m][[3,0,0,4][m]]);
 }
 flow70('model0');
 flow70('challenge');check('B70 no reveal',content().includes('PaCO₂ ?')&&!flow70('grade'));
 flow70('vote02');flow70('vote10');flow70('grade');check('B70 independent grades',content().includes('ถูก 2 / 2')&&content().includes('PaCO₂ เพิ่มขึ้น • pH ลดลง'));
 flow70('again');flow70('vote01');flow70('va2');assert(!flow70('grade'));flow70('display');result70(0,vectors70[0][5]);
 flow70('match');result70(0,vectors70[0][4]);
 flow70('model3');flow70('bicar0');flow70('same');result70(3,vectors70[3][0]);
 for(const [i,k]of [0,3,7,9].entries()){
 flow70('model'+i);flow70('calcquiz');check('B70 exercise '+i,content().includes('data-ph70="q'+k+'" class="" aria-current="step"'));flow70('tab5');
}
flow70('tab1');
for(const k of ["r6_081","r6_082","r6_083","r4_057","r4_058","r4_059","r4_061","r4_063"]){
 flow70('edge-'+k);flow70('go-'+k);
 check('B70 atlas '+k,test("state.ph70&&state.view==='control6'")&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 const g=get('edges').innerHTML.split('data-edge="'+k+'"')[1].split('</g>')[0];
 check('B70 arrow '+k,g.includes('marker-end')===true&&g.includes('stroke-dasharray')===['r6_081','r6_082'].includes(k));
 push('detail','data-ab70',k);check('B70 return '+k,content().includes('data-topic70="'+k+'"'));
}
flow70('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow70('case'+i);
 for(let j=0;j<3;j++){
  flow70('guess'+j);check('B70 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow70('guess'+j));if(j!==2)flow70('retrycase');
 }
}
flow70('tab3');
for(const [i,n]of [7,7,5].entries()){
 flow70('path'+i);flow70('pick'+n);check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count70="0"'));
 for(let j=0;j<n;j++){flow70('pick'+j);check('path '+[i,j],content().includes('data-count70="'+(j+1)+'"'));assert(!flow70('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow70('redo');
}
flow70('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow70('q'+i);flow70('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow70('ans'+k));flow70('retry');flow70('ans'+k);
 check('B70 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow70('review');assert(content().includes('data-topic70="'));flow70('tab4');assert(content().includes('id="why70"'));
}
check('B70 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow70('reset');flow70('exit');
check('B70 independent',progress()===original&&writes()===0);
mode('exam');
const flow71=k=>push('learnContent','data-ph71',k);
flow71('launch');check('B71 start',content().includes('id="rc71"')&&content().includes('data-scene71="0"'));
for(let i=0;i<6;i++){
 flow71('scene'+i);
 for(let j=0;j<2;j++){
  flow71('phase'+j);
  check('B71 state '+[i,j],content().includes('data-scene71="'+i+'" data-phase71="'+j+'"')&&content().includes(test('B71.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place71=/g)||[]).length===3);
 }
 flow71('try');check('B71 scene to experiment '+i,content().includes('data-model71="'+[0,1,0,2,3,2][i]+'"'));flow71('tab0');
}
flow71('tab5');
const result71=(model,want)=>{
 const values=content().match(/data-values71="([^"]+)"/)[1].split('|').map(Number);
 check('B71 model '+model+' '+want.slice(0,2),content().includes('data-model71="'+model+'"')&&values.length===want.length&&want.every((v,i)=>Math.abs(v-values[i])<.000501));
};
const vectors71=[[[0,1,1],[1,2,0],[2,1,1],[3,0,0]],[[0,50,50,16.0,3.125],[1,50,100,16.0,6.25],[2,50,150,16.0,9.375],[3,75,50,3.160494,15.820312],[4,75,100,3.160494,31.640625],[5,75,150,3.160494,47.460938],[6,100,50,1.0,50.0],[7,100,100,1.0,100.0],[8,100,150,1.0,150.0]],[[0,50,1.0,50.0],[1,50,1.5,33.333333],[2,50,2.0,25.0],[3,75,1.0,75.0],[4,75,1.5,50.0],[5,75,2.0,37.5],[6,100,1.0,100.0],[7,100,1.5,66.666667],[8,100,2.0,50.0]],[[0,4,1],[1,3,0],[2,2,0]]], actions71=[[["image0"],["image1"],["image2"],["image3"]],[["radius0","drive0"],["radius0","drive1"],["radius0","drive2"],["radius1","drive0"],["radius1","drive1"],["radius1","drive2"],["radius2","drive0"],["radius2","drive1"],["radius2","drive2"]],[["area0","depth0"],["area0","depth1"],["area0","depth2"],["area1","depth0"],["area1","depth1"],["area1","depth2"],["area2","depth0"],["area2","depth1"],["area2","depth2"]],[["bound0"],["bound1"],["bound2"]]];
 for(let m=0;m<4;m++){
  flow71('model'+m);
  for(const [n,k]of actions71[m].entries()){
   k.forEach(flow71);result71(m,vectors71[m][n]);
  }
  flow71('base');result71(m,vectors71[m][[1,1,2,1][m]]);
 }
 flow71('model0');
 flow71('challenge');check('B71 no reveal',content().includes('ภาพขวาต่างจากภาพซ้ายอย่างไร ?')&&!flow71('grade'));
 flow71('vote02');flow71('vote10');flow71('grade');check('B71 independent grades',content().includes('ถูก 2 / 2')&&content().includes('ช่องลมแคบ • ความต้านทานเพิ่ม'));
 flow71('again');flow71('vote01');flow71('image3');assert(!flow71('grade'));flow71('display');result71(0,vectors71[0][3]);
 flow71('model1');flow71('base');flow71('drive2');flow71('baseflow');result71(1,vectors71[1][1]);
 flow71('model2');flow71('base');flow71('thin');result71(2,vectors71[2][0]);
 for(const [i,k]of [0,3,7,9].entries()){
 flow71('model'+i);flow71('calcquiz');check('B71 exercise '+i,content().includes('data-ph71="q'+k+'" class="" aria-current="step"'));flow71('tab5');
}
flow71('tab1');
for(const k of ["r6_085","r6_086","r6_087"]){
 flow71('edge-'+k);flow71('go-'+k);
 check('B71 atlas '+k,test("state.air71&&state.view==='disresp6'")&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 const g=get('edges').innerHTML.split('data-edge="'+k+'"')[1].split('</g>')[0];
 check('B71 arrow '+k,g.includes('marker-end')===true&&g.includes('stroke-dasharray')===['r6_085','r6_086'].includes(k));
 push('detail','data-ab71',k);check('B71 return '+k,content().includes('data-topic71="'+k+'"'));
}
flow71('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow71('case'+i);
 for(let j=0;j<3;j++){
  flow71('guess'+j);check('B71 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow71('guess'+j));if(j!==2)flow71('retrycase');
 }
}
flow71('tab3');
for(const [i,n]of [7,7,5].entries()){
 flow71('path'+i);flow71('pick'+n);check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count71="0"'));
 for(let j=0;j<n;j++){flow71('pick'+j);check('path '+[i,j],content().includes('data-count71="'+(j+1)+'"'));assert(!flow71('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow71('redo');
}
flow71('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow71('q'+i);flow71('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow71('ans'+k));flow71('retry');flow71('ans'+k);
 check('B71 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow71('review');assert(content().includes('data-topic71="'));flow71('tab4');assert(content().includes('id="why71"'));
}
check('B71 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow71('reset');flow71('exit');
check('B71 independent',progress()===original&&writes()===0);
mode('exam');
const flow72=k=>push('learnContent','data-ph72',k);
flow72('launch');check('B72 start',content().includes('id="rc72"')&&content().includes('data-scene72="0"'));
for(let i=0;i<6;i++){
 flow72('scene'+i);
 for(let j=0;j<2;j++){
  flow72('phase'+j);
  check('B72 state '+[i,j],content().includes('data-scene72="'+i+'" data-phase72="'+j+'"')&&content().includes(test('B72.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place72=/g)||[]).length===3);
 }
 flow72('try');check('B72 scene to experiment '+i,content().includes('data-model72="'+[0,3,3,1,2,1][i]+'"'));flow72('tab0');
}
flow72('tab5');
const result72=(model,want)=>{
 const values=content().match(/data-values72="([^"]+)"/)[1].split('|').map(Number);
 check('B72 model '+model+' '+want.slice(0,2),content().includes('data-model72="'+model+'"')&&values.length===want.length&&want.every((v,i)=>v===values[i]));
};
const vectors72=[[[0,760,21,159.6],[1,600,21,126.0],[2,500,21,105.0],[3,400,21,84.0]],[[0,12,250,3.0,1.2],[1,12,500,6.0,4.2],[2,12,750,9.0,7.2],[3,20,250,5.0,2.0],[4,20,500,10.0,7.0],[5,20,750,15.0,12.0],[6,24,250,6.0,2.4],[7,24,500,12.0,8.4],[8,24,750,18.0,14.4]],[[0,60,50,3.0],[1,60,70,4.2],[2,60,90,5.4],[3,100,50,5.0],[4,100,70,7.0],[5,100,90,9.0],[6,140,50,7.0],[7,140,70,9.8],[8,140,90,12.6]],[[0,1,1],[1,2,2],[2,0,0]]], actions72=[[["pressure0"],["pressure1"],["pressure2"],["pressure3"]],[["rate0","tidal0"],["rate0","tidal1"],["rate0","tidal2"],["rate1","tidal0"],["rate1","tidal1"],["rate1","tidal2"],["rate2","tidal0"],["rate2","tidal1"],["rate2","tidal2"]],[["pulse0","stroke0"],["pulse0","stroke1"],["pulse0","stroke2"],["pulse1","stroke0"],["pulse1","stroke1"],["pulse1","stroke2"],["pulse2","stroke0"],["pulse2","stroke1"],["pulse2","stroke2"]],[["epo0"],["epo1"],["epo2"]]];
 for(let m=0;m<4;m++){
  flow72('model'+m);
  for(const [n,k]of actions72[m].entries()){
   k.forEach(flow72);result72(m,vectors72[m][n]);
  }
  flow72('base');result72(m,vectors72[m][[1,1,5,1][m]]);
 }
 flow72('model0');
 flow72('challenge');check('B72 no reveal',content().includes('PO₂ ของอากาศแห้งเท่าไร ?')&&!flow72('grade'));
 flow72('vote01');flow72('vote10');flow72('grade');check('B72 independent grades',content().includes('ถูก 2 / 2')&&content().includes('126 mmHg'));
 flow72('again');flow72('vote01');flow72('pressure3');assert(!flow72('grade'));flow72('display');result72(0,vectors72[0][3]);
 flow72('model1');flow72('base');flow72('shallow');result72(1,vectors72[1][6]);
 flow72('model2');flow72('base');flow72('resting');result72(2,vectors72[2][1]);
 for(const [i,k]of [0,3,7,9].entries()){
 flow72('model'+i);flow72('calcquiz');check('B72 exercise '+i,content().includes('data-ph72="q'+k+'" class="" aria-current="step"'));flow72('tab5');
}
flow72('tab1');
for(const k of ["r6_088","r6_089","r6_090","r6_091"]){
 flow72('edge-'+k);flow72('go-'+k);
 check('B72 atlas '+k,test("state.air72&&state.view==='disresp6'")&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 const g=get('edges').innerHTML.split('data-edge="'+k+'"')[1].split('</g>')[0];
 check('B72 arrow '+k,g.includes('marker-end')===true&&g.includes('stroke-dasharray')===['r6_088','r6_090','r6_091'].includes(k));
 push('detail','data-ab72',k);check('B72 return '+k,content().includes('data-topic72="'+k+'"'));
}
flow72('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow72('case'+i);
 for(let j=0;j<3;j++){
  flow72('guess'+j);check('B72 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow72('guess'+j));if(j!==2)flow72('retrycase');
 }
}
flow72('tab3');
for(const [i,n]of [7,7,5].entries()){
 flow72('path'+i);flow72('pick'+n);check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count72="0"'));
 for(let j=0;j<n;j++){flow72('pick'+j);check('path '+[i,j],content().includes('data-count72="'+(j+1)+'"'));assert(!flow72('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow72('redo');
}
flow72('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow72('q'+i);flow72('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow72('ans'+k));flow72('retry');flow72('ans'+k);
 check('B72 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow72('review');assert(content().includes('data-topic72="'));flow72('tab4');assert(content().includes('id="why72"'));
}
check('B72 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow72('reset');flow72('exit');
check('B72 independent',progress()===original&&writes()===0);
mode('exam');
const flow73=k=>push('learnContent','data-ph73',k);
flow73('launch');check('B73 start',content().includes('id="rc73"')&&content().includes('data-scene73="0"'));
for(let i=0;i<6;i++){
 flow73('scene'+i);
 for(let j=0;j<2;j++){
  flow73('phase'+j);
  check('B73 state '+[i,j],content().includes('data-scene73="'+i+'" data-phase73="'+j+'"')&&content().includes(test('B73.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place73=/g)||[]).length===3);
 }
 flow73('try');check('B73 scene to experiment '+i,content().includes('data-model73="'+[0,0,1,1,3,2][i]+'"'));flow73('tab0');
}
flow73('tab5');
const result73=(model,want)=>{
 const values=content().match(/data-values73="([^"]+)"/)[1].split('|').map(Number);
 check('B73 model '+model+' '+want.slice(0,2),content().includes('data-model73="'+model+'"')&&values.length===want.length&&want.every((v,i)=>v===values[i]));
};
const vectors73=[[[0,-5,0,5],[1,-2,0,2],[2,0,0,0],[3,-7,0,7]],[[0,-1,-7,6,1],[1,-1,-5,4,1],[2,-1,-2,1,1],[3,0,-7,7,0],[4,0,-5,5,0],[5,0,-2,2,0],[6,1,-7,8,-1],[7,1,-5,6,-1],[8,1,-2,3,-1]],[[0,0,1,0.0],[1,0,2,0.0],[2,0,4,0.0],[3,2,1,2.0],[4,2,2,1.0],[5,2,4,0.5],[6,4,1,4.0],[7,4,2,2.0],[8,4,4,1.0]],[[0,1,1],[1,2,0],[2,0,2]]], actions73=[[["pleura0"],["pleura1"],["pleura2"],["pleura3"]],[["alveolus0","space0"],["alveolus0","space1"],["alveolus0","space2"],["alveolus1","space0"],["alveolus1","space1"],["alveolus1","space2"],["alveolus2","space0"],["alveolus2","space1"],["alveolus2","space2"]],[["drive0","load0"],["drive0","load1"],["drive0","load2"],["drive1","load0"],["drive1","load1"],["drive1","load2"],["drive2","load0"],["drive2","load1"],["drive2","load2"]],[["beta0"],["beta1"],["beta2"]]];
 for(let m=0;m<4;m++){
  flow73('model'+m);
  for(const [n,k]of actions73[m].entries()){
   k.forEach(flow73);result73(m,vectors73[m][n]);
  }
  flow73('base');result73(m,vectors73[m][[1,1,5,1][m]]);
 }
 flow73('model0');
 flow73('challenge');check('B73 no reveal',content().includes('ผลต่างที่ช่วยกางปอดเท่าไร ?')&&!flow73('grade'));
 flow73('vote02');flow73('vote10');flow73('grade');check('B73 independent grades',content().includes('ถูก 2 / 2')&&content().includes('PA − Ppl = 2 cmH₂O'));
 flow73('again');flow73('vote02');flow73('pleura3');assert(!flow73('grade'));flow73('display');result73(0,vectors73[0][3]);
 flow73('model1');flow73('base');flow73('pauseair');result73(1,vectors73[1][3]);
 flow73('model2');flow73('base');flow73('nodrive');result73(2,vectors73[2][2]);
 for(const [i,k]of [0,3,7,9].entries()){
 flow73('model'+i);flow73('calcquiz');check('B73 exercise '+i,content().includes('data-ph73="q'+k+'" class="" aria-current="step"'));flow73('tab5');
}
flow73('tab1');
for(const k of ["r6_092","r6_093"]){
 flow73('edge-'+k);flow73('go-'+k);
 check('B73 atlas '+k,test("state.air73&&state.view==='disresp6'")&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 const g=get('edges').innerHTML.split('data-edge="'+k+'"')[1].split('</g>')[0];
 check('B73 arrow '+k,g.includes('marker-end')===true&&g.includes('stroke-dasharray')===['r6_092'].includes(k));
 push('detail','data-ab73',k);check('B73 return '+k,content().includes('data-topic73="'+k+'"'));
}
flow73('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow73('case'+i);
 for(let j=0;j<3;j++){
  flow73('guess'+j);check('B73 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow73('guess'+j));if(j!==2)flow73('retrycase');
 }
}
flow73('tab3');
for(const [i,n]of [7,7,5].entries()){
 flow73('path'+i);flow73('pick'+n);check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count73="0"'));
 for(let j=0;j<n;j++){flow73('pick'+j);check('path '+[i,j],content().includes('data-count73="'+(j+1)+'"'));assert(!flow73('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow73('redo');
}
flow73('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow73('q'+i);flow73('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow73('ans'+k));flow73('retry');flow73('ans'+k);
 check('B73 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow73('review');assert(content().includes('data-topic73="'));flow73('tab4');assert(content().includes('id="why73"'));
}
check('B73 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow73('reset');flow73('exit');
check('B73 independent',progress()===original&&writes()===0);
mode('exam');
const flow74=k=>push('learnContent','data-ph74',k);
flow74('launch');check('B74 start',content().includes('id="rc74"')&&content().includes('data-scene74="0"'));
for(let i=0;i<6;i++){
 flow74('scene'+i);
 for(let j=0;j<2;j++){
  flow74('phase'+j);
  check('B74 state '+[i,j],content().includes('data-scene74="'+i+'" data-phase74="'+j+'"')&&content().includes(test('B74.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place74=/g)||[]).length===3);
 }
 flow74('try');check('B74 scene to experiment '+i,content().includes('data-model74="'+[0,1,2,2,2,3][i]+'"'));flow74('tab0');
}
flow74('tab5');
const vectors74=[[[0,1,0,0],[1,0,1,1],[2,1,0,1],[3,0,1,2]],[[0,2,0,1],[1,2,2,0],[2,2,2,0],[3,3,0,1],[4,3,1,2],[5,3,2,0]],[[0,5,1,0],[1,6,0,0],[2,7,3,2],[3,9,2,1]],[[0,4,0,1],[1,6,1,3],[2,10,2,0],[3,11,3,2]]];
for(const [m,rows]of vectors74.entries()){
 flow74('model'+m);flow74('base');
 for(const [j,art,u,v] of rows){
  flow74(m===1?'slot'+(j>=3?3:0):'slot'+j);
  if(m===1)flow74('step'+(j%3));
  const flag='data-values74="'+[j,art,u,v].join('|')+'"';
  check('B74 state '+m+'.'+j,content().includes(flag)&&content().includes('data-layer74="art'+art+'"'));
  flow74('challenge');assert(!flow74('grade'));flow74('vote0'+u);assert(!flow74('grade'));flow74('vote1'+v);flow74('grade');
  check('B74 result '+m+'.'+j,content().includes('ถูก 2 / 2'));flow74('display');
  if(m===1)flow74('step0');
 }
}
for(const [i,n]of ['รูเมน','เรติคูลัม','โอมาซัม','อะโบมาซัม'].entries()){
 flow74('model3');flow74('slot'+i);
 const diagram=content().split('<svg')[1].split('</svg>')[0];
 check('B74 single compartment '+i,diagram.includes('data-organ74="'+i+'"')&&diagram.includes('>'+n+'</text>')&&(diagram.match(/data-organ74=/g)||[]).length===1);
}
 for(const [i,k]of [0,3,7,9].entries()){
 flow74('model'+i);flow74('calcquiz');check('B74 exercise '+i,content().includes('data-ph74="q'+k+'" class="" aria-current="step"'));flow74('tab5');
}
flow74('tab1');
for(const k of ["dg7_001","dg7_002","dg7_003","dg7_004","dg7_005","dg7_006"]){
 flow74('edge-'+k);flow74('go-'+k);
 check('B74 atlas '+k,test("state.feed74&&state.view==='animal7'")&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 const g=get('edges').innerHTML.split('data-edge="'+k+'"')[1].split('</g>')[0];
 check('B74 arrow '+k,g.includes('marker-end')===(k!=='dg7_001')&&g.includes('stroke-dasharray')===['dg7_001'].includes(k));
 push('detail','data-ab74',k);check('B74 return '+k,content().includes('data-topic74="'+k+'"'));
}
flow74('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow74('case'+i);
 for(let j=0;j<3;j++){
  flow74('guess'+j);check('B74 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow74('guess'+j));if(j!==2)flow74('retrycase');
 }
}
flow74('tab3');
for(const [i,n]of [7,7,5].entries()){
 flow74('path'+i);flow74('pick'+n);check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count74="0"'));
 for(let j=0;j<n;j++){flow74('pick'+j);check('path '+[i,j],content().includes('data-count74="'+(j+1)+'"'));assert(!flow74('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow74('redo');
}
flow74('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow74('q'+i);flow74('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow74('ans'+k));flow74('retry');flow74('ans'+k);
 check('B74 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow74('review');assert(content().includes('data-topic74="'));flow74('tab4');assert(content().includes('id="why74"'));
}
check('B74 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow74('reset');flow74('exit');
check('B74 independent',progress()===original&&writes()===0);
mode('exam');
const flow75=k=>push('learnContent','data-ph75',k);
flow75('launch');check('B75 start',content().includes('id="rc75"')&&content().includes('data-scene75="0"'));
for(let i=0;i<6;i++){
 flow75('scene'+i);
 for(let j=0;j<2;j++){
  flow75('phase'+j);
  check('B75 state '+[i,j],content().includes('data-scene75="'+i+'" data-phase75="'+j+'"')&&content().includes(test('B75.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place75=/g)||[]).length===3);
 }
 flow75('try');check('B75 scene to experiment '+i,content().includes('data-model75="'+[0,0,3,3,2,3][i]+'"'));flow75('tab0');
}
flow75('tab5');
const vectors75=[[[0,0,0,0],[1,1,1,1],[2,2,2,2],[3,3,3,3]],[[0,12,0,0],[1,13,0,1],[2,14,1,0],[3,15,1,1],[4,16,2,0],[5,17,2,1]],[[0,4,0,0],[1,6,1,1],[2,8,2,2],[3,9,2,3]],[[0,5,0,0],[1,7,1,1],[2,10,2,2],[3,11,3,3]]];
for(const [m,rows]of vectors75.entries()){
 flow75('model'+m);flow75('base');
 for(const [j,art,u,v] of rows){
  flow75(m===1?'slot'+(j-j%2):'slot'+j);
  if(m===1)flow75('step'+(j%2));
  const flag='data-values75="'+[j,art,u,v].join('|')+'"';
  check('B75 state '+m+'.'+j,content().includes(flag)&&content().includes('data-layer75="art'+art+'"'));
  flow75('challenge');assert(!flow75('grade'));flow75('vote0'+u);assert(!flow75('grade'));flow75('vote1'+v);flow75('grade');
  check('B75 result '+m+'.'+j,content().includes('ถูก 2 / 2'));flow75('display');
  if(m===1)flow75('step0');
 }
}
flow75('tab6');
const places75=["oral7","phary6","esophagus7","les7","stomach7n","pylorus7","duod7","jej7","ileum7","cecum7","asc7","trans7","desc7","sig7","rectum7"];
for(const [j,k]of places75.entries()){
 check('B75 step '+j,content().includes('data-stop75="'+k+'"')&&content().includes(test('N["'+k+'"].th')));
 flow75('nextstop');
}
check('B75 loop',content().includes('data-stop75="oral7"'));
for(let i=14;i>=0;i--){
 assert(flow75('stop'+i));
 check('B75 select '+i,content().includes('data-stop75="'+places75[i]+'"'));
 if(i)assert(flow75('prevstop'));else assert(!flow75('prevstop'));
}
flow75('tab5');
 for(const [i,k]of [0,3,7,9].entries()){
 flow75('model'+i);flow75('calcquiz');check('B75 exercise '+i,content().includes('data-ph75="q'+k+'" class="" aria-current="step"'));flow75('tab5');
}
flow75('tab1');
for(const [j,k]of ["dg7_007","dg7_008","dg7_009","dg7_010","dg7_011","dg7_012","dg7_013","dg7_014","dg7_015","dg7_016","dg7_017","dg7_018","dg7_019","dg7_020"].entries()){
 flow75('group'+[0,0,1,1,2,2,3,3,4,5,5,5,5,5][j]);assert(flow75('edge-'+k));
 check('B75 connection '+k,content().includes('data-topic75="'+k+'"'));
 flow75('follow');check('B75 go to source '+k,content().includes('data-stop75="'+places75[j]+'"'));
 flow75('tab1');assert(flow75('go-'+k));
 check('B75 atlas '+k,test("state.gut75&&state.view==='mouth7'")&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 const g=get('edges').innerHTML.split('data-edge="'+k+'"')[1].split('</g>')[0];
 check('B75 arrow '+k,g.includes('marker-end')&&!g.includes('stroke-dasharray')&&g.includes('data-semantic="FLOW"'));
 push('detail','data-ab75',k);check('B75 return '+k,content().includes('data-topic75="'+k+'"'));
}
flow75('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow75('case'+i);
 for(let j=0;j<3;j++){
  flow75('guess'+j);check('B75 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow75('guess'+j));if(j!==2)flow75('retrycase');
 }
}
flow75('tab3');
for(const [i,n]of [7,7,5].entries()){
 flow75('path'+i);flow75('pick'+n);check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count75="0"'));
 for(let j=0;j<n;j++){flow75('pick'+j);check('path '+[i,j],content().includes('data-count75="'+(j+1)+'"'));assert(!flow75('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow75('redo');
}
flow75('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow75('q'+i);flow75('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow75('ans'+k));flow75('retry');flow75('ans'+k);
 check('B75 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow75('review');assert(content().includes('data-topic75="'));flow75('tab4');assert(content().includes('id="why75"'));
}
check('B75 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow75('reset');flow75('exit');
check('B75 independent',progress()===original&&writes()===0);
mode('exam');
const flow76=k=>push('learnContent','data-ph76',k);
flow76('launch');check('B76 start',content().includes('id="rc76"')&&content().includes('data-scene76="0"'));
for(let i=0;i<6;i++){
 flow76('scene'+i);
 for(let j=0;j<2;j++){
  flow76('phase'+j);
  check('B76 state '+[i,j],content().includes('data-scene76="'+i+'" data-phase76="'+j+'"')&&content().includes(test('B76.scenes['+i+'].'+(j?'effect':'main')))&&(content().match(/data-place76=/g)||[]).length===3);
 }
 flow76('try');check('B76 scene to experiment '+i,content().includes('data-model76="'+[0,1,0,2,2,3][i]+'"'));flow76('tab0');
}
flow76('tab5');
const vectors76=[[[0,0,0,0],[1,1,1,1],[2,2,2,2],[3,5,3,3]],[[0,12,0,0],[1,13,0,1],[2,14,1,1],[3,15,1,1],[4,16,2,1],[5,17,2,1]],[[0,6,0,0],[1,7,1,1],[2,8,2,2],[3,9,3,3]],[[0,10,0,0],[1,11,1,1],[2,18,2,2],[3,19,3,3]]];
for(const [m,rows]of vectors76.entries()){
 flow76('model'+m);flow76('base');
 for(const [j,art,u,v] of rows){
  flow76(m===1?'slot'+(j-j%2):'slot'+j);
  if(m===1)flow76('step'+(j%2));
  const flag='data-values76="'+[j,art,u,v].join('|')+'"';
  check('B76 state '+m+'.'+j,content().includes(flag)&&content().includes('data-layer76="art'+art+'"'));
  flow76('challenge');assert(!flow76('grade'));flow76('vote0'+u);assert(!flow76('grade'));flow76('vote1'+v);flow76('grade');
  check('B76 result '+m+'.'+j,content().includes('ถูก 2 / 2'));flow76('display');
  if(m===1)flow76('step0');
 }
}
flow76('tab6');
const places76=["teeth7","salivary7","saliva7","tongue","bolus7","medulla","swallow7","epi6","esophagus7","peristalsis7"];
for(const [j,k]of places76.entries()){
 check('B76 step '+j,content().includes('data-stop76="'+k+'"')&&content().includes(test('N["'+k+'"].th')));
 flow76('nextstop');
}
check('B76 loop',content().includes('data-stop76="teeth7"'));
for(let i=9;i>=0;i--){
 assert(flow76('stop'+i));
 check('B76 select '+i,content().includes('data-stop76="'+places76[i]+'"'));
 if(i)assert(flow76('prevstop'));else assert(!flow76('prevstop'));
}
flow76('tab7');
for(let j=0;j<5;j++){
 check('B76 wave '+j,content().includes('data-pulse76="'+j+'"')&&content().includes('M19 51 H'+(35+49*j)+' '));
 assert(flow76('afterwave'))
}
check('B76 wave wrap',!flow76('beforewave'));
flow76('wave3');flow76('beforewave');check('B76 wave reverse',content().includes('data-pulse76="2"'));
flow76('wavequiz');check('B76 wave cue',content().includes('data-ph76="q9" class="" aria-current="step"'));
flow76('tab5');
 for(const [i,k]of [0,3,7,9].entries()){
 flow76('model'+i);flow76('calcquiz');check('B76 exercise '+i,content().includes('data-ph76="q'+k+'" class="" aria-current="step"'));flow76('tab5');
}
flow76('tab1');
for(const [j,k]of ["dg7_022","dg7_023","dg7_024","dg7_025","dg7_026","dg7_027","dg7_028","dg7_029"].entries()){
 flow76('group'+[0,1,1,2,3,4,4,5][j]);assert(flow76('edge-'+k));
 check('B76 connection '+k,content().includes('data-topic76="'+k+'"'));
 flow76('follow');check('B76 go to source '+k,content().includes('data-stop76="'+["teeth7","salivary7","saliva7","tongue","medulla","swallow7","swallow7","peristalsis7"][j]+'"'));
 flow76('tab1');assert(flow76('go-'+k));
 check('B76 atlas '+k,test("state.oral76&&state.view==='mouth7'")&&test('state.edge')===k&&get('edges').innerHTML.includes('data-edge="'+k+'"'));
 const g=get('edges').innerHTML.split('data-edge="'+k+'"')[1].split('</g>')[0];
 check('B76 arrow '+k,g.includes('marker-end')&&!g.includes('stroke-dasharray')&&g.includes('data-semantic="'+["HELP76","RELEASE","HELP76","HELP76","NEURAL","COORD76","FLOW","DRIVE66"][j]+'"'));
 push('detail','data-ab76',k);check('B76 return '+k,content().includes('data-topic76="'+k+'"'));
}
flow76('tab2');
for(const [i,k] of [1,0,2,1,0,2].entries()){
 flow76('case'+i);
 for(let j=0;j<3;j++){
  flow76('guess'+j);check('B76 case '+[i,j],content().includes('<strong>'+(j===k?'ถูกต้อง':'เฉลย')+' ·'));
  assert(!flow76('guess'+j));if(j!==2)flow76('retrycase');
 }
}
flow76('tab3');
for(const [i,n]of [7,7,5].entries()){
 flow76('path'+i);flow76('pick'+n);check('wrong path '+i,content().includes('ยังไม่ใช่จุดที่ 1')&&content().includes('data-count76="0"'));
 for(let j=0;j<n;j++){flow76('pick'+j);check('path '+[i,j],content().includes('data-count76="'+(j+1)+'"'));assert(!flow76('pick'+j))}
 assert(content().includes('เรียงถูกครบทุกจุด'));flow76('redo');
}
flow76('tab4');
for(const [i,k]of [1,0,2,1,2,0,1,2,0,1].entries()){
 flow76('q'+i);flow76('ans'+(k+1)%3);assert(content().includes('เฉลย '));assert(!flow76('ans'+k));flow76('retry');flow76('ans'+k);
 check('B76 question '+i,content().includes('<strong>ถูกต้อง</strong>'));flow76('review');assert(content().includes('data-topic76="'));flow76('tab4');assert(content().includes('id="why76"'));
}
check('B76 quiz total',content().includes('10 / 10 · ถูก 10 ข้อ'));flow76('reset');flow76('exit');
check('B76 independent',progress()===original&&writes()===0);

for(const v of ['recall','connection','simulation','exam','dashboard','explore']){mode(v);check('mode '+v,c.Learning10.mode()===v)}
const viewids=test('Object.keys(VIEWS)');get('search').value='__none__';
for(const id of viewids){test('changeView("'+id+'")');assert(get('drawing').innerHTML.includes('data-hit='),id);report.views.push(id)}
const d=JSON.parse(read(html,'dataset'));
for(const n of d.nodes){
 test('select("'+n.id+'")');const s=get('detail').innerHTML;
 assert(s.includes('<h2>'+test('esc(N[state.id].th)')+'</h2>')&&s.includes(test('esc(N[state.id].summary)')),n.id);
 report.nodes.push(n.id);
}
for(const e of d.links){
 test('showEdge("'+e.id+'")');const s=get('detail').innerHTML;
 assert(s.includes(test('esc(E[state.edge].desc)'))&&s.includes('data-organ="'+e.a+'"')&&s.includes('data-organ="'+e.b+'"'),e.id);
 report.edges.push(e.id);
}
const defs=html.match(/<svg id="atlas"[^>]*>.*?(<defs>[\s\S]*?<\/defs>)/)[1];
for(const id of ['s2','s3','s4','s5','s27','s28']){
 const e=d.links.find(e=>e.id===id);
 test('select("'+e.a+'")');const links=get('edges').innerHTML;
 const g=links.split('data-edge="'+id+'"')[1]?.split('</g>')[0];
 assert(g&&g.includes('marker-end')===(id!=='s27')&&g.includes(e.label),id);
 report.routes.push([id,e.a,e.b,g.match(/<path d="([^"]+)"/)[1]]);
 write(id+'.svg','<svg xmlns="http://www.w3.org/2000/svg" width="500" height="700" viewBox="0 0 500 700"><style>text{font-family:Noto Sans Thai,sans-serif}.shape{stroke:#102632;stroke-width:1.7}.hit.selected .shape{stroke:#fff;stroke-width:2.8}.label{font-size:14px;fill:#dceaf3;paint-order:stroke;stroke:#142330;stroke-width:3px;stroke-linejoin:round}.leader{stroke:#7894a7;stroke-width:1.2;fill:none}.edge text{fill:#dff6ff;font-size:12px;paint-order:stroke;stroke:#13232d;stroke-width:4px}</style>'+defs+'<rect width="500" height="700" fill="#0e1e29"/>'+get('drawing').innerHTML+links+'</svg>');
}
for(const shift of [0,1,2,3,4]){
 const env=run(html,shift);env.mode('exam');env.action('resumeExam');env.action('finishExam');
 const ev=env.c.Learning10.progress().events.filter(e=>e.kind==='exam');
 assert.equal(ev.length,180);for(const e of ev){assert.equal(e.ok,shift===0);report.quiz.push([e.qid,e.choice,e.ok])}
}
const sims=w=>w.Learning10.simulations.map(s=>[s.title,...[2,5,3].map(j=>s.calc(Object.fromEntries(s.controls.map(t=>[t[0],t[j]]))))]);
report.sim=sims(c);
if(process.argv[4])check('12 simulation baselines match previous build',report.sim.length===12&&JSON.stringify(report.sim)===JSON.stringify(sims(run(fs.readFileSync(process.argv[4],'utf8')).c)));
write('NODE_RESULTS.json',JSON.stringify(report,null,1));console.log(Object.fromEntries(Object.entries(report).map(([k,v])=>[k,v.length])));
