'use strict';
const $=(s,r=document)=>r.querySelector(s);
const E=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const P={up:'<path d="M12 20V5"/><path d="m5 12 7-7 7 7"/>',play:'<path d="M8 5v14l11-7z"/>',home:'<path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',search:'<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',bell:'<path d="M6 9a6 6 0 1 1 12 0c0 5 2 6 2 7H4c0-1 2-2 2-7z"/><path d="M10 20a2 2 0 0 0 4 0"/>',bookmark:'<path d="M6 3h12v18l-6-4.5L6 21z"/>',store:'<path d="M4 10v10h16V10M3 9l2-5h14l2 5a3 3 0 0 1-6 0 3 3 0 0 1-6 0 3 3 0 0 1-6 0zM10 20v-5h4v5"/>',building:'<path d="M4 21V5a1 1 0 0 1 1-1h8a1 1 0 0 1 1 1v16M14 9h5a1 1 0 0 1 1 1v11M2 21h20M7.5 8h3M7.5 12h3M7.5 16h3"/>',user:'<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-6.5 8-6.5s8 2.5 8 6.5"/>',more:'<circle cx="12" cy="12" r="9"/><circle class="d" cx="8" cy="12" r="1.1"/><circle class="d" cx="12" cy="12" r="1.1"/><circle class="d" cx="16" cy="12" r="1.1"/>',reply:'<path d="M4 12a8 8 0 1 1 4.2 7L4 20l1-3.8A8 8 0 0 1 4 12z"/>',repost:'<path d="m4.5 8 3-3 3 3M7.5 5v10a2 2 0 0 0 2 2h4M19.5 16l-3 3-3-3M16.5 19V9a2 2 0 0 0-2-2h-4"/>',heart:'<path d="M12 20.5s-7.5-4.4-7.5-10A4.3 4.3 0 0 1 12 8a4.3 4.3 0 0 1 7.5 2.5c0 5.6-7.5 10-7.5 10z"/>',build:'<path d="m14 6 4 4M12.5 7.5 16.5 3.5l4 4-4 4zM13.5 9.5 4 19l1.5 1.5L15 11"/>',views:'<path d="M5 20V11M10 20V4M15 20v-7M20 20V8"/>',share:'<path d="M12 15V3M8 7l4-4 4 4M5 13v6a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-6"/>',image:'<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="8.5" cy="9.5" r="1.5"/><path d="m21 16-5-5-8 8"/>',design:'<rect x="3" y="4" width="6" height="5" rx="1"/><rect x="3" y="15" width="6" height="5" rx="1"/><rect x="15" y="9.5" width="6" height="5" rx="1"/><path d="M9 6.5h3v11H9M12 12h3"/>',back:'<path d="M20 12H5M11 6l-6 6 6 6"/>',dots:'<circle class="d" cx="5" cy="12" r="1.5"/><circle class="d" cx="12" cy="12" r="1.5"/><circle class="d" cx="19" cy="12" r="1.5"/>',close:'<path d="m6 6 12 12M18 6 6 18"/>',link:'<path d="M10 14a4 4 0 0 0 5.7 0l3-3A4 4 0 0 0 13 5.300l-1 1M14 10a4 4 0 0 0-5.700 0l-3 3A4 4 0 0 0 11 18.700l1-1"/>',pin:'<path d="M12 21s-6.500-6-6.500-11a6.500 6.500 0 0 1 13 0c0 5-6.500 11-6.500 11z"/><circle cx="12" cy="10" r="2.300"/>',cal:'<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4"/>',plus:'<path d="M12 5v14M5 12h14"/>',moon:'<path d="M20 14.500A8 8 0 0 1 9.500 4 8 8 0 1 0 20 14.500z"/>',globe:'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.500 3 14.500 0 18M12 3c-3 3.500-3 14.500 0 18"/>',sad:'<circle cx="12" cy="12" r="9"/><path d="M9 15.500c1.500-1.500 4.500-1.500 6 0"/><circle class="d" cx="9" cy="10" r="1"/><circle class="d" cx="15" cy="10" r="1"/>',mute:'<path d="M4 9v6h4l5 4V5L8 9zM17 9.500l4 5M21 9.500l-4 5"/>',chev:'<path d="m9 6 6 6-6 6"/>',pen:'<path d="M4 20h4L19 9l-4-4L4 16zM13 7l4 4"/>',out:'<path d="M14 4h5a1 1 0 0 1 1 1v14a1 1 0 0 1-1 1h-5M10 8l-4 4 4 4M6 12h9"/>'};
const ic=(n,f)=>`<svg class="ic${f?' fl':''}" viewBox="0 0 24 24" aria-hidden="true">${P[n]}</svg>`;
const MARK=`<path fill-rule="evenodd" clip-rule="evenodd" d="M7.95375 17.2038L24.2351 22.5743L27.8041 33.0773L0 22.1664V12.0712L27.8721 0.922363L24.2351 11.6633L7.95375 17.2038ZM51.3942 17.2037L35.1128 11.6972L31.6118 0.990234L59.348 12.0711V22.1663L31.6798 33.0092L35.1128 22.5402L51.3942 17.2037Z"/>`;
/* The platform is American Stack (Umar, 28 Dec 2026). Its own mark, from americanstack.ai: three layers and a star. */
const LOGO=`<svg viewBox="1 0 22 24" aria-hidden="true"><path d="M3 17.5 12 22l9-4.5" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M3 12.5 12 17l9-4.5" fill="none" stroke="#E5384F" stroke-width="1.5"/><path d="M12 2 3 6.5 12 11l9-4.5z" fill="#3563D9"/><path d="M12.00 4.20 L12.56 5.73 L14.19 5.79 L12.90 6.79 L13.35 8.36 L12.00 7.45 L10.65 8.36 L11.10 6.79 L9.81 5.79 L11.44 5.73z" fill="#fff"/></svg>`;
const BADGE=`<svg class="aff" viewBox="0 0 20 20" role="img" aria-label="CodeAtoms"><title>Part of CodeAtoms</title><rect width="20" height="20" rx="3" fill="#0f1419"/><g transform="translate(3.200 6) scale(.230)" fill="#E31E30">${MARK}</g></svg>`;
const COLOGO='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect width="120" height="120" fill="#0f1419"/><g transform="translate(22 37) scale(1.280)" fill="#E31E30">${MARK}</g></svg>`);
const CH={energy:['Energy & Utilities','Power grids, water and gas. Ideas for the control room.'],oilgas:['Oil & Gas','Pipelines, terminals and plants.'],mining:['Mining','Pits, tunnels, tailings and haul fleets.'],rail:['Rail','Track, trains and dispatch.'],ports:['Ports & Maritime','Berths, vessels, cranes and gates.'],aviation:['Aviation','Hangars, engines and certified parts.'],manufacturing:['Manufacturing','Plants, machines and vehicles.'],heavy:['Heavy Industry','Steel, cement, fertilizer and construction.'],agriculture:['Agriculture','Water, crops and land, from field and space.'],supply:['Supply Chain','Freight, customs and cold chain.'],warehousing:['Warehousing','Robots, docks and stock.'],chips:['Semiconductors','Chip design and the fab.'],health:['Healthcare','Hospitals and imaging.']};
const SAMPLES=[{n:'Flood gate control for a river authority',sec:'energy',src:['River gauges','Gate controllers','Weather feed','Duty log'],who:'The duty engineer',objs:['River reach','Gate','Gauge','Forecast','Work order'],t:'A river that opens its own gates only when a person says yes.'},{n:'Patrol drones for a solar farm',sec:'energy',src:['Drone fleet','Panel register','Inverter data'],who:'The site manager',objs:['Panel row','Inverter','Mission','Detection','Work order'],t:'Drones that find the dead panel and book the repair.'},{n:'Energy use in a desalination plant',sec:'heavy',src:['Plant historian','Power meters','Lab results'],who:'The shift lead',objs:['Pump','Membrane','Meter','Lab result','Setpoint'],t:'Clean water for less power, tuned on the plant\u2019s own server.'}];
/* Freedom Marketplace (Umar, 28 Dec 2026): finished products built on open source stacks, unlike the
   open ideas on the wall. None is a public download. The words come from
   each product's own page on codeatoms.ai, and the card links there. Each card says plainly who can use the
   tool today. No prices, no counts. A new tool is one more entry here. */
const mkn=(x,y,w,t,c)=>`<rect x="${x}" y="${y}" width="${w}" height="26" rx="6" fill="${c||'#1d2733'}" stroke="#4b5b6b"/><text x="${x+w/2}" y="${y+17}" text-anchor="middle">${t}</text>`;
const mkl=d=>`<path d="${d}" fill="none" stroke="#6b7c8d" stroke-width="1.5"/>`;
const TOOLS=[
{n:'Praxis',what:'Turns a real problem into a complete system design on open models: what to sense, where each model runs, what it costs and who approves each action.',make:'the full design for a mine, a port or a power grid, from one page of requirements.',open:'Free access',how:'For engineers. Each account is approved first.',go:[['Get free access','https://app.codeatoms.ai/signup'],['See how it works','https://codeatoms.ai/praxis/']],
 pic:'<g transform="translate(0 10)">'+mkl('M160 38v14M160 78v14M100 105H76M220 105h24')+mkn(95,12,130,'Your problem','#3563D9')+mkn(95,52,130,'System design')+mkn(100,92,120,'Architecture')+mkn(16,92,60,'Cost')+mkn(244,92,60,'People')+'</g>'},
{n:'Hyper Ontology',what:'The digital twin of your organization. Bring any open weight model, and it works from one living model of your operation: its data, logic, actions and rules.',make:'a living system from a reference architecture, over the systems you already run.',open:'Not public yet',how:'Coming later. For now, access is by request.',go:[['Ask for access','/contact/?start=Hyper%20Ontology%3A%20'],['See how it works','https://codeatoms.ai/hyper-ontology/']],
 pic:mkl('M160 75 62 33M160 75 258 33M160 75 62 117M160 75 258 117M62 46v58')+mkn(118,62,84,'Work order','#3563D9')+mkn(24,20,76,'Pump')+mkn(220,20,76,'Engineer')+mkn(24,104,76,'Sensor')+mkn(220,104,76,'Site')},
{n:'Hyper Pragma',what:'The AI layer on your ontology. Agents read what each record means, take governed actions inside your workflows and learn from every run.',make:'an agent that finds new faults, opens the work orders and skips the duplicates.',open:'Not public yet',how:'Coming later. For now, access is by request.',go:[['Ask for access','/contact/?start=Hyper%20Pragma%3A%20'],['See how it works','https://codeatoms.ai/hyper-pragma/']],
 pic:'<g transform="translate(0 -17)">'+mkl('M84 75h16M168 75h16M252 75h12M142 88v26h-88V88')+mkn(16,62,68,'Watch')+mkn(100,62,68,'Decide')+mkn(184,62,68,'Approve','#B3243A')+mkn(264,62,42,'Act')+'<text x="98" y="132" text-anchor="middle" fill="#9fb0c0">every run is graded</text></g>'},
{n:'Hyper Engram',what:'Trains sovereign AI models in their weights and in their memory, from every run of your operation. All of it stays inside your own walls.',make:'agents that start each run with what the last one learned.',open:'Not public yet',how:'Coming later. For now, access is by request.',go:[['Ask for access','/contact/?start=Hyper%20Engram%3A%20'],['See how it works','https://codeatoms.ai/hyper-engram/']],
 pic:[25,50,75,100,125].map(y=>mkl(`M34 ${y}C80 ${y} 90 75 118 75M202 75C230 75 240 ${y} 286 ${y}`)+`<circle cx="30" cy="${y}" r="5" fill="#9fb0c0"/><circle cx="290" cy="${y}" r="5" fill="#E5384F"/>`).join('')+mkn(118,62,84,'Memory','#3563D9')}];
