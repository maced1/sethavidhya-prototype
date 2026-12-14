{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const head=$('header.site'),burger=$('.burger');
const stick=()=>head.classList.toggle('stuck',scrollY>420);
addEventListener('scroll',stick,{passive:true});stick();
const menu=on=>{head.classList.toggle('open',on);burger.setAttribute('aria-expanded',on);document.body.style.overflow=on?'hidden':''};
burger.onclick=()=>menu(!head.classList.contains('open'));
addEventListener('keydown',e=>e.key==='Escape'&&menu(false));
$$('.navs a').forEach(a=>a.addEventListener('click',()=>menu(false)));

// Tabs: SPARK years and parent voices. Arrow keys move between them.
$$('[role=tablist]').forEach(list=>{
  const tabs=$$('[role=tab]',list);
  const pick=(t,focus)=>{tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;document.getElementById(x.getAttribute('aria-controls')).hidden=!on});if(focus)t.focus()};
  tabs.forEach((t,i)=>{t.onclick=()=>pick(t);t.onkeydown=e=>{const d={ArrowRight:1,ArrowLeft:-1}[e.key];if(d){e.preventDefault();pick(tabs[(i+d+tabs.length)%tabs.length],true)}}});
});

const film=$('.hero video'),btn=$('.pause');
if(film){
  const set=off=>{btn.classList.toggle('off',off);btn.setAttribute('aria-label',off?'Play film':'Pause film')};
  btn.onclick=()=>film.paused?film.play():film.pause();
  film.onplay=()=>set(false);film.onpause=()=>set(true);
  if(matchMedia('(prefers-reduced-motion:reduce)').matches){film.removeAttribute('autoplay');film.pause()}
  set(film.paused);
}
const form=$('form');
if(form)form.onsubmit=e=>{e.preventDefault();const d=$('.done');d.hidden=false;d.focus()};
}
