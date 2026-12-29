/* SEOheal reply check: draws the result. Nothing is sent anywhere. */
{
const $=s=>document.querySelector(s),R=window.ReplyCheck;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
/* made-up replies, not from any clinic */
const EG={
 nice:"Dear Rahul ji, thank you for choosing City Clinic for your root canal. We are so happy the pain is gone! See you next Friday for the crown.",
 angry:"This is false. We checked your file and you were given the correct report on 12 March. You did not pay the full bill and your wife was rude to our staff.",
 hin:"हमें चुनने के लिए धन्यवाद। आपकी सर्जरी अच्छी रही और आपकी माँ का भी हमने पूरा ध्यान रखा। जल्दी ठीक हो जाइए।",
 hing:"Aap jab aaye the tab aapki sugar bahut high thi. Aapka ilaj hamare yahan accha hua. Dhanyavaad!"
};
const SAY={
 en:{happy:"Thank you for taking the time to write this. It made the whole team's day.",
  sad:"Thank you for telling us. We take every complaint seriously. We can't talk about anything personal here, so please contact our front desk{c} and ask for the manager.",
  odd:"We take every review seriously. For privacy, we never say here who has or hasn't come to us. Please contact our front desk{c} so we can look into this."},
 hi:{happy:"इतना समय निकालकर लिखने के लिए धन्यवाद। पढ़कर पूरी टीम को अच्छा लगा।",
  sad:"हमें बताने के लिए धन्यवाद। हम हर शिकायत को गंभीरता से लेते हैं। यहाँ निजी बातें नहीं कर सकते, इसलिए कृपया हमारे फ्रंट डेस्क से संपर्क करें{c} और मैनेजर से बात करें।",
  odd:"हम हर रिव्यू को गंभीरता से लेते हैं। प्राइवेसी की वजह से हम यहाँ नहीं बताते कि कौन हमारे यहाँ आया है और कौन नहीं। कृपया हमारे फ्रंट डेस्क से संपर्क करें{c}, ताकि हम इसे देख सकें।"},
 hing:{happy:"Itna samay nikaal kar likhne ke liye dhanyavaad. Padhkar poori team ko accha laga.",
  sad:"Batane ke liye dhanyavaad. Hum har shikayat ko gambhirta se lete hain. Yahan personal baatein nahi kar sakte, isliye please hamare front desk se contact kijiye{c} aur manager se baat kijiye.",
  odd:"Hum har review ko gambhirta se lete hain. Privacy ki wajah se hum yahan nahi batate ki kaun hamare yahan aaya hai aur kaun nahi. Please hamare front desk se contact kijiye{c}, taaki hum ise dekh sakein."}
};
const box=$("#rcText"),con=$("#rcCon");let mood="happy",lang="en";
function guess(t){lang=/[\u0900-\u097f]/.test(t)?"hi":/\b(aap|aapka|aapki|hamare|humare|dhanyavaad|nahi|hai|tha|the tab|accha|ilaj|kijiye)\b/i.test(t)?"hing":"en";const r=R.check(t),k=r.hits.flatMap(h=>h.all);mood=k.includes("deny")?"odd":k.includes("argue")||k.includes("record")||/\b(?:sorry|apolog|complain|regret|inconvenience)/i.test(t)?"sad":"happy"}
const word=n=>["No","One","Two","Three","Four","Five","Six","Seven","Eight","Nine"][n]||String(n);
function run(first){
 const t=box.value;if(!t.trim()){$("#rcOut").hidden=true;return}
 $("#rcOut").hidden=false;const r=R.check(t);
 $("#rcBig").textContent=r.red?"Don't post this yet.":r.amber?"Read it once more.":"Nothing found.";
 $("#rcSub").textContent=r.red?`${word(r.red)} ${r.red===1?"part of it tells":"parts of it tell"} everyone this person was your patient.`:r.amber?"It doesn't clearly give a patient away, but one part could still hurt you.":"I couldn't find anything that gives a patient away. Read it once yourself, because I only know words, not the whole story.";
 let h="",p=0;for(const x of r.hits){h+=esc(t.slice(p,x.i))+`<mark class="${x.red?"":"am"}">${esc(t.slice(x.i,x.e))}</mark>`;p=x.e}$("#rcMark").innerHTML=h+esc(t.slice(p));
 const g={};for(const x of r.hits){const y=g[x.k]||(g[x.k]=[]);if(!y.some(w=>w.toLowerCase()===x.w.toLowerCase()))y.push(x.w)}
 $("#rcList").innerHTML=Object.keys(g).map(k=>`<li><b>${esc(R.WHY[k][0])}</b>${g[k].map(w=>`<q>${esc(w)}</q>`).join(", ")}<p>${esc(R.WHY[k][1])}</p></li>`).join("");$("#rcList").hidden=!r.hits.length;
 $("#rcSafeH").textContent=r.hits.length?"Post this instead":"Or copy this one";say();if(first&&innerWidth<1000)$("#rcOut").scrollIntoView({behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth",block:"start"});
}
function text(){const c=con.value.trim();const on={en:" on ",hi:": ",hing:": "}[lang];return SAY[lang][mood].replace("{c}",c?on+c:"")}
function say(){$("#rcSay").textContent=text();$("#rcSay").lang=lang==="hi"?"hi":"en";for(const b of document.querySelectorAll("[data-mood]"))b.setAttribute("aria-pressed",b.dataset.mood===mood);for(const b of document.querySelectorAll("[data-lang]"))b.setAttribute("aria-pressed",b.dataset.lang===lang);$("#rcConW").hidden=mood==="happy"}
document.addEventListener("click",e=>{const b=e.target.closest("[data-eg],[data-mood],[data-lang]");if(!b)return;const d=b.dataset;
 if(d.eg){box.value=EG[d.eg];guess(box.value);$("#rcTag").hidden=false;run(true)}else{if(d.mood)mood=d.mood;if(d.lang)lang=d.lang;say()}});
$("#rcGo").addEventListener("click",()=>{guess(box.value);if(!box.value.trim())box.focus();run(true)});
box.addEventListener("input",()=>{$("#rcTag").hidden=true;clearTimeout(box.t);box.t=setTimeout(()=>run(false),300)});
con.addEventListener("input",say);
$("#rcCopy").addEventListener("click",async e=>{const b=e.currentTarget;let ok=true;try{await navigator.clipboard.writeText(text())}catch(x){ok=false}b.textContent=ok?"Copied":"Press and hold the text to copy";setTimeout(()=>{b.textContent="Copy this reply"},1800)});
window.RC={get:()=>({t:box.value,c:con.value,m:mood,l:lang}),set:d=>{if(!d||typeof d.t!=="string")return;box.value=d.t;con.value=d.c||"";mood=d.m||"happy";lang=d.l||"en";$("#rcTag").hidden=box.value!==EG.nice;run(false)}};
box.value=EG.nice;run(false);
}