const KEY='tof-x-2';
const DEF={me:'umar',acct:null,fol:['codeatoms'],like:[],build:[],bm:[],rp:[],posts:[],hide:[],mute:[],co:[],news:[],d:'light',seen:0};
let st;try{st=Object.assign({},DEF,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch(e){st=Object.assign({},DEF)}
try{st.d=localStorage.getItem('tof-d')||st.d}catch(e){}
let LIVE=false,ACCTS={},SIGNIN=false,WAYS={},EMAILIN=false,AGENTS=false,IDEAS={},OPEN={},VID={};
const API=((document.querySelector('meta[name=tof-api]')||{}).content||'').replace(/\/$/,'');
const save=()=>{try{LIVE?localStorage.setItem('tof-d',st.d):localStorage.setItem(KEY,JSON.stringify(st))}catch(e){}};
/* The server is the truth when there is one. Every change is sent, then the state is read again. */
async function api(method,path,body){
  let r;try{r=await fetch(API+path,{method,credentials:'include',headers:body?{'Content-Type':'application/json'}:{},body:body?JSON.stringify(body):undefined})}catch(e){toast('You seem to be offline. Try again.');return null}
  if(r.status===401){await sync();join();return null}
  let j={};try{j=await r.json()}catch(e){}
  if(!r.ok){toast(typeof j.detail==='string'?j.detail:'That did not work. Try again.');await sync();return null}
  return j}
/* The queue (Umar, 28 Dec 2026): a post with a time still to come waits. It is drawn only once its time has come, and
   "new posts" counts real posts since this visitor's last visit, never a made up number. */
let REVIEW=null,OUT=[],RAW=null,SHOWN=0,NEWN=0,OFF=0,BUILT=0,SINCE=0;const KEYV='tof.visit';
/* One clock for everyone: the time comes from the site's own answer, not from the visitor's device, so a device set
   ahead does not bring a post out early, and refreshing never does. Without that answer the device clock is used. */
const nowT=()=>Date.now()+OFF;
const KEYO='tof.off';
const within=(p,ms)=>Promise.race([p,new Promise((y,n)=>setTimeout(()=>n(new Error('slow')),ms))]);
const setclock=r=>{const d=Date.parse(r.headers.get('date')||'');if(d){const o=d-Date.now();OFF=Math.abs(o)>90000?o:0}return d};
async function clock(){try{const r=await within(fetch('?clock='+Date.now(),{method:'HEAD',cache:'no-store'}),2500);if(setclock(r))try{localStorage.setItem(KEYO,OFF)}catch(e){}}catch(e){}}
/* The first time check runs beside the files, not before them. A returning visitor starts from the difference measured
   last time, so the feed does not wait for it; if it turns out to have changed, the page is drawn again at once. */
let CLOCK=null;
function firstclock(){let o=null;try{o=localStorage.getItem(KEYO)}catch(e){}const c=clock();if(o===null||!isFinite(+o)){CLOCK=c;return}
  OFF=+o;CLOCK=Promise.resolve();c.then(()=>{if(RAW&&OFF!==+o){build(BARE);draw(1)}})}
/* A file that fails or hangs is asked for once more. */
const getj=async f=>{const one=async()=>{const r=await within(f(),12000);if(!r.ok)throw new Error(r.status);return r.json()};try{return await one()}catch(e){return one()}};
/* A server sends only what is out, so its answer is believed: to weigh it again by the device's time hid a post someone had just made
   (a clock a minute behind is enough). The file of the read only site also holds ideas that wait for their time. */
const out=(p,now)=>!STATIC||Date.parse(p.at)<=now;
const dueN=()=>RAW?RAW.posts.filter(p=>out(p,nowT())).length:0;
/* Behind sign-up (Umar, 29 Dec 2026): the server sends a visitor no wall, only the one idea a link names. The page then shows the join page everywhere else. */
let CLOSED=false;
/* Once there is much, the server sends every idea, the newest posts and the people in them (`more`). A person's page, an older post
   and a search ask for the rest (/api/look) and it joins what the page holds. Umar, 29 Dec 2026: ready for many people. */
const XTRA=new Map();let LOOKING='',ASKED={};   /* question -> {at, accounts, posts}: an answer is replaced whole, and goes after five minutes, so a post taken down does not stay */
function withX(s){for(const[k,x]of XTRA)if(k!==lookFor()&&nowT()-x.at>3e5)XTRA.delete(k);if(!s.more)return s;
  const a=new Set(s.accounts.map(x=>x.h)),p=new Set(s.posts.map(x=>x.id)),m=s.me&&s.me.h,ac=[],pp=[],own=s.posts.filter(x=>x.by===m).map(x=>+x.id).sort((x,y)=>y-x),from=own[299]||0;
  for(const x of XTRA.values()){x.accounts.forEach(y=>{if(!a.has(y.h)){a.add(y.h);ac.push(y)}});
    x.posts.forEach(y=>{if(!p.has(y.id)&&!(y.by===m&&+y.id>=from)){p.add(y.id);pp.push({...y,x:1})}})}   /* your own newest 300 always come with the feed: one missing there was deleted */
  return Object.assign({},s,{accounts:s.accounts.concat(ac),posts:s.posts.concat(pp).sort((x,y)=>Date.parse(y.at)-Date.parse(x.at))})}
const lookFor=()=>{const[v,arg]=route();if(v==='u')return'h='+arg;if(v==='i'){const p=post(arg),n=p?p.id:/^\d+(-|$)/.test(arg)?parseInt(arg,10):'';return/^\d+$/.test(n)?'i='+n:''}
  return v==='explore'&&Q&&Q.k==='q'?'s='+encodeURIComponent([...words(Q.v).join(' ')].slice(0,60).join('')):''};
function look(){const k=LIVE&&!STATIC&&RAW&&RAW.more?lookFor():'';if(!k||ASKED[k]>nowT()-6e4)return;ASKED[k]=nowT();LOOKING=k;
  const done=ok=>{if(LOOKING===k)LOOKING='';if(!ok)setTimeout(()=>delete ASKED[k],5000);if(lookFor()===k)draw(1)};
  fetch(API+'/api/look?'+k,{credentials:'include'}).then(r=>r.ok?r.json():null).then(j=>{if(j){XTRA.set(k,{at:nowT(),accounts:j.accounts,posts:j.posts});if(j.data)filld(OPEN,x=>'open:'+x.id)(j.data.open||[]);build(BARE)}done(!!j)}).catch(()=>done(false))}
let BARE=null;   /* the feed as the server sent it, before what was looked up joins it */
function build(s0){BARE=s0;s0=withX(s0);RAW=s0;CLOSED=!!s0.closed&&!s0.me;if(s0.data){filld(IDEAS,x=>x.id)(s0.data.ideas||[]);filld(OPEN,x=>'open:'+x.id)(s0.data.open||[]);filld(VID,x=>'video:'+x.id)(s0.data.videos||[])}const now=nowT(),s=Object.assign({},s0,{posts:s0.posts.filter(p=>out(p,now))});SHOWN=s.posts.length;BUILT=now;
  if(!build.once){build.once=1;/* A visit lasts until half an hour passes without the page: a refresh inside a visit must not wipe the count
     (Umar, 28 Dec 2026: he refreshed and never saw "new posts"). The mark moves when the visitor presses the bar. */
    let v=0,l=0;try{v=+localStorage.getItem(KEYV)||0;l=+localStorage.getItem(KEYV+'.at')||v;if(v&&now-l>18e5){v=l;localStorage.setItem(KEYV,v)}if(!v)localStorage.setItem(KEYV,now);localStorage.setItem(KEYV+'.at',now)}catch(e){}
    SINCE=v;NEWN=v?s.posts.filter(p=>!p.re&&Date.parse(p.at)>v).length:0}
  SIGNIN=!!s.signin;WAYS={google:!!s.google,github:!!s.github,x:!!s.x};EMAILIN=!!s.email;AGENTS=!!s.agents;ACCTS={};s.accounts.forEach(a=>ACCTS[a.h]=a);const m=s.me;try{m?localStorage.setItem('tof.in','1'):localStorage.removeItem('tof.in')}catch(e){}
  st=Object.assign({},DEF,{d:st.d,me:m?m.h:null,admin:!!(m&&m.admin),news:m&&m.news||[],making:m&&m.making||[],waits:!!(m&&m.waiting),seen:m?told(m.h):0,fol:m?m.fol:[],like:m?m.like:[],build:m&&m.build?m.build:[],bm:m?m.bm:[],hide:m?m.hide:[],mute:m?m.mute:[],rp:m?m.rp.map(r=>({id:r.id,ts:Date.parse(r.at)})):[],posts:[],co:[],acct:null});
  SEED=[];s.posts.forEach(p=>{const x=p.design&&IDEAS[p.design];
    if(x){if(x.clip)SEED.push({id:p.id,sl:sl(p.design),by:p.by,text:p.text,...(x.at?{ts:Date.parse(p.at)}:{date:p.at.slice(0,10)}),fig:x.fig,clip:x.clip,d:x,...impact(p.design,p.text),likes:p.likes,reposts:p.reposts,rn:p.replies,bl:p.builders})}
    else if(!p.design||OPEN[p.design]||VID[p.design])st.posts.push({id:p.id,sl:sl(p.design),k:p.k,by:p.by,text:p.text,ts:Date.parse(p.at),re:p.re||undefined,q:p.q||undefined,likes:p.likes,reposts:p.reposts,ag:p.agent||undefined,bf:p.from||undefined,xt:p.x,bo:p.own||undefined,was:p.was?sl(p.was):undefined,held:p.held||undefined,rn:p.replies,bl:p.builders,pg:p.progress||undefined,o:p.design?OPEN[p.design]:undefined,v:p.design?VID[p.design]:undefined,...(p.imp?{imp:p.imp,why:p.why}:p.design?impact(p.design,p.text):{})})});
  objects()}
/* 'static' is the read only site: the same page, drawn from a saved copy of the state, with nobody signed in. */
const STATIC=API==='static';
const PATHAT=STATIC||document.querySelector('link[rel=canonical]')?'':'https://americanstack.ai';   /* path pages, /overview/ and /contact/ are the site's, never held by the join site's server: a path button there opened "This account doesn't exist" (seen live 29 Dec 2026). tests/e2e_links.js opens every link. */
/* The first question is asked by the page itself, ahead of this program (publish_stack.py). Where an old #i- address asked another one, that answer lies unused
   and the browser may hand it to a later question: someone who joined meanwhile looked signed out. So every later question has a number of its own. */
let ASKS=0;
const getstate=ask=>getj(()=>STATIC?(ask?fetch('./state.json',{cache:'no-cache'}) /* Home asks the site itself, not the browser's ten minute copy, and not the copy named by this build (publish_stack.py names only the plain fetch) */:fetch('state.json?v=94aa79d09e')):fetch(API+'/api/state'+(/^i-./.test(rkey())?'?i='+encodeURIComponent(rkey().slice(2)):'')+(ASKS++?(/^i-./.test(rkey())?'&':'?')+'n='+ASKS:''),{credentials:'include'}).then(r=>{setclock(r);return r})); /* the server's answer carries its time: behind sign-up nothing else set the clock right (1 Jan 2027) */
async function sync(quiet,got){try{const c=STATIC?(CLOCK||clock()):0;CLOCK=null;const s=await (got||getstate());await c;build(s);if(!quiet)draw(1);return true}catch(e){return false}}
const send=(method,path,body)=>{if(LIVE)api(method,path,body).then(j=>{if(j)sync()})};
const IMP={};   // post id -> its impact on the world, judged without knowing who posted it
const impact=(id,text)=>{const r=IMP[id];return r&&r.text===String(text).slice(0,280)?{imp:r.imp,why:r.why}:{}};   // a reworded post has no score until it is judged again
let D=[],SEED=[],OBJ=[],tab={home:'for',prof:'',exp:'trend',noti:'all',srch:'top'},Q=null,draft={t:'',arch:null,img:null,re:null,q:null},LAST=null;

/* accounts */
const COL=['#1d9bf0','#7856ff','#f91880','#ff7a00','#00ba7c','#536471'];
const TOPIC={openweights:['Open Weights','New open weight models, and what could be built on them.'],opensoftware:['Open Software','Open source tools, agents and stacks you can own.'],openhardware:['Open Hardware','Open boards, robots and machines anyone can build.'],heroes:['Open Source Heroes','Celebrating the people whose open work the wall stands on.'],scout:['Atoms Scout','An AI agent run by American Stack. It finds open skills and videos few have seen and turns each into an idea.']};
const BOT={scout:1};   /* accounts that are openly an agent, run by American Stack (Umar, 28 Dec 2026: what agents share) */
/* Pages about people, made by the community to celebrate their open work (Umar, 28 Dec 2026). Never an account: nobody posts as them. */
const HERO={},CLAIM='https://codeatoms.ai/contact/';
const STACK={americanstack:['American Stack','Helping American Sovereign AI win, in America and around the world.','americanstack.ai'],uaestack:['UAE Stack','Helping Emirati Sovereign AI win, in the Emirates and around the world.','uaestack.com'],frenchstack:['French Stack','Helping French Sovereign AI win, in France and across Europe.','frenchstack.ai'],pakistanstack:['Pakistan Stack','Transforming the state owned enterprises and government institutions of Pakistan.','pakistanstack.com'],saudistack:['Saudi Stack','Helping Saudi Sovereign AI win, in the Kingdom and around the world.','saudistack.ai'],arabamerican:['Arab American Instruments','Low-power edge devices for sensing, satcoms and real-time controls in air gapped environments. Shares open hardware ideas.','arabamerican.ai']};
function acc(h){
  if(HERO[h])return{h,n:HERO[h].n,bio:HERO[h].about,hero:1,links:HERO[h].links,img:HERO[h].img,credit:HERO[h].credit};
  if(STACK[h])return{h,n:STACK[h][0],bio:STACK[h][1]+(h==='americanstack'?' The company page of the team that runs this platform.':' An American Stack platform.'),img:`img/ch/${h}-s.webp`,cover:`img/ch/${h}.webp`,link:STACK[h][2],sq:1,co:1};
  if(TOPIC[h])return{h,n:TOPIC[h][0],bio:TOPIC[h][1]+(BOT[h]?'':' A channel run by American Stack.'),img:`img/ch/${h}-s.webp`,cover:`img/ch/${h}.webp`,link:'americanstack.ai',sq:1,ch:1};
  /* One home for every community idea, run by American Stack; a sector page holds CodeAtoms' reference architectures only (Umar, 29 Dec 2026, 12:40 PKT). */
  if(h==='community')return{h,n:'Community',bio:'Ideas anyone can build, each on open work that someone shared. The maker is named on every idea. Run by American Stack.',img:'/img/community.jpg',cover:'img/ch/hero.webp',link:'americanstack.ai',grp:1};
  if(h==='umar')return{h,n:'Muhammad Umar',bio:'Building Praxis, a deep domain expert and physical AI system architect that works with founders to build forward deployed engineering companies.',img:'img/p/muhammad-umar-bilal.webp',cover:'img/ch/hero.webp',link:'codeatoms.ai',aff:1};
  if(h==='codeatoms')return{h,n:'CodeAtoms',bio:'Sovereign AI for the physical world. Home of Praxis, Hyper Ontology, Pragma and Engram.',img:COLOGO,cover:'img/ch/atoms.webp',link:'codeatoms.ai',sq:1,co:1};
  if(CH[h])return{h,n:CH[h][0],bio:CH[h][1]+' Reference architectures from CodeAtoms.',img:`img/ch/${h}-s.webp`,cover:`img/ch/${h}.webp`,link:'codeatoms.ai',sq:1,aff:1,ch:1};
  const c=st.co.find(x=>x.h===h);if(c)return{h,n:c.n,bio:c.b,sq:1,co:1,mine:1,sec:c.s};
  if(st.acct&&st.acct.h===h)return{h,n:st.acct.n,bio:st.acct.b||'',px:st.acct.px};
  const s=ACCTS[h];if(s)return{h,n:s.n,bio:s.bio,org:s.org,sq:s.kind!=='person'};
  return null}
const me=()=>st.me?acc(st.me):null;
const av=(a,c='')=>a.img?`<img class="av ${a.sq?'sq ':''}${c}" src="${a.img}" alt="" loading="lazy">`:`<span class="av avl ${a.sq?'sq ':''}${c}" style="background:${COL[a.h.length%COL.length]}">${E((a.n||'?')[0].toUpperCase())}</span>`;
const affb=a=>a.aff?BADGE:'';
const allAcc=()=>LIVE?Object.keys(ACCTS).filter(h=>!CH[h]||live().includes(h)):['umar','codeatoms','community',...live(),...st.co.map(c=>c.h),...(st.acct?[st.acct.h]:[])];

/* posts */
const MONL=['January','February','March','April','May','June','July','August','September','October','November','December'];
const MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
const ts=p=>p.ts||Date.parse(p.date+'T12:00:00Z');
function when(p,long){if(p.date){const[y,m,d]=p.date.split('-');return long?`${MON[m-1]} ${+d}, ${y}`:`${MON[m-1]} ${+d}`}
  const s=(nowT()-p.ts)/1000,dt=new Date(p.ts);
  if(long)return dt.toLocaleTimeString([],{hour:'numeric',minute:'2-digit'})+' · '+`${MON[dt.getMonth()]} ${dt.getDate()}, ${dt.getFullYear()}`;
  return s<60?'now':s<3600?Math.floor(s/60)+'m':s<86400?Math.floor(s/3600)+'h':`${MON[dt.getMonth()]} ${dt.getDate()}`}
const posts=()=>st.posts.concat(SEED);
/* An address made by the read only site names a post by what it shares (/i/open-...): it still lands here, where posts have numbers. */
const sl=d=>d?String(d).toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,''):undefined;
const adr=p=>p.sl||(p.k?p.id+'-'+p.k:p.id); /* a post's address comes from what it shares, never a row number, here as on the read only site (CLAUDE.md); a member's own post has only its number */
const post=id=>posts().find(p=>p.id===id)||(/[^0-9]/.test(String(id))?posts().find(p=>p.sl===id||p.was===id||p.k&&p.id+'-'+p.k===id):undefined);
const kids=id=>st.posts.filter(p=>p.re===id).sort((a,b)=>a.ts-b.ts);
const nRe=id=>Math.max(kids(id).length,LIVE&&RAW&&RAW.more?(post(id)||{}).rn||0:0) /* a long wall sends the newest answers only, and the number of all */,nRp=id=>LIVE?(post(id)||{}).reposts||0:st.rp.filter(r=>r.id===id).length+st.posts.filter(p=>p.q===id).length,nLk=id=>LIVE?(post(id)||{}).likes||0:st.like.includes(id)?1:0;
const visible=p=>!st.hide.includes(p.id)&&!st.mute.includes(p.by);
/* How the feed is ordered. Impact is the base (Umar, 28 Dec 2026), and nobody meets the same top ideas again and again
   (Umar, 29 Dec 2026, 14:06 PKT: "that should be the part of ranking algorithm"). Four rules on top of impact:
   1. an idea fades with its age, and only with its age: likes and followers never count;
   2. an idea this person has seen goes below the ones they have not;
   3. one place in five goes to an idea that is new, whatever its rank;
   4. no neighbours from the same sector or maker while there is a choice.
   The box "Highest impact ideas" keeps the true order. The order is worked out once a visit, so nothing moves under the reader:
   Home brings new posts in on top, or says there are none (28 Dec, 21:45 PKT: "every ideas are just circulating").
   What was seen is kept in this browser only, for each account, and never sent anywhere. */
const FADE=14,FRESH=2,TURNS=5; /* days until an idea counts half; days an idea is new; one place in this many is for a new one */
let TURN=null;
const memkey=()=>'tof.open'+(LIVE&&st.me?'.'+st.me:'');
const ranked=()=>seeking().filter(p=>p.imp&&visible(p));
function memory(){let m={};try{m=JSON.parse(localStorage.getItem(memkey()))||{}}catch(e){}
  const seen={};if(m.seen&&typeof m.seen==='object')for(const i in m.seen){if(m.seen[i]>0&&post(i))seen[i]=+m.seen[i]}else if(Array.isArray(m.had))m.had.forEach(i=>{if(post(i))seen[i]=1});
  return{n:Number.isInteger(m.n)&&m.n>=0?m.n:0,at:+m.at||0,seen}}
/* Counted once a visit for each idea; it changes the next visit's order, never this one's. */
function sawnow(ids,look){const m=memory();ids.forEach(i=>{if(!TURN.saw.has(i)){TURN.saw.add(i);m.seen[i]=(m.seen[i]||0)+1}});
  try{localStorage.setItem(memkey(),JSON.stringify({n:TURN.n+1,at:look?nowT():m.at,seen:m.seen}))}catch(e){}}
const makerOf=p=>p.o&&p.o.on&&p.o.on[0]?(p.o.src?p.o.src.n:p.o.on[0].by):'';
const near2=(a,b)=>!!(a&&b)&&(!!secOf(a)&&secOf(a)===secOf(b)||!!makerOf(a)&&makerOf(a)===makerOf(b)||shownBy(a).h===shownBy(b).h);
/* The same order, with neighbours from one sector or maker moved apart where that is possible. */
function spread(l,last){const left=l.slice(),out=[];while(left.length){const i=left.findIndex(p=>!near2(out[out.length-1]||last,p));out.push(left.splice(Math.max(0,i),1)[0])}return out}
function order(l,since,seen,t){
  const best=Math.max(1,...l.map(p=>p.imp||0)),w=new Map(l.map(p=>[p,(p.imp||0)/best*.5**(Math.max(0,t-ts(p))/864e5/FADE)-(seen[p.id]||0)])),byw=(a,b)=>w.get(b)-w.get(a)||ts(b)-ts(a);
  const out=[],used=new Set(),take=(c,apart)=>{const last=out[out.length-1],p=c.find(p=>!used.has(p)&&!(apart&&near2(last,p)));if(p){used.add(p);out.push(p)}return p};
  /* the first three are ideas from people and the community, never a company's; ones that came out since the last look lead */
  const top=ranked().filter(p=>w.has(p)).sort(byw),late=top.filter(p=>since&&ts(p)>since&&!seen[p.id]);
  const any=(...ls)=>ls.some(c=>take(c,1))||ls.some(c=>take(c)); /* a neighbour from the same sector or maker only when no list has another */
  while(out.length<3&&any(late,top));
  const op=l.filter(p=>!p.d).sort(byw),de=l.filter(p=>p.d).sort(byw),nw=op.filter(p=>!seen[p.id]&&t-ts(p)<FRESH*864e5).sort((a,b)=>ts(b)-ts(a));
  /* ideas built on open work have no picture of their own: one design with its scene, then two of them, and so on */
  for(let k=0,given=0;out.length<l.length;){if(Math.floor((out.length+1)/TURNS)>given&&take(nw,1)){given++;continue}if(!(k++%3?any(op,de):any(de,op)))break}
  return apart(out)}
/* When only one account has posts left, they end up side by side: each goes up to the nearest place where it has other neighbours, never into the first three. */
function apart(o){for(let i=o.length-1;i>3;i--){if(shownBy(o[i]).h!==shownBy(o[i-1]).h)continue;
  for(let j=i-1;j>3;j--)if(!near2(o[j-1],o[i])&&!near2(o[i],o[j])){o.splice(j,0,o.splice(i,1)[0]);i++;break}}
  return o}
function turn(){if(TURN&&TURN.key===memkey())return TURN /* someone else signed in: their own order */;const m=memory(),since=m.at,all=posts().filter(p=>!p.re&&!p.xt),   /* xt: looked up for one page, not part of the feed */
    seq=order(all.filter(p=>visible(p)&&!p.v&&!(p.o&&p.o.hero)),since,m.seen,nowT()).map(p=>p.id);
  /* heroes with a real picture first (Umar, 28 Dec 2026), taking turns; one that came out since the last look goes before the rest */
  const hs=all.filter(p=>p.o&&p.o.hero),he=from0(hs.filter(p=>shownBy(p).img),m.n).concat(from0(hs.filter(p=>!shownBy(p).img),m.n)).sort((a,b)=>(ts(b)>since)-(ts(a)>since));
  TURN={key:memkey(),n:m.n,seq,he:he.map(p=>p.id),on:new Set(posts().map(p=>p.id)),saw:new Set()};
  sawnow(seq.slice(0,1),1);return TURN} /* the first is on the screen for sure; the rest count when they are really seen */
/* The order this visit started with; one that came in since goes first, so the others keep their order. */
const inturn=(l,ids)=>l.filter(p=>!ids.includes(p.id)).concat(ids.map(i=>l.find(p=>p.id===i)).filter(Boolean));
/* Home or the pill pressed: the new ideas go on top, by impact, and what was on the page stays below them in its order. */
function comein(){const t=turn(),isnew=p=>!p.xt&&!t.on.has(p.id)||(NEWN>0&&ts(p)>SINCE) /* by id, not by time: a post let through after review is new too */,any=posts().some(p=>!p.re&&isnew(p)),ids=spread(ranked().filter(isnew).slice(0,6)).map(p=>p.id);
  if(any){t.seq=ids.concat(t.seq.filter(i=>!ids.includes(i)));posts().forEach(p=>t.on.add(p.id));sawnow(ids.slice(0,1),1)}
  return any}
const from0=(l,n)=>l.length?l.slice(n%l.length).concat(l.slice(0,n%l.length)):l;
function forYou(){const now=turn(),all=posts().filter(p=>!p.re&&!p.xt&&visible(p)),l=all.filter(p=>!p.v&&!(p.o&&p.o.hero)),
    byid=new Map(l.map(p=>[p.id,p])),inseq=new Set(now.seq),known=now.seq.map(i=>byid.get(i)).filter(Boolean),late=l.filter(p=>!inseq.has(p.id)).sort((a,b)=>ts(b)-ts(a)),top=new Set(ranked()),
    o=known.filter(p=>top.has(p)).slice(0,3) /* one was hidden or muted: the next idea takes its place, never a company's */;
  const led=new Set(o);o.push(...spread(late,o[o.length-1]),...known.filter(p=>!led.has(p)));
  const he=inturn(all.filter(p=>p.o&&p.o.hero),now.he),vi=all.filter(p=>p.v).sort((a,b)=>ts(b)-ts(a));
  /* a person's own videos take their place in the feed, one in six, never first */
  for(let i=o.length>2?5:0;vi.length&&i<=o.length;i+=6){while(i<o.length&&i&&[o[i-1],o[i]].some(p=>p.by===vi[0].by))i++;o.splice(i,0,vi.shift())}
  /* after every three posts, one that celebrates an open source hero (Umar, 28 Dec 2026) */
  for(let i=3;he.length&&i<=o.length;i+=4)o.splice(i,0,he.shift());
  return o.map(p=>({p}))}
/* Seen means at least half of it, or half the screen, was in view for a second in this feed. */
const SEENT=new Map(),SO='IntersectionObserver'in window?new IntersectionObserver(es=>es.forEach(e=>{const id=e.target.dataset.go.slice(2),off=()=>{clearTimeout(SEENT.get(id));SEENT.delete(id)};off();
  if(e.intersectionRatio>=.5||e.intersectionRect.height>=innerHeight/2)SEENT.set(id,setTimeout(()=>{off();if(TURN&&TURN.key===memkey()&&e.target.isConnected&&!document.hidden){SO.unobserve(e.target);sawnow([id])}},1000))}),{threshold:[0,.25,.5]}):null;
const seewatch=()=>{if(!SO)return;SO.disconnect();SEENT.forEach(clearTimeout);SEENT.clear();if(TURN&&route()[0]==='home'&&tab.home==='for')document.querySelectorAll('#main .cell .p[data-go^="i-"]').forEach(e=>{if(!TURN.saw.has(e.dataset.go.slice(2)))SO.observe(e)})};
document.addEventListener('visibilitychange',()=>{if(!document.hidden)seewatch()}); /* back from another tab: start counting again */
function following(){const f=new Set(st.fol.concat(st.me||[]));
  const a=posts().filter(p=>!p.re&&f.has(p.by)&&visible(p)).map(p=>({p,t:ts(p)}));
  const b=st.rp.map(r=>({p:post(r.id),t:r.ts,rp:st.me})).filter(x=>x.p);
  return a.concat(b).sort((x,y)=>y.t-x.t)}
/* Every word must be there, in any order: "clinic doctor" finds the rural clinic. */
const FILL=/^(a|an|and|the|for|of|in|on|to|my|our|with|some|any|something|anything|tool|tools|idea|ideas|build|want|need|i|we)$/;
const words=q=>{const w=q.toLowerCase().split(/\s+/).filter(Boolean),k=w.filter(x=>!FILL.test(x));return k.length?k:w};
/* One or many: "doctors" finds the doctor, "cities" the city. Whole words only are changed, never cut to a stump. */
const forms=w=>w.length<5||w[0]==='@'?[w]:w.endsWith('ies')?[w,w.slice(0,-3)+'y']:w.endsWith('es')?[w,w.slice(0,-1),w.slice(0,-2)]:w.endsWith('s')&&!w.endsWith('ss')?[w,w.slice(0,-1)]:w.endsWith('y')?[w,w.slice(0,-1)+'ies']:[w];
const has=(t,q)=>{t=t.toLowerCase();return words(q).every(w=>forms(w).some(f=>t.includes(f)))};
const secOf=p=>p.d?p.d.sec:p.sec||(CH[p.by]?p.by:'');
function match(p,q){const d=p.d,a=acc(p.by)||{},o=p.o,h=o&&HERO[o.hero];
  return has([p.text,a.n,'@'+p.by,d&&d.country,d&&CH[d.sec][0],d&&d.src.join(' '),d&&d.objs.map(o=>o.n).join(' '),d&&d.who,d&&d.mod,o&&o.on.map(x=>x.n+' '+x.by).join(' '),o&&o.src&&o.src.n,h&&h.n,p.v&&p.v.title].filter(Boolean).join(' '),q)}
function results(){if(!Q)return[];const l=posts().filter(p=>!p.re&&visible(p));
  if(Q.k==='sec')return l.filter(p=>secOf(p)===Q.v);
  if(Q.k==='country')return l.filter(p=>p.d&&p.d.country===Q.v);
  if(Q.k==='obj')return l.filter(p=>p.d&&p.d.objs.some(o=>o.n.toLowerCase()===Q.v));
  const all=l.filter(p=>match(p,Q.v)),w=words(Q.v);if(all.length||w.length<2)return all;
  /* no idea has every word: the ones with most of them, never an empty page while something is close */
  const n=new Map(l.map(p=>[p,w.filter(x=>match(p,x)).length])),top=Math.max(0,...n.values());return top?l.filter(p=>n.get(p)===top):[]}
const qLabel=()=>!Q?'':Q.k==='sec'?CH[Q.v][0]:Q.k==='obj'?'#'+tag(Q.v):Q.v;
const tag=n=>n.replace(/[^A-Za-z0-9 ]/g,'').split(' ').filter(Boolean).map(w=>w[0].toUpperCase()+w.slice(1)).join('');

/* pieces */
function arch(s){const W=1000,H=553,n=s.src.length,bh=Math.min(70,(H-150)/n-12);let o=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" font-family="Helvetica,Arial,sans-serif"><rect width="${W}" height="${H}" fill="#fff"/><text x="40" y="50" font-size="15" font-weight="700" fill="#b0771b" letter-spacing="3">THE DESIGN ON ONE PAGE</text><text x="40" y="100" font-size="11" font-weight="700" fill="#6b7280" letter-spacing="2">SOURCES IT READS</text><text x="420" y="100" font-size="11" font-weight="700" fill="#6b7280" letter-spacing="2">ONE OBJECT MODEL</text><text x="760" y="100" font-size="11" font-weight="700" fill="#6b7280" letter-spacing="2">WHO DECIDES</text>`;
  s.src.forEach((x,i)=>{const y=120+i*(bh+12);o+=`<rect x="40" y="${y}" width="270" height="${bh}" rx="8" fill="#fff" stroke="#d1d5db" stroke-width="1.5"/><text x="58" y="${y+bh/2+6}" font-size="17" font-weight="700" fill="#111">${E(x)}</text><path d="M314 ${y+bh/2} L412 ${H/2+10}" stroke="#b0771b" stroke-width="2" fill="none"/>`});
  o+=`<rect x="420" y="${H/2-110}" width="270" height="240" rx="10" fill="#21334d"/><text x="440" y="${H/2-72}" font-size="18" font-weight="700" fill="#fff">${s.objs.length} objects, joined</text>`;
  s.objs.forEach((x,i)=>{o+=`<text x="440" y="${H/2-40+i*26}" font-size="15" fill="#e5e7eb">${E(x)}</text>`});
  o+=`<path d="M694 ${H/2+10} H752" stroke="#b0771b" stroke-width="2"/><rect x="760" y="${H/2-55}" width="200" height="130" rx="10" fill="#faf1e1" stroke="#e6cfa0" stroke-width="1.5"/><text x="778" y="${H/2-18}" font-size="17" font-weight="700" fill="#111">${E(s.who)}</text><text x="778" y="${H/2+10}" font-size="13" fill="#6b5a2e">sees the advice and</text><text x="778" y="${H/2+30}" font-size="13" fill="#6b5a2e">its evidence, then decides</text></svg>`;
  return 'data:image/svg+xml;charset=utf-8,'+encodeURIComponent(o)}
const fig=p=>p.fig?`f/${p.fig}.webp`:p.arch?arch(p.arch):'';
const vpic=v=>v.img||`https://i.ytimg.com/vi/${v.yt}/${v.tall?'oar2':'maxresdefault'}.jpg`;
const pic=p=>p.v?vpic(p.v):p.fig?(p.clip?`clip/${p.fig}.webp`:`ph/${p.fig}.webp`):p.arch?arch(p.arch):p.img||'';
/* A video plays from YouTube inside the post, or opens on X when that is the only place it lives. Nothing loads from YouTube's player before the click. */
function vid(p){const v=p.v,s=`<img src="${E(vpic(v))}" alt="" loading="lazy"><span class="pl">${ic('play',1)}</span><span class="dur">${v.yt?'':'Plays on X \u00b7 '}${E(v.len)}</span>`,n=E(v.title||first(p.text));
  return v.yt?`<button class="md vid${v.tall?' tall':''}" data-a="play" data-id="${E(p.id)}" aria-label="Play the video: ${n}">${s}</button>`:`<a class="md vid" href="${E(v.x)}" target="_blank" rel="noopener" aria-label="Watch on X: ${n}">${s}</a>`}
function media(p){if(p.v)return vid(p);const s=pic(p);if(!s)return'';const id=E(p.id);
  if(!p.d)return`<button class="md${p.img?' up':''}" data-a="zoom" data-id="${id}" aria-label="Open the picture"><img src="${s}" alt="${p.arch?'Reference architecture':'Picture'}" loading="lazy"></button>`;
  return`<div class="md" data-a="zoom" data-id="${id}" role="button" tabindex="0" aria-label="Open the ${p.clip?'simulation':'picture'}: ${E(p.d.t)}">${p.clip?`<video src="clip/${p.fig}.mp4" data-poster="${s}" muted loop playsinline preload="none" aria-label="Simulation of ${E(p.d.t)}"></video><span class="dur" aria-hidden="true">0:12</span>`:`<img src="${s}" alt="${E(p.d.t)}" loading="lazy">`}</div>`}
/* PREVIEW, off unless the address carries ?look=community (Umar, 29 Dec 2026, 10:44 PKT): community ideas should not look as if a
   company page posted them. One Community poster with a group badge; the maker of the open work is named with a picture as its
   creator, never as the one who posted. A maker's picture is used only where heroes.json holds one with a free licence; otherwise initials. */
/* Community ideas go out under one Community account with a photo of real people; the maker is credited in a card, never shown as the poster (Umar, 29 Dec 2026). */
const LOOK=true,MK=false;
const comm=p=>LOOK&&p.o&&!p.o.hero&&!STACK[p.by]&&!BOT[p.by]&&!!(acc(p.by)||{}).ch;
/* A face beside a name is a second link to the same page: a screen reader and the Tab key skip it. */
const PL='tabindex="-1" aria-hidden="true"';
const GROUP='<img class="av" src="/img/community.jpg" alt="" title="Photo: CodeNinja">';
const maker=(o,z='s32')=>{const s=o.src||{n:o.on[0].by,u:o.on[0].u},k=Object.keys(HERO).find(h=>HERO[h].n===s.n&&HERO[h].img),w=(o.who||[]).map(x=>Object.keys(HERO).find(h=>HERO[h].n===x.n&&HERO[h].img)).find(Boolean),h=k||w;
  return{n:s.n,u:s.u,h,pic:h?`<img class="av ${z}" src="${HERO[h].img}" alt="" loading="lazy" title="${E(HERO[h].credit||'')}">`:`<span class="av avl ${z}" style="background:${COL[s.n.length%COL.length]}">${E(s.n.replace(/^the /i,'')[0].toUpperCase())}</span>`}};
function head(p,a){const c=comm(p);if(c&&MK){const m=maker(p.o,'');return`<div class="hd"><a class="nm" href="${E(m.u)}" target="_blank" rel="noopener">${E(m.n)}</a>${host(m.u)?`<span class="h">on ${host(m.u)}</span>`:''}<span class="t">· ${when(p)}</span><button class="mo" data-a="pmenu" data-id="${E(p.id)}" aria-label="More">${ic('dots')}</button></div>`}return`<div class="hd">${c?`<a class="nm" href="#u-community">Community</a>${CH[p.by]?sect(p):`<a class="tag tp" href="#u-${E(p.by)}">${E(acc(p.by).n)}</a>`}`:`<a class="nm" href="#u-${E(a.h)}">${E(a.n)}</a>${affb(a)}${a.hero?'':`<a class="h" href="#u-${E(a.h)}">@${E(a.h)}</a>`}${isArch(p)?`<a class="tag tp" href="#u-${E(p.by)}" title="Reference architectures for this sector">${E(acc(p.by).n)}</a>`:''}`}<span class="t">· ${when(p)}</span>${p.bf?'<span class="tag" title="Built by American Stack from this person\u2019s own post">On their behalf</span>':p.ag?'<span class="tag" title="Shared by this person\u2019s own agent">Agent</span>':BOT[a.h]?'<span class="tag" title="Shared by an AI agent run by American Stack">Agent</span>':''}${p.bf?'' /* one tag only: two pushed the member's name off a phone's screen */:p.o&&!a.hero&&!STACK[a.h]&&!BOT[a.h]&&!c?'<span class="tag" title="Shared by an American Stack community channel">Community</span>':''}${p.pg?'<span class="tag" title="An update from someone building this idea">Progress</span>':''}${p.held?'<span class="tag" title="Only you and the team can see this post until it has been looked at">Waiting for review</span>':''}<button class="mo" data-a="pmenu" data-id="${E(p.id)}" aria-label="More">${ic('dots')}</button></div>`}
function quote(id){const p=post(id);if(!p)return'';const a=acc(p.by);return`<a class="q" href="#i-${E(adr(p))}"><div class="in"><div class="hd">${av(a,'s20')}<span class="nm">${E(a.n)}</span>${affb(a)}<span class="h">@${E(a.h)}</span><span class="t">· ${when(p)}</span></div><div class="tx">${E(p.text)}</div></div>${pic(p)?`<div class="md"><img src="${pic(p)}" alt="" loading="lazy"></div>`:''}</a>`}
const num=n=>n?`<span>${n}</span>`:'<span></span>';
function acts(p){const id=E(p.id),lk=st.like.includes(p.id),bm=st.bm.includes(p.id),rp=st.rp.some(r=>r.id===p.id);
  return`<div class="acts"><button class="ac" data-a="reply" data-id="${id}" aria-label="Reply"><i>${ic('reply')}</i>${num(nRe(p.id))}</button><button class="ac rp${rp?' on':''}" data-a="rmenu" data-id="${id}" aria-label="Repost or build on"><i>${ic('repost')}</i>${num(nRp(p.id))}</button><button class="ac lk2${lk?' on':''}" data-a="like" data-id="${id}" aria-label="I\u2019d build this" title="I\u2019d build this" aria-pressed="${lk}"><i>${ic('build',lk)}</i>${num(nLk(p.id))}</button><span class="acr"><button class="ac bm${bm?' on':''}" data-a="bm" data-id="${id}" aria-label="Bookmark" aria-pressed="${bm}"><i>${ic('bookmark',bm)}</i></button><button class="ac" data-a="share" data-id="${id}" aria-label="Share"><i>${ic('share')}</i></button></span></div>`}
/* A celebration shows the person it celebrates, like a member's post, with a small tag: the wall wrote it, not they (Umar, 28 Dec 2026). */
/* Free posting (Umar, 29 Dec 2026): a member's post stays as written; American Stack makes a second post from it under the
   member's own name, with a path, tags and a rank. It says so, and links the member's own words. */
const built=p=>{if(!p.bf)return'';const o=post(p.bf),a=acc(p.by);return`\n<small class="via bfy">Built by American Stack from ${o?`<a href="#i-${E(adr(o))}">${E(a.n.split(' ')[0])}\u2019s post</a>`:E(a.n.split(' ')[0])+'\u2019s post'}</small>`};
/* In real time (Umar, 29 Dec 2026): the member, and only they, see under their post that an idea is being built from it. */
const making=p=>{const m=(st.making||[]).find(m=>m.post===p.id);return m?`\n<small class="via mkg" role="status">${m.step==='later'?'This one needs more time. If it works out, the idea will show up here by itself.':`Building an idea from your post. ${E(m.step)}\u2026`}</small>`:''};
/* Asked again while something is being built, and in the first minute of a post of their own, also when the page was opened anew: then the finished idea is there without a refresh. */
const justposted=()=>LIVE&&st.me&&st.posts.some(p=>p.by===st.me&&!p.re&&!p.bf&&nowT()-ts(p)<6e4);
let slow=0,owed=0;/* `slow`: one that waits for more time is asked for about once a minute */ /* a finished idea came while they were typing: drawn as soon as they stop */
setInterval(async()=>{if(!LIVE||document.hidden||!(owed||justposted()||st.waits||(st.making||[]).some(m=>m.step!=='later')||(st.making||[]).length&&++slow%8===0))return;
  const typing=()=>document.activeElement&&/TEXTAREA|INPUT/.test(document.activeElement.tagName)||layer.firstChild,had=JSON.stringify(st.making||[]);await sync(1);if(JSON.stringify(st.making||[])!==had)owed=1;if(owed&&!typing()){owed=0;draw(1)}},8000);
const isArch=p=>!!(p.d&&CH[p.by]);   /* a CodeAtoms reference architecture: CodeAtoms is its poster, the sector a small tag */
const shownBy=p=>p.o&&p.o.hero&&HERO[p.o.hero]?acc(p.o.hero):isArch(p)?acc('codeatoms'):acc(p.by);
const sect=p=>`<a class="tag tp" href="#search" data-a="q" data-k="sec" data-v="${E(p.by)}" title="Everything for this sector">${E(acc(p.by).n)}</a>`;
function cell(x){const p=x.p,a=shownBy(p);if(!a)return'';const par=p.re&&post(p.re);
  return`<article class="cell"><div class="p" data-go="i-${E(adr(p))}">${x.rp?`<div class="ctx"><i>${ic('repost')}</i>${x.rp===st.me?'You':E(acc(x.rp).n)} reposted</div>`:''}${comm(p)&&MK?SHB(a):''}<div class="row">${comm(p)?MK?maker(p.o,'').pic:`<a href="#u-community" ${PL}>${GROUP}</a>`:`<a href="#u-${E(a.h)}" ${PL}>${av(a)}</a>`}<div class="col">${head(p,a)}${par?`<div class="re">Replying to <a class="blue" href="#u-${E(par.by)}">@${E(par.by)}</a></div>`:''}<div class="tx">${E(p.text)}${lnk(p)}${built(p)}${making(p)}</div>${media(p)}${p.q?quote(p.q):''}${acts(p)}</div></div></div></article>`}
const SHB=a=>`<div class="ctx shb"><i>${GROUP}</i>Shared by Community · <a href="#u-${E(a.h)}">${E(a.n)}</a></div>`;
const SITE={'huggingface.co':'Hugging Face','github.com':'GitHub','gitlab.com':'GitLab','codeberg.org':'Codeberg','arxiv.org':'arXiv','hackaday.io':'Hackaday','x.com':'X'};
const host=u=>{try{return SITE[new URL(u).hostname]||''}catch(e){return''}};
// Other people's work goes out under their own name, with a link to where they shared it. They have no account here.
const from=o=>{const s=o.src||{n:o.on[0].by,u:o.on[0].u};if(MK&&!o.hero&&!STACK[o.by]&&!BOT[o.by])return'';if(LOOK&&!o.hero&&!STACK[o.by]&&!BOT[o.by]){const m=maker(o);return`\n<span class="mkr">${m.h?`<a href="#u-${E(m.h)}" aria-label="${E((acc(m.h)||m).n)}">${m.pic}</a>`:m.pic}<span class="mt"><small>${o.src?'As shared by':'Open work by'}</small><a href="${E(m.u)}" target="_blank" rel="noopener"><b>${E(m.n)}</b></a>${host(m.u)?' <small class="on">on '+host(m.u)+'</small>':''}</span></span>`}return`\n<small class="via">${o.hero?'<span class="cel">Shared by the community</span> \u00b7 ':''}${o.src?'As shared by':'Open work by'} <a href="${E(s.u)}" target="_blank" rel="noopener">${E(s.n)}</a>${host(s.u)?' on '+host(s.u):''}</small>`};
const ptags=t=>Array.isArray(t)?t.map(x=>`<span class="need">${E(x)}</span>`).join(''):'';      // what a builder must know before they open the path
const olnk=o=>`\n\nBuilt on open work:\n${o.on.map(x=>`<a href="${E(x.u)}" target="_blank" rel="noopener">${E(x.n)}</a> by ${E(x.by)}${x.lic?' \u00b7 '+E(x.lic):''}`).join('\n')}${o.who&&o.who.length?'\nPeople behind it: '+o.who.map(x=>`<a href="${E(x.u)}" target="_blank" rel="noopener">${E(x.n)}</a>`).join(', '):''}${o.path?`\n<a class="ap" href="${o.here?API+'/api':PATHAT}/path/${E(o.id)}" target="_blank" title="Steps your own agent can follow to build this idea">Agent path</a>${ptags(o.path)}`:''}${from(o)}`;
const vlnk=v=>(v.title?`\n<small class="via">Video: ${E(v.title)}</small>`:'')+(v.link?`\n\n<a href="${E(v.link)}" target="_blank" rel="noopener">${E(v.link.replace(/^https:\/\/|\/$/g,''))}</a>`:'');
const lnk=p=>p.v?vlnk(p.v):p.o?olnk(p.o):p.d?`\n\nThe end-to-end architecture is open. Own it and build on top of it:\n<a href="https://codeatoms.ai/${E(p.d.id)}/" target="_blank" rel="noopener">codeatoms.ai/${E(p.d.id)}</a>${p.d.path?`\n<a class="ap" href="${PATHAT}/path/${E(p.d.id)}" target="_blank" title="Steps to build a company around this design with Praxis">Praxis path</a>${ptags(p.d.path)}`:''}`:'';
const feed=(l,empty)=>{if(!l.length)return empty;const k=lkey(),n=MO?LEN[k]||PAGE:l.length;REST=l.length>n?{k,l,n}:null;return l.slice(0,n).map(cell).join('')+(REST?'<div id="more" aria-hidden="true"></div>':'')};
const empty=(h,t,b)=>`<div class="empty"><h2>${h}</h2><p>${t}</p>${b||''}</div>`;
function tabsH(k,items){return`<div class="tabs" role="tablist">${items.map(([v,l])=>`<button role="tab" aria-selected="${tab[k]===v}" data-a="tab" data-k="${k}" data-v="${v}"><span>${l}</span></button>`).join('')}</div>`}
const fbtn=(h,sm=1)=>h===st.me?'':st.fol.includes(h)?`<button class="bl${sm?' sm':''}" data-a="follow" data-h="${E(h)}">Following</button>`:`<button class="bk${sm?' sm':''}" data-a="follow" data-h="${E(h)}">Follow</button>`;
function person(h,bio){const a=acc(h);return`<div class="fr" data-go="u-${E(h)}">${av(a)}<div class="g"><div class="hd"><b class="nm">${E(a.n)}</b>${affb(a)}</div><span>${a.hero?'Open Source Hero':'@'+E(h)}</span>${bio?`<p>${E(a.bio)}</p>`:''}</div>${a.hero?'':fbtn(h)}</div>`}
function composer(){const a=me();if(!a)return'';return`<div class="comp home-comp">${av(a)}<div class="c"><textarea id="ht" rows="1" placeholder="What\u2019s your sovereign idea?" aria-label="Your idea" data-a="open">${E('')}</textarea><div class="tools">${LIVE?'':`<button class="tb" data-a="compose" data-v="img" aria-label="Add a picture">${ic('image')}</button><button class="tb" data-a="compose" data-v="praxis" aria-label="Attach a design from Praxis">${ic('design')}</button>`}<span class="sp"></span><button class="bk" disabled>Post</button></div></div></div>`}

/* trends */
function trends(){const all=posts().filter(p=>!p.re&&visible(p)&&secOf(p)),last=Math.max(...all.map(ts)),rec=all.filter(p=>last-ts(p)<30*864e5),o=[];
  const c={};rec.forEach(p=>c[secOf(p)]=(c[secOf(p)]||0)+1);
  Object.keys(c).sort((a,b)=>c[b]-c[a]).forEach(k=>o.push({k:'sec',v:k,m:'Sector · Trending',t:CH[k][0],n:all.filter(p=>secOf(p)===k).length}));
  return o}
const countries=()=>{const c={};SEED.forEach(p=>c[p.d.country]=(c[p.d.country]||0)+1);return Object.keys(c).sort((a,b)=>c[b]-c[a]).map(k=>({k:'country',v:k,m:'Country',t:k,n:c[k]}))};
const trendCell=(x,i)=>`<button class="tr" data-a="q" data-k="${x.k}" data-v="${E(x.v)}"><small>${i!=null?(i+1)+' · ':''}${x.m}</small><b>${E(x.t)}</b><small>${x.n} ${x.n===1?'idea':'ideas'}</small></button>`;
function mixed(){const t=trends(),o=OBJ.slice(0,3).map(x=>({k:'obj',v:x[0],m:'Shared object · Trending',t:'#'+tag(x[0]),n:x[1]})),c=countries();return[t[0],o[0],t[1],c[0],o[1],t[2],c[1],o[2],t[3],t[4]].filter(Boolean)}

const waiting=()=>dueN()-SHOWN;
/* New posts are announced the way X does it (Umar, 28 Dec 2026): a small pill that floats over the top of the feed with
   the pictures of who posted. It shows only when there really are new posts; its label carries the true count. */
const newwho=w=>{const t=nowT(),l=RAW?RAW.posts.filter(p=>{const a=Date.parse(p.at);return w?a>BUILT&&a<=t:!p.re&&a>SINCE&&a<=BUILT}):[],o=[];
  l.sort((a,b)=>Date.parse(b.at)-Date.parse(a.at)).forEach(p=>{const x=(typeof OPEN!=='undefined'&&OPEN[p.design])||0,a=acc(x.hero||p.by);if(a&&!o.some(y=>y.h===a.h))o.push(a)});return o.slice(0,3)};
const newbar=()=>{const w=waiting(),n=w>0?w:NEWN;if(n<1)return'';const lab=w>0?`Show ${w} new ${w>1?'posts':'post'}`:`${NEWN} new ${NEWN>1?'posts':'post'} since your last visit`;
  return`<div class="newpw"><button class="newp${w>0?'':' seen'}" data-a="fresh" aria-label="${lab}" title="${lab}">${ic('up')}<span class="who">${newwho(w>0).map(a=>av(a,'s24')).join('')}</span><b>posted</b></button></div>`};
setInterval(()=>{if(STATIC&&Math.random()<.1)clock();if(waiting()>0&&route()[0]==='home'&&!document.querySelector('.newp[data-a]')&&!document.querySelector('iframe.vid'))draw(1)},30000);
/* views */
const V={
join(){if(me()){setTimeout(()=>goto('home'),0)}else setTimeout(()=>{if(route()[0]==='join'&&!layer.firstChild)join(/[?&]in=/.test(location.search)?'in':undefined)},0);return CLOSED?'':V.home()},
home(){const l=tab.home==='for'?forYou():following();
  return`<div class="top"><div class="mtop"><button data-a="drawer" aria-label="Menu">${me()?av(me(),'s32'):ic('user')}</button><a class="logo brand" href="#home" aria-label="American Stack">${LOGO}<b>American Stack</b></a></div><h1 class="vh">Home</h1>${tabsH('home',[['for','For you'],['fol','Following']])}${newbar()}</div>${composer()}${feed(l,tab.home==='fol'?empty('Welcome to American Stack','Follow a few channels and people. Their ideas show up here.','<a class="bk" href="#explore">Find channels</a>'):empty('Nothing here yet','Ideas you hide stay hidden. Reset from More.'))}`},
i(id){const p=post(id);if(!p)return bar('Idea')+(LOOKING.startsWith('i=')?empty('One moment\u2026',''):empty('This idea is not here','It may have been removed.'));const a=shownBy(p),d=p.d,par=p.re&&post(p.re);
  const lk=nLk(p.id),rp=nRp(p.id),bm=st.bm.includes(p.id)?1:0;
  let h=bar(p.re?'Reply':'Idea');
  if(par){const pa=acc(par.by);h+=`<article class="cell th ln up"><div class="p" data-go="i-${E(adr(par))}"><div class="row"><a href="#u-${E(pa.h)}" ${PL}>${av(pa)}</a><div class="col">${head(par,pa)}<div class="tx">${E(par.text)}</div>${media(par)}${acts(par)}</div></div></div></article>`}
  h+=`<article class="fp">${comm(p)&&MK?SHB(a):''}<div class="hd2">${comm(p)&&MK?(m=>`${m.pic}<a class="g" href="${E(m.u)}" target="_blank" rel="noopener"><span class="hd"><b class="nm">${E(m.n)}</b></span><span>Open work${host(m.u)?' on '+host(m.u):''}</span></a>`)(maker(p.o,'')):comm(p)?`<a href="#u-community" ${PL}>${GROUP}</a><a class="g" href="#u-community"><span class="hd"><b class="nm">Community</b></span><span>Ideas for ${E(a.n)}</span></a>`:`<a href="#u-${E(a.h)}" ${PL}>${av(a)}</a><a class="g" href="#u-${E(a.h)}"><span class="hd"><b class="nm">${E(a.n)}</b>${affb(a)}</span><span>${a.hero?'Open Source Hero':'@'+E(a.h)}</span></a>${a.hero?'':fbtn(a.h)}`}<button class="rb mut" data-a="pmenu" data-id="${E(p.id)}" aria-label="More">${ic('dots')}</button></div>${par?`<div class="re" style="margin-bottom:8px">Replying to <a class="blue" href="#u-${E(par.by)}">@${E(par.by)}</a></div>`:''}<div class="tx">${E(p.text)}${lnk(p)}${built(p)}${making(p)}</div>${media(p)}${p.q?quote(p.q):''}<div class="when">${when(p,1)}${d?' · '+E(d.country):''}</div>${lk+rp+bm?`<div class="st">${rp?`<span><b>${rp}</b> ${rp===1?'Repost':'Reposts'}</span>`:''}${lk?`<span><b>${lk}</b> would build this</span>`:''}${bm?`<span><b>${bm}</b> Bookmark</span>`:''}</div>`:''}${acts(p)}</article>${building(p)}${lineage(p)}`;
  if(d){const part=(t,last)=>`<article class="cell th${last?'':' ln'}" style="border-bottom:${last?'':'0'}"><div class="p" style="cursor:default"><div class="row">${av(a)}<div class="col"><div class="hd"><span class="nm">${E(a.n)}</span>${affb(a)}<span class="h">@${E(a.h)}</span><span class="t">· ${when(p)}</span></div>${t}</div></div></div></article>`;
    h+=`<div style="border-top:1px solid var(--line)"></div>`+part(`<div class="tx">It reads what the operation already runs: ${E(d.src.join(', '))}.\n\nWho decides: ${E(d.who)}.</div>`)
      +part(`<div class="tx">Three years cost ${E(d.cost)}. It runs on open models: ${E(d.mod)}.\n\nBuilt on ${d.objs.length} objects: ${d.objs.slice(0,8).map(o=>`<a href="#search" data-a="q" data-k="obj" data-v="${E(o.n.toLowerCase())}">#${E(tag(o.n))}</a>`).join(' ')}</div>`)
      +part(`<div class="tx">The complete reference architecture is open.${d.doi?' DOI '+E(d.doi):''}</div><button class="md fig" data-a="zoomarch" data-id="${E(p.id)}" aria-label="Open the reference architecture"><img src="f/${p.fig}.webp" alt="Reference architecture for ${E(d.t)}" loading="lazy"></button>`,1)}
  if(me())h+=`<div class="comp" style="padding-top:8px">${av(me())}<div class="c"><textarea id="rt" rows="1" placeholder="Post your reply" aria-label="Your reply" maxlength="280"></textarea><div class="tools"><span class="sp"></span><button class="bk" data-a="sendreply" data-id="${E(p.id)}">Reply</button></div></div></div>`;
  return h+kids(p.id).map(k=>cell({p:k})).join('')},
u(h){const a=acc(h);if(!a)return bar('Profile')+(LOOKING==='h='+h?empty('One moment\u2026',''):empty('This account doesn\u2019t exist','Try searching for another.'));
  if(a.hero)return heroPage(a);
  const own=posts().filter(p=>h==='community'?comm(p):h==='codeatoms'?p.by===h||isArch(p):CH[h]?p.by===h&&!comm(p):p.by===h);
  const ideas=own.filter(p=>!p.re),isMe=h===st.me;
  const first=ideas.length?new Date(Math.min(...ideas.map(ts))):new Date(LIVE&&ACCTS[h]?ACCTS[h].joined:nowT());
  const sv=ACCTS[h]||{};const fing=LIVE?sv.following||0:isMe?st.fol.length:0,fers=LIVE?sv.followers||0:st.fol.includes(h)?1:0;
  /* A person's page (Umar, 29 Dec 2026): first the ideas of theirs that rank best by impact, then their posts, then what their agent posted. Places only, never a score. */
  const person=!a.co&&!a.ch&&!a.grp&&!CH[h]&&!BOT[h],mine=person?ideas.filter(p=>!p.ag):ideas,bot=person?ideas.filter(p=>p.ag):[],best=person?ideas.filter(p=>p.imp).sort((x,y)=>y.imp-x.imp||ts(y)-ts(x)):[];
  const tabsL=a.co&&!STACK[h]?[['ideas','Ideas'],['aff','Affiliates'],['arch','Architectures']]:(person?[['top','Top ideas'],['ideas','Posts'],['agent','Agent posts']]:[['ideas','Ideas']]).concat([['rep','Replies'],['arch','Architectures']],isMe?[['likes','Would build']]:[]);
  if(!tabsL.some(t=>t[0]===tab.prof))tab.prof=best.length?'top':'ideas';
  let body;
  if(tab.prof==='top')body=feed(best.map(p=>({p})),empty(isMe?'No ranked idea yet':`@${E(h)} has no ranked idea yet`,'Every idea is judged for its impact on the world. The ones that rank best show up here first.',isMe?'<button class="bk" data-a="compose">Share an idea</button>':''));
  else if(tab.prof==='agent')body=feed(bot.sort((x,y)=>ts(y)-ts(x)).map(p=>({p})),empty(isMe?'Your agent hasn\u2019t posted yet':`@${E(h)}\u2019s agent hasn\u2019t posted`,isMe?'Your own agent can share ideas here as you. Its posts carry a small Agent tag.':'Ideas their agent shares show up here.',isMe&&LIVE&&AGENTS?'<button class="bk" data-a="agentkeys">Let your agent post</button>':''));
  else if(tab.prof==='ideas'){const rp=isMe?st.rp.map(r=>({p:post(r.id),t:r.ts,rp:h})).filter(x=>x.p):[];
    body=feed(mine.map(p=>({p,t:ts(p)})).concat(rp).sort((x,y)=>y.t-x.t),empty(isMe?'Share your first idea':CH[h]?'No reference architecture yet':`@${E(h)} hasn\u2019t posted`,isMe?'Say it in two or three easy lines and attach its reference architecture.':CH[h]?'Community ideas for this sector are under Community.':'When they do, their ideas will show up here.',isMe?'<button class="bk" data-a="compose">Share an idea</button>':''))}
  else if(tab.prof==='rep')body=feed(own.filter(p=>p.re).sort((x,y)=>ts(y)-ts(x)).map(p=>({p})),empty(isMe?'You haven\u2019t replied yet':`@${E(h)} hasn\u2019t replied`,'Replies show up here.'));
  else if(tab.prof==='arch'){const m=ideas.filter(fig);body=m.length?`<div class="grid">${m.map(p=>`<button data-go="i-${E(adr(p))}" aria-label="${E(p.text)}"><img src="${fig(p)}" alt="" loading="lazy"></button>`).join('')}</div>`:empty('No architectures yet','Reference architectures attached to ideas show up here.')}
  else if(tab.prof==='likes')body=feed(st.like.map(post).filter(Boolean).map(p=>({p})),empty('Nothing here yet','Tap the hammer on an idea you\u2019d build. It shows up here.'));
  else body=(h==='codeatoms'?['umar',...live()]:[st.me].filter(Boolean)).map(x=>person(x,1)).join('');
  return bar(a.n,`${ideas.length} ${ideas.length===1?'idea':'ideas'}`)+(a.cover?`<img class="cover" src="${a.cover}" alt="">`:'<div class="cover"></div>')+`<div class="pf"><div class="r1">${av(a,'big')}${isMe||a.mine?`<button class="bl" data-a="${a.mine?'co':'edit'}" data-h="${E(h)}">Edit profile</button>`:a.grp?'':fbtn(h,0)}</div><h2>${E(a.n)}${affb(a)}</h2><div class="mut">@${E(h)}</div><div class="bio">${E(a.bio)}</div><div class="meta">${CH[h]?`<span>${ic('building')}Sector of CodeAtoms</span>`:a.ch||a.grp?`<span>${ic('building')}Run by American Stack</span>`:a.co?`<span>${ic('building')}Company</span>`:a.org?`<span>${ic('building')}${E(a.org)}</span>`:''}${a.link?`<span>${ic('link')}<a class="blue lk" href="https://${a.link}/" target="_blank" rel="noopener">${a.link}</a></span>`:''}<span>${ic('cal')}Joined ${MONL[first.getMonth()]} ${first.getFullYear()}</span></div>${rep(h,ideas)}<div class="ff">${fing?`<span><b>${fing}</b> Following</span>`:''}${fers?`<span><b>${fers}</b> ${fers===1?'Follower':'Followers'}</span>`:''}</div></div>${tabsH('prof',tabsL)}${body}`},
explore(){const sb=`<div class="top"><h1 class="vh">Explore</h1><div class="bar"><label class="srb" style="flex:1">${ic('search')}<input id="q" type="search" placeholder="Search" aria-label="Search" value="${Q&&Q.k==='q'?E(Q.v):''}"></label></div>`;
  if(Q){const l=results();const ppl=Q.k==='q'?[...new Set(allAcc().concat(Object.keys(HERO)))].filter(h=>{const a=acc(h);return has(a.n+(a.hero?' ':' @'+h+' ')+a.bio,Q.v)}):Q.k==='sec'?[Q.v]:[];
    let b;if(tab.srch==='top')b=(ppl.length?`<div class="sec">People</div>${ppl.slice(0,3).map(h=>person(h,1)).join('')}<div class="cell"></div>`:'')+feed(l.map(p=>({p})),ppl.length?'':empty(`No results for \u201c${E(qLabel())}\u201d`,'Try another word, like water, rail or work order.'));
    else if(tab.srch==='latest')b=feed(l.slice().sort((x,y)=>ts(y)-ts(x)).map(p=>({p})),empty('No ideas yet','Yours could be the first.'));
    else if(tab.srch==='people')b=ppl.map(h=>person(h,1)).join('')||empty('No people found','Try a sector, like rail.');
    else b=l.filter(fig).length?`<div class="grid">${l.filter(fig).map(p=>`<button data-go="i-${E(adr(p))}" aria-label="${E(p.text)}"><img src="${fig(p)}" alt="" loading="lazy"></button>`).join('')}</div>`:empty('No architectures','Try another word.');
    return`<div class="top"><h1 class="vh">Search results for ${E(qLabel())}</h1><div class="bar"><button class="rb" data-a="clearq" aria-label="Back">${ic('back')}</button><label class="srb" style="flex:1">${ic('search')}<input id="q" type="search" placeholder="Search" aria-label="Search" value="${E(qLabel())}"></label></div>${tabsH('srch',[['top','Top'],['latest','Latest'],['people','People'],['arch','Architectures']])}</div>${b}`}
  let b;if(tab.exp==='trend')b=mixed().map(trendCell).join('');
  else if(tab.exp==='sec')b=live().map(k=>person(k,1)).join('');
  else if(tab.exp==='ppl')b=members().map(h=>person(h,1)).join('')||empty('Nobody here yet','People who join show up here.');
  else if(tab.exp==='ctry')b=countries().map(x=>trendCell(x)).join('');
  else b=OBJ.slice(0,20).map(x=>trendCell({k:'obj',v:x[0],m:'Shared object',t:'#'+tag(x[0]),n:x[1]})).join('');
  return sb+tabsH('exp',[['trend','Trending'],['sec','Sectors'],...(LIVE&&!STATIC?[['ppl','People']]:[]),['ctry','Countries'],['obj','Objects']])+`</div>`+b},
notifications(){if(!me())return bar('Notifications')+empty('Join to get notifications','When someone replies to you, follows you or builds your idea, you\u2019ll find it here.','<button class="bk" data-a="join">Join</button>');
  const all=notes(),l=tab.noti==='all'?all:all.filter(x=>x.k==='men');st.seen=all.length?ts(all[0].p):st.seen;if(LIVE)told(st.me,st.seen);save();
  const top=seeking().slice(0,3),dig=tab.noti==='all'&&top.length?`<section class="lin dig"><h2>Highest impact ideas now</h2>${top.map((p,i)=>`<a class="lr" href="#i-${E(adr(p))}"><small>${i+1}</small><span>${E((p.d?p.d.t:p.text).slice(0,110))}</span></a>`).join('')}</section>`:'';
  const b=dig+(l.map(({p,k,to})=>{const a=k==='mine'?acc('americanstack'):acc(p.by)||{h:p.by,n:p.by};return`<article class="cell nt" data-go="${E(to||'i-'+adr(p))}" data-k="${k}"><i>${ic(k==='fol'?'bell':k==='got'?'user':['grew','mine','bld','mate'].includes(k)?'build':'reply',1)}</i><div class="g2">${av(a,'s32')}<p><b>${E(a.n)}</b> ${NOTE[k]} <span class="mut">· ${when(p)}</span></p><div class="tx">${E(p.text)}</div></div></article>`}).join('')||(tab.noti==='all'?empty('Nothing to see here yet','When someone replies to your idea, builds on it or shares progress, you\u2019ll find it here.','<a class="bk" href="#explore">Find channels</a>'):empty('Nothing to see here yet','When someone mentions you, you\u2019ll find it here.')));
  return`<div class="top"><div class="bar"><h1>Notifications</h1></div>${tabsH('noti',[['all','All'],['men','Mentions']])}</div>${b}`},
review(){if(!st.admin)return bar('Review')+empty('Only for the team','This page is for the people who look after the platform.');
  if(!REVIEW){api('GET','/api/admin/review').then(j=>{REVIEW=j?j.posts:[];OUT=j&&j.suspended||[];if(route()[0]==='review')draw()});return bar('Review')+empty('Loading','')}
  const WHY={links:'Waiting: links',words:'Waiting: a word on the list',reports:'Waiting: reported by several people'},R={spam:'spam',abuse:'abuse',false:'false or misleading',other:'something else'};
  return bar('Review',REVIEW.length+' to look at')+(REVIEW.length?REVIEW.map(p=>{const a=acc(p.by)||{h:p.by,n:p.by},n=Object.entries(p.reports||{}).map(([k,v])=>v+' '+(R[k]||k)).join(', ');
    return`<article class="cell rv"><div><div class="hd"><a class="nm" href="#u-${E(a.h)}">${E(a.n)}</a><a class="h" href="#u-${E(a.h)}">@${E(a.h)}</a></div><p class="tx">${E(p.text)}</p><p class="mut">${E([WHY[p.held],n&&'Reports: '+n].filter(Boolean).join(' \u00b7 '))}</p><div class="rvb"><button class="bk" data-a="release" data-id="${E(p.id)}">Let it through</button><button class="bw" data-a="remove" data-id="${E(p.id)}">Remove the post</button><button class="bw" data-a="suspend" data-v="${E(p.by)}">Suspend @${E(p.by)}</button></div></div></article>`}).join(''):empty('Nothing to review','Posts that wait and posts people report will show here.'))+(OUT.length?`<div class="sec">Suspended accounts</div>`+OUT.map(a=>`<article class="cell rv"><div><div class="hd"><span class="nm">${E(a.n)}</span><span class="h">@${E(a.h)}</span></div><div class="rvb"><button class="bw" data-a="unsuspend" data-v="${E(a.h)}">Let @${E(a.h)} back in</button></div></div></article>`).join(''):'')},
bookmarks(){return bar('Bookmarks',me()?'@'+st.me:'')+feed(st.bm.map(post).filter(Boolean).map(p=>({p})),empty('Save ideas for later','Bookmark ideas to easily find them again in the future.'))},
companies(){const mine=st.co.map(c=>c.h);
  return bar('Companies')+`<div class="sec">Build your company in the open</div><p style="padding:0 16px 12px" class="mut">A company page gets a square picture, and its people carry its badge next to their name.</p><div style="padding:0 16px 16px">${LIVE?'<span class="mut">Company pages open soon. Your company name already shows on your profile.</span>':'<button class="bk" data-a="co">Create a company page</button>'}</div><div class="cell"></div>${mine.length?`<div class="sec">Your pages</div>${mine.map(h=>person(h,1)).join('')}<div class="cell"></div>`:''}<div class="sec">Companies</div>${['codeatoms',...Object.keys(STACK)].map(h=>person(h,1)).join('')}`},
marketplace(){return bar('Freedom Marketplace','Finished products on open source stacks')+`<p class="mk-in">Finished products that securely connect open models to real applications. Bring any open weight model, keep it inside your own walls and put it to work.</p><div class="mk">${TOOLS.map(t=>`<article class="mkc"><svg class="mkp" viewBox="0 0 320 150" aria-hidden="true">${t.pic}</svg><div class="mkb"><h2>${t.n}</h2><p>${t.what}</p><p class="mut"><b>Build with it:</b> ${t.make}</p><p class="mks"><span class="tag">${t.open}</span>${t.how}</p><div class="mka">${t.go.map(([l,u],i)=>`<a class="${i?'bl':'bk'} sm" href="${u[0]==='/'?PATHAT+u:u}"${u[0]==='/'?'':' target="_blank" rel="noopener"'} aria-label="${l}: ${t.n}">${l}</a>`).join('')}</div></div></article>`).join('')}</div>`},
platform(){return bar('Platform','codeatoms.ai')+`<img class="cover" src="img/ch/hero.webp" alt=""><div class="sec">Sovereign AI for the physical world</div><p style="padding:0 16px 12px" class="mut">The platform behind the ideas. Every page keeps its address.</p>${[['CodeAtoms','The platform\u2019s own homepage','platform'],['Praxis','Design a system','praxis'],['Hyper Ontology','Bring the design to life','hyper-ontology'],['Hyper Pragma','Run governed agents on it','hyper-pragma'],['Hyper Engram','Give it memory','hyper-engram'],['Infinity Founders','Start your own company','infinity-founders'],['Research','All 52 reference architectures','sovereign-ai-reference-architectures']].map(x=>`<a class="li cell" href="https://codeatoms.ai/${x[2]}/" target="_blank" rel="noopener"><span class="g"><b>${x[0]}</b><span>${x[1]}</span></span>${ic('chev')}</a>`).join('')}`}
};
function heroPage(a){const own=posts().filter(p=>p.o&&(p.o.hero===a.h||p.o.on.some(x=>x.by===a.n))).sort((x,y)=>ts(y)-ts(x)),first=a.n.split(' ')[0];
  return bar(a.n,'Open Source Hero')+'<div class="cover"></div>'+`<div class="pf"><div class="r1">${av(a,'big')}<a class="bl" href="${CLAIM}" target="_blank" rel="noopener">Claim or remove this page</a></div><h2>${E(a.n)}</h2><div class="mut"><span class="tag" style="margin:0">Open Source Hero</span></div><div class="bio">${E(a.bio)}</div><p class="hero-note">The community made this page to celebrate ${E(first)}\u2019s open work. ${E(first)} did not make it and does not post here. Is this you? <a class="blue" href="${CLAIM}" target="_blank" rel="noopener">Claim it or ask us to remove it</a>.</p>${a.credit?`<p class="mut" style="font-size:12px;margin:6px 0 0">Picture: ${E(a.credit)}</p>`:''}<div class="meta">${a.links.map(l=>`<span>${ic('link')}<a class="blue lk" href="${E(l.u)}" target="_blank" rel="noopener">${E(l.n)}</a></span>`).join('')}</div></div><div class="sec">Celebrated work</div>${feed(own.map(p=>({p})),empty('Nothing here yet','Ideas built on this person\u2019s open work show up here.'))}`}
const bar=(t,s)=>`<div class="top"><div class="bar"><button class="rb" data-a="back" aria-label="Back">${ic('back')}</button><h1>${E(t)}${s?`<small>${E(s)}</small>`:''}</h1></div></div>`;
/* The people here, the newest first: a town square where nobody can be found is an empty one (Umar, 29 Dec 2026). */
const members=()=>Object.keys(ACCTS).filter(h=>ACCTS[h].kind==='person'&&h!==st.me&&!st.mute.includes(h)).sort((a,b)=>Date.parse(ACCTS[b].joined)-Date.parse(ACCTS[a].joined)).slice(0,200);
const live=()=>Object.keys(CH).concat(Object.keys(TOPIC),Object.keys(STACK)).filter(k=>posts().some(p=>p.by===k&&!(CH[k]&&comm(p))));
/* What brings a person back (Umar, 28 Dec 2026): someone replied to your idea, built on it, or shared progress on an
   idea you build; then new ideas from who you follow. All from real posts, nothing invented. */
const NOTE={reply:'replied to your idea',grew:'built on your idea',prog:'shared progress on your idea',team:'shared progress on an idea you are building',men:'mentioned you',fol:'shared a new idea',mine:'built this from your post. It is ranked and has steps to build it',bld:'is building your idea',mate:'is building the same idea as you',got:'follows you'};
function notes(){if(!me())return[];const m=st.me,now=nowT(),out=[];
  posts().forEach(p=>{if(p.by===m&&p.bf&&ts(p)<=now)out.push({p,k:'mine'});if(p.by===m||ts(p)>now)return;const par=p.re&&post(p.re),from=p.q&&post(p.q);let k;
    if(par&&par.by===m)k=p.pg?'prog':'reply';else if(from&&from.by===m)k='grew';else if(p.pg&&st.build.includes(p.re))k='team';
    else if(new RegExp('(^|[^a-z0-9_])@'+m+'(?![a-z0-9_])','i').test(p.text||''))k='men';else if(!p.re&&st.fol.includes(p.by))k='fol';
    if(k)out.push({p,k})});
  /* what is not a post: someone joined an idea of theirs or one they build, or follows them (/api/state, me.news) */
  st.news.forEach(x=>{const p=x.post&&post(x.post);if(acc(x.h)&&!st.mute.includes(x.h)&&(!x.post||p))out.push({k:x.k==='follow'?'got':p.by===m?'bld':'mate',h:x.h,p:{id:x.h,ts:Date.parse(x.at),by:x.h,text:p?p.text:''},to:p?'i-'+adr(p):'u-'+x.h})});
  return out.sort((a,b)=>ts(b.p)-ts(a.p)).slice(0,40)}
/* The time of the newest notification they read, kept in this browser: the count came back with every visit. */
const told=(h,t)=>{const k='tof.told.'+h;try{if(t)localStorage.setItem(k,t);return+localStorage.getItem(k)||0}catch(e){return t||0}};
const unread=()=>notes().filter(x=>ts(x.p)>st.seen).length;

/* chrome */
/* Clean addresses (Umar, 28 Dec 2026): /home, /<name>, /i/<post>, like X. Inside, a place is still a key such as u-rail.
   Old links with a hashtag (/#u-rail) keep working: they are turned into the clean address on arrival. */
const VIEWS=['home','explore','notifications','bookmarks','companies','marketplace','platform','search','review','join'];
const key2path=k=>{k=k||'home';const i=k.indexOf('-'),v=i>0?k.slice(0,i):k,a=i>0?k.slice(i+1):'';return v==='u'?'/'+a:v==='i'?'/i/'+a:'/'+k};
const path2key=p=>{try{p=decodeURIComponent(p)}catch(e){}const s=p.replace(/\.html$/,'').split('/').filter(Boolean);if(!s.length||s[0]==='index')return'home';
  return s[0]==='i'&&s[1]?'i-'+s[1]:VIEWS.includes(s[0])?s[0]:'u-'+s[0]};
const oldkey=()=>{const h=location.hash.slice(1),v=h.split('-')[0];return h&&(VIEWS.includes(h)||(v==='u'||v==='i')&&h.length>2)?h:''};
const CLEAN=location.protocol.startsWith('http');   // a file opened from disk keeps the hashtag
let RK=CLEAN?(oldkey()||path2key(location.pathname)):(location.hash.slice(1)||'home');
if(CLEAN&&location.pathname+location.hash!==key2path(RK))history.replaceState(null,'',key2path(RK)+location.search);
const rkey=()=>CLEAN?RK:(location.hash.slice(1)||'home');
function goto(k){if(k===rkey())return;for(const x in LEN)if(x.startsWith(k+'|'))delete LEN[x];if(!CLEAN){location.hash=k;return}RK=k;history.pushState(null,'',key2path(k));scrollTo(0,0);onroute()}
function route(){const h=rkey();const i=h.indexOf('-');const v=i>0?h.slice(0,i):h,arg=i>0?decodeURIComponent(h.slice(i+1)):'';if(CLOSED&&v!=='i')return['join',''];return V[v]?[v,arg]:h==='search'?['explore','']:['home','']}
function nav(){const[v,arg]=route(),m=me(),n=unread();
  const items=[['home','Home','home'],['explore','Explore','search']].concat(m?[['notifications','Notifications','bell'],['bookmarks','Bookmarks','bookmark']]:[],[['companies','Companies','building'],['marketplace','Freedom Marketplace','store']],m?[['u-'+st.me,'Profile','user']]:[],st.admin?[['review','Review','sad']]:[]);
  const on=k=>k===v||(k==='u-'+st.me&&v==='u'&&arg===st.me);
  $('#nav').innerHTML=`<div><a class="logo brand" href="#home" aria-label="American Stack" title="American Stack">${LOGO}<b>American Stack</b></a><nav aria-label="Main">${items.map(([k,l,i])=>`<a class="ni${on(k)?' on':''}" href="#${k}" aria-label="${l}"><span>${ic(i,on(k)&&i!=='search')}${k==='notifications'&&n&&v!=='notifications'?`<span class="dot">${n}</span>`:''}<b${l.length>14?' class="long"':''}>${l}</b></span></a>`).join('')}<a class="ni" href="${PATHAT}/overview/" aria-label="Overview of American Stack" title="Overview of American Stack"><span>${ic('globe')}<b>Overview</b></span></a><a class="ni" href="https://codeatoms.ai/" aria-label="CodeAtoms website" title="The CodeAtoms website"><span>${ic('globe')}<b>CodeAtoms</b></span></a><a class="ni" href="about-us/" aria-label="About us"><span>${ic('user')}<b>About us</b></span></a><button class="ni" data-a="moremenu" aria-label="More"><span>${ic('more')}<b>More</b></span></button></nav>${m?`<button class="post-b" data-a="compose" aria-label="Post">${ic('pen')}<em style="font-style:normal">Post</em></button><button class="acct" data-a="acctmenu" aria-label="Account">${av(m)}<span class="g"><b>${E(m.n)}</b><span>@${E(m.h)}</span></span>${ic('dots')}</button>`:`<button class="post-b" data-a="join" aria-label="Join">${ic('plus')}<em style="font-style:normal">Join</em></button>`}</div>`;
  $('#bot').innerHTML=[['home','home'],['explore','search']].concat(m?[['notifications','bell'],['bookmarks','bookmark']]:[['companies','building']],[['marketplace','store']]).map(([k,i])=>`<a href="#${k}" class="${k===v?'on':''}" aria-label="${k}">${ic(i,k===v&&i!=='search')}${k==='notifications'&&n&&v!=='notifications'?`<span class="dot">${n}</span>`:''}</a>`).join('')}
/* Only what is true: a count is people who pressed "I'd build this", and a lineage is a post that was really built on another. */
const builtOn=id=>st.posts.filter(p=>p.q===id);
// Ordered by impact on the world (p.imp, from the ranking work), never by likes or by who follows whom (Umar, 28 Dec 2026). Newest first until scores exist.
/* Every idea is judged, but only ideas from people and the community compete in the box: no company page, no agent (Umar, 28 Dec 2026).
   One exception (Umar, 29 Dec 2026): an idea built from what a member wrote themselves (p.bo) competes, because the idea is theirs. Built from their agent's post, it does not. The box says so. */
const seeking=()=>posts().filter(p=>!p.re&&!(p.o&&p.o.hero)&&!acc(p.by).co&&!BOT[p.by]&&(!p.ag||p.bo)&&!p.v&&!p.d /* the ten designs are a company's own ideas: scored and on the wall, not in the competition (Umar, 28 Dec 2026) */ &&(p.o||!acc(p.by).ch)).sort((a,b)=>(b.imp||0)-(a.imp||0)||ts(b)-ts(a));
const first=t=>{const m=String(t).match(/^.{20,110}?[.?!](?=\s|$)/);return m?m[0]:String(t).slice(0,110)};
const BOXT='Highest impact ideas';   /* the wall's answer to trends: ideas in order of impact on the world, never likes (Umar, 28 Dec 2026) */
const problemCell=(p,i)=>{const n=nLk(p.id),a=acc(p.by);return`<a class="tr" href="#i-${E(adr(p))}"><small class="rk">${i+1}</small><b>${E(p.d?p.d.t:first(p.text))}</b>${p.why?`<small>${E(p.why)}</small>`:''}<small class="by">${comm(p)?`Shared by Community \u00b7 ${E(a.n)}`:isArch(p)?'Shared by CodeAtoms <span class="h">@codeatoms</span>':`Shared by ${E(a.n)} <span class="h">@${E(a.h)}</span>`}${p.bf?' \u00b7 built from their post':''}${p.o?' \u00b7 work by '+E((p.o.src||p.o.on[0]).n&&p.o.src?p.o.src.n:p.o.on[0].by):''}</small><small>${n?n+(n===1?' person would build this':' people would build this'):'Be the first to build this'}</small></a>`};
const grown=()=>{const n={};st.posts.forEach(p=>{if(p.q)n[p.q]=(n[p.q]||0)+1});return SEED.slice().sort((a,b)=>(n[b.id]||0)-(n[a.id]||0)||ts(b)-ts(a))}; /* counted once: asking every post again for each comparison made every press slower as the wall grew (1 Jan 2027, tests/eval_live.js) */
const grownCell=p=>{const n=builtOn(p.id).length;return`<div class="tr gr"><a href="#i-${E(adr(p))}"><b>${E(p.d.t)}</b><small>${n?n+(n===1?' idea grew from this':' ideas grew from this'):'Nothing has grown from this yet'}</small></a><button class="bk sm" data-a="buildon" data-id="${E(p.id)}">Build on</button></div>`};
/* "I'm building this" (Umar, 28 Dec 2026): people join an idea as builders and show progress under it. Only real people, real updates. */
function building(p){if(p.re||p.v||(p.o&&p.o.hero))return'';const bs=(p.bl||[]).map(acc).filter(Boolean),mine=st.build.includes(p.id),id=`data-id="${E(p.id)}"`;
  const ups=st.posts.filter(x=>x.re===p.id&&x.pg).sort((a,b)=>a.ts-b.ts);
  return`<section class="lin bld"><h2>Builders</h2>${bs.length?`<div class="bl">${bs.slice(0,12).map(a=>`<a href="#u-${E(a.h)}" title="${E(a.n)}" aria-label="${E(a.n)}">${av(a,'s32')}</a>`).join('')}<span class="mut">${bs.length===1?'1 person is':bs.length+' people are'} building this</span></div>`:'<p class="mut">Nobody is building this yet. Be the first.</p>'}<div class="rvb"><button class="${mine?'bw':'bk'}" data-a="build" ${id} aria-pressed="${mine}">${mine?'You are building this':'I\u2019m building this'}</button><button class="bw" data-a="praxis" ${id}>Design it in Praxis</button></div>${mine&&LIVE?`<div class="pgc"><textarea id="pgt" rows="2" maxlength="280" placeholder="Share your progress" aria-label="Your progress"></textarea><button class="bk" data-a="sendprogress" ${id}>Post progress</button></div>`:''}${ups.length?`<h2 style="margin-top:14px">Progress</h2>`+ups.map(u=>{const a=acc(u.by);return`<a class="lr" href="#i-${E(adr(u))}"><small>${when(u)}</small><span><b>${E(a?a.n:u.by)}</b> ${E(u.text.slice(0,140))}</span></a>`}).join(''):''}</section>`}
/* What comes back to someone who shares (Umar, 29 Dec 2026: "their value is reputation"): how many people build their ideas and
   what grew from them. Real people and real posts only, never a score, and nothing at all while there is nothing to say. */
const rep=(h,ideas)=>{const ids=new Set(ideas.map(p=>p.id)),b=new Set(ideas.flatMap(p=>p.bl||[]).filter(x=>x!==h)).size,g=st.posts.filter(p=>p.q&&ids.has(p.q)&&p.by!==h).length;
  return b||g?`<div class="ff rep">${b?`<span><b>${b}</b> ${b===1?'person is':'people are'} building ${b===1?'an idea':'ideas'} of theirs</span>`:''}${g?`<span><b>${g}</b> ${g===1?'idea':'ideas'} grew from theirs</span>`:''}</div>`:''};
function lineage(p){const from=p.q&&post(p.q),kids=builtOn(p.id);if(!from&&!kids.length&&!p.d)return'';
  const row=(x,l)=>{const a=acc(x.by);return`<a class="lr" href="#i-${E(adr(x))}"><small>${l}</small><span><b>${E(a?a.n:x.by)}</b> ${E((x.d?x.d.t:x.text).slice(0,90))}</span></a>`};
  return`<section class="lin"><h2>Lineage</h2>${from?row(from,'Grew from'):''}${kids.map(k=>row(k,'Grew into')).join('')}${!kids.length?`<p class="mut">Nothing has grown from this yet. <button class="blue" data-a="buildon" data-id="${E(p.id)}">Build on it</button></p>`:''}</section>`}
function side(){const[v]=route(),m=me();
  const sug=['codeatoms',...live()].filter(h=>!st.fol.includes(h)).slice(0,3);
  $('#side').innerHTML=`<div>${v==='explore'?'':`<div class="sr"><label>${ic('search')}<input id="sq" type="search" placeholder="Search" aria-label="Search"></label></div>`}<section class="box"><h2>American Stack</h2><p>Technologies of freedom: open ideas for sovereign AI in the physical world. Each one comes with its reference architecture.</p><button class="bk${m?'':' bb'}" data-a="${m?'compose':'join'}">${m?'Share your idea':'Join'}</button></section>${CLOSED?'':`<section class="box"><h2>${BOXT}</h2>${seeking().slice(0,4).map(problemCell).join('')}<a class="more" href="#explore">Show more</a></section><section class="box"><h2>Build on this</h2>${grown().slice(0,3).map(grownCell).join('')}</section>` /* a visitor holds one shared idea: a box that calls it number 1 would say what is not true */}<div class="foot"><a href="about-us/">About us</a><a href="rules/">Rules</a><a href="terms/">Terms</a><a href="privacy/">Privacy</a><a href="#platform">Platform</a><a href="https://codeatoms.ai/praxis/" target="_blank" rel="noopener">Praxis</a><a href="https://codeatoms.ai/infinity-founders/" target="_blank" rel="noopener">Infinity Founders</a><a href="https://codeatoms.ai/sovereign-ai-reference-architectures/" target="_blank" rel="noopener">Research</a><span>© 2026 CodeAtoms</span></div></div>`}
/* A press on a button redraws the page. While a video plays, only the buttons change, or the player would start over. */
function playing(html){if(!$('#main iframe.vid'))return false;const t=document.createElement('div');t.innerHTML=html;
  const a=[...document.querySelectorAll('#main .acts')],b=[...t.querySelectorAll('.acts')],id=x=>x.querySelector('[data-id]').dataset.id;
  if(a.length!==b.length||a.some((x,i)=>id(x)!==id(b[i])))return false;a.forEach((x,i)=>x.replaceWith(b[i]));return true}
/* The tab says where you are, in the same words as each address's own page (build_static.py). */
const NAMES={explore:'Explore',companies:'Companies',platform:'Platform',marketplace:'Freedom Marketplace',notifications:'Notifications',bookmarks:'Bookmarks',review:'Review'};
function title(v,arg){const p=v==='i'&&post(arg),a=v==='u'?acc(arg):p&&acc(p.by);
  return v==='u'&&a?`${a.n} (@${arg}) / American Stack`:a?`${a.n} on American Stack`:NAMES[v]?NAMES[v]+' / American Stack':'American Stack'}
/* Words being written on an idea's page (a reply, a progress update) stay when the page is drawn again, which happens a moment
   after any press, once the server has answered. Before 29 Dec 2026 they were wiped. Only for the same idea; what was sent is emptied first. */
const WRITE=['rt','pgt'],boxOf=e=>{const b=e.closest('.comp,.pgc'),x=b&&b.querySelector('[data-id]');return x?x.dataset.id:''};
const written=()=>WRITE.map(i=>$('#'+i)).filter(e=>e&&(e.value||e===document.activeElement)).map(e=>({i:e.id,p:boxOf(e),t:e.value,h:e.style.height,f:e===document.activeElement,a:e.selectionStart,b:e.selectionEnd}));
const rewrite=l=>l.forEach(o=>{const e=$('#'+o.i);if(!e||boxOf(e)!==o.p)return;e.value=o.t;e.style.height=o.h;if(o.f){e.focus({preventScroll:true});e.setSelectionRange(o.a,o.b)}});
/* Empties the box only if it is still the one that was sent: by then the person may be writing under another idea. */
const sentoff=(i,el,t)=>{const e=$('#'+i);if(e&&boxOf(e)===el.dataset.id&&e.value.trim()===t)e.value=''};
function draw(keep){const[v,arg]=route(),y=scrollY,w=written(),on=document.activeElement,at=on&&on.matches(PRESS)?place(on):null;document.body.dataset.d=st.d;REST=null;document.title=title(v,arg);
  look();nav();side();if(!(keep&&playing(V[v](arg)))){$('#main').innerHTML=V[v](arg);rewrite(w)}
  if(CLEAN)tidy(document);refocus(at);
  let j=$('#joinbar');if(!me()&&!j){j=document.createElement('div');j.id='joinbar';j.className='join';j.setAttribute('role','region');j.setAttribute('aria-label','Join American Stack');j.innerHTML='<div><div class="g"><b>Open-source your sovereign ideas</b><span>People on American Stack see new ideas first.</span></div>'+(LIVE?'':'<button data-a="praxisin" style="background:none;color:#fff;border:1px solid rgba(255,255,255,.6)">Sign in with Praxis</button>')+'<button data-a="join">'+(LIVE?(STATIC||SIGNIN||EMAILIN||Object.values(WAYS).some(Boolean)?'Join':'Opens soon'):'Join')+'</button></div>';document.body.appendChild(j)}else if(me()&&j)j.remove();
  let f=$('.fab');if(!f){f=document.createElement('button');f.className='fab';f.setAttribute('aria-label','Post');f.innerHTML=ic('pen');document.body.appendChild(f)}f.dataset.a=me()?'compose':'join';
  scrollTo(0,keep?y:0);watch()}
const IO='IntersectionObserver'in window?new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.intersectionRatio>=.6){if(!matchMedia('(prefers-reduced-motion:reduce)').matches){const pr=v.play();if(pr)pr.catch(()=>{})}}else v.pause()}),{threshold:[0,.6]}):null;
/* A video's picture is fetched when the video comes near the screen: browsers have no lazy loading for it. */
const near=v=>{if(v.dataset.poster){v.poster=v.dataset.poster;delete v.dataset.poster}};
const PO='IntersectionObserver'in window?new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){near(e.target);PO.unobserve(e.target)}}),{rootMargin:'900px 0px'}):null;
/* Long lists are drawn a screenful at a time, and grow as the reader comes near the end. Back finds the same length again. */
const PAGE=16,LEN={};let REST=null;
const lkey=()=>[rkey(),tab.home,tab.prof,tab.srch,Q?Q.k+Q.v:''].join('|');
const MO='IntersectionObserver'in window?new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting))more()},{rootMargin:'1500px 0px'}):null;
function more(){const e=$('#more');if(!e||!REST)return;const add=REST.l.slice(REST.n,REST.n+PAGE);REST.n+=add.length;LEN[REST.k]=REST.n;e.insertAdjacentHTML('beforebegin',add.map(cell).join(''));if(REST.n>=REST.l.length){e.remove();REST=null}watch()}
function watch(){seewatch();if(MO){MO.disconnect();const e=$('#more');if(e)MO.observe(e)}
  if(PO){PO.disconnect();document.querySelectorAll('main video[data-poster]').forEach(v=>PO.observe(v))}else document.querySelectorAll('main video').forEach(near);
  if(IO){IO.disconnect();document.querySelectorAll('main video').forEach(v=>{IO.observe(v);v.addEventListener('loadedmetadata',()=>{const d=v.parentNode.querySelector('.dur');if(d&&isFinite(v.duration))d.textContent='0:'+String(Math.round(v.duration)).padStart(2,'0')},{once:true})})}}
