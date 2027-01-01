/* For addresses that have no page of their own (a member's page, /notifications, a member's own post): they get 404.html, which
   cannot know its address beforehand. This small file arrives before app.js and sends the page's question at once, exactly as
   getstate() and path2key() in app.js ask it, or it would be asked twice (tests/eval_live.js). It also sets the dark screen early. */
(function(){
  if(typeof ASKS!=='undefined')return;   // app.js was faster: it has asked, and set the screen
  /* the body may not be there yet, and DOMContentLoaded comes only after app.js: set it the moment it appears */
  try{const v=localStorage.getItem('tof-d'),d=()=>document.body&&(document.body.dataset.d=v);
    if(v&&!d())new MutationObserver((m,o)=>{if(d())o.disconnect()}).observe(document.documentElement,{childList:true})}catch(e){}
  if(location.hash)return;               // an old link is another address
  try{const p=decodeURIComponent(location.pathname).replace(/\.html$/,'').split('/').filter(Boolean),l=document.createElement('link');
    l.rel='preload';l.as='fetch';l.crossOrigin='use-credentials';
    l.href='/api/state'+(p[0]==='i'&&p[1]?'?i='+encodeURIComponent(p[1]):'');document.head.appendChild(l)}catch(e){}
})();
