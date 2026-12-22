/* Hanayori. — email popup: every mailto: link opens a small card with the address,
   a copy button, and ways to open it (mail app / Gmail). */
(function(){
  var ADDR='hanayori.haruka@gmail.com';
  var T={
    ja:{title:'メールでのご相談',lead:'こちらのアドレスまでお気軽にどうぞ。',copy:'コピー',copied:'コピーしました ✓',app:'メールアプリで開く',gmail:'Gmailで作成',close:'閉じる'},
    en:{title:'Contact by email',lead:'Feel free to write to this address.',copy:'Copy',copied:'Copied ✓',app:'Open mail app',gmail:'Write in Gmail',close:'Close'},
    ko:{title:'이메일 문의',lead:'이 주소로 편하게 연락해 주세요.',copy:'복사',copied:'복사했습니다 ✓',app:'메일 앱으로 열기',gmail:'Gmail로 작성',close:'닫기'}
  };
  var css=''+
  '.mpop{position:fixed;inset:0;z-index:200;display:flex;align-items:center;justify-content:center;padding:20px;background:rgba(40,38,50,.28);backdrop-filter:blur(4px);opacity:0;pointer-events:none;transition:opacity .3s}'+
  '.mpop.on{opacity:1;pointer-events:auto}'+
  '.mpop-card{position:relative;width:min(460px,100%);display:grid;grid-template-columns:minmax(0,1fr) 64px;background:#F9F7F4;border-radius:22px;box-shadow:0 20px 50px -10px rgba(40,38,50,.35);transform:translateY(16px) scale(.98);transition:transform .4s cubic-bezier(.2,.7,.2,1)}'+
  '.mpop.on .mpop-card{transform:none}'+
  '.mpop-main{padding:30px 26px 26px}'+
  '.mpop-eb{font-family:"Courier Prime",monospace;font-size:11px;letter-spacing:.3em;color:#6D78A8}'+
  '.mpop h3{font-family:"Zen Old Mincho","Noto Serif KR",serif;font-weight:400;font-size:21px;letter-spacing:.08em;margin:6px 0 4px;color:#3A3D4F}'+
  '.mpop p{font-size:13px;color:#55586A;margin:0}'+
  '.mpop-addr{display:flex;align-items:center;gap:10px;margin:18px 0 16px;padding:12px 14px;border-radius:12px;background:#fff;box-shadow:inset 0 0 0 1px #D9D3CC;font-family:"Courier Prime",monospace;font-size:15px;color:#3B4A8A;word-break:break-all;user-select:all}'+
  '.mpop-addr i{font-style:normal;color:#E27AA8;font-family:"Segoe UI Symbol","Apple Symbols",sans-serif}'+
  '.mpop-btns{display:flex;flex-wrap:wrap;gap:8px}'+
  '.mpop-btns a,.mpop-btns button{font-family:inherit;font-size:13px;letter-spacing:.04em;border:none;cursor:pointer;text-decoration:none;padding:10px 16px;border-radius:999px;transition:.3s}'+
  '.mpop .cp{background:#3B4A8A;color:#fff}.mpop .cp:hover{background:#E27AA8}'+
  '.mpop .op{background:none;box-shadow:inset 0 0 0 1.5px #3B4A8A;color:#3B4A8A}.mpop .op:hover{background:#3B4A8A;color:#fff}'+
  '.mpop-stub{border-left:1.6px dotted #E27AA8;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:"Courier Prime",monospace;color:#3B4A8A;font-size:12px;letter-spacing:.2em;line-height:1.6;text-align:center}'+
  '.mpop-x{position:absolute;top:10px;right:76px;width:30px;height:30px;border:none;background:none;font-size:20px;line-height:1;color:#8A8C99;cursor:pointer;border-radius:50%}'+
  '.mpop-x:hover{background:rgba(59,74,138,.08)}'+
  '@media (max-width:480px){.mpop-main{padding:28px 20px 22px}.mpop-addr{font-size:13px;padding:11px 12px;gap:8px;word-break:normal;overflow-wrap:anywhere}.mpop-card{grid-template-columns:minmax(0,1fr)}.mpop-stub{display:none}.mpop-x{right:10px}.mpop-btns a,.mpop-btns button{flex:1 1 auto;text-align:center}}';
  var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);

  var pop,lastFocus,subject='';
  function t(){var l=document.documentElement.lang;return T[l]||T.ja;}
  function build(){
    pop=document.createElement('div');pop.className='mpop';pop.setAttribute('role','dialog');pop.setAttribute('aria-modal','true');pop.setAttribute('aria-labelledby','mpopT');
    pop.innerHTML='<div class="mpop-card"><button class="mpop-x" type="button">×</button><div class="mpop-main">'+
      '<div class="mpop-eb">CONTACT</div><h3 id="mpopT"></h3><p class="mpop-lead"></p>'+
      '<div class="mpop-addr"><i aria-hidden="true">✉&#xFE0E;</i><span>'+ADDR+'</span></div>'+
      '<div class="mpop-btns"><button class="cp" type="button"></button><a class="op app" href="#"></a><a class="op gm" href="#" target="_blank" rel="noopener"></a></div>'+
      '</div><div class="mpop-stub">JPN<br>↓<br>YOU</div></div>';
    document.body.appendChild(pop);
    pop.addEventListener('click',function(e){if(e.target===pop)close();});
    pop.querySelector('.mpop-x').addEventListener('click',close);
    pop.querySelector('.cp').addEventListener('click',copy);
    pop.querySelector('.app').addEventListener('click',function(){setTimeout(close,300);});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&pop.classList.contains('on'))close();});
  }
  function copy(){
    var b=pop.querySelector('.cp');
    var done=function(){b.textContent=t().copied;setTimeout(function(){b.textContent=t().copy;},1800);};
    if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(ADDR).then(done,fallback);}else fallback();
    function fallback(){var ta=document.createElement('textarea');ta.value=ADDR;ta.style.cssText='position:fixed;opacity:0';document.body.appendChild(ta);ta.select();try{document.execCommand('copy');}catch(e){}document.body.removeChild(ta);done();}
  }
  function open(href){
    if(!pop)build();
    var m=/[?&]subject=([^&]*)/.exec(href||'');subject=m?m[1]:'';
    var x=t();
    pop.querySelector('h3').textContent=x.title;
    pop.querySelector('.mpop-lead').textContent=x.lead;
    pop.querySelector('.cp').textContent=x.copy;
    pop.querySelector('.mpop-x').setAttribute('aria-label',x.close);
    var app=pop.querySelector('.app');app.textContent=x.app;app.href='mailto:'+ADDR+(subject?'?subject='+subject:'');
    var gm=pop.querySelector('.gm');gm.textContent=x.gmail;gm.href='https://mail.google.com/mail/?view=cm&fs=1&to='+encodeURIComponent(ADDR)+(subject?'&su='+subject:'');
    lastFocus=document.activeElement;
    pop.classList.add('on');
    setTimeout(function(){pop.querySelector('.cp').focus();},50);
  }
  function close(){pop.classList.remove('on');if(lastFocus&&lastFocus.focus)lastFocus.focus();}
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href^="mailto:"]');
    if(!a||(pop&&pop.contains(a)))return;
    e.preventDefault();e.stopPropagation();
    open(a.getAttribute('href'));
  },true);
})();
