/* Ocean Paradise — redesign concept · shared behaviour */
(function(){
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hasG = typeof gsap !== 'undefined' && typeof ScrollTrigger !== 'undefined';
  const $ = (s,c=document)=>c.querySelector(s), $$ = (s,c=document)=>[...c.querySelectorAll(s)];
  let lenisRef=null;
  const hdr = $('#hdr'), prog = $('#progress'), curtain = $('#curtain');
  const isHome = document.body.classList.contains('home');

  /* ---------- booking dates ---------- */

  /* ---------------- booking engine link ---------------- */
  const BOOK='https://oceanparadiseresort.securedreservations.com/reservation';
  const DEST='b1db78f5-aef0-4466-85e4-6e8c0e88501f', PROP='UI-0480660';
  const iso=d=>{const z=n=>String(n).padStart(2,'0');return d.getFullYear()+'-'+z(d.getMonth()+1)+'-'+z(d.getDate())};
  const addDays=(d,n)=>{const x=new Date(d);x.setDate(x.getDate()+n);return x};
  function defaults(){const ci=addDays(new Date(),14);return {ci:iso(ci),co:iso(addDays(ci,4)),ad:2,ages:[]}}
  function state(){try{const s=JSON.parse(sessionStorage.getItem('opr_book')||'null');if(s&&s.ci>=iso(new Date()))return s}catch(e){}return defaults()}
  function bookURL(s){
    const guest='[ac1='+s.ad+',cc1='+s.ages.length+',ca1=['+s.ages.join(',')+']]';
    return BOOK+'?desttype=2&checkInDate='+s.ci+'&checkOutDate='+s.co+'&guest='+encodeURIComponent(guest)+'&destid='+DEST+'&propCode='+PROP;
  }
  window.oprBookURL=()=>bookURL(state());
  document.addEventListener('click',e=>{
    const b=e.target.closest('[data-book]');if(!b)return;
    e.preventDefault();location.href=bookURL(state());
  });
  $$('form.bookform').forEach(f=>{
    const ci=$('[name=ci]',f),co=$('[name=co]',f),ad=$('[name=ad]',f),ch=$('[name=ch]',f),ages=$('.ages',f),agesIn=$('.ages-in',f);
    const s=state();ci.value=s.ci;co.value=s.co;ad.value=s.ad;ch.value=s.ages.length;
    ci.min=iso(new Date());co.min=iso(addDays(new Date(),1));
    function drawAges(){
      const n=+ch.value,cur=$$('select',agesIn).map(x=>x.value);
      agesIn.innerHTML='';for(let i=0;i<n;i++){const sel=document.createElement('select');sel.setAttribute('aria-label','Age of child '+(i+1));for(let a=0;a<=17;a++){const o=document.createElement('option');o.value=a;o.textContent=a===0?'Under 1':a+' yrs';sel.appendChild(o)}sel.value=cur[i]||(s.ages[i]??5);agesIn.appendChild(sel)}
      ages.classList.toggle('show',n>0);
    }
    drawAges();ch.addEventListener('change',drawAges);
    ci.addEventListener('change',()=>{if(co.value<=ci.value)co.value=iso(addDays(new Date(ci.value),3));co.min=iso(addDays(new Date(ci.value),1))});
    f.addEventListener('submit',e=>{
      e.preventDefault();
      const st={ci:ci.value,co:co.value>ci.value?co.value:iso(addDays(new Date(ci.value),1)),ad:+ad.value,ages:$$('select',agesIn).map(x=>+x.value)};
      try{sessionStorage.setItem('opr_book',JSON.stringify(st))}catch(err){}
      location.href=bookURL(st);
    });
  });

  /* ---------- word split ---------- */
  $$('[data-words]').forEach(el=>{el.innerHTML=el.textContent.trim().split(/\s+/).map(w=>`<span class="w">${w}</span>`).join(' ')});

  /* ---------- header / progress ---------- */
  function onScroll(){
    const y=scrollY,h=document.documentElement.scrollHeight-innerHeight;
    if(prog)prog.style.transform=`scaleX(${h>0?y/h:0})`;
    if(hdr&&!document.body.classList.contains('no-hero'))hdr.classList.toggle('solid',y>innerHeight*.6);
  }
  addEventListener('scroll',onScroll,{passive:true});onScroll();

  /* ---------- mobile nav ---------- */
  const mnav=$('#mnav');
  $$('.burger').forEach(b=>b.addEventListener('click',()=>mnav.classList.add('open')));
  if(mnav){$('.close',mnav).addEventListener('click',()=>mnav.classList.remove('open'))}

  /* ---------- page transitions ---------- */
  function isInternal(a){
    const href=a.getAttribute('href')||'';
    if(!href||href.startsWith('#')||a.target==='_blank'||/^(mailto|tel|https?|javascript):/i.test(href))return false;
    return /\.html(#.*)?$/.test(href);
  }
  document.addEventListener('click',e=>{
    const a=e.target.closest('a');if(!a||e.metaKey||e.ctrlKey||e.shiftKey||!isInternal(a)||reduce||!curtain)return;
    e.preventDefault();
    curtain.classList.remove('up');curtain.classList.add('down');
    void curtain.offsetWidth;
    curtain.classList.remove('down');curtain.classList.add('cover');
    setTimeout(()=>location.href=a.getAttribute('href'),720);
  });
  function openCurtain(){if(curtain){curtain.classList.remove('cover','down');curtain.classList.add('up')}}
  addEventListener('pageshow',e=>{if(e.persisted)openCurtain()});

  /* ---------- lightbox ---------- */
  const lb=$('#lb');let lbList=[],lbI=0;
  function lbShow(){const im=$('img',lb);im.src=lbList[lbI].dataset.full||lbList[lbI].src;$('.c',lb).textContent=(lbI+1)+' / '+lbList.length}
  document.addEventListener('click',e=>{
    const img=e.target.closest('[data-lb]');if(!img||!lb)return;
    const group=img.closest('[data-lb-group]')||document;
    lbList=$$('[data-lb]',group).filter(x=>!x.closest('.hide')).map(x=>x.tagName==='IMG'?x:$('img',x));
    const t=img.tagName==='IMG'?img:$('img',img);lbI=Math.max(0,lbList.indexOf(t));lbShow();lb.classList.add('open');
  });
  if(lb){
    $('.x',lb).onclick=()=>lb.classList.remove('open');
    $('.p',lb).onclick=()=>{lbI=(lbI-1+lbList.length)%lbList.length;lbShow()};
    $('.n',lb).onclick=()=>{lbI=(lbI+1)%lbList.length;lbShow()};
    lb.addEventListener('click',e=>{if(e.target===lb)lb.classList.remove('open')});
    addEventListener('keydown',e=>{if(!lb.classList.contains('open'))return;if(e.key==='Escape')lb.classList.remove('open');if(e.key==='ArrowLeft')$('.p',lb).click();if(e.key==='ArrowRight')$('.n',lb).click()});
  }

  /* ---------- expanding photo panels ---------- */
  $$('.strip').forEach(s=>{
    const figs=$$('figure',s);if(!figs.length)return;
    const act=f=>figs.forEach(x=>x.classList.toggle('on',x===f));
    act(figs[0]);
    figs.forEach(f=>{
      f.addEventListener('mouseenter',()=>act(f));
      f.addEventListener('focus',()=>act(f));
      f.tabIndex=0;
      f.insertAdjacentHTML('beforeend','<span class="zoom" aria-hidden="true">⤢</span>');
    });
  });

  /* ---------- gallery filters ---------- */
  $$('.filters button').forEach(b=>b.addEventListener('click',()=>{
    $$('.filters button').forEach(x=>x.classList.toggle('on',x===b));
    const f=b.dataset.f;$$('.masonry figure').forEach(fig=>fig.classList.toggle('hide',f!=='all'&&fig.dataset.cat!==f));
    if(hasG)ScrollTrigger.refresh();
  }));

  /* ---------- contact form (concept) ---------- */
  $$('form.form').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();f.classList.add('sent');const ok=$('.ok',f);ok&&ok.scrollIntoView({block:'center'})}));

  /* ---------- experiences hover image ---------- */
  const fl=$('#expFloat');
  if(fl&&matchMedia('(hover:hover)').matches){
    const fli=$('img',fl);let mx=0,my=0,fx=0,fy=0;
    addEventListener('mousemove',e=>{mx=e.clientX;my=e.clientY});
    (function loop(){fx+=(mx-fx)*.14;fy+=(my-fy)*.14;fl.style.left=fx+'px';fl.style.top=fy+'px';requestAnimationFrame(loop)})();
    $$('.exp[data-img]').forEach(el=>{
      el.addEventListener('mouseenter',()=>{fli.src=el.dataset.img;fl.classList.add('show')});
      el.addEventListener('mouseleave',()=>fl.classList.remove('show'));
    });
  }

  /* ---------- sticky image swap (dining) ---------- */
  const dv=$('#dineVisual');
  if(dv){
    const imgs=$$('img',dv),nm=$('#dineName');
    const io=new IntersectionObserver(es=>es.forEach(e=>{
      if(!e.isIntersecting)return;const v=e.target.dataset.v;
      $$('.venue').forEach(x=>x.classList.toggle('on',x===e.target));
      imgs.forEach(i=>i.classList.toggle('on',i.dataset.v===v));
      if(nm)nm.textContent=e.target.dataset.name;
    }),{rootMargin:'-45% 0px -45% 0px'});
    $$('.venue').forEach(v=>io.observe(v));
  }

  /* ---------- counters ---------- */
  function count(el){
    const t=parseFloat(el.dataset.count),dec=+el.dataset.dec||0,pre=el.dataset.pre||'',suf=el.dataset.suf||'';
    const fmt=v=>pre+Number(v.toFixed(dec)).toLocaleString('en-US',{minimumFractionDigits:dec,maximumFractionDigits:dec})+suf;
    if(!hasG||reduce){el.textContent=fmt(t);return}
    const o={v:0};gsap.to(o,{v:t,duration:2,ease:'power3.out',onUpdate:()=>el.textContent=fmt(o.v)});
  }
  const cio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){count(e.target);cio.unobserve(e.target)}}),{threshold:.5});
  $$('[data-count]').forEach(c=>cio.observe(c));



  /* ---------- in-page film player ---------- */
  const film=$('#film');
  if(film){
    const fr=$('.frame',film);
    const close=()=>{film.classList.remove('open');fr.innerHTML='';try{lenisRef&&lenisRef.start()}catch(e){}};
    document.addEventListener('click',e=>{
      const b=e.target.closest('[data-film]');if(!b)return;e.preventDefault();
      fr.innerHTML=`<iframe src="https://www.youtube-nocookie.com/embed/${b.dataset.film}?autoplay=1&rel=0&modestbranding=1&iv_load_policy=3&playsinline=1&color=white" allow="autoplay; fullscreen; encrypted-media; picture-in-picture" allowfullscreen title="Ocean Paradise film"></iframe>`;
      film.classList.add('open');try{lenisRef&&lenisRef.stop()}catch(e){}
    });
    $('.x',film).addEventListener('click',close);
    film.addEventListener('click',e=>{if(e.target===film)close()});
    addEventListener('keydown',e=>{if(e.key==='Escape'&&film.classList.contains('open'))close()});
  }
  /* ---------- hero film: drone intro (0:00-0:14) then the resort clip, cross-faded, looping ---------- */
  (function(){
    const box=document.querySelector('[data-seq]');if(!box)return;
    const vids=[...box.querySelectorAll('video')];if(!vids.length)return;
    if(matchMedia('(prefers-reduced-motion: reduce)').matches){vids.forEach(v=>{v.removeAttribute('autoplay');v.pause()});return}
    let cur=0,switching=false;
    vids.forEach(v=>{v.muted=true;v.defaultMuted=true;v.controls=false;v.loop=false});
    const play=v=>{const p=v.play();p&&p.catch(()=>{})};
    const showBox=()=>box.classList.add('on');
    vids[0].addEventListener('playing',showBox,{once:true});
    function advance(){
      if(switching||vids.length<2)return;switching=true;
      const a=vids[cur],n=(cur+1)%vids.length,b=vids[n];
      try{b.currentTime=0}catch(e){}play(b);b.classList.add('on');
      setTimeout(()=>{a.classList.remove('on');setTimeout(()=>{a.pause();try{a.currentTime=0}catch(e){}switching=false},900)},50);
      cur=n;
    }
    vids.forEach((v,i)=>{
      v.addEventListener('timeupdate',()=>{if(i===cur&&v.duration&&v.currentTime>=v.duration-0.9)advance()});
      v.addEventListener('ended',()=>{if(i===cur){if(vids.length<2){v.currentTime=0;play(v)}else advance()}});
    });
    const kick=()=>{const v=vids[cur];if(v.paused)play(v)};
    kick();
    ['pointermove','mousemove','wheel','scroll','touchstart','keydown','click'].forEach(ev=>addEventListener(ev,kick,{passive:true}));
    new IntersectionObserver(es=>es.forEach(en=>{en.isIntersecting?kick():vids[cur].pause()}),{threshold:0}).observe(box);
    document.addEventListener('visibilitychange',()=>{document.hidden?vids[cur].pause():kick()});
  })();

  /* ---------- loader / entry ---------- */
  const loader=$('#loader');
  let started=false;
  function start(){
    if(started)return;started=true;
    const firstVisit=isHome&&!sessionStorage.getItem('opr_seen');
    try{sessionStorage.setItem('opr_seen','1')}catch(e){}
    if(!hasG||reduce){loader&&loader.remove();openCurtain();$$('.reveal-text .w').forEach(w=>w.style.opacity=1);return}
    if(loader&&firstVisit){
      if(curtain)curtain.style.display='none';
      gsap.to('#loader .bar i',{width:'100%',duration:.9,ease:'power2.inOut'});
      gsap.to(loader,{yPercent:-100,duration:1.1,ease:'expo.inOut',delay:.95,onComplete:()=>{loader.remove();if(curtain){curtain.style.display='';curtain.classList.add('up')}}});
      intro(1.35);
    }else{
      loader&&loader.remove();openCurtain();intro(.45);
    }
  }

  if(!hasG){addEventListener('load',start);setTimeout(start,2000);return}
  gsap.registerPlugin(ScrollTrigger);

  /* ---------- smooth scroll ---------- */
  let lenis=null;
  if(typeof Lenis!=='undefined'&&!reduce){
    lenis=new Lenis({lerp:.085,smoothWheel:true});lenisRef=lenis;
    lenis.on('scroll',ScrollTrigger.update);
    gsap.ticker.add(t=>lenis.raf(t*1000));gsap.ticker.lagSmoothing(0);
    $$('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{
      const h=a.getAttribute('href');if(h.length<2)return;const t=$(h);if(!t)return;e.preventDefault();lenis.scrollTo(t,{offset:h==='#top'?0:-80,duration:1.6});
    }));
    if(mnav){const o=new MutationObserver(()=>mnav.classList.contains('open')?lenis.stop():lenis.start());o.observe(mnav,{attributes:true})}
    $$('.strip').forEach(s=>s.setAttribute('data-lenis-prevent-horizontal',''));
  }

  function intro(delay){
    gsap.from('.hero .bg, .phero .bg',{scale:1.16,duration:2.6,ease:'expo.out',delay:Math.max(0,delay-.4)});
    gsap.from('.hero h1 .line-mask>span, .phero h1 .line-mask>span',{yPercent:110,duration:1.3,stagger:.12,ease:'expo.out',delay});
    gsap.from('.hero-in',{y:30,opacity:0,duration:1.1,stagger:.1,ease:'power3.out',delay:delay+.25});
  }
  if(reduce){start();return}

  /* hero parallax */
  ['.hero','.phero'].forEach(sel=>{
    if(!$(sel))return;
    gsap.to(sel+' .bg, '+sel+' .video',{yPercent:16,ease:'none',scrollTrigger:{trigger:sel,start:'top top',end:'bottom top',scrub:true}});
    gsap.to(sel+' .content, '+sel+' .wrap',{yPercent:-22,opacity:0,ease:'none',scrollTrigger:{trigger:sel,start:'top top',end:'bottom top',scrub:true}});
  });

  /* word reveal */
  $$('.reveal-text').forEach(rt=>{
    gsap.to($$('.w',rt),{opacity:1,stagger:.08,ease:'none',scrollTrigger:{trigger:rt,start:'top 82%',end:'bottom 50%',scrub:true}});
  });

  /* image parallax */
  $$('[data-speed]').forEach(img=>{
    gsap.fromTo(img,{yPercent:0},{yPercent:+img.dataset.speed||-12,ease:'none',scrollTrigger:{trigger:img.parentElement,start:'top bottom',end:'bottom top',scrub:true}});
  });
  $$('[data-clip], .collage figure, .spa-stack figure').forEach(f=>{
    gsap.from(f,{clipPath:'inset(100% 0 0 0)',duration:1.4,ease:'expo.out',scrollTrigger:{trigger:f,start:'top 88%'}});
  });

  /* generic reveals */
  $$('.sec-head, .rv, .room-grid, .stats, .facts, .chips, .info-grid, .offer, .timeline .t, .hours, .spec-card, .amen, .notes, .strip-head, .c-block, .form, .climate, .tbl-wrap').forEach(el=>{
    gsap.from(el,{y:50,opacity:0,duration:1.1,ease:'power3.out',scrollTrigger:{trigger:el,start:'top 90%'}});
  });
  $$('main h2').forEach(h=>{
    if(h.closest('.sec-head')||h.closest('.ocean')||h.closest('.hero'))return;
    gsap.from(h,{y:40,opacity:0,duration:1.2,ease:'power3.out',scrollTrigger:{trigger:h,start:'top 90%'}});
  });
  $$('.climate .bar i').forEach((b,i)=>gsap.from(b,{scaleY:0,duration:1.2,ease:'expo.out',delay:i*.04,scrollTrigger:{trigger:'.climate',start:'top 80%'}}));
  $$('.strip').forEach(s=>gsap.from($$('figure',s),{x:120,opacity:0,duration:1.2,stagger:.08,ease:'power3.out',scrollTrigger:{trigger:s,start:'top 88%'}}));

  /* horizontal pinned journey */
  const track=$('#track');
  if(track){
    gsap.matchMedia().add('(min-width: 901px)',()=>{
      const dist=()=>track.scrollWidth-innerWidth;
      const tween=gsap.to(track,{x:()=>-dist(),ease:'none',scrollTrigger:{trigger:'.track-wrap',start:'top top',end:()=>'+='+dist(),pin:true,scrub:1,invalidateOnRefresh:true,anticipatePin:1}});
      $$('.ph img',track).forEach(img=>gsap.fromTo(img,{xPercent:-8},{xPercent:0,ease:'none',scrollTrigger:{trigger:img.closest('.panel'),containerAnimation:tween,start:'left right',end:'right left',scrub:true}}));
    });
  }

  /* ocean clip expand */
  $$('.ocean').forEach(o=>{
    const tl=gsap.timeline({scrollTrigger:{trigger:o,start:'top top',end:'bottom bottom',scrub:1}});
    tl.to($('.frame',o),{clipPath:'inset(0% 0% 0% 0%)',ease:'none'},0).to($('.frame img',o),{scale:1,ease:'none'},0).from($('.txt',o),{y:80,opacity:0,ease:'none',duration:.5},.15);
  });

  /* band parallax */
  $$('.band, .next-page').forEach(b=>{const bg=$('.bg',b);bg&&gsap.fromTo(bg,{yPercent:-8},{yPercent:8,ease:'none',scrollTrigger:{trigger:b,start:'top bottom',end:'bottom top',scrub:true}})});

  addEventListener('load',()=>ScrollTrigger.refresh());
  document.readyState==='complete'?start():addEventListener('load',start);
  setTimeout(start,3000);
})();
