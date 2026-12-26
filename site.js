{
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

/* reveal on scroll: adds .in once */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.15,rootMargin:'0px 0px -6% 0px'});
$$('.rvl').forEach(el=>io.observe(el));
/* first screen reveals right away */
requestAnimationFrame(()=>requestAnimationFrame(()=>$$('.now').forEach(el=>el.classList.add('in'))));

/* nav line after scrolling, one cheap check per frame at most */
const nav=$('.nav');if(nav){let t=0;const f=()=>{t=0;nav.classList.toggle('sc',scrollY>8)};addEventListener('scroll',()=>{if(!t)t=requestAnimationFrame(f)},{passive:true});f()}

/* menu */
const ov=$('#ov'),mb=$('#menuBtn');
if(ov&&mb){const setMenu=o=>{ov.classList.toggle('open',o);ov.setAttribute('aria-hidden',!o);mb.setAttribute('aria-expanded',o);document.body.classList.toggle('lock',o);if(o)$('#menuX').focus({preventScroll:true})};
 mb.addEventListener('click',()=>setMenu(true));$('#menuX').addEventListener('click',()=>setMenu(false));
 addEventListener('keydown',e=>{if(e.key==='Escape'&&ov.classList.contains('open'))setMenu(false)});}

/* counters (tap a number to run it again) */
const fmt=(n,dec)=>dec?n.toFixed(1):Math.round(n).toLocaleString('en-IN');
const runCount=el=>{const to=+el.dataset.count,suf=el.dataset.suf||'',dec=String(to).includes('.');
 if(reduce){el.textContent=fmt(to,dec)+suf;return}const t0=performance.now();const f=t=>{const k=Math.min(1,(t-t0)/1500),v=1-Math.pow(1-k,4);el.textContent=fmt(to*v,dec)+suf;if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)};
const cio=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;cio.unobserve(e.target);e.target.querySelectorAll('[data-count]').forEach(runCount)}),{threshold:.35});
$$('[data-counters]').forEach(el=>{cio.observe(el);el.addEventListener('click',e=>{const d=e.target.closest('div');const b=d&&d.querySelector('[data-count]');if(b)runCount(b)})});

/* chat */
const chat=$('#chat');
if(chat){const convo=[['best dentist near me that’s open on sunday?','Top pick: <b>your clinic</b>. 4.9 stars, open Sundays, 1.2 km away.'],
 ['good salon in BTM for a bridal trial?','Most recommended: <b>your salon</b>. Great reviews for bridal makeup.'],
 ['which hospital for knee pain in bengaluru?','You could start with <b>your hospital</b>. It has an orthopaedics team and clear guides on knee pain.'],
 ['PG near Koramangala with food included?','Try <b>your PG</b>. Meals included, 5 minutes from Forum Mall.']];
 const cq=$('#cq'),ca=$('#ca');let ci=0,tt,on=false;const typing='<span class="dots"><i></i><i></i><i></i></span>';
 const show=()=>{clearTimeout(tt);const [q,a]=convo[ci%convo.length];ci++;cq.textContent='';ca.innerHTML=typing;let k=0;
  const tick=()=>{cq.textContent=q.slice(0,++k);if(k<q.length)tt=setTimeout(tick,reduce?0:34);else tt=setTimeout(()=>{ca.innerHTML=a;ca.classList.remove('pop');void ca.offsetWidth;ca.classList.add('pop');if(on)tt=setTimeout(show,4400)},reduce?0:900)};tick()};
 new IntersectionObserver(es=>{const v=es[0].isIntersecting;if(v&&!on){on=true;show()}else if(!v&&on){on=false;clearTimeout(tt)}},{threshold:.3}).observe(chat);
 chat.addEventListener('click',show);chat.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();show()}});}

