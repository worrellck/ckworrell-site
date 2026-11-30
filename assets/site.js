(function(){
  // Rotating word (3s per word, 0.5s colour ease)
  var words = [['Maker.','#000000'],['Hiker.','#03b8e6'],['Price is Right Winner.','#6cdb8b'],['Builder.','#e25f37'],['Girl Dad.','#ff11b8'],['Photographer.','#606060']];
  var rot = document.getElementById('rotator');
  if (rot){ var wi = 0; setInterval(function(){ wi = (wi + 1) % words.length; rot.textContent = words[wi][0]; rot.style.color = words[wi][1]; }, 3000); }

  // Card hover states
  document.querySelectorAll('.hoverable').forEach(function(card){
    card.addEventListener('mouseenter', function(){ card.classList.add('is-hover'); });
    card.addEventListener('mouseleave', function(){ card.classList.remove('is-hover'); });
    card.addEventListener('focusin', function(){ card.classList.add('is-hover'); });
    card.addEventListener('focusout', function(){ card.classList.remove('is-hover'); });
  });

  // Scale card art when the column is narrower than 545px
  document.querySelectorAll('.feature .media:not(.plain)').forEach(function(m){
    var stage = document.createElement('div'); stage.className = 'stage';
    while (m.firstChild) stage.appendChild(m.firstChild);
    m.appendChild(stage);
  });
  function fitMedia(){
    document.querySelectorAll('.feature .media:not(.plain)').forEach(function(m){
      if (m.clientWidth) m.style.setProperty('--s', Math.min(1, m.clientWidth / 545));
    });
  }
  window.addEventListener('resize', fitMedia); fitMedia();

  // Scroll reveal
  var els = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window){
    var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } }); }, {threshold: .12, rootMargin: '0px 0px -40px 0px'});
    els.forEach(function(el){ io.observe(el); });
  } else els.forEach(function(el){ el.classList.add('in'); });

  // /#work scrolls to Selected Work
  if (location.hash === '#work'){ var t = document.getElementById('work'); if (t) setTimeout(function(){ t.scrollIntoView({behavior:'smooth'}); }, 300); }
})();