let tt;function toast(t,undo){clearTimeout(tt);let e=$('.toast');if(!e){e=document.createElement('div');e.className='toast';e.setAttribute('role','status');document.body.appendChild(e)}e.innerHTML=`<span>${E(t)}</span>${undo?'<button data-a="undo">Undo</button>':''}`;LAST=undo||null;tt=setTimeout(()=>e.remove(),4000)}
const layer=$('#layer');
/* One window at a time holds the keyboard: while a menu, a dialog, the side menu or a large picture is open, the page behind it
   cannot be reached, and closing it goes back to what opened it. Watches the page, so a new window needs nothing of its own. */
const over=()=>layer.lastElementChild||$('.lb')||$('.drawer'),free=()=>!document.activeElement||document.activeElement===document.body;
/* Where the keyboard is, kept so that it survives a new drawing: what the button does and for which idea, or where the link goes, and
   the how manieth of its kind it is (a repost and its original can both be on the page). */
const PRESS='a,button,[role=button]',sig=e=>[e.tagName,e.dataset.a,e.dataset.id,e.dataset.h,e.dataset.v,e.tagName==='A'?e.pathname+e.hash:e.dataset.k].join('|');
const twins=s=>[...document.querySelectorAll(PRESS)].filter(x=>sig(x)===s),place=e=>{const s=sig(e);return{e,s,n:twins(s).indexOf(e)}};
function refocus(o){if(!o||!free())return;const l=o.e.isConnected?[]:twins(o.s),t=o.e.isConnected?o.e:l[o.n]||l[l.length-1];if(t)t.focus({preventScroll:true})}
const tohead=()=>{const h=$('#main h1');if(h&&free()){h.tabIndex=-1;h.focus({preventScroll:true})}};
let OPENER=null,HELD=false;
function hold(){const o=over();[...document.body.children].forEach(e=>{if(!e.matches('#layer,.lb,.drawer,.toast,script'))e.inert=!!o});
  if(o){if(!o.contains(document.activeElement)){const f=$('button,a[href],input',o);if(f)f.focus({preventScroll:true})}}
  else if(HELD){refocus(OPENER);tohead()}HELD=!!o}
