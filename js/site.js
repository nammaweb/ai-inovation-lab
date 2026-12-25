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