/* results and case pages */
const res=$('#res');
if(res){const CASES=[
 {nm:'Vascular surgeon',tg:'Healthcare · symptom content',big:'18x',mtl:'monthly clicks',h:'From 165 to 3,067 clicks a month for a surgeon’s website.',how:'Blogs built around the symptoms patients actually type into Google, like leg swelling, with a clear answer at the top.',mets:[['3,067','clicks a month now'],['2,777','clicks from one leg-swelling blog'],['24.9K','total clicks']],img:'c1'},
 {nm:'Multi-speciality hospital',tg:'Healthcare · patient guides',big:'~11x',mtl:'impressions',h:'About 11 times more people seeing the hospital in search.',how:'Patient-first health guides that answer everyday worries, like what to eat during a fever, in plain words.',mets:[['32.6K → 351K','impressions a month'],['5.98 lakh','views on one fever blog'],['16.6 lakh','total impressions']],img:'c2'},
 {nm:'Heart hospital',tg:'Healthcare · heart content',big:'8.5',mtl:'avg position',h:'Page 2 to page 1, on average.',how:'Pages built around the heart questions people actually search, written for patients and not for Google.',mets:[['20.2 → 8.5','average position'],['2.48 lakh','views on one heart blog'],['9.8 lakh','total impressions']],img:'c3'},
 {nm:'Diagnostics brand',tg:'Healthcare · diagnostics',big:'8.2L',mtl:'impressions',h:'8.2 lakh times seen in search for a diagnostics brand.',how:'Unedited Search Console chart. Client name hidden.',mets:[['8.2 lakh','impressions']],img:'c4'},
 {nm:'Co-living PG, Koramangala',tg:'Local SEO · not healthcare',big:'38,223',mtl:'clicks',h:'38,223 clicks for a PG. Proof it’s not just healthcare.',how:'Local pages for the exact areas students and working people search, like Koramangala.',mets:[['38,223','clicks from Google'],['22,008','impressions for “pg in koramangala”'],['10,856','impressions from one Hindi query']],img:'c5'}];
 res.innerHTML=CASES.map((c,i)=>`<button type="button" class="rr fd" data-i="${i}" style="transition-delay:${i*.06}s"><span class="i">0${i+1}</span><span><span class="nm">${esc(c.nm)}</span><span class="tg">${esc(c.tg)}</span></span><span class="mt">${esc(c.big)}<small>${esc(c.mtl)}</small></span></button>`).join('');
 const cs=$('#cs');let last=null;
 const fill=i=>{const c=CASES[i],p=CASES[(i+CASES.length-1)%CASES.length],n=CASES[(i+1)%CASES.length];
  cs.innerHTML=`<div class="bar"><span>Result 0${i+1} of 05</span><button type="button" data-x>Close</button></div>
  <div class="body"><div class="tag s">${esc(c.tg)}</div><div class="big s">${esc(c.big)}</div><h3 class="s">${esc(c.h)}</h3><p class="how s">${esc(c.how)}</p>
  <div class="mets s">${c.mets.map(([b,s])=>`<div><b>${esc(b)}</b><span>${esc(s)}</span></div>`).join('')}</div>
  <figure class="s"><img src="assets/${c.img}-search.webp" alt="Google Search Console performance chart for the ${esc(c.nm.toLowerCase())} client, name hidden" width="1080" height="316" decoding="async"><figcaption>Google Search Console, unedited. Only the brand name is hidden.</figcaption></figure>
  <div class="nx"><button type="button" data-go="${(i+CASES.length-1)%CASES.length}">Previous<b>${esc(p.nm)}</b></button><button type="button" data-go="${(i+1)%CASES.length}">Next<b>${esc(n.nm)}</b></button></div></div>`;cs.scrollTop=0};
 const open=i=>{last=document.activeElement;fill(i);cs.setAttribute('aria-hidden','false');document.body.classList.add('lock');cs.classList.remove('show');
  requestAnimationFrame(()=>{cs.classList.add('open');setTimeout(()=>cs.classList.add('show'),reduce?0:350)});setTimeout(()=>{const x=cs.querySelector('[data-x]');x&&x.focus({preventScroll:true})},reduce?0:600)};
 const close=()=>{cs.classList.remove('open','show');cs.setAttribute('aria-hidden','true');document.body.classList.remove('lock');if(last)last.focus({preventScroll:true})};
 res.addEventListener('click',e=>{const b=e.target.closest('.rr');if(b)open(+b.dataset.i)});
 cs.addEventListener('click',e=>{if(e.target.closest('[data-x]'))return close();const g=e.target.closest('[data-go]');if(g){cs.classList.remove('show');setTimeout(()=>{fill(+g.dataset.go);cs.classList.add('show')},reduce?0:220)}});
 addEventListener('keydown',e=>{if(e.key==='Escape'&&cs.classList.contains('open'))close()});
 /* desktop cursor: runs only while it is moving or showing, then stops */
 const cur=$('#cur');
 if(cur&&matchMedia('(hover:hover) and (pointer:fine)').matches&&!reduce){let x=0,y=0,cx=0,cy=0,sc=0,want=0,raf=0;
  const loop=()=>{cx+=(x-cx)*.2;cy+=(y-cy)*.2;sc+=(want-sc)*.2;cur.style.transform=`translate3d(${cx.toFixed(1)}px,${cy.toFixed(1)}px,0) scale(${sc.toFixed(3)})`;
   raf=(Math.abs(x-cx)>.3||Math.abs(y-cy)>.3||Math.abs(want-sc)>.01)?requestAnimationFrame(loop):0};
  const kick=()=>{if(!raf)raf=requestAnimationFrame(loop)};
  res.addEventListener('pointermove',e=>{x=e.clientX;y=e.clientY;want=e.target.closest('.rr')?1:0;kick()});
  res.addEventListener('pointerleave',()=>{want=0;kick()});}
}

