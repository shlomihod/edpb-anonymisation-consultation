{
const D=JSON.parse(document.getElementById('data').textContent), S=D.subs, B=S.filter(s=>!s.fl);
const $=id=>document.getElementById(id);
const el=(t,a={},...k)=>{const e=document.createElement(t);for(const[n,v]of Object.entries(a)){if(n==='class')e.className=v;else if(n==='style')e.style.cssText=v;else if(n.startsWith('on'))e.addEventListener(n.slice(2),v);else if(v!==undefined&&v!==false)e.setAttribute(n,v===true?'':v)}for(const c of k.flat())if(c!=null)e.append(c.nodeType?c:document.createTextNode(c));return e};
const NS='http://www.w3.org/2000/svg';
const sv=(t,a={},txt)=>{const e=document.createElementNS(NS,t);for(const[n,v]of Object.entries(a))e.setAttribute(n,v);if(txt!=null)e.textContent=txt;return e};
const cnt=(arr,f)=>{const m=new Map();for(const x of arr){const k=f(x);m.set(k,(m.get(k)||0)+1)}return[...m].sort((a,b)=>b[1]-a[1])};
const med=a=>{const s=[...a].sort((x,y)=>x-y),n=s.length;return n?(n%2?s[(n-1)/2]:(s[n/2-1]+s[n/2])/2):0};
const fmt=n=>Math.round(n).toLocaleString('en-GB');
const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
const DIR={'-2':['Much looser','--m2'],'-1':['Somewhat looser','--m1'],'0':['Neither way','--z'],'1':['Somewhat tighter','--p1'],'2':['Much tighter','--p2']};
const dc=d=>`var(${DIR[d][1]})`;
const OT=['Industry association','Individual','Company','Academic / research','Law firm / consultancy','Public body','Professional body','Civil society / consumer'];
const IS={examples:'More or different examples',perspective:'Whose perspective counts, SRB',reassess:'Reassessment over time',process:'Legal basis, transparency, records',criteria:'The three criteria, record isolation, linkage',safeguards:'Contracts and other safeguards',adversaries:'Who counts as an attacker',threshold:'What “insignificant” means',practical:'Burden, SMEs, templates, standards',inference:'The No Inference criterion',processor:'Processors take the controller’s view',ai:'AI models, LLMs, agents',simplified:'Simplified against contextual approach',onward:'Onward transfer, chains of means',pets:'Privacy-enhancing technologies',mixed:'Mixed datasets, all individuals',otherlaws:'Fit with other EU and foreign law',singling:'Singling out, online identifiers',research:'Research and health data',synthetic:'Synthetic data',unstructured:'Text, images, location, genomes',pseudonym:'Boundary with pseudonymisation',aggregate:'Aggregates and statistics',omnibus:'Digital Omnibus',relates:'When data “relates to” a person',legacy:'Older assessments and datasets',reident_ban:'Banning re-identification'};
const PO={loosen:['Loosen','--m2'],clarify:['Clarify','--z'],endorse:['Endorse','--p1'],tighten:['Tighten','--p2']};
const CT=c=>({'Czech Republic':'Czechia'})[c]||c;

/* the page owner's reply: set MINE to 0 to remove every mark */
const MINE=1734,me=S.find(s=>s.id===MINE);
const starD=(x,y,r)=>{let d='';for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,q=i%2?r*.45:r;d+=(i?'L':'M')+(x+q*Math.cos(a)).toFixed(2)+','+(y+q*Math.sin(a)).toFixed(2)}return d+'Z'};
const star=()=>{const s=sv('svg',{viewBox:'0 0 16 16',class:'star',role:'img','aria-label':'My reply'});s.append(sv('path',{d:starD(8,8.4,7)}));return s};
const ringAt=(x,y,r)=>{const g=sv('g',{style:'pointer-events:none'});g.append(sv('circle',{cx:x,cy:y,r:r+2.2,fill:'none',stroke:'var(--ink)','stroke-width':5}),sv('circle',{cx:x,cy:y,r:r+2.2,fill:'none',stroke:'var(--mine)','stroke-width':2.8}));return g};
const ringKey=()=>{const s=sv('svg',{viewBox:'0 0 18 18',style:'width:18px;height:18px;flex:none'});s.append(sv('circle',{cx:9,cy:9,r:4.5,fill:'var(--mute)'}),ringAt(9,9,4));return s};
/* tooltip */
const tip=$('tip');
const showTip=(e,lines)=>{tip.replaceChildren(...lines.map((l,i)=>i?el('span',{style:'display:block'},l):el('b',{},l)));tip.style.opacity=1;const r=e.currentTarget?.getBoundingClientRect?.();const x=e.clientX??(r?r.x+r.width/2:0),y=e.clientY??(r?r.y:0);const w=tip.offsetWidth,h=tip.offsetHeight;tip.style.left=Math.max(8,Math.min(innerWidth-w-8,x+14))+'px';tip.style.top=(y+18+h>innerHeight?Math.max(8,y-h-14):y+18)+'px'};
const hideTip=()=>{tip.style.opacity=0};
const hover=(n,f)=>{n.addEventListener('pointermove',e=>showTip(e,f()));n.addEventListener('pointerleave',hideTip);n.addEventListener('focus',e=>{const r=n.getBoundingClientRect();showTip({clientX:r.x+r.width/2,clientY:r.y+r.height},f())});n.addEventListener('blur',hideTip)};
addEventListener('scroll',hideTip,{passive:true});
const subTip=s=>[(s===me?'★ My reply: ':'')+s.org,`${s.ot}, ${CT(s.c)}`,`${DIR[s.d][0]}; ${fmt(s.w)} words`,s.sum];

