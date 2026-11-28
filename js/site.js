(function(){
var b=document.querySelector('.menu-btn'),n=document.getElementById('mainnav');
if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)})}
document.querySelectorAll('.vid[data-yt]').forEach(function(el){
 el.addEventListener('click',function(){
  var f=document.createElement('iframe');
  f.src='https://www.youtube-nocookie.com/embed/'+el.getAttribute('data-yt')+'?autoplay=1&rel=0&playsinline=1';
  f.title=el.getAttribute('data-title')||'Namma Web video';
  f.allow='accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture';
  f.setAttribute('allowfullscreen','');
  el.innerHTML='';el.appendChild(f);
 });
});
})();