new MutationObserver(hold).observe(document.body,{childList:true});new MutationObserver(hold).observe(layer,{childList:true});
document.addEventListener('click',ev=>{if(!over()){const e=ev.target.closest(PRESS);OPENER=e&&place(e)}},true);
function closeAll(){layer.innerHTML='';document.body.style.overflow='';if(CLOSED)setTimeout(()=>{if(CLOSED&&!layer.firstChild&&route()[0]==='join')join()},0)}
function menu(el,items){const r=el.getBoundingClientRect();layer.innerHTML=`<div class="ov" style="background:none" data-a="close"></div><div class="menu" role="menu">${items.filter(Boolean).map(([a,i,l,x])=>`<button role="menuitem" data-a="${a}" ${x||''}>${ic(i)}${l}</button>`).join('')}</div>`;
  const m=$('.menu',layer),w=m.offsetWidth,h=m.offsetHeight;m.style.left=Math.max(8,Math.min(innerWidth-w-8,r.right-w+(r.left<300?w-r.width:0)))+'px';m.style.top=Math.max(8,Math.min(innerHeight-h-8,r.top))+'px';m.querySelector('button').focus()}
function dialog(html){layer.innerHTML=`<div class="ov" data-a="close"><div class="dlg" role="dialog" aria-modal="true">${html}</div></div>`;document.body.style.overflow='hidden';const t=$('.jr h2',layer)||$('h1,h2',layer);$('.dlg',layer).setAttribute('aria-label',t?t.firstChild.textContent:'Write');const f=$('textarea,input,.dlg .body button',layer);if(f)f.focus()}
const ring=n=>{const left=280-n,r=10,c=2*Math.PI*r,col=left<0?'#f4212e':left<=20?'#ffd400':'var(--blue)';return n?`${left<=20?`<span class="cnt" style="${left<0?'color:#f4212e':''}">${left}</span>`:''}<svg class="ring" viewBox="0 0 26 26" aria-hidden="true"><circle cx="13" cy="13" r="${r}" fill="none" stroke="var(--line)" stroke-width="2"/><circle cx="13" cy="13" r="${r}" fill="none" stroke="${col}" stroke-width="2" stroke-dasharray="${c}" stroke-dashoffset="${c*(1-Math.min(1,n/280))}"/></svg>`:''};
function compose(){const m=me();if(!m)return join();const re=draft.re&&post(draft.re),ra=re&&acc(re.by);
  const att=draft.arch?arch(draft.arch):draft.img;
  dialog(`<div class="bar"><button class="rb" data-a="close" data-x="1" aria-label="Close">${ic('close')}</button></div>${re?`<div class="th ln" style="padding:0 16px"><div class="row">${av(ra)}<div class="col"><div class="hd"><b class="nm">${E(ra.n)}</b>${affb(ra)}<span class="h">@${E(ra.h)}</span><span class="t">· ${when(re)}</span></div><div class="tx">${E(re.text)}</div><div class="re" style="margin-top:12px">Replying to <span class="blue">@${E(ra.h)}</span></div></div></div></div>`:''}<div class="comp">${av(m)}<div class="c"><textarea id="ct" rows="3" placeholder="${re?'Post your reply':draft.q?'Add your idea':'What\u2019s your sovereign idea?'}" aria-label="Text">${E(draft.t)}</textarea>${att?`<div class="att"><div class="md${draft.img?' up':''}" style="margin:0"><img src="${att}" alt="Attached"></div><button class="x" data-a="unatt" aria-label="Remove">${ic('close')}</button></div>`:''}${draft.q?quote(draft.q):''}</div></div><div class="tools">${re||draft.q||LIVE?'':`<button class="tb" data-a="pickimg" aria-label="Add a picture">${ic('image')}</button><button class="tb" data-a="pickdesign" aria-label="Attach a design from Praxis">${ic('design')}</button>`}<span class="sp"></span><span id="ring">${ring(draft.t.length)}</span><button class="bk" id="pub" data-a="publish" ${draft.t.trim()&&draft.t.length<=280?'':'disabled'}>${re?'Reply':'Post'}</button></div><input type="file" id="file" accept="image/*" hidden>`);
  const t=$('#ct');t.focus();t.setSelectionRange(t.value.length,t.value.length)}