/* detail dialog */
const dlg=$('dlg');
const open=s=>{hideTip();const b=$('dbody');
 const row=(k,v)=>[el('dt',{},k),el('dd',{},v)];
 b.replaceChildren(...[el('h2',{},s.org,s===me?star():null),el('p',{style:'color:var(--mute);margin-top:6px'},s.title),
 el('dl',{},row('Submitted by',s.by==='-'?'Name not given':s.by),row('Box ticked',s.t),row('Read as',`${s.ot}; ${s.s}`),row('Country',CT(s.c)),row('Filed',new Date(s.dt+':00Z').toLocaleString('en-GB',{timeZone:'UTC',day:'numeric',month:'long',year:'numeric',hour:'2-digit',minute:'2-digit'})),row('Length',`${fmt(s.w)} words, ${s.p} page${s.p>1?'s':''}`),row('Format',s.kind),
  row('Direction',el('span',{style:'display:inline-flex;gap:8px;align-items:center'},el('i',{class:'sw',style:`background:${dc(s.d)}`}),s.fl?'Not counted':DIR[s.d][0])),row('Tone',s.rec[0].toUpperCase()+s.rec.slice(1)),row('Coding confidence',s.cf[0].toUpperCase()+s.cf.slice(1)),s.cl!=null?row('Text group',D.clusters[s.cl].name):[]),
 s.note?el('p',{class:'note'},s.note):null,
 el('p',{class:'note'},'Summary, requests and labels were written by Claude Opus 5.5 and may contain mistakes.'),el('h3',{},'Summary'),el('p',{style:'margin-top:4px'},s.sum),el('h3',{},'Main requests'),el('ul',{},s.asks.map(a=>el('li',{},a))),el('blockquote',{},'“'+s.q+'”'),
 el('h3',{},'Topics raised'),el('div',{class:'pills'},Object.entries(s.iss).sort((a,b)=>Object.keys(PO).indexOf(a[1])-Object.keys(PO).indexOf(b[1])).map(([i,p])=>el('span',{},el('i',{class:'sw sq',style:`background:var(${PO[p][1]})`}),`${IS[i]}: ${PO[p][0].toLowerCase()}`))),
 s.par.length?[el('h3',{},'Paragraphs cited'),el('p',{style:'margin-top:4px;font-size:15px'},s.par.join(', '))]:null,
 el('p',{style:'margin-top:22px'},el('a',{href:s.url,target:'_blank',rel:'noopener'},'Read the full submission (PDF, EDPB site)'))].flat().filter(Boolean));
 if(!dlg.open)dlg.showModal();dlg.scrollTop=0};
$('dx').addEventListener('click',()=>dlg.close());dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close()});

/* legends */
if(me)$('mineline').append(star(),'My reply: ',el('button',{type:'button',onclick:()=>open(me)},`submission ${MINE}, ${me.org}`),' (joint response)');else $('mineline').remove();
for(const id of['dirleg','dirleg2'])$(id).append(...[-2,-1,0,1,2].map(k=>DIR[k]).map(([n,v])=>el('span',{},el('i',{class:'sw',style:`background:var(${v})`}),n)),...(me?[el('span',{},ringKey(),'My reply')]:[]));
const onSize=(n,f)=>{let w=0;const ro=new ResizeObserver(()=>{const c=n.clientWidth;if(Math.abs(c-w)>2){w=c;f()}});ro.observe(n)};

/* roving keyboard focus for dots */
const rove=(svg,getDots)=>{let i=-1;svg.setAttribute('tabindex','0');svg.setAttribute('role','group');
 svg.addEventListener('keydown',e=>{const d=getDots();if(!d.length)return;if(['ArrowRight','ArrowDown'].includes(e.key))i=(i+1)%d.length;else if(['ArrowLeft','ArrowUp'].includes(e.key))i=(i-1+d.length)%d.length;else if((e.key==='Enter'||e.key===' ')&&i>=0){e.preventDefault();open(d[i].s);return}else return;e.preventDefault();const r=d[i].n.getBoundingClientRect();showTip({clientX:r.x+r.width/2,clientY:r.y+r.height},subTip(d[i].s));d.forEach((q,j)=>q.n.setAttribute('stroke',j===i?'var(--ink)':q.st))});svg.addEventListener('blur',()=>{hideTip();getDots().forEach(q=>q.n.setAttribute('stroke',q.st))})};
const ring=d=>d===-1?'var(--m2)':d===1?'var(--p2)':'none';

