// Brick & Grit — interactions
(function(){
  const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];

  // custom cursor
  const cur=document.createElement('div');cur.className='cursor';document.body.appendChild(cur);
  addEventListener('mousemove',e=>{cur.style.left=e.clientX+'px';cur.style.top=e.clientY+'px';
    const b=$('.hero .blob'); if(b){b.style.setProperty('--bx',e.clientX+'px');b.style.setProperty('--by',e.clientY+'px');}});
  $$('a,button,.card,.track-wrap').forEach(el=>{el.addEventListener('mouseenter',()=>cur.classList.add('big'));el.addEventListener('mouseleave',()=>cur.classList.remove('big'));});

  // mobile menu
  const mb=$('.menu-btn'),nav=$('.nav');
  if(mb&&nav){mb.addEventListener('click',()=>{const o=nav.classList.toggle('open');document.body.classList.toggle('menu-open',o);mb.textContent=o?'CLOSE':'MENU';});
    $$('a',nav).forEach(a=>a.addEventListener('click',()=>{nav.classList.remove('open');document.body.classList.remove('menu-open');mb.textContent='MENU';}));}

  // reveal on scroll
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}}),{threshold:.12});
  $$('.reveal,.card').forEach(el=>io.observe(el));

  // hero blob takes colour of hovered card
  $$('.card').forEach(c=>c.addEventListener('mouseenter',()=>{const b=$('.hero .blob');if(b)b.style.background=getComputedStyle(c).getPropertyValue('--c');document.documentElement.style.setProperty('--accent',getComputedStyle(c).getPropertyValue('--c'));}));

  // filters
  $$('.filters button').forEach(btn=>btn.addEventListener('click',()=>{
    $$('.filters button').forEach(b=>b.classList.remove('on'));btn.classList.add('on');
    const f=btn.dataset.f;$$('.card').forEach(c=>c.classList.toggle('hidden',f!=='all'&&!c.dataset.f.split(' ').includes(f)));
  }));

  // interviews list: floating cover preview
  const hi=$('.hover-img');
  if(hi){$$('.irow').forEach(r=>{r.addEventListener('mouseenter',()=>{hi.src=r.dataset.img;hi.classList.add('on');});r.addEventListener('mouseleave',()=>hi.classList.remove('on'));r.addEventListener('mousemove',e=>{hi.style.left=(e.clientX+140)+'px';hi.style.top=e.clientY+'px';});});}

  // reading progress
  const pr=$('.progress');
  if(pr){addEventListener('scroll',()=>{const h=document.documentElement;pr.style.width=(h.scrollTop/(h.scrollHeight-h.clientHeight)*100)+'%';},{passive:true});}

  // carousel: drag, arrows, keys, dots
  $$('.carousel').forEach(car=>{
    const w=$('.track-wrap',car),figs=$$('figure',car),dots=$('.dots',car),cnt=$('.count',car);
    figs.forEach(()=>dots&&dots.appendChild(document.createElement('i')));
    const step=()=>figs[0].getBoundingClientRect().width+16;
    const upd=()=>{const i=Math.round(w.scrollLeft/step());if(dots)$$('i',dots).forEach((d,k)=>d.classList.toggle('on',k===i));if(cnt)cnt.textContent=String(Math.min(i+1,figs.length)).padStart(2,'0')+' / '+String(figs.length).padStart(2,'0');};
    w.addEventListener('scroll',upd,{passive:true});upd();
    $('.prev',car).onclick=()=>w.scrollBy({left:-step(),behavior:'smooth'});
    $('.nxt',car).onclick=()=>w.scrollBy({left:step(),behavior:'smooth'});
    w.tabIndex=0;w.addEventListener('keydown',e=>{if(e.key==='ArrowRight')$('.nxt',car).click();if(e.key==='ArrowLeft')$('.prev',car).click();});
    let down=false,x0=0,s0=0;
    w.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse')return;down=true;x0=e.clientX;s0=w.scrollLeft;w.classList.add('drag');});
    addEventListener('pointermove',e=>{if(down)w.scrollLeft=s0-(e.clientX-x0);});
    addEventListener('pointerup',()=>{if(!down)return;down=false;w.classList.remove('drag');const i=Math.round(w.scrollLeft/step());w.scrollTo({left:i*step(),behavior:'smooth'});});
  });
})();
