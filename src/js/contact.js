{
const f=document.getElementById('form'),st=document.getElementById('status');
const chk=[['fName','name',v=>v.trim().length>1],['fMail','email',v=>/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim())],['fMsg','msg',v=>v.trim().length>4]];
chk.forEach(([w,id,ok])=>{const i=document.getElementById(id);i.addEventListener('input',()=>{if(document.getElementById(w).classList.contains('bad')&&ok(i.value)){document.getElementById(w).classList.remove('bad');i.removeAttribute('aria-invalid')}})});
f.addEventListener('submit',e=>{e.preventDefault();let first=null;
 chk.forEach(([w,id,ok])=>{const i=document.getElementById(id),bad=!ok(i.value);document.getElementById(w).classList.toggle('bad',bad);bad?i.setAttribute('aria-invalid','true'):i.removeAttribute('aria-invalid');if(bad&&!first)first=i});
 if(first){st.className='status';st.textContent='';first.focus();return}
 st.className='status ok';st.innerHTML='<b>Thanks for reaching out.</b>Your message has been received. We\'ll get back to you as soon as we can.<small>Preview of the success message only. This form isn\'t connected yet, so nothing was sent.</small>'});
}