/* The way in, like X (Umar, 28 Dec 2026): one press with Google, GitHub or X, or name, email and password with a code
   sent to the email. Praxis people use the account they have. Only what the server has switched on is offered. */
const WAYN={google:'Google',github:'GitHub',x:'X'};
const jhead=()=>`<div class="bar">${CLOSED&&route()[0]==='join'?'<span class="rb"></span>':`<button class="rb" data-a="close" data-x="1" aria-label="Close">${ic('close')}</button>`}<span class="logo" style="margin:0 auto;transform:translateX(-22px)">${LOGO}</span></div>`;
const jerr=m=>{const e=$('#je');if(e){e.textContent=m||'';e.hidden=!m}};
const legal='<p class="mut" style="margin-top:16px;font-size:13px">By joining you agree to the <a class="blue" href="/rules/" target="_blank">rules</a>, <a class="blue" href="/terms/" target="_blank">terms</a> and <a class="blue" href="/privacy/" target="_blank">privacy</a> page.</p>';
/* The join page (Umar, 29 Dec 2026): a page of its own, pictures and a welcome on one side, the way in on the other. The pictures are
   the wall's own: three reference architectures and the true number of community ideas. On the read only site the way in opens on the server. */
const JOINAT='https://community.americanstack.ai',JOINPG=1;   /* 0 until the join site's server has the join page (image 6bf99e5 or newer): until then its /join says "This account doesn't exist" (seen live 29 Dec 2026). tests/e2e_joinlink.js checks the live answer. */
/* The welcome when someone has just joined (Umar, 29 Dec 2026): confetti in the platform's own colours for three seconds. Nothing for people who asked for less motion. */
function confetti(){if(matchMedia('(prefers-reduced-motion:reduce)').matches||$('#confetti'))return;const c=document.createElement('canvas');c.id='confetti';c.setAttribute('aria-hidden','true');c.style.cssText='position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:40';document.body.appendChild(c);
  const W=c.width=innerWidth,H=c.height=innerHeight,g=c.getContext('2d'),col=['#1d9bf0','#2f5fd0','#e0393e','#0f1419','#ffd400','#00ba7c'],t0=performance.now();
  const ps=Array.from({length:Math.min(220,Math.round(W/6))},(_,i)=>({x:Math.random()*W,y:-20-Math.random()*H*.5,vx:(Math.random()-.5)*3,vy:2+Math.random()*4,w:6+Math.random()*6,h:8+Math.random()*8,r:Math.random()*6,vr:(Math.random()-.5)*.3,c:col[i%col.length]}));
  (function step(t){const k=(t-t0)/3200;g.clearRect(0,0,W,H);g.globalAlpha=k>.75?Math.max(0,(1-k)*4):1;for(const p of ps){p.x+=p.vx;p.y+=p.vy;p.vy+=.03;p.r+=p.vr;g.save();g.translate(p.x,p.y);g.rotate(p.r);g.fillStyle=p.c;g.fillRect(-p.w/2,-p.h/2,p.w,p.h);g.restore()}k<1?requestAnimationFrame(step):c.remove()})(t0)}