/* 1 unit chart */
const topC=cnt(B,s=>s.c).slice(0,9).map(x=>x[0]);
const lenBand=w=>w<1000?'Under 1,000 words':w<2000?'1,000 to 1,999':w<3500?'2,000 to 3,499':w<5000?'3,500 to 4,999':'5,000 and more';
const sectN=new Map(cnt(B,s=>s.s)),secN=s=>sectN.get(s)>=5?s.replace(/ \(PETs.*/,''):'Other sectors';
const GR={ot:['Stakeholder',s=>s.ot,OT],s:['Sector',s=>secN(s.s),null],c:['Country',s=>topC.includes(s.c)?CT(s.c):'Other countries',null],l:['Length',s=>lenBand(s.w),['Under 1,000 words','1,000 to 1,999','2,000 to 3,499','3,500 to 4,999','5,000 and more']],r:['Tone',s=>({welcoming:'Welcoming',mixed:'Mixed',critical:'Critical'})[s.rec],['Welcoming','Mixed','Critical']],cl:['Text group',s=>D.clusters[s.cl]?.name??'Not grouped',null],a:['All together',()=>'All distinct replies',null]};
let g='ot';
const usvg=sv('svg',{'aria-label':'Dots for each reply, from looser on the left to tighter on the right. Use arrow keys to step through, Enter to open.'}),uT=sv('g'),uD=sv('g');usvg.append(uT,uD);$('unit').append(usvg);
const dots=B.map(s=>{const n=sv('circle',{class:'dot',fill:dc(s.d),stroke:ring(s.d),'stroke-width':1.3});n.addEventListener('pointermove',e=>showTip(e,subTip(s)));n.addEventListener('pointerleave',hideTip);n.addEventListener('click',()=>open(s));uD.append(n);return{s,n,st:ring(s.d)}});
const uR=sv('g',{class:'dot',style:'pointer-events:none'});uD.append(uR);
const drawUnit=()=>{const W=$('unit').clientWidth;if(!W)return;const narrow=W<720,[,f,ord]=GR[g];
 const m=new Map();for(const d of dots){const k=f(d.s);(m.get(k)||m.set(k,[]).get(k)).push(d)}
 let keys=ord?ord.filter(k=>m.has(k)):[...m.keys()].sort((a,b)=>/^(Other|Not)/.test(a)-/^(Other|Not)/.test(b)||m.get(b).length-m.get(a).length);
 const lab=narrow?0:Math.min(270,W*.27),pad=narrow?26:40,av=W-lab-pad*2;
 const H=keys.length<3?(narrow?9:6):keys.length<6?(narrow?6:3):(narrow?4:2);let h=H,step;
 const ext=h=>{let L=0,R=0;for(const k of keys){const a=m.get(k),z=Math.ceil(a.filter(d=>d.s.d===0).length/h)/2;L=Math.max(L,z+Math.ceil(a.filter(d=>d.s.d<0).length/h));R=Math.max(R,z+Math.ceil(a.filter(d=>d.s.d>0).length/h))}return[L,R]};
 let[L,R]=ext(h);step=Math.min(narrow?13:17,av/(L+R+.6));while(step<9.5&&h<14){h++;[L,R]=ext(h);step=Math.min(narrow?13:17,av/(L+R+.6))}
 const r=step/2-1.1,x0=lab+pad+(av-(L+R+.6)*step)/2+(L+.3)*step,gap=step*.3,top=24;
 const rowH=h*step+(narrow?40:22);uT.replaceChildren();
 uT.append(sv('text',{x:x0-gap-4,y:13,'text-anchor':'end','font-size':14,style:'fill:var(--mute)'},'Looser'),sv('text',{x:x0+gap+4,y:13,'font-size':14,style:'fill:var(--mute)'},'Tighter'));
 keys.forEach((k,ri)=>{const a=m.get(k).sort((p,q)=>p.s.d-q.s.d||q.s.w-p.s.w),y=top+ri*rowH+(narrow?22:8),by=c=>a.filter(d=>c(d.s.d));
  const neg=by(d=>d<0).reverse(),zer=by(d=>d===0),pos=by(d=>d>0).sort((p,q)=>p.s.d-q.s.d),zc=Math.ceil(zer.length/h),zw=zc*step;
  const put=(d,x,row)=>{d.n.setAttribute('r',r.toFixed(2));d.n.style.transform=`translate(${x.toFixed(1)}px,${(y+row*step+step/2).toFixed(1)}px)`;d.i=ri*1000+x;if(d.s===me){uD.append(d.n);uR.replaceChildren(ringAt(0,0,r));uR.style.transform=d.n.style.transform;uD.append(uR)}};
  zer.forEach((d,i)=>put(d,x0-zw/2+Math.floor(i/h)*step+step/2,i%h));
  neg.forEach((d,i)=>put(d,x0-zw/2-gap-Math.floor(i/h)*step-step/2,i%h));
  pos.forEach((d,i)=>put(d,x0+zw/2+gap+Math.floor(i/h)*step+step/2,i%h));
  const ym=y+h*step/2+5;
  if(narrow){uT.append(sv('text',{x:0,y:y-7,'font-size':14,'font-weight':650},k),sv('text',{x:W,y:y-7,'font-size':14,'text-anchor':'end',style:'fill:var(--mute)'},a.length))}
  else{const t=sv('text',{x:0,y:ym,'font-size':15,'font-weight':600});const words=k.split(' ');let line='',lines=[];const maxc=Math.floor((lab-48)/7.9);for(const w of words){if((line+' '+w).trim().length>maxc&&line){lines.push(line);line=w}else line=(line+' '+w).trim()}lines.push(line);lines.slice(0,3).forEach((ln,i,arr)=>t.append(sv('tspan',{x:0,y:ym-(arr.length-1)*8.5+i*17},ln)));uT.append(t,sv('text',{x:lab-6,y:ym,'font-size':15,'text-anchor':'end',style:'fill:var(--mute)'},a.length))}
  if(neg.length)uT.append(sv('text',{x:x0-zw/2-gap-Math.ceil(neg.length/h)*step-7,y:ym,'font-size':14,'font-weight':650,'text-anchor':'end'},neg.length));
  if(pos.length)uT.append(sv('text',{x:x0+zw/2+gap+Math.ceil(pos.length/h)*step+7,y:ym,'font-size':14,'font-weight':650},pos.length));
  if(ri)uT.prepend(sv('line',{x1:0,x2:W,y1:y-(narrow?26:11),y2:y-(narrow?26:11),stroke:'var(--line)'}))});
 const HH=top+keys.length*rowH+4;usvg.setAttribute('viewBox',`0 0 ${W} ${HH}`);usvg.setAttribute('height',HH)};
for(const k in GR)$('groupby').append(el('button',{type:'button','aria-pressed':String(k===g),onclick:e=>{g=k;[...$('groupby').children].forEach(b=>b.setAttribute('aria-pressed',b===e.currentTarget));drawUnit()}},GR[k][0]));
onSize($('unit'),drawUnit);rove(usvg,()=>[...dots].sort((a,b)=>a.i-b.i));

/* bars */
const hb=(id,rows,o={})=>{const mx=o.max||Math.max(...rows.map(r=>r[1]));const n=typeof id==='string'?$(id):id;n.replaceChildren(...rows.map(([l,v,fn,tt,mk])=>{const k=[el('span',{},l,mk?star():null),el('span',{class:'tr'},el('span',{class:'f',style:`width:${v/mx*100}%`})),el('span',{class:'v'},v)];const x=fn?el('button',{type:'button',onclick:fn},k):el('div',{class:'r'},k);if(tt)hover(x,()=>tt);return x}))};
/* explorer state, shared by every chart that links to it */
const F={q:'',ot:'',s:'',c:'',d:'',i:'',p:'',cl:'',sort:'new'};let shown=30;
const go=o=>{Object.assign(F,{q:'',ot:'',s:'',c:'',d:'',i:'',p:'',cl:''},o);syncCtl();render();$('browse').scrollIntoView({behavior:reduce?'auto':'smooth'})};

/* who */
hb('types',OT.map(o=>[o,S.filter(s=>s.ot===o).length,()=>go({ot:o}),,me?.ot===o]).sort((a,b)=>b[1]-a[1]));
hb('sectors',cnt(S,s=>s.s).filter(r=>r[0]!=='Other').concat([['Other',S.filter(s=>s.s==='Other').length]]).map(([l,v])=>[l.replace(' (PETs, anonymisation, synthetic data)',''),v,()=>go({s:l}),,me?.s===l]));
{const cs=cnt(S,s=>s.c),half=Math.ceil(cs.length/2),mx=cs[0][1],a=el('div',{class:'hb'}),b=el('div',{class:'hb'});hb(a,cs.slice(0,half).map(([l,v])=>[CT(l),v,()=>go({c:l}),,me?.c===l]),{max:mx});hb(b,cs.slice(half).map(([l,v])=>[CT(l),v,()=>go({c:l}),,me?.c===l]),{max:mx});
 $('countries').append(a,b)}
/* maps */
const cN=new Map(cnt(S,s=>s.c));
const drawMap=(id,g,land,pts,k0,label)=>{const n=$(id),svg=sv('svg',{role:'img','aria-label':label});n.append(svg);onSize(n,()=>{const W=n.clientWidth,k=W/g.w,H=g.h*k,q=k0*Math.max(.62,Math.min(1.15,k));svg.replaceChildren();svg.setAttribute('viewBox',`0 0 ${W} ${H}`);svg.setAttribute('height',H);svg.style.overflow='hidden';
 const G=sv('g',{transform:`scale(${k})`});G.append(sv('path',{d:land,class:'land'}));if(g===D.geo.europe)for(const c in g.c)G.append(sv('path',{d:g.c[c].d,class:'inl'}));svg.append(G);
 for(const p of [...pts].sort((a,b)=>b.v-a.v)){const r=q*Math.sqrt(p.v),x=p.x*k,y=p.y*k,c=sv('circle',{cx:x,cy:y,r,class:'pt'});const show=()=>{const a=p.cs.flatMap(z=>S.filter(s=>s.c===z));return[`${p.n}: ${p.v} submission${p.v>1?'s':''}`,cnt(a,s=>s.ot).slice(0,4).map(([t,v])=>`${t} ${v}`).join(', ')]};c.addEventListener('pointermove',e=>showTip(e,show()));c.addEventListener('pointerleave',hideTip);c.addEventListener('click',()=>{hideTip();p.cs.length===1?go({c:p.cs[0]}):$('emap').scrollIntoView({behavior:reduce?'auto':'smooth',block:'center'})});svg.append(c);if(g===D.geo.europe&&me&&p.cs.includes(me.c))svg.append(sv('path',{d:starD(x+r*.78,y-r*.78,8),class:'starp',style:'pointer-events:none'}));if(r<12){const hit=sv('circle',{cx:x,cy:y,r:12,fill:'transparent',style:'cursor:pointer'});hit.addEventListener('pointermove',e=>showTip(e,show()));hit.addEventListener('pointerleave',hideTip);hit.addEventListener('click',()=>{hideTip();go({c:p.cs[0]})});svg.append(hit)}
  if(r>=(p.v>9?9.5:7.1)&&p.v>2){svg.append(sv('text',{x,y:y+4.6,'text-anchor':'middle','font-size':13,'font-weight':700,style:'fill:var(--bg);pointer-events:none'},p.v))}
  else if(W>=500||g!==D.geo.europe)svg.append(sv('text',{x:x+r+3,y:y+4.5,'font-size':13,'font-weight':650,style:'paint-order:stroke;stroke:var(--bg);stroke-width:3px;pointer-events:none'},p.v))}})};
{const E=D.geo.europe,Wd=D.geo.world;drawMap('emap',E,E.other,Object.entries(E.c).map(([c,p])=>({n:CT(c),cs:[c],v:cN.get(c),x:p.x,y:p.y})),5.2,'Map of Europe with a circle for each country, sized by number of submissions. The bars below give the same figures.');
 const ev=Wd.eu.reduce((a,c)=>a+cN.get(c),0);drawMap('wmap',Wd,Wd.land,[{n:`${Wd.eu.length} European countries`,cs:Wd.eu,v:ev,x:Wd.eux,y:Wd.euy},...Object.entries(Wd.c).filter(([c])=>!Wd.eu.includes(c)).map(([c,p])=>({n:CT(c),cs:[c],v:cN.get(c),x:p.x,y:p.y}))],3.6,'World map with one circle for the European countries together and one for each other country.')}
{const T=cnt(S,s=>s.t).map(x=>x[0]),t=$('recl');t.append(el('thead',{},el('tr',{},el('th',{},'Box ticked'),OT.map(o=>el('th',{style:'text-align:center'},o)))),el('tbody',{},T.map(k=>el('tr',{},el('th',{},k.replace(' (NGO)','')),OT.map(o=>{const n=S.filter(s=>s.t===k&&s.ot===o).length;return el('td',{class:n>=20?'h4':n>=8?'h3':n>=3?'h2':n?'h1':'',style:n?`background:var(--h${n>=20?4:n>=8?3:n>=3?2:1})`:''},n||'',me&&me.t===k&&me.ot===o?star():null)})))))}

/* length */
{const n=$('len'),svg=sv('svg');n.append(svg);let dd=[],mk=null;const draw=()=>{const W=n.clientWidth,nar=W<720,lab=nar?0:190,x0=lab+(nar?8:14),x1=W-14,lo=Math.log(150),hi=Math.log(20000),X=w=>x0+(Math.log(Math.max(150,Math.min(20000,w)))-lo)/(hi-lo)*(x1-x0),r=nar?3.6:4.6,rh=nar?92:78,top=26;svg.replaceChildren();dd=[];
 const H=top+OT.length*rh+6;svg.setAttribute('viewBox',`0 0 ${W} ${H}`);svg.setAttribute('height',H);
 for(const t of[200,500,1000,2000,5000,10000,20000]){if(nar&&[500,20000,200].includes(t)&&t!==200)continue;svg.append(sv('line',{x1:X(t),x2:X(t),y1:top-6,y2:H-4,stroke:'var(--line)'}),sv('text',{x:X(t),y:13,'font-size':13,'text-anchor':t===20000?'end':'middle',style:'fill:var(--mute)'},fmt(t)))}
 OT.map(o=>[o,B.filter(s=>s.ot===o)]).sort((a,b)=>med(b[1].map(s=>s.w))-med(a[1].map(s=>s.w))).forEach(([o,a],ri)=>{const cy=top+ri*rh+rh/2+(nar?10:0),pl=[];
  for(const s of[...a].sort((p,q)=>p.w-q.w)){const x=X(s.w);let off=0;for(let k=0;k<40;k++){const y=(k%2?1:-1)*Math.ceil(k/2)*(r*1.05);if(!pl.some(p=>(p.x-x)**2+(p.y-y)**2<(2*r+.8)**2)){off=y;break}}pl.push({x,y:off});const c=sv('circle',{cx:x,cy:cy+off,r,fill:'var(--bar)',stroke:'var(--bg)','stroke-width':1,class:'dot'});c.addEventListener('pointermove',e=>showTip(e,[s.org,`${fmt(s.w)} words, ${s.p} page${s.p>1?'s':''}`,s.ot+', '+CT(s.c)]));c.addEventListener('pointerleave',hideTip);c.addEventListener('click',()=>open(s));svg.append(c);dd.push({s,n:c,st:'var(--bg)'});if(s===me)mk={x,y:cy+off}}
  if(mk){svg.append(ringAt(mk.x,mk.y,r),sv('text',{x:mk.x,y:mk.y-r-9,'font-size':13,'font-weight':650,'text-anchor':'middle',style:'paint-order:stroke;stroke:var(--bg);stroke-width:4px;pointer-events:none'},'My reply'));mk=null}
  const m=med(a.map(s=>s.w));svg.append(sv('line',{x1:X(m),x2:X(m),y1:cy-27,y2:cy+27,stroke:'var(--m2)','stroke-width':2.5}),sv('text',{x:X(m)+5,y:cy-21,'font-size':13,'font-weight':650,style:'paint-order:stroke;stroke:var(--bg);stroke-width:4px'},'median '+fmt(m)));
  if(nar)svg.append(sv('text',{x:0,y:top+ri*rh+12,'font-size':14,'font-weight':650},o));else svg.append(sv('text',{x:0,y:cy+5,'font-size':15,'font-weight':600},o))})};
 svg.setAttribute('aria-label','Length of each reply in words by stakeholder, logarithmic scale. Arrow keys step through.');onSize(n,draw);rove(svg,()=>dd);
 const L=[...B].filter(s=>!/^Two-page note|^Cover letter/.test(s.note||'')).sort((a,b)=>b.w-a.w),tb=(id,a)=>$(id).append(el('table',{class:'tbl',style:'margin-top:8px'},el('tbody',{},a.map(s=>el('tr',{},el('td',{},el('a',{href:'#browse',onclick:e=>{e.preventDefault();open(s)}},s.org)),el('td',{class:'n'},fmt(s.w)+' words'))))));
 tb('longest',[...B].sort((a,b)=>b.w-a.w).slice(0,6));tb('shortest',[...B].sort((a,b)=>a.w-b.w).slice(0,6))}

/* topics */
$('itype').append(el('option',{value:''},'everyone'),...OT.map(o=>el('option',{value:o},o)));
const drawIss=()=>{const ty=$('itype').value,A=B.filter(s=>!ty||s.ot===ty),so=$('isort').value;
 let rows=Object.keys(IS).filter(i=>i!=='reident_ban').map(i=>{const c={loosen:0,clarify:0,endorse:0,tighten:0};for(const s of A)if(s.iss[i])c[s.iss[i]]++;const n=c.loosen+c.clarify+c.endorse+c.tighten;return{i,c,n}}).filter(r=>r.n);
 const key={n:r=>r.n,l:r=>r.c.loosen,t:r=>r.c.tighten+r.c.endorse,c:r=>r.c.clarify}[so];rows.sort((a,b)=>key(b)-key(a)||b.n-a.n);
 const L=Math.max(...rows.map(r=>r.c.loosen+r.c.clarify/2)),R=Math.max(...rows.map(r=>r.c.clarify/2+r.c.endorse+r.c.tighten)),T=L+R,w=$('issues').clientWidth;const trackW=w<600?w:w-17*16-52-28;
 $('issues').style.setProperty('--zero',L/T*100+'%');
 $('issues').replaceChildren(...rows.map(r=>{let x=L-r.c.loosen-r.c.clarify/2;const seg=Object.keys(PO).map(p=>{const v=r.c[p];if(!v)return null;const wpx=v/T*trackW;const b=el('button',{type:'button','aria-label':`${IS[r.i]}, ${PO[p][0]}: ${v} replies`,style:`left:${x/T*100}%;width:${v/T*100}%;background:var(${PO[p][1]});color:${p==='endorse'?'light-dark(#0b1b4d,#fff)':p==='loosen'?'light-dark(#fff,#0f1430)':p==='tighten'?'light-dark(#fff,#0f1430)':'light-dark(#fff,#0f1430)'}`,onclick:()=>go({i:r.i,p,ot:ty})},wpx>26?v:'');x+=v;hover(b,()=>[`${v} replies: ${PO[p][0].toLowerCase()}`,IS[r.i],`${Math.round(v/r.n*100)}% of those raising it`]);return b});
  let dm=null;if(me&&me.iss[r.i]&&(!ty||me.ot===ty)){let q=L-r.c.loosen-r.c.clarify/2;for(const p of Object.keys(PO)){if(p===me.iss[r.i]){dm=star();dm.setAttribute('class','star dm');dm.setAttribute('aria-label','My reply: '+PO[p][0].toLowerCase());dm.style.left=(q+r.c[p]/2)/T*100+'%';break}q+=r.c[p]}}
  return el('div',{class:'irow'},el('span',{class:'l'},IS[r.i]),el('div',{class:'tr'},seg,dm),el('span',{class:'v'},r.n))}))};
$('itype').addEventListener('change',drawIss);$('isort').addEventListener('change',drawIss);onSize($('issues'),drawIss);
{const order=Object.keys(IS).filter(i=>i!=='reident_ban').sort((a,b)=>B.filter(s=>s.iss[b]).length-B.filter(s=>s.iss[a]).length),t=$('iheat');t.append(el('thead',{},el('tr',{},el('th',{},'Topic'),OT.map(o=>el('th',{style:'text-align:center'},o,el('br'),el('span',{style:'font-weight:400;color:var(--mute)'},`n = ${B.filter(s=>s.ot===o).length}`))))),el('tbody',{},order.map(i=>el('tr',{},el('th',{},IS[i]),OT.map(o=>{const a=B.filter(s=>s.ot===o),p=Math.round(a.filter(s=>s.iss[i]).length/a.length*100),k=p>=80?4:p>=60?3:p>=40?2:p>=20?1:0;return el('td',{class:'h'+k,style:`background:var(--h${k})`},p+'%')})))))}

/* draft paragraphs */
const pc=Array.from({length:104},(_,p)=>B.filter(s=>s.par.includes(p)).length);
{const n=$('pchart'),svg=sv('svg',{role:'img','aria-label':'Number of replies citing each of the 103 paragraphs'});n.append(svg);const top8=[15,21,30,35,41,89];
 onSize(n,()=>{const W=n.clientWidth,H=W>=860?342:W>=600?282:252,pb=W>=860?108:46,pt=24,bw=W/103,mx=Math.max(...pc);svg.replaceChildren();svg.setAttribute('viewBox',`0 0 ${W} ${H}`);svg.setAttribute('height',H);
 D.secs.forEach(([num,nm,a,b],i)=>{const x=(a-1)*bw,w=(b-a+1)*bw;if(i%2===0)svg.append(sv('rect',{x,y:pt-14,width:w,height:H-pb-pt+14,fill:'var(--soft)'}));
  const lines=[];const maxc=Math.floor(w/7.2);if(W>=860){let line='';for(const wd of nm.split(' ')){if((line+' '+wd).trim().length>maxc&&line){lines.push(line);line=wd}else line=(line+' '+wd).trim()}lines.push(line)}
  const bad=lines.some(l=>l.length>maxc)||lines.length>4;svg.append(sv('text',{x:x+3,y:H-pb+29,'font-size':13,'font-weight':650},w>24?(W>=860?'§'+num:num):''));if(!bad)lines.forEach((l,j)=>svg.append(sv('text',{x:x+3,y:H-pb+45+j*15,'font-size':13,style:'fill:var(--mute)'},l)))});
 for(const t of[20,40,60]){const y=H-pb-(H-pb-pt)*t/mx;svg.append(sv('line',{x1:0,x2:W,y1:y,y2:y,stroke:'var(--line)'}),sv('text',{x:W,y:y-4,'font-size':13,'text-anchor':'end',style:'fill:var(--mute)'},t))}
 for(let p=1;p<=103;p++){const h=(H-pb-pt)*pc[p]/mx,x=(p-1)*bw;const bar=sv('rect',{x:x+bw*.12,y:H-pb-h,width:Math.max(1.5,bw*.76),height:h,fill:'var(--bar)',rx:Math.min(2,bw*.2)});svg.append(bar);if(me&&me.par.includes(p))svg.append(sv('rect',{x:x+bw*.12,y:H-pb+5,width:Math.max(1.6,bw*.76),height:7,style:'fill:var(--mine);stroke:var(--mineo);stroke-width:'+(bw>6?.9:0)}));const hit=sv('rect',{x,y:pt-14,width:bw,height:H-pb-pt+14,fill:'transparent'});hover(hit,()=>[`Paragraph ${p}: ${pc[p]} replies`,D.paras[p]]);svg.append(hit)}
 top8.forEach(p=>{svg.append(sv('text',{x:(p-.5)*bw,y:H-pb-(H-pb-pt)*pc[p]/mx-5,'font-size':13,'font-weight':650,'text-anchor':'middle'},p))});
 svg.append(sv('line',{x1:0,x2:W,y1:H-pb,y2:H-pb,stroke:'var(--mute)'}))});
 const top=[...pc.keys()].slice(1).sort((a,b)=>pc[b]-pc[a]).slice(0,10);$('ptab').append(el('thead',{},el('tr',{},el('th',{},'Para'),el('th',{},'The draft says'),el('th',{class:'n'},'Replies'))),el('tbody',{},top.map(p=>el('tr',{},el('td',{class:'n'},p,me?.par.includes(p)?star():null),el('td',{},D.paras[p]),el('td',{class:'n'},pc[p])))));
 const ex=cnt(B.flatMap(s=>s.ex),x=>x).slice(0,10);hb('exs',ex.map(([e,v])=>[`${e}. ${D.exn[e]}`,v,,,me?.ex.includes(e)]));
 hb('cites',cnt(B.flatMap(s=>s.ci),x=>x).slice(0,14).map(([l,v])=>[l,v,,,me?.ci.includes(l)]));
 $('vocab').append(el('thead',{},el('tr',{},el('th',{},'Term'),el('th',{class:'n'},'Uses in the draft'),el('th',{class:'n'},'Replies using it'))),el('tbody',{},D.vocab.map(([t,a,b,key])=>el('tr',{},el('td',{},t,me&&(me.te.includes(key)||me.ci.includes(key))?star():null),el('td',{class:'n'},a),el('td',{class:'n'},b)))))}

/* cluster map */
let selC=-1;
{const n=$('map'),svg=sv('svg',{'aria-label':'Map of replies by wording. Arrow keys step through, Enter opens.'});n.append(svg);let md=[];const M=B.filter(s=>s.x!=null);
 const draw=()=>{const W=n.clientWidth,H=Math.max(380,Math.min(640,W*.56)),px=W<600?14:70,py=36,X=s=>px+s.x*(W-2*px),Y=s=>py+(1-s.y)*(H-2*py),r=W<600?4.6:6.5;svg.replaceChildren();svg.setAttribute('viewBox',`0 0 ${W} ${H}`);svg.setAttribute('height',H);md=[];
 const P=M.map(s=>({s,x:X(s),y:Y(s)}));for(let it=0;it<60;it++)for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){const dx=P[j].x-P[i].x,dy=P[j].y-P[i].y,d=Math.hypot(dx,dy)||.01,mn=2*r+1.2;if(d<mn){const k=(mn-d)/2/d;P[i].x-=dx*k;P[i].y-=dy*k;P[j].x+=dx*k;P[j].y+=dy*k}}
 for(const p of P){const on=selC<0||p.s.cl===selC;const c=sv('circle',{cx:p.x,cy:p.y,r,fill:dc(p.s.d),stroke:ring(p.s.d)==='none'?'var(--bg)':ring(p.s.d),'stroke-width':1.2,opacity:on?1:.13,class:'dot'});c.addEventListener('pointermove',e=>showTip(e,[...subTip(p.s).slice(0,3),D.clusters[p.s.cl].name]));c.addEventListener('pointerleave',hideTip);c.addEventListener('click',()=>open(p.s));svg.append(c);if(on)md.push({s:p.s,n:c,st:c.getAttribute('stroke')})}
 const placed=[];if(me&&(selC<0||selC===me.cl)){const p=P.find(p=>p.s===me);svg.append(ringAt(p.x,p.y,r),sv('text',{x:p.x,y:p.y-r-9,'font-size':W<600?13:14,'font-weight':700,'text-anchor':'middle',style:'paint-order:stroke;stroke:var(--bg);stroke-width:4px;pointer-events:none'},'My reply'));placed.push({x:p.x,y:p.y-r-13,hw:32,hh:10})}D.clusters.forEach((cl,ci)=>{const a=P.filter(p=>p.s.cl===ci);if(!a.length||(selC>=0&&selC!==ci)||(W<600&&selC<0))return;const cx=med(a.map(p=>p.x)),cy=med(a.map(p=>p.y)),words=cl.name.split(' '),mid=Math.ceil(words.length/2),ls=words.length>3?[words.slice(0,mid).join(' '),words.slice(mid).join(' ')]:[cl.name],fs=W<600?13:15,lh=fs+3,hw=Math.max(...ls.map(l=>l.length))*fs*.27+3,hh=ls.length*lh/2+2;
  let best=null;for(let dx=-120;dx<=120;dx+=12)for(let dy=-96;dy<=96;dy+=8){const x=Math.max(hw+2,Math.min(W-hw-2,cx+dx)),y=Math.max(hh,Math.min(H-hh,cy+dy));let c=Math.hypot(x-cx,y-cy)/55;for(const p of P)if((selC<0||p.s.cl===selC)&&Math.abs(p.x-x)<hw+r&&Math.abs(p.y-y)<hh+r)c+=1;for(const q of placed)if(Math.abs(q.x-x)<hw+q.hw+6&&Math.abs(q.y-y)<hh+q.hh+4)c+=20;if(!best||c<best.c)best={x,y,c}}
  placed.push({x:best.x,y:best.y,hw,hh});const t=sv('text',{x:best.x,y:best.y-hh+fs+1,'text-anchor':'middle','font-size':fs,'font-weight':700,style:'paint-order:stroke;stroke:var(--bg);stroke-width:4px;stroke-linejoin:round;pointer-events:none'});ls.forEach((l,i)=>t.append(sv('tspan',{x:best.x,dy:i?lh:0},l)));svg.append(t)})};
 onSize(n,draw);rove(svg,()=>md);
 const cards=D.clusters.map((c,ci)=>{const a=B.filter(s=>s.cl===ci);return{c,ci,a}}).sort((p,q)=>q.a.length-p.a.length);
 $('ccards').append(...cards.map(({c,ci,a})=>{const b=el('button',{class:'card',type:'button','aria-pressed':'false',onclick:()=>{selC=selC===ci?-1:ci;[...$('ccards').children].forEach(x=>x.setAttribute('aria-pressed',x===b&&selC===ci));draw()}},el('div',{class:'top'},el('h3',{},c.name,me?.cl===ci?star():null),el('b',{},a.length)),el('p',{},c.sub+'. Typical words: '+c.terms.join(', ')+'.'),el('p',{},'Includes '+[...a].sort((x,y)=>y.w-x.w).slice(0,4).map(s=>s.org.replace(/ \(.*/,'')).join(', ')+'.'),el('div',{class:'mini','aria-hidden':'true'},[-2,-1,0,1,2].map(d=>{const k=a.filter(s=>s.d===d).length;return k?el('i',{style:`flex:${k};background:${dc(d)}`}):null})));hover(b,()=>[c.name,`${a.filter(s=>s.d<0).length} looser, ${a.filter(s=>!s.d).length} neither, ${a.filter(s=>s.d>0).length} tighter`]);return b}))}

/* shared text */
{const by=id=>S.find(s=>s.id===id),lk=id=>el('a',{href:'#browse',onclick:e=>{e.preventDefault();open(by(id))}},by(id).org,id===MINE&&me?star():null);
const rows=[[[lk(1721),' and ',lk(1722)],'The same joint response, filed 43 minutes apart under two names and two categories.'],[[lk(1724),' and ',lk(1753)],'Identical text, sent by the association itself and again through BioMed Alliance.'],[[lk(1699),' and ',lk(1821)],'The same June 2026 report, “From pseudonymous to anonymous data”, attached to both. Afep, Criteo, EUTA, FEDMA and IAB Europe cite it by name.'],[[lk(1761),' and ',lk(1763)],'Eight shared passages (about 235 words) on a glossary, the UK motivated-intruder test and paragraph 48.'],[[lk(1743),' and ',lk(1759)],'Five shared passages (about 180 words) calling for positive examples and proportionate measures.'],[[lk(1671),' and ',lk(1754)],'Seven shared passages (about 170 words) on processors and encrypted data.'],[[lk(1764),' and ',lk(1747)],'No copied text, but vfa states that it broadly supports EFPIA’s response.'],[[lk(1839),' and ',lk(1734)],'The first says it complements the second’s joint response, of which its author is a co-author.'],[[lk(1690)],'One respondent made four filings: a letter and three earlier papers.']];
$('shtab').append(el('thead',{},el('tr',{},el('th',{style:'width:38%'},'Submissions'),el('th',{},'What they share'))),el('tbody',{},rows.map(([a,b])=>el('tr',{},el('td',{},a),el('td',{},b)))))}

/* voices */
{const V=[['Looser','--m2',[1743,1763,1855,1712]],['Neither way','--z',[1801,1777,1844,1846]],['Tighter','--p2',[1819,1765,1700,1783]]];
$('vq').append(...V.map(([h,c,ids])=>el('div',{},el('h3',{style:`border-color:var(${c})`},h),ids.map(id=>{const s=S.find(x=>x.id===id);return el('blockquote',{},'“'+(/^[a-z]/.test(s.q)?'… ':'')+s.q+(/[.!?]$/.test(s.q)?'':' …')+'”',el('button',{type:'button',onclick:()=>open(s)},s.org+(id===1765?', wording proposed for the Guidelines':'')))}))))}

/* explorer */
const sel=(k,l,opts)=>{const s=el('select',{'aria-label':l,id:'f_'+k,onchange:e=>{F[k]=e.target.value;if(k==='i'&&!F.i){F.p='';$('f_p').value=''}shown=30;render()}},el('option',{value:''},l),opts.map(([v,t])=>el('option',{value:v},t)));return s};
$('ctl').append(el('input',{type:'search',id:'f_q',class:'wide',placeholder:'Search names, summaries, requests','aria-label':'Search submissions',oninput:e=>{F.q=e.target.value;shown=30;render()}}),
 sel('ot','Any stakeholder',OT.map(o=>[o,o])),sel('s','Any sector',cnt(S,s=>s.s).map(([s])=>[s,s.replace(' (PETs, anonymisation, synthetic data)','')])),sel('c','Any country',[...new Set(S.map(s=>s.c))].sort().map(c=>[c,CT(c)])),sel('d','Any direction',[-2,-1,0,1,2].map(d=>[String(d),DIR[d][0]])),sel('i','Any topic',Object.entries(IS)),sel('p','Any position on it',Object.entries(PO).map(([k,v])=>[k,v[0]])),sel('cl','Any text group',D.clusters.map((c,i)=>[String(i),c.name])),
 el('select',{id:'f_sort','aria-label':'Sort',onchange:e=>{F.sort=e.target.value;render()}},[['new','Latest first'],['old','Earliest first'],['long','Longest first'],['short','Shortest first'],['az','Name, A to Z']].map(([v,t])=>el('option',{value:v},t))));
const syncCtl=()=>{for(const k in F)$('f_'+k).value=F[k];shown=30};
const filt=()=>{const q=F.q.trim().toLowerCase();return S.filter(s=>(!F.ot||s.ot===F.ot)&&(!F.s||s.s===F.s)&&(!F.c||s.c===F.c)&&(!F.d||(String(s.d)===F.d&&!s.fl))&&(!F.i||(F.p?s.iss[F.i]===F.p:s.iss[F.i])&&!s.fl)&&(!(F.p&&!F.i)||Object.values(s.iss).includes(F.p))&&(!F.cl||String(s.cl)===F.cl)&&(!q||[s.org,s.by,s.title,s.sum,s.asks.join(' '),s.q,s.c,s.s,s.ot].join(' ').toLowerCase().includes(q))).sort({new:(a,b)=>b.dt.localeCompare(a.dt)||b.id-a.id,old:(a,b)=>a.dt.localeCompare(b.dt)||a.id-b.id,long:(a,b)=>b.w-a.w,short:(a,b)=>a.w-b.w,az:(a,b)=>a.org.localeCompare(b.org)}[F.sort])};
const render=()=>{const a=filt();$('cnt').textContent=a.length===S.length?`All ${S.length} submissions`:`${a.length} of ${S.length} submissions`;
 $('list').replaceChildren(...(a.length?a.slice(0,shown).map(s=>el('button',{class:'row',type:'button',onclick:()=>open(s)},el('i',{class:'sw',style:`background:${s.fl?'transparent;border:1px solid var(--mute)':dc(s.d)}`,title:s.fl?'Not counted':DIR[s.d][0]}),el('span',{},el('b',{},s.org,s===me?star():null),el('small',{},`${s.ot}, ${CT(s.c)}`),el('small',{},s.fl?'Not counted: '+(s.fl==='dup'?'re-filed copy':'earlier paper'):DIR[s.d][0])),el('span',{class:'s'},s.sum),el('span',{class:'w'},fmt(s.w)+' words'))):[el('p',{style:'padding:22px 0'},'No submission matches all of these filters. Remove one, or clear them.')]));
 $('more').hidden=a.length<=shown};
$('more').addEventListener('click',()=>{shown+=30;render()});$('clr').addEventListener('click',()=>{Object.assign(F,{q:'',ot:'',s:'',c:'',d:'',i:'',p:'',cl:''});syncCtl();render()});
$('csv').addEventListener('click',async e=>{const q=v=>'"'+String(v).replace(/"/g,'""')+'"',t=[['id','organisation','submitted_by','box_ticked','read_as','sector','country','filed','words','pages','direction','tone','summary','url'].join(',')].concat(filt().map(s=>[s.id,s.org,s.by,s.t,s.ot,s.s,s.c,s.dt,s.w,s.p,s.fl?'':s.d,s.rec,s.sum,s.url].map(q).join(','))).join('\n');const b=e.currentTarget;try{await navigator.clipboard.writeText(t);b.textContent='Copied'}catch{b.textContent='Copy was blocked by the browser'}setTimeout(()=>b.textContent='Copy list as CSV',2200)});
render();
/* nav */
const links=[...document.querySelectorAll('nav a')],io=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting)links.forEach(a=>a.classList.toggle('on',a.hash==='#'+e.target.id))},{rootMargin:'-20% 0px -70% 0px'});document.querySelectorAll('main section').forEach(s=>io.observe(s));
}
