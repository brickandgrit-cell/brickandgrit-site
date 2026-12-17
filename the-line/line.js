// THE LINE — rail, map and filters
(function(){
  const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
  const stops=$$('.stop'), links=$$('.rail a'), rail=$('.rail'), on=$('.map .route-on');
  const capWhen=$('.mc-when'), capCity=$('.mc-city'), page=document.body;
  if(!stops.length) return;

  // route drawing: length of the route up to each stop's first point
  let total=0, cut=[];
  if(on){
    total=on.getTotalLength();
    on.style.strokeDasharray=total; on.style.strokeDashoffset=total;
    const segs=on.getAttribute('d').slice(1).split(' L').map(p=>p.split(',').map(Number));
    const lens=[0]; for(let i=1;i<segs.length;i++){const a=segs[i-1],b=segs[i];lens.push(lens[i-1]+Math.hypot(b[0]-a[0],b[1]-a[1]));}
    const cities={}; $$('.map .city').forEach(g=>{const c=g.querySelector('circle');cities[g.dataset.k]=[+c.getAttribute('cx'),+c.getAttribute('cy')];});
    let ptr=0;
    stops.forEach(s=>{s.dataset.pts.split(',').forEach(k=>{const c=cities[k];
        for(let j=ptr;j<segs.length;j++){if(segs[j][0]===c[0]&&segs[j][1]===c[1]){ptr=j;break;}}});
      cut.push(lens[ptr]);});
  }

  let cur=-1;
  function setStop(i){
    if(i===cur) return; cur=i;
    const s=stops[i], c=getComputedStyle(s).getPropertyValue('--c').trim();
    page.style.setProperty('--c',c);
    links.forEach((a,k)=>{a.classList.toggle('cur',k===i);a.classList.toggle('past',k<i);});
    const a=links[i];
    if(a){
      const ri=rail.getBoundingClientRect(), ai=a.querySelector('i').getBoundingClientRect();
      rail.style.setProperty('--fill',(ai.top-ri.top+ai.height/2-10)+'px');
      rail.style.setProperty('--fillx',(ai.left-ri.left+ai.width/2-8)+'px');
    }
    if(on) on.style.strokeDashoffset=Math.max(0,total-cut[i]);
    const keys=s.dataset.pts.split(',');
    $$('.map .city').forEach(g=>{g.classList.toggle('on',keys.includes(g.dataset.k));});
    stops.slice(0,i+1).forEach(x=>x.dataset.pts.split(',').forEach(k=>{const g=$(`.map .city[data-k="${k}"]`);if(g)g.classList.add('seen');}));
    if(capWhen){capWhen.textContent=$('.when',s).textContent;capCity.textContent=$('.where',s).textContent;}
  }

  // current stop = the one crossing the upper third of the screen
  function pick(){
    const y=innerHeight*0.38; let best=0;
    stops.forEach((s,i)=>{if(s.getBoundingClientRect().top<=y)best=i;});
    setStop(best);
  }
  addEventListener('scroll',()=>requestAnimationFrame(pick),{passive:true});
  addEventListener('resize',()=>{cur=-1;pick();});
  pick();

  // reveal
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('seen');io.unobserve(e.target);}}),{threshold:.08});
  stops.forEach(s=>io.observe(s));

  // filters: dim stops and stations outside the theme
  let theme='all';
  $$('.l-filters button').forEach(b=>b.addEventListener('click',()=>{
    theme=b.dataset.f;
    $$('.l-filters button').forEach(x=>x.classList.toggle('on',x===b));
    const ok=el=>theme==='all'||el.dataset.t.split(' ').includes(theme);
    stops.forEach(s=>s.classList.toggle('dim',!ok(s)));
    links.forEach(a=>a.classList.toggle('dim',!ok(a)));
    if(theme!=='all'){const first=stops.find(ok);if(first&&!ok(stops[cur]))go(stops.indexOf(first));}
  }));

  // keyboard: next / previous stop (skips dimmed stops when a filter is on)
  function go(i){if(i<0||i>=stops.length)return;stops[i].scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'start'});}
  function step(d){let i=cur+d;while(i>=0&&i<stops.length&&stops[i].classList.contains('dim'))i+=d;go(i);}
  addEventListener('keydown',e=>{
    if(e.target.closest('input,textarea'))return;
    if(['ArrowDown','j','J'].includes(e.key)){e.preventDefault();step(1);}
    if(['ArrowUp','k','K'].includes(e.key)){e.preventDefault();step(-1);}
  });
})();