const jside=()=>{const a=posts().filter(isArch).slice(0,3),n=posts().filter(comm).length;return`<div class="jl"><span class="logo brand">${LOGO}<b>American Stack</b></span><h2>Build your company on open stacks, <em>with agents at your side.</em></h2><p class="jw3">For people who build on open work, people who write it, and people who champion it.</p><div class="jc">${a.map((x,i)=>`<figure class="k${i}"><img src="${pic(x)}" alt=""><figcaption>${E(x.d.t)}</figcaption></figure>`).join('')}</div>${n?`<p class="jn">${GROUP}<span><b>${n} community ideas</b>, each on open work someone shared, each with a path to build it and sell it.</span></p>`:''}</div>`};
function jpage(body){dialog(`${jside()}<div class="jr">${jhead()}<div class="body jbody" style="padding:0 32px 32px">${body}</div></div>`);layer.firstChild.classList.add('jp');const f=$('.jr input,.jr .body button,.jr .body a.bk',layer);if(f)f.focus()}
function join(step,keep){if(LIVE){const ways=Object.keys(WAYN).filter(w=>WAYS[w]),any=ways.length||EMAILIN||SIGNIN,k=keep||{};
  const sso=ways.map(w=>`<button class="bw wide jw" data-a="wayin" data-v="${w}">Continue with ${WAYN[w]}</button>`).join('')+(SIGNIN?'<button class="bw wide jw" data-a="praxisin">Sign in with Praxis</button>':'');
  const or=sso&&EMAILIN?'<div class="or"><span>or</span></div>':'',err='<p id="je" class="jerr" role="alert" hidden></p>';
  let body;
  if(!any&&STATIC)body=`<h2>Join American Stack</h2><p class="mut">Share open ideas for sovereign AI and build on what others share.</p><a class="bk wide jgo" href="${JOINAT}/${JOINPG?'join':''}">Create your account</a><a class="bw wide jgo" href="${JOINAT}/${JOINPG?'join?in=1':''}">Sign in</a><p class="mut" style="margin-top:16px;font-size:13px">Join with your email and a password, or with your Praxis account.</p>${legal}`;
  else if(!any)body='<h2>Join American Stack</h2><p class="mut">Share open ideas for sovereign AI, follow the sectors you care about and build on what others share.</p><p style="margin-top:24px"><b>Joining opens soon.</b></p>';
  else if(step==='code')body=`<h2>We sent you a code</h2><p class="mut">Enter the six numbers we sent to ${E(k.email)}.</p><label>Code<input class="f" id="jc" inputmode="numeric" maxlength="6" autocomplete="one-time-code"></label>${err}<button class="bk wide" data-a="jverify" data-v="${E(k.email)}">Next</button>`;
  else if(step==='in')body=`<h2>Sign in to American Stack</h2>${sso}${or}${EMAILIN?`<label>Email<input class="f" id="je1" type="email" autocomplete="email"></label><label>Password<input class="f" id="jp" type="password" autocomplete="current-password"></label>${err}<button class="bk wide" data-a="jsignin">Sign in</button><p class="mut" style="margin-top:12px"><button class="blue" data-a="jstep" data-v="forgot">Forgot password?</button></p>`:''}<p class="mut" style="margin-top:12px">No account yet? <button class="blue" data-a="jstep" data-v="up">Sign up</button></p>`;
  else if(step==='forgot')body=`<h2>Find your account</h2><p class="mut">Enter your email. If it has an account, we send a code to set a new password.</p><label>Email<input class="f" id="je1" type="email" autocomplete="email"></label>${err}<button class="bk wide" data-a="jforgot">Send the code</button>`;
  else if(step==='reset')body=`<h2>Choose a new password</h2><p class="mut">Enter the code we sent to ${E(k.email)} and your new password.</p><label>Code<input class="f" id="jc" inputmode="numeric" maxlength="6" autocomplete="one-time-code"></label><label>New password<input class="f" id="jp" type="password" autocomplete="new-password"></label>${err}<button class="bk wide" data-a="jreset" data-v="${E(k.email)}">Save and sign in</button>`;
  else body=`<h2>Join American Stack</h2><p class="mut">Share open ideas for sovereign AI and build on what others share.</p>${sso}${or}${EMAILIN?`<label>Name<input class="f" id="jn" maxlength="50" autocomplete="name"></label><label>Email<input class="f" id="je1" type="email" autocomplete="email"></label><label>Password<input class="f" id="jp" type="password" autocomplete="new-password" placeholder="8 characters or more"></label>${err}<button class="bk wide" data-a="jsignup">Create account</button>`:''}${legal}<p class="mut" style="margin-top:12px">Have an account already? <button class="blue" data-a="jstep" data-v="in">Sign in</button></p>`;
  return jpage(body)}
  dialog(`<div class="bar"><button class="rb" data-a="close" data-x="1" aria-label="Close">${ic('close')}</button><span class="logo" style="margin:0 auto;transform:translateX(-22px)">${LOGO}</span></div><div class="body" style="padding:0 32px 32px"><h2>Join American Stack</h2><p class="mut">Share open ideas for sovereign AI, follow the sectors you care about and build on what others share.</p><button class="bk wide" data-a="praxisin">Sign in with Praxis</button><p class="mut" style="margin-top:8px;font-size:13px">Infinity founders use the account they already have. No new password.</p><div class="or"><span>or</span></div><label style="margin-top:0">Name<input class="f" id="jn" maxlength="50" autocomplete="off"></label><label>Handle<input class="f" id="jh" maxlength="15" placeholder="@" autocomplete="off"></label><button class="bl wide" data-a="joined">Create account</button><p class="mut" style="margin-top:12px;font-size:13px">This is a design preview. Nothing leaves this browser.</p></div>`)}
