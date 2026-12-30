// Namma Web — menu, lite YouTube, scroll reveal
(function(){
  var btn=document.querySelector('.menu-btn'),nav=document.getElementById('mainnav');
  if(btn&&nav){btn.addEventListener('click',function(){var open=nav.classList.toggle('open');btn.setAttribute('aria-expanded',open);});}
  document.querySelectorAll('.vid').forEach(function(v){
    v.addEventListener('click',function(){
      var id=v.getAttribute('data-yt');if(!id)return;
      var f=document.createElement('iframe');
      f.src='https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0';
      f.title=v.getAttribute('data-title')||'Video';f.allow='accelerometer;autoplay;encrypted-media;picture-in-picture';
      f.allowFullscreen=true;f.style.cssText='width:100%;aspect-ratio:16/9;border:0;border-radius:16px';
      v.replaceWith(f);
    });
  });
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{threshold:.12});
    document.querySelectorAll('.card,.win,.band,.cta-band').forEach(function(el){el.classList.add('reveal');io.observe(el);});
  }
})();

/* Shakthi AI Competition — apply popup + banner (2026-12-30)
   Clicking any Apply / hr@nammaweb.com job link shows the competition
   popup first; email application remains available inside the popup.
   Direct placement wording is for selected/winners only. */
(function(){
  var REG='/shakthi-ai-competition/register/';
  var path=location.pathname||'/';
  if(path.indexOf('/shakthi-ai-competition')===0) return;
  var css=document.createElement('style');
  css.textContent=[
    '.nw-pop-ov{position:fixed;inset:0;background:rgba(4,20,28,.72);z-index:99990;display:flex;align-items:center;justify-content:center;padding:16px}',
    '.nw-pop{background:#fff;color:#0b2b36;max-width:520px;width:100%;border-radius:20px;padding:28px 24px 22px;position:relative;box-shadow:0 24px 60px rgba(0,0,0,.35);font-family:inherit;text-align:left;max-height:92vh;overflow:auto}',
    '.nw-pop h2{margin:0 36px 10px 0;font-size:26px;line-height:1.2;color:#063f4d}',
    '.nw-pop p{margin:0 0 12px;font-size:16px;line-height:1.55}',
    '.nw-pop .nw-win{font-size:19px;font-weight:800;color:#007a87}',
    '.nw-pop-x{position:absolute;top:10px;right:12px;border:0;background:#eef6f7;width:36px;height:36px;border-radius:50%;font-size:20px;cursor:pointer;color:#063f4d}',
    '.nw-pop-btn{display:block;text-align:center;background:#007a87;color:#fff!important;text-decoration:none;font-weight:800;font-size:18px;padding:15px 18px;border-radius:12px;margin:14px 0 10px}',
    '.nw-pop-btn:hover{background:#005f69}',
    '.nw-pop-alt{display:block;text-align:center;color:#007a87;font-weight:700;padding:8px;text-decoration:underline}',
    '.nw-pop small{display:block;color:#5b7078;line-height:1.45;margin-top:8px}',
    '.nw-banner{position:fixed;left:12px;right:12px;bottom:12px;z-index:99980;background:#063f4d;color:#fff;border-radius:14px;padding:12px 44px 12px 16px;box-shadow:0 12px 34px rgba(0,0,0,.3);font-size:15px;line-height:1.4}',
    '.nw-banner a{color:#7ef0e2;font-weight:800}',
    '.nw-banner-x{position:absolute;top:6px;right:8px;border:0;background:transparent;color:#fff;font-size:20px;cursor:pointer;padding:4px 8px}',
    '@media(max-width:560px){.nw-pop h2{font-size:22px}.nw-banner{font-size:14px}}'
  ].join('');
  document.head.appendChild(css);

  function closePop(ov){ if(ov&&ov.parentNode) ov.parentNode.removeChild(ov); document.removeEventListener('keydown',esc); }
  var esc=function(e){ if(e.key==='Escape'){ var ov=document.querySelector('.nw-pop-ov'); closePop(ov);} };
  function showPop(mailHref){
    if(document.querySelector('.nw-pop-ov')) return;
    var ov=document.createElement('div'); ov.className='nw-pop-ov';
    ov.setAttribute('role','dialog'); ov.setAttribute('aria-modal','true'); ov.setAttribute('aria-label','Shakthi AI Competition registration');
    ov.innerHTML='<div class="nw-pop">'
      +'<button class="nw-pop-x" aria-label="Close">&times;</button>'
      +'<h2>\uD83C\uDFC6 Win \u20B91,00,000 + Direct Placement</h2>'
      +'<p class="nw-win">Applying for a job / internship? Register &amp; win first.</p>'
      +'<p>Join the <strong>Shakthi AI Competition</strong> with a team of <strong>2 or 4</strong>. <strong>Selected / winning team members get direct placement / direct hiring opportunities at NWR Labs \u2014 no separate interview round for them</strong> (winning freshers up to 4 LPA; terms shared with the selected/winning team).</p>'
      +'<p>Registration closes <strong>25 January 2027</strong>. Open for school\u2013PUC, diploma, degree (any stream), postgraduates and passed-out graduates.</p>'
      +'<a class="nw-pop-btn" href="'+REG+'">Register &amp; Win \u2192</a>'
      +(mailHref?'<a class="nw-pop-alt" href="'+mailHref+'">Continue email application to hr@nammaweb.com</a>':'')
      +'<small>Direct placement is for selected/winners only \u2014 not a job guarantee for every applicant. Show your skills, get selected, get placed.</small>'
      +'</div>';
    document.body.appendChild(ov);
    document.addEventListener('keydown',esc);
    ov.addEventListener('click',function(e){ if(e.target===ov) closePop(ov); });
    ov.querySelector('.nw-pop-x').addEventListener('click',function(){ closePop(ov); });
    var reg=ov.querySelector('.nw-pop-btn'); if(reg) reg.focus();
  }

  document.addEventListener('click',function(e){
    var a=e.target.closest?e.target.closest('a'):null; if(!a) return;
    var href=a.getAttribute('href')||'';
    var txt=(a.textContent||'').trim().toLowerCase();
    var isHrMail=href.toLowerCase().indexOf('mailto:hr@nammaweb.com')===0;
    var isApply=txt.indexOf('apply')===0||txt.indexOf('mail hr')===0;
    if(isHrMail&&(isApply||href.toLowerCase().indexOf('subject=application')>-1)){
      e.preventDefault(); showPop(href);
    }
  });

  /* Dismissible bottom banner, once per browser session */
  try{
    if(!sessionStorage.getItem('nwCompBanner')){
      var b=document.createElement('div'); b.className='nw-banner';
      b.innerHTML='\uD83C\uDFC6 <strong>Win \u20B91,00,000 + Direct Placement</strong> for selected winners \u2014 no interview for them. <a href="'+REG+'">Register your team of 2 or 4 \u2192</a> Closes 25 Jan 2027.'
        +'<button class="nw-banner-x" aria-label="Dismiss">&times;</button>';
      document.body.appendChild(b);
      b.querySelector('.nw-banner-x').addEventListener('click',function(){
        b.parentNode.removeChild(b);
        try{sessionStorage.setItem('nwCompBanner','1');}catch(_){}
      });
    }
  }catch(_){}
})();
