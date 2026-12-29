/* SEOheal reply check: finds words in a clinic's Google review reply that give the reviewer away as a patient.
   Plain word patterns, no AI, no network. English, Hinglish and Hindi. */
(function(root){
"use strict";
const YOU="(?:you|your|u|ur|aap|aapka|aapki|aapke|aapko|apka|apki|apke|apko)";
const GAP="(?:(?!(?:kind|words?|feedback|reviews?|ratings?|concerns?|complaints?|comments?|suggestions?|support|numbers?|contact|details|time|appreciation|recommendation|message|experience|is|was|are|on|about|for|to|and|so|with|at|in|our|the|this|we|or|from|of|that|please|will|may|can|baat|baatein|shikayat|sujhaa?v|ke|ki|ka|ko|se|hamare|humare) )[a-z\\d-]+ ){0,3}";
const CARE="(?:opd|ipd|icu|slots?|(?:blood |urine )?samples?|refunds?|beds?|wards?|consent|stitches|dressings?|vaccin(?:e|ation)s?|treatments?|surger(?:y|ies)|operations?|procedures?|consultations?|appointments?|visits?|check ?ups?|follow ?ups?|admissions?|discharge|delivery|recover(?:y|ed|ing)?|diagnos(?:is|ed)|conditions?|symptoms?|pain|therapy|sessions?|sittings?|scans?|x ?rays?|mri|ct|ecg|tests?|results?|health (?:issue|problem|condition|has|improved)|ilaj|ilaaj|operation|tabiyat|takleef|dard|jaanch)";
/* kind, pattern, sure */
const P=[
 /* it says they came to you */
 ["visit","(?:thank(?:s| you)(?: so much| a lot)?|glad|happy|grateful|pleasure|dhanyavaad|dhanyawad|shukriya)[^.!?]{0,40}?\\b(?:for |that you |to )?(?:visit(?:ing|ed)?|cho(?:osing|se)|trust(?:ing|ed)?|coming|consult(?:ing|ed)?|treat(?:ing)? you|serv(?:e|ing) you|having you|car(?:e|ing) for you)(?: (?:us|to us|our [a-z]+(?: [a-z]+)?|with us|at our [a-z]+))?"],
 ["visit","\\b(?:your|ur) "+GAP+CARE+"\\b"],
 ["visit","\\b(?:when|since|after|before|while) you (?:came|come|visited|were|got|had|left|arrived|walked|called)[a-z ]{0,24}"],
 ["visit","\\byou (?:asked (?:for|us)|wanted|demanded|requested|insisted|visited|came|were (?:admitted|treated|seen|examined|discharged|under|given|told|advised|prescribed|attended)|had (?:come|visited|booked|an? )|booked|missed|refused|cancelled|consulted|are (?:our|recovering|feeling|doing|now|cured))[a-z ]{0,20}"],
 ["visit","\\b(?:we|our (?:team|doctors?|staff|nurses?)|dr\\.? ?[a-z]+|doctor) (?:have |had |has )?(?:treated|examined|operated|admitted|saw|seen|attended|diagnosed|discharged|advised|prescribed|explained to|counselled|informed|helped|cured|performed)(?: on)? ?(?:you|your|him|her|them)?\\b"],
 ["visit","\\b(?:as |being )?(?:our|a|my|valued|regular|old|long ?time) (?:valued |regular |dear )?patients?\\b(?= (?:like you|since|of ours|for|with us))|\\bpatients? like you\\b|\\bas our patient\\b|\\bdear patient\\b|\\bour valued patient\\b"],
 ["visit","\\b(?:see|seeing) you (?:again|soon|on|for|at|next)[a-z ]{0,16}|\\bget well soon\\b|\\bspeedy recovery\\b|\\bwish(?:ing)? you (?:a )?(?:speedy|quick|better|smooth|full|fast)[a-z ]{0,16}"],
 ["visit","\\b(?:aap|ap)(?: log)?(?: jab)? (?:aaye|aye|aaya|ayi|aayi|aae)(?: the| thi| hue)?\\b|\\b(?:hamare|humare|hamari) (?:yahan|yaha|clinic|hospital) (?:aane|aaye|aye|ilaj)[a-z ]{0,16}|\\b(?:aapka|apka|aapki|apki|aapke|apke) "+GAP+"(?:opd|ipd|icu|scan|sample|refund|checking|ilaj|ilaaj|operation|surgery|treatment|checkup|check up|test|report|appointment|tabiyat|dard|takleef|visit)[a-z]*\\b|\\bjaldi (?:theek|thik) ho\\b"],
 ["visit","आप(?: जब)? (?:आए|आये|आई|आयी)(?: थे| थी)?|हमारे यहाँ? (?:आने|आए)|(?:आपका|आपकी|आपके) (?:(?!शिकायत|सुझाव|बात|रिव्यू|समीक्षा|शब्द|विचार|के |की |का |को |लिए)[^\\s।.!?]+ ){0,2}(?:ओपीडी|विज़िट|विजिट|मुलाकात|एडमिशन|डिस्चार्ज|स्कैन|टेस्ट|बिल|इलाज|ऑपरेशन|सर्जरी|जांच|जाँच|तबीयत|तबियत|दर्द|रिपोर्ट|अपॉइंटमेंट|उपचार)|जल्दी ठीक|हमें चुनने|हमारे मरीज"],
 /* what they did while they were there, and other ways of saying "you came" */
 ["visit","\\byou (?:(?:last|first|never|also|then|even|just) )?(?:entered|arrived|walked in|sat|waited|left (?!us|this|a (?:review|comment|rating))|returned|shouted|screamed|yelled|argued|threatened|declined|agreed|chose|selected|found (?!us)|felt|enjoyed|signed|received|underwent|brought|complained|spoke|met|saw|requested|skipped|took (?!the time|time|a moment|a minute|out)|needed|suffered|recovered)(?: [a-z]+){0,3}"],
 ["visit","\\byou (?:were|got|became) (?:very |so |extremely |also )?(?:rude|angry|aggressive|abusive|upset|late|impatient|drunk|in pain|unwell|scared|nervous|anxious)(?: [a-z]+){0,3}"],
 ["visit","\\bthank(?:s| you)(?: so much)? for (?:arriving|stopping by|dropping (?:by|in)|being (?:a|such|so|our)|allowing us|letting us (?:treat|care|serve|help|be)|giving us (?:the|a) (?:chance|opportunity) to|your (?:visit|patience|prompt payment|payment|cooperation|continued trust|trust|loyalty|time with us))(?: [a-z]+){0,3}"],
 ["visit","\\b(?:look(?:ing)? forward to|can.?t wait to|hope to|love to) (?:see|seeing|serve|serving|treat|treating|welcom(?:e|ing)|car(?:e|ing) for|continu(?:e|ing)|support(?:ing)?|hav(?:e|ing)) (?:you|your|to)(?: [a-z]+){0,3}"],
 ["visit","\\b(?:love|loved|enjoy|enjoyed|appreciate|pleasure|privilege|joy|honou?r|treat|delighted|glad|happy|great|lovely|nice|wonderful)(?: (?:to|it's|it|was|is|of|that|we|could|when))* (?:treat(?:ing)?|serv(?:e|ing)|see(?:ing)?|meet(?:ing)?|hear from|help(?:ing)?|be able to help|have|car(?:e|ing) for|our)(?: [a-z]+){0,2} (?:you|patients?|customers?|clients?|kids|children|family|smile)\\b"],
 ["visit","\\b(?:glad|happy|happier|delighted|thrilled|pleased|overjoyed|honou?red|grateful|wonderful|great|heartwarming|rewarding|lovely|good|relieved|proud)(?: (?:to|that|it|is|know|hear|see|learn|read|knowing|hearing))* (?:you|your)(?:(?:'|\u2019)(?:re|ve|d))? (?!sh(?:are|ared|aring)|took|taking|wrote|writ|feedback|kind|review|words|liked|rated|gave|reached|told|feel this|comment|suggestion|recommend)(?:[a-z'\u2019-]+)(?: [a-z'\u2019-]+){0,5}"],
 ["visit","\\b(?:glad|happy|pleased|able) (?:that )?(?:we|i|our [a-z]+|dr\\.? ?[a-z]+)?(?: (?:was|were|am|are|have|had|been|could|can))* ?(?:able to |to )?(?:be of (?:assistance|help|service)|assisted|helped|guided?|satisfy|supported|support you|served)(?: (?:to )?you)?\\b"],
 ["visit","\\b(?:appreciate|thank|thankful for|grateful for) you (?:for )?(?:selecting|choosing|picking|coming|visiting|trusting|travell?ing)(?: [a-z]+){0,4}|\\b(?:thanks?(?: you)? for|appreciate|value|grateful for) your (?:visits?|patience|trust|loyalty|faith|confidence|continued|cooperation)(?: [a-z]+){0,3}|\\byour (?:trust|patience|faith|confidence|loyalty|comfort)\\b|\\byour (?:(?:new|beautiful|brighter|confident) )?(?:smile|teeth|tooth|gums?|transformation|makeover|jaw|bite)\\b"],
 ["visit","\\b(?:see|meet|serve|serving|seeing|welcome|treat|help) (?:you )?(?:again|soon|in (?:a|two|three|six|\\d+) (?:days?|weeks?|months?))\\b|\\b(?:you were|you are|you're|being) (?:a|such a|an) (?:[a-z]+ ){0,2}patient\\b|\\b(?:tak(?:e|ing) (?:[a-z]+ )?care of|took (?:[a-z]+ )?care of|working with|to work with|care for|provid(?:e|ed|ing)|gave|giving|offered|cared for|attended to|helped|operated on) (?:you|your)(?: [a-z]+){0,4}|\\bhave you as (?:a|our)(?: [a-z]+){1,2}|\\byour (?:doctor|surgeon|therapist|dentist|physician|consultant|nurse|physio(?:therapist)?)\\b"],
 ["visit","\\b(?:care|support|service|services|treatment|help|attention) you (?:experienced|received|got|had)\\b|\\bour (?:first.?time|new|returning|repeat|loyal|happy|lovely) (?:customers?|patients?|clients?)\\b|\\b(?:appointments?|patients?|cases?) like yours?\\b|\\byour (?:patient|treatment|hospital|clinic|dental|surgical) (?:experience|journey|stay)\\b|\\byour (?:stay|smile|procedure|selection of|decision to)\\b|\\b(?:select|pick)ing (?:us|our)\\b|\\byour (?:health|healing|recovery|wellness) journey\\b"],
 ["visit","\\b(?:he|she|they|this (?:patient|person|lady|gentleman|man|woman)) (?:(?:last|first|never|also|even|just|had|has|have) )?(?:came|visited|was (?:given|admitted|treated|seen|examined|told|advised|prescribed|discharged|under|operated|rude)|refused|missed|cancelled|booked|walked|left|underwent|did ?n.t (?:pay|come|follow|show))(?: [a-z]+){0,3}|\\b(?:this|that|the said|your) (?:[a-z]+ )?patient\\b"],
 /* records and money */
 ["record","\\b(?:your|the|his|her|as per|per|checked) (?:[a-z]+ )?(?:records?|files?|case ?sheets?|reports?|history|bills?|billing|invoices?|payments?|dues|insurance|claims?|cctv|register)\\b|\\b(?:in |per |checked )?our (?:records?|files?|case ?sheets?|cctv|register)\\b|\\b(?:the|your) discharge(?: summary| papers| card)?\\b|\\byou (?:did ?n.?t|did not|have ?n.?t|never) (?:pay|paid|clear|submit)[a-z ]{0,16}|\\b(?:unpaid|pending) (?:bill|amount|dues)\\b|\\b(?:bill|payment|paisa|paise) (?:nahi|nhi|baki|baaki)[a-z ]{0,12}|बिल|भुगतान|रिकॉर्ड"],
 ["record","\\b(?:as (?:discussed|explained|told|informed|agreed)|we (?:spoke|talked|called)(?: to| with)? you)(?: [a-z]+){0,5}"],
 /* family */
 ["family","(?<!you and )\\b(?:your|ur|aapki|apki|aapke|apke|aapka|apka) (?:mother|mom|mummy|maa|father|dad|papa|wife|husband|son|daughter|baby|child|kid|brother|sister|parents?|grand(?:mother|father|ma|pa|son|daughter|parents?)|nephew|niece|family|families|kids|children|loved ones?|partner|in.?laws?|uncle|aunt|bacch[aeio]|beti|beta|patni|pati|mataji|pitaji)\\b|(?:आपकी|आपके|आपका) (?:माता|मां|माँ|पिता|पत्नी|पति|बेटी|बेटे|बेटा|बच्चे|बच्ची|बच्चा)"],
 /* dates */
 ["date","\\bon (?:the )?\\d{1,2}(?:st|nd|rd|th)?(?: of)? ?(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*(?: \\d{2,4})?\\b|\\b(?:on|dated) \\d{1,2}[\\/.-]\\d{1,2}(?:[\\/.-]\\d{2,4})?\\b|\\b(?:on|last|this|next) (?:monday|tuesday|wednesday|thursday|friday|saturday|sunday|week|month)\\b|\\byesterday\\b|\\bthat (?:day|night|evening|morning)\\b"],
 /* saying they never came */
 ["deny","\\b(?:could ?n.t|could not|unable to|did ?n.t|did not|cannot|can.?t) (?:find|locate|trace|see)[^.!?]*|\\b(?:no|any|not have any|don.t have any) (?:such )?records?[^.!?]*|\\bnever (?:visited|came|been)[a-z ]{0,20}|\\b(?:not|never been) (?:our|a) patient\\b"],
 /* arguing */
 ["argue","\\b(?:fake|false|baseless|lies|lying|liar|jhooth?|jhut|galat|defam(?:e|ing|ation|atory)|legal action|police|court|sue|blackmail(?:ing)?|extort[a-z]*|misbehav(?:ed|ing|iour)|rude|abus(?:ed|ive|ing)|shame on|your fault|worst (?:ever )?(?:patient|experience))\\b|झूठ|फर्जी|गलत|कानूनी"],
 /* adverts */
 ["ad","\\b(?:best|no\\.? ?1|number one|top|leading|most trusted) (?:[a-z]+ ){0,3}(?:hospital|clinic|doctor|surgeon|dentist|centre|center|specialist|treatment|[a-z]+ologist)s?(?: in [a-z]+(?: [a-z]+)?)?\\b|\\b(?:discount|offer|% off|free (?:checkup|consultation))\\b"]
];
/* health words. Red when the line also speaks to the reviewer. */
const MED=["root canal","rct","implants?","braces","aligners?","cleaning","filling","extraction","crown","surger(?:y|ies)","operation","angioplasty","bypass","stent","dialysis","laser","lasik","cataract","knee replacement","hip replacement","replacement","ivf","iui","c ?section","normal delivery","delivery","pregnan(?:t|cy)","abortion","mtp","infertility","pcos","pcod","periods?","diabetes","diabetic","sugar(?: level)?","bp","blood pressure","cholesterol","thyroid","cancer","tumou?r","chemo[a-z]*","hiv","std","piles","fissure","fistula","hernia","kidney","stones?","varicose","veins?","dvt","stroke","heart","chest pain","knee","back pain","slip disc","spine","fracture","arthritis","migraine","tooth","teeth","molars?","cavit(?:y|ies)","gum disease","whitening","veneers?","dentures?","scoliosis","radiographs?","fever","dengue","malaria","typhoid","infection","allergy","asthma","skin","acne","hair ?(?:fall|transplant)","prp","botox","fillers?","depression","anxiety","therapy","addiction","biopsy","mri","ct scan","x ?ray","ecg","echo","ultrasound","blood test","endoscopy","medicines?","tablets?","injections?","dose","antibiotics?","bukhar","sujan","pathri","bawaseer","दवा","दवाई","बुखार","सर्जरी","ऑपरेशन","डिलीवरी","पथरी","शुगर","घुटन","गर्भ","[a-z]{2,}(?:itis|osis|emia|oma|pathy|ectomy|plasty|oscopy|uxism)"];
const WHY={
 visit:["Says they came to you","Anyone reading now knows this person was your patient."],
 med:["Names a health problem or treatment","This is the part that hurts most. Even if they wrote it first, you can't repeat it."],
 record:["Talks about their file or bill","Reports, payments and insurance are between you and them."],
 family:["Points to a family member","Now two people are exposed."],
 date:["Gives a day","A day plus a name is enough to work out who it was."],
 name:["Uses their name","Their name sits above the review already. In your reply it ties them to you."],
 argue:["Argues in public","The next patient reads this before calling you. Sort it out on the phone."],
 deny:["Says they never came","If you're wrong, it looks careless. If it's a fake review, report it to Google and don't discuss who came in."],
 ad:["Reads like an advert","Keywords in a reply look odd, and doctors in India can't claim to be the best without proof."]
};
const talk=s=>s.replace(/\b(?:your|you) (?:[a-z\d-]+ ){0,3}(?:reviews?|feedback|words|ratings?|comments?|stars?|recommendation|appreciation)\b/gi,"");
const RED={visit:1,med:1,record:1,family:1,date:1,name:1};
const esc=s=>s.replace(/[.*+?^${}()|[\]\\]/g,"\\$&");
const bound=p=>new RegExp(p,"giu");
const RX=P.map(([k,p])=>[k,bound(p)]);
const MRX=new RegExp("(?<![\\p{L}\\p{M}])(?:"+MED.join("|")+")(?![\\p{L}])","giu");
const YRX=new RegExp("(?<![\\p{L}])(?:"+YOU+"|dear|ji|mr|mrs|ms|आप[\\p{L}\\p{M}]*|him|her|she|he)(?![\\p{L}])","iu");
const PAST=/\b(?:healed|went well|recover(?:ed|ing)|glad|happy to hear|sorry|successful|painless|performed|identified|diagnosed|examination|exam|procedure went)\b/i;
/* words that look risky but are the safe way to say it */
const SAFE=[/can(?:no|')?t (?:discuss|share|talk about|confirm)[^.!?]*/giu,/(?:who|whether) (?:has|have|anyone)[^.!?]*/giu,/privacy[^.!?]*/giu,/get well[^.!?]{0,0}$/giu];
function check(text,opt){
 opt=opt||{};let hits=[];const t=String(text);
 const safe=[];for(const r of SAFE.slice(0,3))for(const m of t.matchAll(r))safe.push([m.index,m.index+m[0].length]);
 const add=(k,i,w)=>{if(/[a-z]$/i.test(w)&&/[a-z]/i.test(t[i+w.length]||""))w=w.replace(/ [a-z]*$/i,"");let z;while(w!==(z=w.replace(/ (?:for|the|a|an|to|and|of|our|at|in|on|with|so|but|that|is|was|aur|ke|ka|ki|se)$/i,"").trimEnd()))w=z;const lead=w.length-w.trimStart().length;i+=lead;w=w.trim();if(!w||safe.some(s=>i>=s[0]&&i<s[1]))return;hits.push({k,i,e:i+w.length,w,red:!!RED[k]})};
 for(const [k,r] of RX)for(const m of t.matchAll(r))add(k,m.index,m[0]);
 for(const m of t.matchAll(MRX)){const a=Math.max(t.lastIndexOf(".",m.index),t.lastIndexOf("!",m.index),t.lastIndexOf("?",m.index),t.lastIndexOf("\n",m.index),t.lastIndexOf("।",m.index))+1;let b=t.slice(m.index).search(/[.!?\n।]/);b=b<0?t.length:m.index+b;const n=hits.length;add("med",m.index,m[0]);if(hits.length>n)hits[n].red=YRX.test(talk(t.slice(a,b)))||PAST.test(t.slice(a,b))}
 for(const nm of String(opt.name||"").split(/[\s,]+/).filter(x=>x.length>2))for(const m of t.matchAll(new RegExp("(?<![\\p{L}])"+esc(nm)+"(?![\\p{L}])","giu")))add("name",m.index,m[0]);
 for(const h of hits)if(h.k==="date"){const a=Math.max(t.lastIndexOf(".",h.i),t.lastIndexOf("!",h.i),t.lastIndexOf("\n",h.i))+1;let b=t.slice(h.i).search(/[.!?\n]/);b=b<0?t.length:h.i+b;if(!YRX.test(t.slice(a,b)))h.drop=1}
 hits=hits.filter(h=>!h.drop);
 /* merge overlaps: keep the earliest start, prefer the health word when it is inside a longer match */
 const pr={med:0,name:1,family:2,record:3,date:4,visit:5,deny:-1,argue:6,ad:7};
 hits.sort((a,b)=>a.i-b.i||b.e-a.e);const out=[];
 for(const h of hits){const l=out[out.length-1];if(l&&h.i<l.e){if(h.e>l.e)l.e=h.e;l.w=t.slice(l.i,l.e);l.red=l.all.includes("deny")?false:(l.red||h.red);if(!l.all.includes(h.k))l.all.push(h.k)}else out.push({...h,all:[h.k]})}
 out.forEach(o=>{o.all.sort((a,b)=>pr[a]-pr[b]);o.k=o.all[0]});
 return {hits:out,red:out.filter(h=>h.red).length,amber:out.filter(h=>!h.red).length};
}
const api={check,WHY};
if(typeof module!=="undefined"&&module.exports)module.exports=api;else root.ReplyCheck=api;
})(typeof self!=="undefined"?self:this);