const PX={h:'samplefounder',n:'Sample Founder',co:{h:'sampleworks',n:'Sample Works',b:'Sovereign AI for water utilities. A sample company for this preview.',s:'energy'}};
function praxisDlg(){dialog(`<div class="bar" style="border-bottom:1px solid var(--line)"><button class="rb" data-a="join" aria-label="Back">${ic('back')}</button><h1>app.codeatoms.ai<small>Praxis sign-in page</small></h1></div><div class="body" style="padding:8px 32px 32px"><h2>American Stack wants to use your Praxis account</h2><div class="fr" style="padding:12px 0;cursor:default">${av(PX)}<div class="g"><b>${PX.n}</b><span>Signed in to Praxis · sample account for this preview</span></div></div><p><b>It gets</b></p><p class="mut">Your name and picture, your company name and website, and the designs you choose to share.</p><p style="margin-top:12px"><b>It never gets</b></p><p class="mut">Your password, your CRM, your customers or your unpublished designs.</p><button class="bk wide" data-a="praxisok">Allow</button><button class="bl wide" data-a="close" data-x="1" style="margin-top:12px">Cancel</button><p class="mut" style="margin-top:12px;font-size:13px">You can remove this from your Praxis account at any time.</p></div>`)}
function coDlg(h){const c=st.co.find(x=>x.h===h)||{n:'',b:'',s:'energy',h:''};dialog(`<div class="bar"><button class="rb" data-a="close" data-x="1" aria-label="Close">${ic('close')}</button><h1>${c.h?'Edit company page':'Create a company page'}</h1></div><div class="body"><label>Company name<input class="f" id="cn" maxlength="50" value="${E(c.n)}"></label><label>What it does, in one line<input class="f" id="cb" maxlength="160" value="${E(c.b)}" placeholder="Sovereign AI for water utilities in the Gulf"></label><label>Sector<select class="f" id="cs">${Object.keys(CH).map(k=>`<option value="${k}" ${k===c.s?'selected':''}>${E(CH[k][0])}</option>`).join('')}</select></label><button class="bk wide" data-a="cosave" data-h="${E(c.h)}">${c.h?'Save':'Create page'}</button></div>`)}
const slug=s=>s.toLowerCase().replace(/[^a-z0-9_]/g,'').slice(0,15);

