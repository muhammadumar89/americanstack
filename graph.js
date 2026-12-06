/* A three dimensional graph of the published ontology. Every point is a real object from a
   United States reference design; every cluster is an industry. Hover a point to read it, click to open
   that industry's ontology, drag to turn the whole thing. */
(function(){
var D=window.AS_GRAPH;if(!D)return;
var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var FM='"Geist Mono",ui-monospace,Menlo,monospace',FS='"Inter Tight","Helvetica Neue",Arial,sans-serif';
function rng(a){return function(){a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}

function make(cv){
 var x=cv.getContext('2d'),host=cv.parentElement,focus=cv.getAttribute('data-focus')||null,hint=document.getElementById('cghint');
 var r=rng(7),N=[],E=[],CL=[],K=D.clusters.length;function g(){return(r()+r()+r()-1.5)/1.5}
 D.clusters.forEach(function(c,i){
  var yy=1-(i+.5)/K*2,rd=Math.sqrt(1-yy*yy),th=i*2.39996,o={x:Math.cos(th)*rd*1.05,y:yy*.62,z:Math.sin(th)*rd*1.05,n:[],name:c.name,slug:c.slug,href:c.href||('/ontology/'+c.slug+'/')},base=N.length;
  c.nodes.forEach(function(lab){N.push({x:o.x+g()*.3,y:o.y+g()*.22,z:o.z+g()*.3,c:i,s:1.9+r()*1.9,lab:lab});o.n.push(N.length-1)});
  c.edges.forEach(function(e){E.push([base+e[0],base+e[1],0])});CL.push(o)});
 function d2(a,b){return(a.x-b.x)*(a.x-b.x)+(a.y-b.y)*(a.y-b.y)+(a.z-b.z)*(a.z-b.z)}
 /* a nearest neighbour keeps every object attached to its industry; a few cross links and spokes tie the whole stack together */
 N.forEach(function(a,i){var s=CL[a.c].n.filter(function(j){return j!==i}).map(function(j){return[j,d2(a,N[j])]}).sort(function(p,q){return p[1]-q[1]});
  if(s[0])E.push([i,s[0][0],0]);if(r()<.16){var j=Math.floor(r()*N.length);if(N[j].c!==a.c)E.push([i,j,1])}if(r()<.14)E.push([i,-1,2])});
 var O={x:0,y:0,z:0},W,H,cx,cy,S,mob,dpr,FD=2.7;
 function size(){dpr=Math.min(2,window.devicePixelRatio||1);W=host.clientWidth;H=host.clientHeight;cv.width=W*dpr;cv.height=H*dpr;x.setTransform(dpr,0,0,dpr,0,0);mob=W<1020;
  if(mob){var h1=host.querySelector('h1'),top=h1?h1.getBoundingClientRect().top-host.getBoundingClientRect().top:H*.5;top=Math.max(230,Math.min(top,H*.6));cx=W*.5;cy=(84+top-18)/2;S=Math.max(70,Math.min(W*.42,(top-104)/1.45))}else{cx=W*(focus?.76:.68);cy=H*.53;S=Math.min(W*(focus?.24:.3),H*.46,560)}}
 size();window.addEventListener('resize',size);window.addEventListener('load',size);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(size);
 var ya=0,cyaw,syaw,cp,sp,oy=0,op=0,mx=0,my=0,px=-1,py=-1,spin=0,vel=1,drag=null,moved=0,hov=-1,hovC=-1,inside=false;
 function prj(p){var X=p.x*cyaw+p.z*syaw,Z=-p.x*syaw+p.z*cyaw,Y=p.y*cp-Z*sp,Z2=p.y*sp+Z*cp,f=FD/(FD+Z2);return[cx+X*f*S,cy+Y*f*S,Z2,f]}
 function dep(z){var q=(z+1.25)/2.5;return q<0?0:q>1?1:q}
 function lerp3(a,b,u){return{x:a.x+(b.x-a.x)*u,y:a.y+(b.y-a.y)*u,z:a.z+(b.z-a.z)*u}}
 host.addEventListener('pointermove',function(e){var b=host.getBoundingClientRect();px=e.clientX-b.left;py=e.clientY-b.top;mx=px/b.width-.5;my=py/b.height-.5;inside=true;
  if(drag!==null){spin+=(e.clientX-drag)*.006;moved+=Math.abs(e.clientX-drag);drag=e.clientX}});
 host.addEventListener('pointerleave',function(){inside=false;px=py=-1;hov=-1;hovC=-1;host.style.cursor=''});
 host.addEventListener('pointerdown',function(e){if(e.target.closest&&e.target.closest('a,button'))return;if(e.pointerType==='mouse'){drag=e.clientX;moved=0}});
 window.addEventListener('pointerup',function(){drag=null});
 host.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('a,button'))return;if(moved>6)return;var c=hov>=0?N[hov].c:hovC;if(c>=0)location.href=CL[c].href});
 var M=[];function spawn(){M.push({e:E[Math.floor(Math.random()*E.length)],t:0,v:.0002+Math.random()*.0004})}
 var t0=performance.now(),last=t0,on=true,ord=N.map(function(_,i){return i}),fi=-1,lab=[];
 if(focus)CL.forEach(function(c,i){if(c.slug===focus)fi=i});
 if('IntersectionObserver' in window)new IntersectionObserver(function(es){on=es[0].isIntersecting},{threshold:0}).observe(cv);

 function frame(now){requestAnimationFrame(frame);if(!on){last=now;return}
  var dt=Math.min(50,now-last);last=now;
  if(hov>=0||hovC>=0||drag!==null)vel=0;else vel+=(1-vel)*.03;if(!RM)spin+=dt*.00012*vel;
  oy+=(mx*.5-oy)*.04;op+=(my*.28-op)*.04;ya=(fi>=0?-Math.atan2(CL[fi].z,CL[fi].x)+1.2:0)+spin+oy;var pa=-.22+op;cyaw=Math.cos(ya);syaw=Math.sin(ya);cp=Math.cos(pa);sp=Math.sin(pa);
  var P=N.map(prj),C0=prj(O),i;x.clearRect(0,0,W,H);
  /* what is under the pointer */
  hov=-1;if(inside&&drag===null){var best=mob?0:17*17;for(i=0;i<P.length;i++){var dx=P[i][0]-px,dy=P[i][1]-py,dd=dx*dx+dy*dy;if(dd<best&&P[i][2]<.9){best=dd;hov=i}}}
  var act=hov>=0?N[hov].c:hovC>=0?hovC:fi;
  host.style.cursor=hov>=0||hovC>=0?'pointer':drag!==null?'grabbing':'';
  if(hint&&hov>=0)hint.style.opacity=0;
  x.lineWidth=1;
  for(i=0;i<E.length;i++){var e=E[i],a=P[e[0]],b=e[1]<0?C0:P[e[1]],q=1-.84*dep((a[2]+b[2])/2),hot=N[e[0]].c===act&&e[2]===0,near=hov>=0&&(e[0]===hov||e[1]===hov);
   x.strokeStyle=near?'rgba(240,84,106,'+(.55+.4*q)+')':hot?'rgba(120,160,255,'+(q*.6)+')':'rgba(150,185,245,'+(q*(e[2]===2?.1:e[2]?.12:.3))+')';
   x.lineWidth=near?1.4:1;x.beginPath();x.moveTo(a[0],a[1]);x.lineTo(b[0],b[1]);x.stroke()}
  if(!RM){while(M.length<(mob?14:40))spawn();M=M.filter(function(m){m.t+=m.v*dt;if(m.t>=1)return false;var p=prj(lerp3(N[m.e[0]],m.e[1]<0?O:N[m.e[1]],m.t));x.fillStyle='rgba(215,228,255,'+(1-.8*dep(p[2]))+')';x.beginPath();x.arc(p[0],p[1],1.5*p[3],0,6.283);x.fill();return true})}
  /* the core every industry hangs from */
  x.fillStyle='rgba(240,84,106,.16)';x.beginPath();x.arc(C0[0],C0[1],22*C0[3],0,6.283);x.fill();x.fillStyle='#F0546A';x.beginPath();x.arc(C0[0],C0[1],5*C0[3],0,6.283);x.fill();
  ord.sort(function(p,q){return P[q][2]-P[p][2]});
  for(i=0;i<ord.length;i++){var ni=ord[i],n=N[ni],p=P[ni],q2=1-.8*dep(p[2]),hl=n.c===act;
   x.fillStyle=ni===hov?'#F0546A':hl?'rgba(150,185,255,'+Math.max(.55,q2)+')':'rgba(120,160,255,'+(.22+.78*q2)+')';
   x.beginPath();x.arc(p[0],p[1],n.s*(mob?.55:1)*p[3]*(.75+.65*q2)*(ni===hov?1.9:hl?1.25:1),0,6.283);x.fill();
   if(ni===hov){x.strokeStyle='rgba(240,84,106,.6)';x.lineWidth=1;x.beginPath();x.arc(p[0],p[1],11,0,6.283);x.stroke()}}
  /* industry names ride their clusters */
  lab=[];x.textBaseline='middle';
  CL.forEach(function(o,ci){var c=prj(o),q=1-dep(c[2]),on2=ci===act,w;x.font='400 '+(mob?10:11)+'px '+FM;var t=o.name.toUpperCase();w=x.measureText(t).width+(mob?0:4);
   if(mob&&q<.42&&!on2)return;var lx=c[0]-w/2,ly=Math.max(96,c[1]-(.3*S*c[3])-10);if(mob)lx=Math.max(10,Math.min(W-w-10,lx));if(mob&&!on2&&lab.some(function(L){return lx-6<L[0]+L[2]&&lx+w+6>L[0]&&ly-12<L[1]+L[3]&&ly+12>L[1]}))return;lab.push([lx-6,ly-10,w+12,20,ci]);
   x.fillStyle=on2?'rgba(255,255,255,.98)':'rgba(212,224,248,'+(.25+.6*q)+')';x.textAlign='left';
   try{x.letterSpacing='1px'}catch(_){ }x.fillText(t,lx,ly);try{x.letterSpacing='0px'}catch(_){ }
   if(on2){x.fillStyle='#F0546A';x.fillRect(lx,ly+9,w-4,1)}});
  hovC=-1;if(inside&&hov<0&&drag===null&&!mob)for(i=0;i<lab.length;i++){var L=lab[i];if(px>=L[0]&&px<=L[0]+L[2]&&py>=L[1]&&py<=L[1]+L[3]){hovC=L[4];break}}
  /* the card for the point under the pointer */
  if(hov>=0){var n2=N[hov],p2=P[hov],t1=n2.lab,t2='ONTOLOGY FOR '+CL[n2.c].name.toUpperCase(),t3=CL[n2.c].slug?'Open the ontology →':'See what changes →';
   x.font='400 17px '+FS;var w1=x.measureText(t1).width;x.font='400 10px '+FM;var w2=x.measureText(t2).width+10;x.font='400 12px '+FS;var w3=x.measureText(t3).width;
   var bw=Math.max(w1,w2,w3)+28,bh=84,bx=p2[0]+18,by=p2[1]-bh/2;if(bx+bw>W-12)bx=p2[0]-18-bw;by=Math.max(76,Math.min(H-bh-12,by));
   x.fillStyle='rgba(8,11,24,.94)';x.fillRect(bx,by,bw,bh);x.strokeStyle='rgba(120,160,255,.5)';x.lineWidth=1;x.strokeRect(bx+.5,by+.5,bw-1,bh-1);
   x.textAlign='left';x.fillStyle='#F0546A';x.font='400 10px '+FM;x.fillText(t2,bx+14,by+19);
   x.fillStyle='#fff';x.font='400 17px '+FS;x.fillText(t1,bx+14,by+43);
   x.fillStyle='rgba(212,224,248,.8)';x.font='400 12px '+FS;x.fillText(t3,bx+14,by+66)}
 }
 requestAnimationFrame(frame);
}
[].forEach.call(document.querySelectorAll('canvas.cg'),function(cv){if(cv.getContext)make(cv)});
})();
