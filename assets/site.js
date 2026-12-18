/* electrajdavis.me: scroll-in, carousels, the experience timeline and the notecard drum. No libraries. */
(function(){
var reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* fade sections in once, when 10% is on screen */
var rv=[].slice.call(document.querySelectorAll('.rv'));
if('IntersectionObserver' in window&&!reduced){
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.1});
  rv.forEach(function(el){io.observe(el)});
}else rv.forEach(function(el){el.classList.add('in')});

/* copy buttons */
[].forEach.call(document.querySelectorAll('[data-copy]'),function(b){var t=b.textContent;b.addEventListener('click',function(){var p=document.getElementById(b.dataset.copy);function ok(){b.textContent='Copied';setTimeout(function(){b.textContent=t},2000)}function pick(){var r=document.createRange();r.selectNodeContents(p);var s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Selected, now press copy'}if(navigator.clipboard)navigator.clipboard.writeText(p.textContent).then(ok,pick);else pick()})});

/* carousel: one card every 3 s, 0.8 s slide, tripled cards so it loops. data-dir="right" runs the other way. */
[].forEach.call(document.querySelectorAll('[data-car]'),function(root){
  var car=root.querySelector('.car'),track=root.querySelector('.track'),orig=[].slice.call(track.children),n=orig.length,gap=24;
  var right=root.dataset.dir==='right',auto=root.dataset.auto!=='0'&&!reduced,fade=true;
  var bleed=root.hasAttribute('data-bleed'),sets=3;if(bleed){fade=false;sets=Math.max(5,Math.ceil(9000/(n*424)));if(sets%2==0)sets++}
  var base=0,lead=0;
  for(var k=0;k<sets-1;k++)orig.forEach(function(c){var d=c.cloneNode(true);d.setAttribute('aria-hidden','true');d.removeAttribute('tabindex');[].forEach.call(d.querySelectorAll('a,button'),function(x){x.tabIndex=-1});track.appendChild(d)});
  var cards=[].slice.call(track.children),cw,step,offset=0,paused=false,busy=false;
  function size(){if(bleed){var W=car.clientWidth;cw=Math.min(W-56,(innerWidth<768?300:360)*parseFloat(getComputedStyle(document.documentElement).fontSize)/16);step=cw+gap;base=step*n*Math.floor(sets/2);lead=(W-cw)/2;track.style.setProperty('--cw',cw+'px');set(base,true);return}car.style.maxWidth='';var cs=getComputedStyle(car),pad=parseFloat(cs.paddingLeft)+parseFloat(cs.paddingRight),avail=car.clientWidth-pad,want=Math.min(avail,innerWidth<768?270:(parseFloat(root.getAttribute('data-cw'))||340)*parseFloat(getComputedStyle(document.documentElement).fontSize)/16),k=Math.max(1,Math.min(n,Math.floor((avail+gap)/(want+gap))));cw=Math.min(want,(avail-(k-1)*gap)/k);car.style.maxWidth=(k*cw+(k-1)*gap+pad)+'px';step=cw+gap;track.style.setProperty('--cw',cw+'px');set(right?step*n:0,true)}
  function paint(){track.style.transform='translateX('+(lead-offset)+'px)';if(!fade)return;cards.forEach(function(c,i){var rel=i*step-offset,o=1,s=1;if(rel<-cw/2){var e=Math.min(1,Math.abs(rel)/cw);o=Math.max(0,1-e*2);s=Math.max(.85,1-e*.15)}c.style.opacity=o;c.style.transform='scale('+s+')'})}
  function set(v,snap){offset=v;if(snap){track.classList.add('snap');paint();track.getBoundingClientRect();track.classList.remove('snap')}else paint()}
  function wrap(){var span=step*n;if(offset>=base+span)set(offset-span,true);else if(offset<base)set(offset+span,true)}
  function go(dir){if(busy)return;busy=true;
    if(bleed){track.classList.remove('flow');track.getBoundingClientRect();set(offset+dir*step);setTimeout(function(){wrap();track.classList.add('flow');busy=false},reduced?0:820);return}
    if(dir>0&&offset>=step*n*2-1)set(offset-step*n,true);
    if(dir<0&&offset<=0)set(offset+step*n,true);
    set(offset+dir*step);
    setTimeout(function(){if(offset>=step*n*2-1)set(offset-step*n,true);busy=false},reduced?0:820)}
  var pb=root.querySelector('.prev'),nb=root.querySelector('.next');if(pb)pb.addEventListener('click',function(){go(-1)});if(nb)nb.addEventListener('click',function(){go(1)});
  car.addEventListener('mouseenter',function(){paused=true});car.addEventListener('mouseleave',function(){paused=false});
  car.addEventListener('focusin',function(){paused=true});car.addEventListener('focusout',function(){paused=false});
  /* press a card to hold the carousel so it can be read; press again to let it run. A sideways swipe still moves one card. */
  var held=false,note=null;
  if(auto&&!pb){note=document.createElement('p');note.className='car-note';note.setAttribute('aria-live','polite');car.appendChild(note)}
  function hold(v){held=v;root.classList.toggle('held',v);if(note)note.textContent=v?'Paused. Press a card again to play.':''}
  var sx=null;car.addEventListener('pointerdown',function(e){sx=e.clientX});car.addEventListener('pointerup',function(e){if(sx===null)return;var dx=e.clientX-sx;sx=null;if(Math.abs(dx)>40){go(dx<0?1:-1);return}if(note&&e.target.closest&&e.target.closest('.card'))hold(!held)});
  car.addEventListener('keydown',function(e){if(note&&(e.key==='Enter'||e.key===' ')&&e.target.classList&&e.target.classList.contains('card')){hold(!held);e.preventDefault()}});
  addEventListener('resize',size);size();
  /* full-width rows glide at a steady speed instead of stepping one card at a time */
  if(auto&&bleed){track.classList.add('flow');var last=0;requestAnimationFrame(function tick(t){var dt=Math.min(50,t-(last||t));last=t;if(!paused&&!held&&!busy){offset+=(right?-1:1)*45*dt/1000;wrap();paint()}requestAnimationFrame(tick)})}
  else if(auto)setInterval(function(){if(!paused&&!held&&!document.hidden)go(right?-1:1)},3000);
});

/* number cards: each row glides and loops; a number counts up each time its card comes into view */
[].forEach.call(document.querySelectorAll('.srow'),function(row){
  var track=row.querySelector('.strack'),orig=[].slice.call(track.children);
  function fmt(v){return Math.round(v).toLocaleString('en-US')}
  function tick(card){[].forEach.call(card.querySelectorAll('[data-to]'),function(el){var to=+el.getAttribute('data-to'),t0=null;if(reduced){el.textContent=fmt(to);return}
    requestAnimationFrame(function f(t){if(t0===null)t0=t;var k=Math.min(1,(t-t0)/1400);el.textContent=fmt(to*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(f)})})}
  if(reduced){row.style.overflowX='auto';return}
  for(var k=0;k<2;k++)orig.forEach(function(c){var d=c.cloneNode(true);d.setAttribute('aria-hidden','true');track.appendChild(d)});
  var right=row.getAttribute('data-dir')==='right',span=0,x=0,paused=false,last=0;
  function measure(){span=track.children[orig.length].offsetLeft-track.children[0].offsetLeft}
  measure();addEventListener('resize',measure);
  row.addEventListener('mouseenter',function(){paused=true});row.addEventListener('mouseleave',function(){paused=false});
  row.addEventListener('pointerup',function(e){if(e.pointerType!=='mouse')paused=!paused});
  if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)tick(e.target)})},{root:null,threshold:.6});[].forEach.call(track.children,function(c){io.observe(c)})}
  requestAnimationFrame(function step(t){var dt=Math.min(50,t-(last||t));last=t;if(!paused&&span){x+=(right?-1:1)*32*dt/1000;if(x>=span)x-=span;if(x<0)x+=span;track.style.transform='translateX('+(-x-span*(right?0:0))+'px)'}requestAnimationFrame(step)});
});

