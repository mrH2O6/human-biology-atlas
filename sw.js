const CACHE='human-biology-atlas-v1.0-rc3.2-semantic35';
const ROOT=new URL('./',self.location.href);
const FILES=['./','./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png'].map(p=>new URL(p,ROOT).href);
self.addEventListener('install',e=>e.waitUntil((async()=>{
  const c=await caches.open(CACHE);
  await c.addAll(FILES.map(u=>new Request(u,{cache:'reload'})));
  await self.skipWaiting();
})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{
  for(const k of await caches.keys()) if(k.startsWith('human-biology-atlas-')&&k!==CACHE) await caches.delete(k);
  await self.clients.claim();
})()));
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET')return;
  const u=new URL(e.request.url);
  if(u.origin!==ROOT.origin||!u.pathname.startsWith(ROOT.pathname))return;
  const index=new URL('index.html',ROOT).href;
  if(e.request.mode==='navigate'&&(u.pathname===ROOT.pathname||u.pathname===new URL(index).pathname)){
    e.respondWith((async()=>{const c=await caches.open(CACHE);return (await c.match(index))||fetch(e.request);})());
  }else if(FILES.includes(u.href)){
    e.respondWith((async()=>{const c=await caches.open(CACHE);return (await c.match(e.request))||fetch(e.request);})());
  }
});
