// Only retry a visible image if the CDN stalls or fails. Keep native lazy loading.
function recover(){
 if (!('IntersectionObserver' in window)) return;
 const backup='https://mehdinoorzehi.ir';
 const observer=new IntersectionObserver(entries=>{
  for(const {target:img,isIntersecting} of entries){
   if(!isIntersecting) continue;
   observer.unobserve(img);
   if(img.naturalWidth) continue;
   const original=img.src;
   let timer;
   function clear(){
    clearTimeout(timer);
    img.removeEventListener('error',retry);
    img.removeEventListener('load',clear);
   }
   function retry(){
    clear();
    if(img.src===original&&!img.naturalWidth) img.src=backup+new URL(original).pathname;
   }
   if(img.complete) retry();
   else{
    img.addEventListener('error',retry);
    img.addEventListener('load',clear);
    timer=setTimeout(retry,1700);
   }
  }
 });
 for(const img of document.images){
  if(img.src.startsWith('https://mehdinoorzehi.github.io/assets/')) observer.observe(img);
 }
}