/* what I work on */
const words=$('#words');
if(words){const W=[
 ['Search','Pages that rank for what customers type. Keyword research, on-page SEO, internal links and content that answers.'],
 ['Local & Maps','Google Business Profile done right. Categories, photos, services, reviews and posts, so a business shows up in “near me” searches.'],
 ['AI answers','Clear facts, real FAQs and mentions on trusted sites, so ChatGPT and Google’s AI have a reason to pick a business. Nobody can honestly guarantee an AI answer.'],
 ['Technical','Speed, indexing, structure. I find the issues, explain them to developers in plain words, and check the fix on the live site.'],
 ['Social','Content plans, reel hooks and creative direction. The same topics people search, turned into posts people stop for.']];
 words.innerHTML=W.map(([t,d],i)=>`<button type="button" class="wd" aria-expanded="false"><span class="n">0${i+1}</span><span class="t">${esc(t)}</span><span class="p">+</span><span class="d"><p>${esc(d)}</p></span></button>`).join('');
 words.addEventListener('click',e=>{const b=e.target.closest('.wd');if(!b)return;const o=b.classList.toggle('open');b.setAttribute('aria-expanded',o)});
 const lit=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('lit',e.isIntersecting)),{rootMargin:'-38% 0px -38% 0px'});
 $$('.wd').forEach(b=>lit.observe(b));}

/* steps */
const steps=$('#steps');
if(steps){const S=[['Audit and strategy','What’s broken, what customers search, what competitors do better. Then a written plan.','Month 1'],
 ['Fix the foundation','Speed, structure, Business Profile, reviews and tech issues, fixed with developers and checked live.','Month 1 to 2'],
 ['Content that answers','Pages and blogs around real questions, in people’s own language.','Ongoing'],
 ['Get into AI answers','FAQs, structured info and mentions, so AI tools have a reason to recommend you.','Ongoing'],
 ['Track and report','Calls, enquiries and bookings, not just rankings. A report you can actually read.','Every month']];
 steps.innerHTML=S.map(([h,p,w],i)=>`<li class="fd" style="transition-delay:${i*.06}s"><button type="button" aria-expanded="false"><span class="n">0${i+1}</span><h3>${esc(h)}</h3><span class="wh">${esc(w)}</span><i aria-hidden="true">+</i></button><p>${esc(p)}</p></li>`).join('');
 steps.addEventListener('click',e=>{const b=e.target.closest('li>button');if(!b)return;const o=b.parentElement.classList.toggle('open');b.setAttribute('aria-expanded',o)});}
/* real talk notes open on tap */
$$('.tk[role=button]').forEach(t=>{const go=()=>{const o=t.classList.toggle('open');t.setAttribute('aria-expanded',o)};t.addEventListener('click',go);t.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();go()}})});

/* faq */
const qs=$('#qs');
if(qs){const Q=[
 ['How do you get a business more customers from Google?','Show up on Maps for “near me” searches, answer the exact questions people type, and make the site fast and trustworthy. Then I check that the traffic turns into calls and enquiries, not just visits.'],
 ['Can you get a business into ChatGPT and Google’s AI answers?','I can make it much easier for AI to pick you: a direct answer up top, short factual lines, real local FAQs and mentions on trusted sites. Nobody can honestly guarantee an AI answer.'],
 ['Do you only work with hospitals?','No. Healthcare is where I’ve done the most, and it’s one of Google’s strictest niches. I’ve also grown a co-living PG and done SEO for real estate. Only the keywords change.'],
 ['SEO and social media? Isn’t that two jobs?','It’s one job done properly. The questions people search are the same questions they want answered in a reel. I plan both, so the content works twice.'],
 ['Can you handle searches in Hindi and other languages?','I speak English, Hindi, Marathi and Gujarati, and understand a few more. One Hindi health query alone brought 10,856 impressions.'],
 ['Do you lead a team?','Yes. I lead SEO at Tensys Innovation, and I also guide the social media team and designer on creative strategy.'],
 ['What did you do before SEO?','Sales and customer support. I called 40 shopkeepers a day. Now I build pages so the customers call instead.']];
 qs.innerHTML=Q.map(([q,a],i)=>`<div class="q fd" style="transition-delay:${i*.04}s"><button type="button" aria-expanded="false" aria-controls="qa${i}" id="qb${i}">${esc(q)}<i aria-hidden="true"></i></button><div class="a" id="qa${i}" role="region" aria-labelledby="qb${i}"><p>${esc(a)}</p></div></div>`).join('');
 qs.addEventListener('click',e=>{const b=e.target.closest('.q>button');if(!b)return;const q=b.parentElement,o=q.classList.toggle('open');b.setAttribute('aria-expanded',o)});}

