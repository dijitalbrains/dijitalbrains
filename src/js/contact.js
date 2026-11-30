{
/* contact form: validate in the browser, then send to /contact.php (public/contact.php) and show the result.
   The hidden "website" field is a honeypot and "t" a timestamp: both are spam traps checked by the server. */
const f=document.getElementById('form'),st=document.getElementById('status');
const chk=[['fName','name',v=>v.trim().length>1],['fMail','email',v=>/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim())],['fMsg','msg',v=>v.trim().length>4]];
const mark=(w,id,bad)=>{const i=document.getElementById(id);document.getElementById(w).classList.toggle('bad',bad);bad?i.setAttribute('aria-invalid','true'):i.removeAttribute('aria-invalid');return i};
document.getElementById('t').value=Date.now();
chk.forEach(([w,id,ok])=>{const i=document.getElementById(id);i.addEventListener('input',()=>{if(document.getElementById(w).classList.contains('bad')&&ok(i.value)){document.getElementById(w).classList.remove('bad');i.removeAttribute('aria-invalid')}})});
const OK='<b>Thanks for reaching out.</b>Your message has been received. We\'ll get back to you as soon as we can.';
const FAIL='<b>Sorry, your message wasn\'t sent.</b>Please try again in a moment, or email us at <a href="mailto:info@dijitalbrains.org">info@dijitalbrains.org</a>.';
let busy=false;
f.addEventListener('submit',async e=>{e.preventDefault();if(busy)return;let first=null;
 chk.forEach(([w,id,ok])=>{const bad=!ok(document.getElementById(id).value),i=mark(w,id,bad);if(bad&&!first)first=i});
 if(first){st.className='status';st.textContent='';first.focus();return}
 busy=true;f.setAttribute('aria-busy','true');
 try{
  const r=await fetch(f.action,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}});
  const j=await r.json().catch(()=>({}));
  if(r.ok&&j.ok){st.className='status ok';st.innerHTML=OK;f.reset();document.getElementById('t').value=Date.now()}
  else if(r.status===422&&j.fields){let fi=null;chk.forEach(([w,id])=>{if(j.fields.includes(id)){const i=mark(w,id,true);fi=fi||i}});st.className='status';st.textContent='';fi&&fi.focus()}
  else{st.className='status bad';st.innerHTML=FAIL}
 }catch(_){st.className='status bad';st.innerHTML=FAIL}
 finally{busy=false;f.removeAttribute('aria-busy')}});
}