/* experience timeline: the list drifts upward and loops */
[].forEach.call(document.querySelectorAll('.tl-list'),function(list){
  if(reduced){list.parentNode.style.overflowY='auto';return}
  var h=list.scrollHeight;list.innerHTML+=list.innerHTML;[].slice.call(list.children,list.children.length/2).forEach(function(li){li.setAttribute('aria-hidden','true')});
  var y=0,last=null,hold=false,box=list.parentNode;
  box.addEventListener('mouseenter',function(){hold=true});box.addEventListener('mouseleave',function(){hold=false});
  requestAnimationFrame(function f(t){if(last!==null&&!hold)y=(y+(t-last)/1000*14)%h;last=t;list.style.transform='translateY('+(-y)+'px)';requestAnimationFrame(f)});
});

/* notecard drum: cards ride a slowly turning drum; drag, use the arrows or pick a name. Tap the centre card to flip it. */
[].forEach.call(document.querySelectorAll('[data-drum]'),function(root){
  var reel=root.querySelector('.reel'),src=[].slice.call(reel.children),N=src.length,list=root.querySelector('.idx ol'),count=root.querySelector('.count');
  var S={offset:0,target:0,w:0,h:0,itemH:0,step:0,count:0,total:0},items=[],active=-1,drag=null,hover=false,lastMove=0;
  function mod(a,n){return((a%n)+n)%n}function clamp(v,a,b){return Math.min(b,Math.max(a,v))}
  function centre(){return S.h/2-S.itemH/2+S.step*1.5}
  function layout(){S.w=reel.clientWidth;S.h=reel.clientHeight;S.itemH=S.w/1.5;S.step=S.itemH+Math.max(14,S.itemH*.12);
    var need=Math.ceil((S.h+S.step*3)/(S.step*N)),c=N*Math.max(2,need);
    if(c!==S.count){S.count=c;reel.innerHTML='';items=[];for(var k=0;k<c;k++){var el=src[k%N].cloneNode(true);el.dataset.k=k%N;if(k>=N)el.setAttribute('aria-hidden','true');reel.appendChild(el);items.push(el)}}
    S.total=S.count*S.step}
  function render(){var R=S.h*.62,top=S.h/2-S.itemH/2,best=0,bestD=1e9,bestEl=null;
    items.forEach(function(el,k){var y=mod(k*S.step+S.offset,S.total)-S.step*1.5,s=y-top,d=Math.abs(s);if(d<bestD){bestD=d;best=k%N;bestEl=el}
      var th=clamp(s/R,-1.7,1.7),dY=top+Math.sin(th)*R,dZ=(Math.cos(th)-1)*R-40,rx=-th*57.3*.85,fade=1-clamp((Math.abs(th)-.75)/.6,0,1);
      el.style.transform='translate3d(0,'+dY.toFixed(1)+'px,'+dZ.toFixed(1)+'px) rotateX('+rx.toFixed(2)+'deg) scale(.94)';el.style.opacity=fade;el.style.zIndex=Math.round(100-d/10)});
    items.forEach(function(el){var on=el===bestEl&&bestD<S.step*.3;el.classList.toggle('on',on);if(!on)el.classList.remove('flip')});
    if(best!==active){active=best;if(list)[].forEach.call(list.children,function(li,i){li.classList.toggle('on',i===best)});if(count)count.textContent=('0'+(best+1)).slice(-2)+' / '+('0'+N).slice(-2)}}
  function snap(){var b=centre();S.target=b+Math.round((S.target-b)/S.step)*S.step}
  function to(k){var want=centre()-k*S.step,n=Math.round((S.target-want)/S.total);S.target=want+n*S.total;lastMove=performance.now()}
  function nudge(d){S.target-=d*S.step;snap();lastMove=performance.now()}
  if(list)src.forEach(function(el,k){var li=document.createElement('li'),b=document.createElement('button');b.type='button';b.textContent=el.dataset.name;b.addEventListener('click',function(){to(k)});li.appendChild(b);list.appendChild(li)});
  root.querySelector('.up').addEventListener('click',function(){nudge(-1)});root.querySelector('.down').addEventListener('click',function(){nudge(1)});
  reel.addEventListener('pointerdown',function(e){drag={y:e.clientY,v:0,moved:0,id:e.pointerId}});
  reel.addEventListener('pointermove',function(e){if(!drag||drag.id!==e.pointerId)return;var dy=e.clientY-drag.y;drag.y=e.clientY;drag.v=dy;drag.moved+=Math.abs(dy);if(drag.moved>6){try{reel.setPointerCapture(e.pointerId)}catch(x){}S.target+=dy*1.1}});
  function end(e){if(!drag)return;var d=drag;drag=null;if(d.moved>6){S.target+=d.v*9;snap();lastMove=performance.now();return}
    var it=e.target.closest&&e.target.closest('.item');if(!it)return;if(it.classList.contains('on')){if(it.querySelector('.back')){it.classList.toggle('flip');lastMove=performance.now()+6000}}else to(+it.dataset.k)}
  reel.addEventListener('pointerup',end);reel.addEventListener('pointercancel',function(){drag=null});
  reel.addEventListener('keydown',function(e){if(e.key==='ArrowDown'){nudge(1);e.preventDefault()}if(e.key==='ArrowUp'){nudge(-1);e.preventDefault()}if(e.key==='Enter'||e.key===' '){var it=reel.querySelector('.item.on');if(it&&it.querySelector('.back')){it.classList.toggle('flip');e.preventDefault()}}});
  root.addEventListener('mouseenter',function(){hover=true});root.addEventListener('mouseleave',function(){hover=false});
  addEventListener('resize',function(){layout();S.target=S.offset=centre()-active*S.step;render()});
  layout();S.target=S.offset=centre();render();
  var prev=performance.now();
  requestAnimationFrame(function f(now){var dt=Math.min(64,now-prev)/1000;prev=now;
    if(!reduced&&!hover&&!drag&&!document.hidden&&now-lastMove>4200&&!reel.querySelector('.flip')){nudge(1)}
    var k=reduced?1:1-Math.pow(1-.07,dt*60);S.offset+=(S.target-S.offset)*k;render();requestAnimationFrame(f)});
});
})();
