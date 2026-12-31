(() => {
 const root=document.documentElement;
 const mirror=location.hostname==='mehdinoorzehi.ir'?'https://mehdinoorzehi.github.io':location.origin;
 const cache=new Map();
 let pending;
 history.scrollRestoration='manual';
 function init(){
  if(document.querySelector('.lookup')) search();
  if(document.querySelector('dialog')) gallery();
  recover();
 }
 init();
 if(!window.AbortController || !window.fetch)return;
 async function navigate(path,back=false){
  if(!back) history.replaceState({y:scrollY,q:document.querySelector('.lookup input')?.value},'');
  pending?.abort();
  const request=pending=new AbortController();
  const timeout=setTimeout(()=>request.abort(),3200);
  root.setAttribute('aria-busy','true');
  try{
   let html=cache.get(path);
   if(!html){
    const response=await fetch(mirror+path,{signal:request.signal,credentials:'omit',redirect:'error'});
    if(!response.ok)throw Error();
    html=await response.text();
   }
   if(pending!==request)return;
   const doc=new DOMParser().parseFromString(html,'text/html');
   if(doc.querySelector('link[rel=canonical]')?.href!=='https://mehdinoorzehi.ir'+path || !doc.querySelector('main h1'))throw Error();
   doc.querySelectorAll('script:not([type="application/json"]):not([type="application/ld+json"])').forEach(s=>s.remove());
   if(cache.size>=8)cache.delete(cache.keys().next().value);
   cache.set(path,html);
   if(!back)history.pushState(null,'',path);
   root.lang=doc.documentElement.lang;
   root.dir=doc.documentElement.dir;
   document.head.replaceWith(doc.head);
   document.body.replaceWith(doc.body);
   const input=document.querySelector('.lookup input');
   if(input && back)input.value=history.state?.q||'';
   init();
   window.scrollTo({top:back?history.state?.y||0:0,behavior:'instant'});
   const main=document.querySelector('main');
   main.tabIndex=-1;
   main.focus({preventScroll:true});
  }catch{
   if(pending===request)location.assign(path);
  }finally{
   clearTimeout(timeout);
   if(pending===request)root.removeAttribute('aria-busy');
  }
 }
 document.addEventListener('click',e=>{
  const a=e.target.closest('a[href]');
  if(!a||e.defaultPrevented||e.button||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey||a.target||a.hasAttribute('download'))return;
  if(a.origin!==location.origin||a.hash||a.search||!a.pathname.endsWith('/'))return;
  e.preventDefault();
  navigate(a.pathname);
 });
 window.addEventListener('popstate',()=>navigate(location.pathname,true));
})();
