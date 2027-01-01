// Exercise the actual worker and the status script against in-memory Cache / Fetch adapters.
const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict'),path=require('node:path');
const root=process.argv[2]||path.join(__dirname,'..');
const html=fs.readFileSync(path.join(root,'index.html'),'utf8'),sw=fs.readFileSync(path.join(root,'sw.js'),'utf8');
const script=Array.from(html.matchAll(/<script>([\s\S]*?)<\/script>/g),m=>m[1]).find(x=>x.includes("getElementById('offlineStatus')"));
const old='human-biology-atlas-v1.0-rc3.1',prev='human-biology-atlas-v1.0-rc3.2-semantic49',current='human-biology-atlas-v1.0-rc3.2-semantic50';
const runs=[];
function ok(k,x){assert(x,k);runs.push(k)}
async function probe(keys,protocol='https:',worker=true){
 const el={},w={controller:true,register:async()=>({}),addEventListener(){},ready:Promise.resolve()}; 
 vm.runInNewContext(script,{window:{isSecureContext:true},location:{protocol},document:{getElementById:()=>el},navigator:worker?{serviceWorker:w}:{},caches:{keys:async()=>{if(!keys)throw Error();return keys}}});
 await new Promise(resolve=>setImmediate(resolve));return el.textContent;
}
async function main(){
 for(const [keys,name,expected]of [[[old],'RC3.1','UPDATE / REOPEN'],[['human-biology-atlas-v1.0-rc3.2-semantic42'],'first B68','UPDATE / REOPEN'],[[prev],'previous B73','UPDATE / REOPEN'],[[],'empty cache','UPDATE / REOPEN'],[[current],'B74 only','OFFLINE READY'],[null,'cache failure','CACHE ERROR']])ok(name,(await probe(keys)).endsWith(expected));
 ok('file indicator',(await probe([],'file:')).endsWith('LOCAL'));
 ok('no service worker',(await probe([],'https:',false)).endsWith('ONLINE ONLY'));
 const u='https://atlas.invalid/test/',handlers={},db=new Map([[old,{}],[prev,{}],['other-app',{}]]);
 let installed=false,claimed=false,fail=false;
 const make=async key=>{
  if(db.has(key))return db.get(key);
  const map=new Map(),cache={
    addAll:async req=>{for(const x of req){assert(x.url.startsWith(u));assert.equal(x.cache,'reload');if(fail)throw Error('unavailable');map.set(x.url,fs.readFileSync(path.join(root,x.url.slice(u.length)||'index.html')))}},
    match:async x=>map.get(typeof x==='string'?x:x.url),map};
  db.set(key,cache);return cache;
 };
 vm.runInNewContext(sw,{URL,Request,self:{location:{href:u+'sw.js'},addEventListener:(k,f)=>handlers[k]=f,skipWaiting:()=>installed=true,clients:{claim:()=>claimed=true}},
 caches:{open:make,keys:()=>[...db.keys()],delete:k=>db.delete(k)},fetch:()=>{throw Error('network fallback unexpected')}});
 const event=(name,request)=>{let p;handlers[name]({request,waitUntil:x=>p=x,respondWith:x=>p=x});return p};
 fail=true;
 await assert.rejects(event('install'),/unavailable/);
 ok('failed install retains old worker and cache',!installed&&db.has(prev)&&!claimed);
 fail=false;await event('install');
 ok('complete install',installed&&db.get(current).map.size===5);
 await event('activate');
 ok('activation keeps unrelated caches',claimed&&db.has(current)&&db.has('other-app')&&!db.has(old)&&!db.has(prev));
 for(const f of ['','index.html','manifest.webmanifest','icon-192.png','icon-512.png']){
   const b=await event('fetch',{method:'GET',mode:(!f||f==='index.html')?'navigate':'cors',url:u+f});
   ok('offline response '+(f||'root'),b.equals(fs.readFileSync(path.join(root,f||'index.html'))));
 }
 for(const [url,method]of [['https://external.invalid/','GET'],['https://atlas.invalid/outside/','GET'],[u+'other','GET'],[u,'POST']]){
  ok('ignore '+url+method,event('fetch',{url,method,mode:'navigate'})===undefined)
 }
 console.log(JSON.stringify({scope:'In-memory worker and readiness logic. No physical device or browser storage.',checks:runs},null,1));
}
main().catch(e=>{console.error(e);process.exitCode=1});
