/* footer, on every page: the © year, and the PSEB certificate popup */
{const y=document.getElementById('yr');if(y)y.textContent=new Date().getFullYear()}
/* PSEB certificate popup (footer) */
{const d=document.getElementById('certd'),b=document.getElementById('psebBtn');if(d&&b){
 const close=()=>{d.close()};b.addEventListener('click',()=>{if(d.showModal)d.showModal();else window.open('/docs/PSEB-Company-Certificate-2026.pdf','_blank')});
 d.addEventListener('click',e=>{if(e.target===d||e.target.closest('[data-close]'))close()});
 d.addEventListener('wheel',e=>e.stopPropagation(),{passive:true});d.addEventListener('touchmove',e=>e.stopPropagation(),{passive:true});
 d.addEventListener('close',()=>b.focus())}}
