(() => {
 const box=document.querySelector('.lookup');
 const input=box.querySelector('input');
 const out=document.querySelector('#matches');
 const listing=document.querySelector('#listing');
 const data=JSON.parse(document.querySelector('#search-index').textContent);
 const fa=document.documentElement.lang==='fa';
 const normalize=text=>text.toLowerCase().replaceAll('ي','ی').replaceAll('ك','ک').replace(/[\s\u200c.-]+/g,'');
 function render(){
  const q=normalize(input.value);
  listing.hidden=!!q;
  out.replaceChildren();
  const rows=q?data.filter(row=>normalize(row.join(' ')).includes(q)):[];
  box.querySelector('output').textContent=q?rows.length+(fa?' نتیجه':' results'):'';
  for(const [slug,title,,,summary] of rows){
   const link=document.createElement('a');
   link.href=(fa?'/':'/en/')+'projects/'+slug+'/';
   link.textContent=title+' ↗';
   const line=document.createElement('p');
   line.textContent=summary;
   link.append(line);
   out.append(link);
  }
 }
 box.hidden=false;
 input.addEventListener('input',render);
 window.addEventListener('pageshow',render);
})();