/* actions */
const need=()=>{if(me())return 1;join();return 0};
const A={
close(el,ev){if(ev.target===el||el.dataset.x){closeAll();if(route()[0]==='join')goto('home')}},
reload(){location.reload()},
tab(el){tab[el.dataset.k]=el.dataset.v;draw(el.dataset.k!=='home'&&el.dataset.k!=='exp'&&el.dataset.k!=='srch'&&el.dataset.k!=='noti')},
back(){history.length>1?history.back():goto('home')},
follow(el){if(!need())return;const h=el.dataset.h,i=st.fol.indexOf(h);i<0?st.fol.push(h):st.fol.splice(i,1);save();draw(1);if(i<0)toast(`You followed @${h}`);send(i<0?'POST':'DELETE',`/api/accounts/${h}/follow`)},
like(el){if(!need())return;const id=el.dataset.id,p=post(id),was=st.like.includes(id);if(LIVE&&p)p.likes=Math.max(0,(p.likes||0)+(was?-1:1));tog(st.like,id);send(was?'DELETE':'POST',`/api/posts/${id}/like`)},
bm(el){if(!need())return;const on=tog(st.bm,el.dataset.id);send(on?'POST':'DELETE',`/api/posts/${el.dataset.id}/bookmark`);toast(on?'Added to your Bookmarks':'Removed from your Bookmarks')},
reply(el){if(!need())return;draft={t:'',arch:null,img:null,re:el.dataset.id,q:null};compose()},
rmenu(el){if(!need())return;const id=el.dataset.id,on=st.rp.some(r=>r.id===id);menu(el,[['repost','repost',on?'Undo repost':'Repost',`data-id="${E(id)}"`],['buildon','pen','Build on',`data-id="${E(id)}"`]])},
repost(el){const id=el.dataset.id,i=st.rp.findIndex(r=>r.id===id),p=post(id);i<0?st.rp.unshift({id,ts:nowT()}):st.rp.splice(i,1);if(LIVE&&p)p.reposts=Math.max(0,(p.reposts||0)+(i<0?1:-1));save();closeAll();draw(1);send(i<0?'POST':'DELETE',`/api/posts/${id}/repost`)},
build(el){if(!need())return;const id=el.dataset.id,was=st.build.includes(id),p=post(id);if(p&&LIVE){p.bl=(p.bl||[]).filter(h=>h!==st.me);if(!was)p.bl.push(st.me)}tog(st.build,id);send(was?'DELETE':'POST',`/api/posts/${id}/build`);if(!was)toast('You are building this. Share your progress here.')},
praxis(el){const p=post(el.dataset.id),t=p?(p.d?p.d.t+'. '+p.d.s:p.text):'';const go=()=>{window.open('https://app.codeatoms.ai/','_blank','noopener');toast('The idea is copied. Paste it into Praxis to design the system.')};(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(go,go)},
sendprogress(el){if(!need())return;const t=$('#pgt').value.trim();if(!t)return;el.disabled=true;api('POST','/api/posts',{text:t,re:el.dataset.id,progress:true}).then(async j=>{if(!j){el.disabled=false;return}sentoff('pgt',el,t);await sync(1);draw(1);toast('Your progress was posted')})},
buildon(el){if(!need())return;closeAll();draft={t:'',arch:null,img:null,re:null,q:el.dataset.id};compose()},
share(el){const p=post(el.dataset.id),u=p.d?`https://codeatoms.ai/${p.d.id}/`:(CLEAN?location.origin+key2path('i-'+adr(p)):location.href.split('#')[0]+'#i-'+p.id);(navigator.clipboard?navigator.clipboard.writeText(u):Promise.reject()).then(()=>toast('Copied to clipboard'),()=>toast('Could not copy the link'))},
pmenu(el){const p=post(el.dataset.id),h=p.by,id=`data-id="${E(p.id)}"`;menu(el,[(p.by===st.me||st.admin)&&!p.d?['del','close','Delete',id]:['hide','sad','Not interested in this idea',id],LIVE&&me()&&p.by!==st.me&&['report','sad','Report this post',id],h!==st.me&&['follow','user',`${st.fol.includes(h)?'Unfollow':'Follow'} @${E(h)}`,`data-h="${E(h)}" data-c="1"`],h!==st.me&&['mutea','mute',`Mute @${E(h)}`,`data-h="${E(h)}"`],p.d&&['paper','link','Open the full design',id]])},
hide(el){st.hide.push(el.dataset.id);send('POST',`/api/posts/${el.dataset.id}/hide`);save();closeAll();if(route()[0]==='i')goto('home');else draw(1);toast('Thanks. You\u2019ll see fewer ideas like this.',{k:'hide',v:el.dataset.id})},
mutea(el){st.mute.push(el.dataset.h);send('POST',`/api/accounts/${el.dataset.h}/mute`);save();closeAll();draw(1);toast(`@${el.dataset.h} has been muted`,{k:'mute',v:el.dataset.h})},
undo(){if(!LAST)return;const l=st[LAST.k],i=l.indexOf(LAST.v);if(i>=0)l.splice(i,1);send('DELETE',LAST.k==='hide'?`/api/posts/${LAST.v}/hide`:`/api/accounts/${LAST.v}/mute`);save();$('.toast').remove();draw(1)},
del(el){const id=el.dataset.id;send('DELETE',`/api/posts/${id}`);st.posts=st.posts.filter(p=>p.id!==id&&p.re!==id);['like','bm'].forEach(k=>st[k]=st[k].filter(x=>x!==id));st.rp=st.rp.filter(r=>r.id!==id);save();closeAll();if(route()[1]===id)goto('home');else draw(1);toast('Your post was deleted')},
report(el){const id=E(el.dataset.id);dialog(`<div class="bar"><button class="rb" data-a="close" data-x="1" aria-label="Close">${ic('close')}</button><h1>Report this post</h1></div><div class="body"><p class="mut">What is wrong with it? Only our team sees your report.</p><div class="rep">${[['spam','Spam or advertising'],['abuse','Abuse, hate or threats'],['false','False or misleading'],['other','Something else']].map(o=>`<button data-a="reportsend" data-id="${id}" data-v="${o[0]}">${o[1]}</button>`).join('')}</div></div>`)},
reportsend(el){send('POST',`/api/posts/${el.dataset.id}/report`,{reason:el.dataset.v});closeAll();toast('Thanks. We\u2019ll take a look.')},
/* The owner's review queue: posts that wait, and posts people reported. Release lets one through for good. */
async release(el){if(await api('POST',`/api/admin/posts/${el.dataset.id}/release`)){REVIEW=null;await sync(1);draw()}},
async remove(el){if(await api('DELETE',`/api/posts/${el.dataset.id}`)){REVIEW=null;await sync(1);draw()}},
async unsuspend(el){if(await api('POST',`/api/admin/unsuspend/${el.dataset.v}`)){REVIEW=null;await sync(1);draw();toast('@'+el.dataset.v+' is back')}},
async suspend(el){if(await api('POST',`/api/admin/suspend/${el.dataset.v}`)){REVIEW=null;await sync(1);draw();toast('@'+el.dataset.v+' is suspended')}},
paper(el){const p=post(el.dataset.id);closeAll();window.open(`https://codeatoms.ai/${p.d.id}/`,'_blank','noopener')},
play(el){const v=post(el.dataset.id).v,f=document.createElement('iframe');f.className=el.className;f.src=`https://www.youtube-nocookie.com/embed/${encodeURIComponent(v.yt)}?autoplay=1&rel=0&playsinline=1`;f.title=v.title||'Video';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.referrerPolicy='strict-origin-when-cross-origin';el.replaceWith(f);f.focus()},
zoom(el,ev,arc){const p=post(el.dataset.id);A.unzoom();const d=document.createElement('div');d.className='lb';d.setAttribute('role','dialog');d.setAttribute('aria-label','Picture');d.dataset.a='unzoom';const two=p.d&&1;
  d.innerHTML=`<button data-a="unzoom" aria-label="Close">${ic('close')}</button>${arc||!p.clip?`<img src="${arc?fig(p):pic(p)}" alt="${arc?'Reference architecture':''}">`:`<video src="clip/${p.fig}.mp4" poster="${pic(p)}" controls autoplay muted loop playsinline></video>`}${two?`<button class="sw" data-a="${arc?'zoom':'zoomarch'}" data-id="${E(p.id)}">${arc?(p.clip?'Simulation':'Picture'):'Architecture'}</button>`:''}`;document.body.appendChild(d);$('button',d).focus()},
zoomarch(el,ev){A.zoom(el,ev,1)},
fresh(ok=true){build(BARE);const any=comein();NEWN=0;try{localStorage.setItem(KEYV,nowT())}catch(e){}for(const x in LEN)delete LEN[x];scrollTo(0,0);draw();if(!any)toast(ok===false?'Could not check for new ideas. Try again in a moment.':'You\u2019re up to date. New ideas come in through the day.')},
unzoom(el,ev){if(ev&&ev.target.closest('video,img'))return;const l=$('.lb');if(l)l.remove()},
open(){if(innerWidth>=500&&me()){draft={t:'',arch:null,img:null,re:null,q:null};compose()}},
compose(el){if(!need())return;draft={t:'',arch:null,img:null,re:null,q:null};compose();if(el.dataset.v==='praxis')A.pickdesign();if(el.dataset.v==='img')$('#file').click()},
pickimg(){$('#file').click()},
unatt(){keepText();draft.arch=draft.img=null;compose()},
pickdesign(){keepText();dialog(`<div class="bar"><button class="rb" data-a="backc" aria-label="Back">${ic('back')}</button><h1>Your designs in Praxis</h1></div><div class="body"><p class="mut">Pick a design. Its one-page architecture is attached to your idea.</p>${SAMPLES.map((s,i)=>`<button class="pick" data-a="picked" data-i="${i}"><b>${E(s.n)}</b><br><span class="mut">${E(CH[s.sec][0])} · ${s.objs.length} objects · sample</span></button>`).join('')}</div>`)},
backc(){compose()},
picked(el){const s=SAMPLES[el.dataset.i];draft.arch=s;draft.img=null;if(!draft.t)draft.t=s.t;compose()},
publish(){keepText();const t=draft.t.trim();if(!t||t.length>280)return;
  if(LIVE){const b={text:t};if(draft.re)b.re=draft.re;if(draft.q)b.q=draft.q;const wasRe=!!draft.re;$('#pub').disabled=true;api('POST','/api/posts',b).then(async j=>{if(!j){const x=$('#pub');if(x)x.disabled=false;return}closeAll();await sync(1);if(wasRe){draw(1);toast('Your reply was sent')}else{tab.home='for';if(route()[0]==='home')draw();else goto('home');toast('Your idea was posted')}});return}
  const p={id:'p'+nowT(),by:st.me,text:t,ts:nowT()};if(draft.re)p.re=draft.re;if(draft.q)p.q=draft.q;if(draft.arch){p.arch=draft.arch;p.sec=draft.arch.sec}if(draft.img)p.img=draft.img;
  st.posts.unshift(p);try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){delete p.img;save()}closeAll();
  if(p.re){draw(1);toast('Your reply was sent')}else{tab.home='for';if(route()[0]==='home')draw();else goto('home');toast('Your idea was posted')}},
sendreply(el){if(!need())return;const t=$('#rt').value.trim();if(!t)return;
  if(LIVE){el.disabled=true;api('POST','/api/posts',{text:t.slice(0,280),re:el.dataset.id}).then(async j=>{if(j){sentoff('rt',el,t);await sync();toast('Your reply was sent')}else el.disabled=false});return}
  st.posts.unshift({id:'p'+nowT(),by:st.me,text:t.slice(0,280),ts:nowT(),re:el.dataset.id});save();$('#rt').value='';draw(1);toast('Your reply was sent')},
join(){join()},
wayin(el){if(WAYN[el.dataset.v])location.href=API+'/auth/'+el.dataset.v+'/start?next='+encodeURIComponent(rkey().replace(/[^A-Za-z0-9_-]/g,''))},
jstep(el){join(el.dataset.v)},
async jpost(path,body,el){jerr('');if(el)el.disabled=true;let r,j={};try{r=await fetch(API+path,{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});j=await r.json().catch(()=>({}))}catch(e){}if(el)el.disabled=false;if(!r||!r.ok){jerr(j.detail&&typeof j.detail==='string'?j.detail:'That did not work. Please try again.');return null}return j},
async jsignup(el){const email=$('#je1').value.trim(),b={name:$('#jn').value.trim(),email,password:$('#jp').value};if(await A.jpost('/auth/email/signup',b,el))join('code',{email})},
async jverify(el){if(await A.jpost('/auth/email/verify',{email:el.dataset.v,code:$('#jc').value.trim()},el)){await A.jdone('Welcome to American Stack');confetti()}},
async jsignin(el){if(await A.jpost('/auth/email/signin',{email:$('#je1').value.trim(),password:$('#jp').value},el))A.jdone('You are signed in')},
async jforgot(el){const email=$('#je1').value.trim();if(await A.jpost('/auth/email/forgot',{email},el))join('reset',{email})},
async jreset(el){if(await A.jpost('/auth/email/reset',{email:el.dataset.v,code:$('#jc').value.trim(),password:$('#jp').value},el))A.jdone('Your new password is saved')},
async jdone(msg){const was=CLOSED;CLOSED=false;closeAll();if(was)await files().catch(()=>0);await sync(1);if(was&&route()[0]==='join')goto('home');else draw();toast(msg)},
praxisin(){if(LIVE){location.href=API+'/auth/praxis/start?next='+encodeURIComponent(rkey().replace(/[^A-Za-z0-9_-]/g,''));return}praxisDlg()},
praxisok(){st.acct={h:PX.h,n:PX.n,b:'Founder, '+PX.co.n+'. Signed in with Praxis.',px:1};st.me=PX.h;if(!st.co.some(c=>c.h===PX.co.h))st.co.push(PX.co);save();closeAll();draw();toast('Signed in with Praxis. Your company page came with you.')},
joined(){const n=$('#jn').value.trim(),h=slug($('#jh').value)||slug(n);if(!n||!h){($('#jn').value.trim()?$('#jh'):$('#jn')).focus();return}if(acc(h)&&!(st.acct&&st.acct.h===h)){$('#jh').value='';$('#jh').placeholder='That handle is taken';$('#jh').focus();return}
  st.acct={h,n};st.me=h;save();closeAll();draw();toast(`Welcome, ${n}`)},
edit(){const a=me();dialog(`<div class="bar"><button class="rb" data-a="close" data-x="1" aria-label="Close">${ic('close')}</button><h1>Edit profile</h1></div><div class="body">${st.me==='umar'&&!LIVE?'<p class="mut" style="margin-top:8px">Your name, picture and bio come from your CodeAtoms account. Editing opens with the live network.</p>':`<label>Name<input class="f" id="en" maxlength="50" value="${E(a.n)}"></label><label>Bio<input class="f" id="eb" maxlength="160" value="${E(a.bio)}"></label><button class="bk wide" data-a="esave">Save</button>`}</div>`)},
esave(){const n=$('#en').value.trim();if(!n)return;if(LIVE){api('PATCH','/api/me',{name:n,bio:$('#eb').value.trim()}).then(j=>{if(j){closeAll();sync()}});return}st.acct.n=n;st.acct.b=$('#eb').value.trim();save();closeAll();draw(1)},
co(el){if(!need())return;coDlg(el.dataset.h||'')},
cosave(el){const n=$('#cn').value.trim();if(!n){$('#cn').focus();return}const old=el.dataset.h;let h=old||slug(n)||'company';if(!old){let b=h,i=2;while(acc(h))h=b.slice(0,13)+i++}
  const c={h,n,b:$('#cb').value.trim(),s:$('#cs').value};const i=st.co.findIndex(x=>x.h===old);i<0?st.co.push(c):st.co[i]=c;save();closeAll();if(rkey()==='u-'+h)draw();else goto('u-'+h);toast(old?'Saved':'Your company page is ready')},
q(el,ev){ev.preventDefault();closeAll();Q={k:el.dataset.k,v:el.dataset.v};tab.srch='top';if(rkey()==='explore')draw();else goto('explore')},
clearq(){Q=null;draw()},
exptab(el){Q=null;tab.exp=el.dataset.v;if(rkey()==='explore')draw();else goto('explore')},
moremenu(el){menu(el,[['go','globe','CodeAtoms platform','data-v="platform"'],LIVE&&AGENTS&&me()&&['agentkeys','repost','Let your agent post'],['display','moon','Display'],!LIVE&&['reset','repost','Reset this preview']])},
acctmenu(el){menu(el,[!LIVE&&st.me!=='umar'&&['switch','user','Switch to @umar','data-v="umar"'],st.acct&&st.me!==st.acct.h&&['switch','user',`Switch to @${E(st.acct.h)}`,`data-v="${E(st.acct.h)}"`],LIVE&&!st.admin&&['leave','close','Delete your account'],['switch','out',`Log out @${E(st.me)}`,'data-v=""']])},
leave(){dialog(`<div class="bar"><button class="rb" data-a="close" data-x="1" aria-label="Close">${ic('close')}</button><h1>Delete your account</h1></div><div class="body"><p>This removes your account and everything you posted here, for good. It cannot be undone.</p><button class="bk wide" data-a="leavenow">Delete my account</button><button class="bw wide" data-a="close" data-x="1" style="margin-top:8px">Keep it</button></div>`)},
leavenow(el){el.disabled=true;api('DELETE','/api/me').then(async j=>{if(!j){el.disabled=false;return}closeAll();await sync(1);goto('home');draw();toast('Your account is deleted')})},
switch(el){if(LIVE){closeAll();const d=$('.drawer');if(d)d.remove();api('POST','/auth/signout').then(()=>{sync().then(()=>{if(['notifications','bookmarks'].includes(route()[0]))goto('home');toast('You\u2019re signed out')})});return}st.me=el.dataset.v||null;save();closeAll();if(!st.me&&['notifications','bookmarks'].includes(route()[0]))goto('home');else draw();toast(st.me?`Now using @${st.me}`:'You\u2019re seeing it as a visitor')},
go(el){closeAll();goto(el.dataset.v)},
async agentkeys(){const l=await api('GET','/api/me/agent-keys');if(!l)return;
  dialog(`<div class="bar"><button class="rb" data-a="close" data-x="1" aria-label="Close">${ic('close')}</button><h1>Let your agent post</h1></div><div class="body"><p class="mut">Your own agent can share ideas here as you. Its posts carry a small Agent tag. Make a key, give it to your agent, and remove it any time.</p>${l.map(k=>`<div class="fr" style="cursor:default"><div class="g"><b>${E(k.label)}</b><span>${k.used?'Last used '+new Date(k.used).toLocaleDateString():'Not used yet'}</span></div><button class="bl" data-a="agentkeydel" data-id="${E(k.id)}">Remove</button></div>`).join('')}<div id="akey"></div>${l.length<3?'<button class="bk" data-a="agentkeynew">Make a key</button>':'<p class="mut">Three keys is the most. Remove one to make another.</p>'}</div>`)},
async agentkeynew(){const k=await api('POST','/api/me/agent-keys',{label:'My agent'});if(!k)return;{const base=API||location.origin;$('#akey').innerHTML='<p><b>Copy this now. It is shown once.</b></p><pre style="white-space:pre-wrap;overflow-wrap:anywhere;font-size:13px"></pre>';$('#akey pre').textContent=`curl -X POST ${base}/api/agent/posts \\\n  -H "Authorization: Bearer ${k.key}" \\\n  -H "Content-Type: application/json" \\\n  -d '{"text":"Your idea, up to 280 characters."}'`}},
async agentkeydel(el){if(await api('DELETE','/api/me/agent-keys/'+el.dataset.id))A.agentkeys()},
display(){dialog(`<div class="bar"><button class="rb" data-a="close" data-x="1" aria-label="Close">${ic('close')}</button><h1>Display</h1></div><div class="body"><p class="mut">Pick the background you like.</p><div class="opt">${[['light','Default','#fff','#0f1419'],['dim','Dim','#15202b','#f7f9f9'],['dark','Lights out','#000','#e7e9ea']].map(o=>`<button data-a="setd" data-v="${o[0]}" aria-pressed="${st.d===o[0]}" style="background:${o[2]};color:${o[3]}">${o[1]}</button>`).join('')}</div><button class="bk wide" data-a="close" data-x="1">Done</button></div>`)},
setd(el){st.d=el.dataset.v;save();document.body.dataset.d=st.d;A.display()},
reset(){closeAll();try{localStorage.removeItem(KEY)}catch(e){}st=JSON.parse(JSON.stringify(DEF));Q=null;goto('home');draw();toast('Back to the start')},
drawer(){const m=me();const d=document.createElement('div');d.className='drawer';d.setAttribute('role','dialog');d.setAttribute('aria-label','Menu');d.dataset.a='undrawer';d.innerHTML=`<div>${m?`<a class="me" href="#u-${E(m.h)}" style="display:block">${av(m)}<b>${E(m.n)}</b><span class="mut">@${E(m.h)}</span></a>`:'<div class="me"><b>American Stack</b></div>'}${[m&&['u-'+m.h,'user','Profile'],['companies','building','Companies'],['marketplace','store','Freedom Marketplace'],m&&['bookmarks','bookmark','Bookmarks'],[PATHAT+'/overview/','globe','Overview'],['https://codeatoms.ai/','globe','CodeAtoms website'],['about-us/','user','About us'],['rules/','link','Rules, terms and privacy']].filter(Boolean).map(x=>`<a class="li" href="${x[0].includes('/')?x[0]:'#'+x[0]}" style="font-size:20px;font-weight:700;gap:20px">${ic(x[1])}<span class="g" style="font-size:20px;line-height:24px">${x[2]}</span></a>`).join('')}<button class="li" data-a="display">${ic('moon')}<span class="g">Display</span></button>${m?`<button class="li" data-a="switch" data-v="">${ic('out')}<span class="g">Log out @${E(m.h)}</span></button>${LIVE&&!st.admin?`<button class="li" data-a="leave">${ic('close')}<span class="g">Delete your account</span></button>`:''}${st.me!=='umar'&&!LIVE?`<button class="li" data-a="switch" data-v="umar">${ic('user')}<span class="g">Switch to @umar</span></button>`:''}`:`<button class="li" data-a="join">${ic('plus')}<span class="g">Join</span></button>${LIVE?'':`<button class="li" data-a="switch" data-v="umar">${ic('user')}<span class="g">Switch to @umar</span></button>`}`}</div>`;document.body.appendChild(d)},
undrawer(el,ev){if(ev.target===el||ev.target.closest('a,button'))el.remove()}
};
function tog(l,id){const i=l.indexOf(id);i<0?l.unshift(id):l.splice(i,1);save();draw(1);return i<0}
function keepText(){const t=$('#ct');if(t)draft.t=t.value}

document.addEventListener('click',ev=>{
  const dr=$('.drawer');if(dr&&ev.target.closest('.drawer a,.drawer button'))setTimeout(()=>dr.remove(),0);
  const el=ev.target.closest('[data-a]');
  if(el&&A[el.dataset.a]){if(el.tagName==='A'&&el.dataset.a!=='q')return;A[el.dataset.a](el,ev);if(el.dataset.c)closeAll();return}
  if(ev.target.closest('a,button,input,textarea,select'))return;
  const g=ev.target.closest('[data-go]');if(g&&!getSelection().toString())goto(g.dataset.go)});
document.addEventListener('focusin',ev=>{if(ev.target.id==='ht'){OPENER=null;A.open()}});
document.addEventListener('input',ev=>{const t=ev.target;
  if(t.id==='ct'){draft.t=t.value;$('#ring').innerHTML=ring(t.value.length);$('#pub').disabled=!t.value.trim()||t.value.length>280;t.style.height='auto';t.style.height=Math.max(120,t.scrollHeight)+'px'}
  if(t.id==='rt'){t.style.height='auto';t.style.height=t.scrollHeight+'px'}
  if(t.id==='jn'&&$('#jh')&&!$('#jh').dataset.t)$('#jh').value=slug(t.value);if(t.id==='jh')t.dataset.t=1});
document.addEventListener('change',ev=>{const t=ev.target;if(t.id!=='file'||!t.files[0])return;keepText();const r=new FileReader();r.onload=()=>{const im=new Image();im.onload=()=>{const s=Math.min(1,1000/im.width),c=document.createElement('canvas');c.width=Math.round(im.width*s);c.height=Math.round(im.height*s);c.getContext('2d').drawImage(im,0,0,c.width,c.height);draft.img=c.toDataURL('image/jpeg',.8);draft.arch=null;compose()};im.src=r.result};r.readAsDataURL(t.files[0])});
document.addEventListener('keydown',ev=>{
  if((ev.key==='Enter'||ev.key===' ')&&ev.target.matches('[role=button]:not(button)')){ev.preventDefault();ev.target.click()}
  if(ev.key==='Escape'){if($('.lb'))A.unzoom();else if($('.drawer'))$('.drawer').remove();else closeAll()}
  if(ev.key==='Enter'&&(ev.target.id==='q'||ev.target.id==='sq')){const v=ev.target.value.trim();if(!v)return;Q={k:'q',v};tab.srch='top';if(rkey()==='explore')draw();else goto('explore')}
  if(ev.key==='Enter'&&(ev.metaKey||ev.ctrlKey)&&ev.target.id==='ct')A.publish();
  if(ev.key==='Enter'&&(ev.target.id==='jn'||ev.target.id==='jh'))A.joined()});
function onroute(){closeAll();A.unzoom();const d=$('.drawer');if(d)d.remove();if(route()[0]!=='explore')Q=null;tab.prof='';const e=document.activeElement;if(e)e.blur();draw();OPENER=null;hold();tohead()}   // a new page: a screen reader says its name, and Tab goes on from there
addEventListener('hashchange',()=>{if(!CLEAN)return onroute();const k=oldkey();if(k){RK=k;history.replaceState(null,'',key2path(k));onroute()}});
addEventListener('popstate',()=>{if(!CLEAN)return;const k=oldkey()||path2key(location.pathname);if(k!==RK){RK=k;onroute()}});
/* Every link inside the app shows its clean address, so it can be copied or opened in a new tab. */
const tidy=r=>{if(CLEAN)(r.querySelectorAll?r.querySelectorAll('a[href^="#"]'):[]).forEach(a=>{const k=a.getAttribute('href').slice(1);if(k){if(!a.dataset.a)a.dataset.k=k;a.setAttribute('href',key2path(k))}})};
/* Home pressed while already on the feed does what X does: back to the top, with the new posts in (Umar, 28 Dec 2026:
   he clicked Home and nothing happened). The logo and the phone menu's Home are the same link. */
document.addEventListener('click',ev=>{const a=ev.target.closest('a[data-k="home"],a[href="#home"]');
  if(!a||ev.button||ev.metaKey||ev.ctrlKey||ev.shiftKey||route()[0]!=='home'||(typeof Q!=='undefined'&&Q))return;
  ev.preventDefault();scrollTo(0,0);sync(1,getstate(1)).then(A.fresh)});
if(CLEAN){new MutationObserver(m=>m.forEach(x=>x.addedNodes.forEach(n=>{if(n.nodeType===1){if(n.matches&&n.matches('a[href^="#"]'))tidy({querySelectorAll:()=>[n]});tidy(n)}}))).observe(document.documentElement,{childList:true,subtree:true});
  document.addEventListener('click',ev=>{const a=ev.target.closest('a[data-k]');if(!a||ev.defaultPrevented||ev.button||ev.metaKey||ev.ctrlKey||ev.shiftKey||a.target==='_blank')return;ev.preventDefault();goto(a.dataset.k)})}

function objects(){const c={};SEED.forEach(p=>new Set(p.d.objs.map(o=>o.n.toLowerCase())).forEach(n=>c[n]=(c[n]||0)+1));
  OBJ=Object.entries(c).filter(x=>x[1]>1).sort((a,b)=>b[1]-a[1]);if(!st.seen&&SEED.length)st.seen=Math.max(...SEED.map(ts))-7*864e5}
/* The files the wall is drawn from. Behind sign-up the server gives a visitor empty ones, so they are read again once someone is in. */
const filld=(o,k)=>l=>l.forEach(x=>o[k(x)]=x);
function files(){const opt=f=>getj(f).catch(()=>[]);return Promise.all([getj(()=>fetch('ideas.json?v=94aa79d09e')).then(l=>{D=l;filld(IDEAS,x=>x.id)(l)}),
    opt(()=>fetch('open.json?v=94aa79d09e')).then(filld(OPEN,x=>'open:'+x.id)),opt(()=>fetch('heroes.json?v=94aa79d09e')).then(filld(HERO,x=>x.h)),
    opt(()=>fetch('videos.json?v=94aa79d09e')).then(filld(VID,x=>'video:'+x.id)),opt(()=>fetch('impact.json?v=94aa79d09e')).then(filld(IMP,x=>x.id))])}   // impact/impact.py
(async()=>{try{
  /* Everything is asked for at the same time: one after another took seven trips to the server before the first idea. */
  if(STATIC)firstclock();
  const state=STATIC||API||location.protocol.startsWith('http')?getstate():null;if(state)state.catch(()=>0);
  await files();
  /* The posts themselves say whether a server stands behind this page: only an address that has none (404, or a page in place of data) shows the
     design alone. A server that stumbles is an error to say, never a wall without its sign-in (31 Dec 2026, tests/eval_live.js). */
  LIVE=STATIC||!!API||!!state&&await state.then(()=>true,e=>!(e instanceof SyntaxError||e.message==='404'));
  if(LIVE){if(!await sync(1,state))throw 0;
    const f=new URLSearchParams(location.search).get('signin');if(f){history.replaceState(null,'',location.pathname+location.hash);setTimeout(()=>toast({declined:'You chose not to sign in.',expired:'That sign in took too long. Please try again.',suspended:'This account is suspended.'}[f]||'Sign in did not work. Please try again.'),300)}}
  else{SEED=D.filter(x=>x.clip).map(x=>({id:x.id,by:x.by,text:x.t+' '+x.s,date:x.date,fig:x.fig,clip:x.clip,d:x,...impact(x.id,x.t+' '+x.s)}));objects();if(st.me&&!acc(st.me))st.me='umar'}
  draw()}catch(e){$('#main').innerHTML=empty('The ideas did not load','Check your connection, then try again.','<button class="bk" data-a="reload">Try again</button>')}})();
