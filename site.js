(function(){
document.documentElement.classList.add('js');
var b=document.getElementById('burger'),n=document.getElementById('nav');
if(b)b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});
if(n)n.addEventListener('click',function(e){if(e.target.tagName==='A'){n.classList.remove('open');b.setAttribute('aria-expanded',false)}});
var els=document.querySelectorAll('.rv');
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{threshold:.12,rootMargin:'0px 0px -40px 0px'});els.forEach(function(e){io.observe(e)})}else els.forEach(function(e){e.classList.add('in')});
var bd=document.getElementById('badge');
if(bd){try{if(sessionStorage.getItem('bd')==='1')bd.classList.add('gone')}catch(e){}
document.getElementById('badgex').addEventListener('click',function(ev){ev.preventDefault();ev.stopPropagation();bd.classList.add('gone');try{sessionStorage.setItem('bd','1')}catch(e){}})}
/* gallery */
var tiles=[].slice.call(document.querySelectorAll('.gt'));
if(tiles.length){
var fb=document.querySelectorAll('.filters button'),cur=0,vis=tiles;
fb.forEach(function(f){f.addEventListener('click',function(){fb.forEach(function(x){x.classList.remove('on')});f.classList.add('on');var c=f.dataset.f;tiles.forEach(function(t){t.hidden=!(c==='all'||t.dataset.cat===c);t.classList.add('in')});})});
var lb=document.getElementById('lb'),li=document.getElementById('lbi');
function list(){return tiles.filter(function(t){return !t.hidden})}
function show(i){vis=list();cur=(i+vis.length)%vis.length;li.src=vis[cur].dataset.full;li.alt=vis[cur].dataset.alt}
tiles.forEach(function(t){t.addEventListener('click',function(){vis=list();show(vis.indexOf(t));lb.hidden=false;document.body.style.overflow='hidden'})});
function close(){lb.hidden=true;document.body.style.overflow=''}
document.getElementById('lbx').onclick=close;document.getElementById('lbp').onclick=function(){show(cur-1)};document.getElementById('lbn').onclick=function(){show(cur+1)};
lb.addEventListener('click',function(e){if(e.target===lb)close()});
document.addEventListener('keydown',function(e){if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(cur-1);if(e.key==='ArrowRight')show(cur+1)})}
/* contact: mailto */
var f=document.getElementById('qf');
if(f)f.addEventListener('submit',function(e){e.preventDefault();var d=new FormData(f);var body='Name: '+d.get('name')+'\nPhone: '+d.get('phone')+'\nEvent type: '+d.get('type')+'\nEvent date: '+(d.get('date')||'')+'\nApprox. guests: '+(d.get('guests')||'')+'\n\n'+(d.get('msg')||'');
location.href='mailto:MyPartyPlaceInc@Yahoo.com?subject='+encodeURIComponent('Event inquiry: '+d.get('type'))+'&body='+encodeURIComponent(body)});
})();