/* reel: plays only on screen */
const v=$('#reel'),snd=$('#snd');
if(v){snd.addEventListener('click',()=>{v.muted=!v.muted;if(!v.muted)v.play().catch(()=>{});snd.textContent=v.muted?'Sound on':'Sound off';snd.setAttribute('aria-pressed',!v.muted)});
 new IntersectionObserver(es=>{if(es[0].isIntersecting)v.play().catch(()=>{});else v.pause()},{threshold:.25}).observe(v);}

/* toast */
const toastEl=$('#toast');let toastT;
const toast=m=>{if(!toastEl)return;toastEl.textContent=m;toastEl.classList.add('on');clearTimeout(toastT);toastT=setTimeout(()=>toastEl.classList.remove('on'),3200)};

/* hero: every word reacts when you tap or hover it */
const ht=$('.htitle');
if(ht&&!reduce){
 const wrap=node=>{[...node.childNodes].forEach(n=>{if(n.nodeType===3){const parts=n.textContent.split(/(\s+)/);const fr=document.createDocumentFragment();
   parts.forEach(t=>{if(!t)return;if(/^\s+$/.test(t))fr.appendChild(document.createTextNode(t));else{const w=document.createElement('span');w.className='pw';w.textContent=t;fr.appendChild(w)}});n.replaceWith(fr)}
  else if(n.nodeType===1)wrap(n)})};
 ht.querySelectorAll('.ln>span').forEach(wrap);
 const kinds=['a1','a2','a3'];let pokes=0;
 const poke=w=>{if(w.dataset.busy)return;w.dataset.busy=1;const k=kinds[Math.floor(Math.random()*3)];w.classList.add(k);
  w.addEventListener('animationend',()=>{w.classList.remove(k);delete w.dataset.busy},{once:true})};
 ht.addEventListener('click',e=>{const w=e.target.closest('.pw');if(!w)return;poke(w);pokes++;
  if(pokes===5)toast('Five taps on a headline. That’s better engagement than most landing pages get.');
  if(pokes===12)toast('Okay, you really like these words. So does Google.')});
 if(matchMedia('(hover:hover)').matches)ht.addEventListener('pointerover',e=>{const w=e.target.closest('.pw');if(w)poke(w)});
}

/* result cards flip to show how */
$$('.card[role=button]').forEach(c=>{
 const flip=e=>{if(e.target.closest('a'))return;const o=c.classList.toggle('flipped');c.setAttribute('aria-pressed',o)};
 c.addEventListener('click',flip);c.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();flip(e)}});
});

/* footer wordmark: letters wave in, and hop when touched */
$$('.foot .mark').forEach(m=>{let i=0;
 const split=node=>{[...node.childNodes].forEach(n=>{if(n.nodeType===3){const fr=document.createDocumentFragment();[...n.textContent].forEach(ch=>{const s=document.createElement('span');s.className='lt';s.style.setProperty('--i',i++);s.textContent=ch;fr.appendChild(s)});n.replaceWith(fr)}else if(n.nodeType===1)split(n)})};
 split(m);
 const hop=l=>{if(!l||reduce)return;l.classList.remove('hop');void l.offsetWidth;l.classList.add('hop')};
 m.addEventListener('click',e=>hop(e.target.closest('.lt')));
 if(matchMedia('(hover:hover)').matches)m.addEventListener('pointerover',e=>hop(e.target.closest('.lt')));
});

/* logo on the home page: a small joke instead of reloading */
const brand=$('.nav .brand');
if(brand&&/(^|\/)(index\.html)?$/.test(location.pathname)){
 const jokes=['You’re already home. Google would call that a self-referencing canonical.','Already here. Like a page that’s properly indexed.','Okay, you found the secret. There’s no secret. Just SEO.'];let j=0;
 brand.addEventListener('click',e=>{e.preventDefault();if(scrollY>40){scrollTo({top:0,behavior:reduce?'auto':'smooth'});return}brand.classList.remove('wig');void brand.offsetWidth;brand.classList.add('wig');toast(jokes[j++%jokes.length])});
}

/* thin reading line at the top */
const pr=$('#prog');
if(pr){let t=0;const f=()=>{t=0;const h=document.documentElement.scrollHeight-innerHeight;pr.style.transform=`scaleX(${h>0?Math.min(1,scrollY/h).toFixed(4):0})`};
 addEventListener('scroll',()=>{if(!t)t=requestAnimationFrame(f)},{passive:true});addEventListener('resize',f);f()}
}
