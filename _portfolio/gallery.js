function gallery(){
 const viewer=document.querySelector('dialog');
 const photos=[...document.querySelectorAll('.gallery a')];
 const image=new Image();
 const buttons=viewer.querySelectorAll('button');
 let index=0;
 function show(n){
  index=(n+photos.length)%photos.length;
  if(!image.parentNode)viewer.prepend(image);
  image.onerror=()=>{image.onerror=null;image.src=photos[index].dataset.full ? photo.src : 'https://mehdinoorzehi.ir'+photos[index].pathname};
  image.alt=photos[index].firstElementChild.alt;
  const photo=photos[index].firstElementChild;
  image.src=photos[index].dataset.full ? photos[index].href : photo.naturalWidth ? photo.src : photos[index].href;
  viewer.querySelector('output').textContent=(index+1)+' / '+photos.length;
 }
 photos.forEach((a,n)=>a.onclick=e=>{
  if(e.ctrlKey||e.metaKey||e.shiftKey||!viewer.showModal)return;
  e.preventDefault();
  show(n);
  viewer.showModal();
 });
 buttons[0].onclick=()=>show(index-1);
 buttons[1].onclick=()=>show(index+1);
 buttons[2].onclick=()=>viewer.close();
 viewer.onkeydown=e=>{
  if(e.key==='ArrowRight') show(index+1);
  if(e.key==='ArrowLeft') show(index-1);
 };
 viewer.onclick=e=>{if(e.target===viewer) viewer.close()};
}
