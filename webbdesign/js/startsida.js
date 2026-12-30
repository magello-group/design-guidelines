/* Ny design för magello.se — beteenden för startsidan (Typografin).
    bilderna glider långsammare än sidan (parallax), påståendet tänds ord för ord,
   och avsnitt tonar in när de kommer i bild */
(function () {
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  // Parallax: varje .sd-par-ram flyttar sin bild långsammare än sidan. Av på mobil och med minskad rörelse
  var pars = document.querySelectorAll('.sd-par');
  if (pars.length && !reduced) {
    var t = false;
    var par = function () {
      t = false;
      var vh = window.innerHeight, on = window.innerWidth > 860;
      pars.forEach(function (box) {
        var img = box.querySelector('img'), r = box.getBoundingClientRect();
        if (!on) { img.style.transform = ''; return; }
        if (r.bottom < -200 || r.top > vh + 200) return;
        var p = (r.top + r.height / 2 - vh / 2) / (vh / 2 + r.height / 2);   // -1 till 1 medan ramen passerar. Bilden är 25 % högre än ramen, så ±10 % visar aldrig kanten
        img.style.transform = 'translate3d(0,' + (p * r.height * 0.1).toFixed(1) + 'px,0)';
      });
    };
    window.addEventListener('scroll', function () { if (!t) { t = true; requestAnimationFrame(par); } }, { passive: true });
    window.addEventListener('resize', par);
    par();
  }
  var words = document.querySelectorAll('.sd-statement b');
  if (words.length && !reduced) {
    var st = document.querySelector('.sd-statement'), t2 = false;
    words.forEach(function (w) { w.style.color = 'var(--mg-grey-300)'; });
    var light = function () {
      t2 = false;
      var r = st.getBoundingClientRect(), p = Math.min(1, Math.max(0, (window.innerHeight * .8 - r.top) / (r.height * .9)));
      var n = Math.round(p * words.length);
      words.forEach(function (w, i) { w.style.color = i < n ? '' : 'var(--mg-grey-300)'; });
    };
    window.addEventListener('scroll', function () { if (!t2) { t2 = true; requestAnimationFrame(light); } }, { passive: true });
    light();
  }
  var rev = document.querySelectorAll('.sd-reveal');
  if (rev.length && 'IntersectionObserver' in window && !reduced) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }); }, { threshold: .15 });
    rev.forEach(function (el) { io.observe(el); });
  } else { rev.forEach(function (el) { el.classList.add('is-in'); }); }
})();

/* Områdena: på dator står avsnittet still medan man skrollar igenom de sex områdena, ett i taget.
   Annars byter listan område av sig själv var 3,5 sekund tills besökaren väljer ett med klick eller piltangenter.
   Att peka visar området och pausar bytet. Bytet pausar när listan inte syns, en stund efter att man skrollat,
   och är avstängt vid minskad rörelse */
(function () {
  var ix = document.querySelector('.sd-ix');
  if (!ix) return;
  var track = document.querySelector('.sd-ix-track');
  var names = Array.prototype.slice.call(ix.querySelectorAll('.sd-ix__name'));
  var panels = ix.querySelectorAll('.sd-ix__panel');
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var canHover = window.matchMedia('(hover: hover)').matches;
  var cur = 0, chosen = false, hovering = false, visible = false, timer = null, lastScroll = 0, scrollIdx = -1;
  var show = function (i) {
    if (i === cur) return;
    cur = i;
    names.forEach(function (b, j) { b.setAttribute('aria-pressed', j === i ? 'true' : 'false'); });
    panels.forEach(function (p, j) { p.classList.toggle('is-on', j === i); });
  };
  var tick = function () {
    clearTimeout(timer);
    if (reduced || chosen || hovering || !visible || document.hidden) return;
    var wait = Math.max(3500, 3500 - (Date.now() - lastScroll) + 2500);
    timer = setTimeout(function () {
      if (Date.now() - lastScroll < 2500) { tick(); return; }
      show((cur + 1) % names.length); tick();
    }, wait);
  };
  // Skrollspåret: var i spåret man är avgör vilket område som visas (bara på dator, där avsnittet står still)
  var pinned = function () { return track && window.innerWidth > 860; };
  var onScroll = function () {
    if (!pinned()) return;
    var r = track.getBoundingClientRect(), span = r.height - window.innerHeight;
    if (r.top > 0 || r.bottom < window.innerHeight) { scrollIdx = -1; return; }
    var i = Math.min(names.length - 1, Math.floor((-r.top / span) * names.length));
    lastScroll = Date.now();
    if (i !== scrollIdx) { scrollIdx = i; show(i); }
    tick();
  };
  var sTick = false;
  window.addEventListener('scroll', function () { if (!sTick) { sTick = true; requestAnimationFrame(function () { sTick = false; onScroll(); }); } }, { passive: true });
  // Klick på ett namn: visa det, sluta byta av sig själv, och flytta skrollen dit i spåret så att de stämmer överens
  var goTo = function (i) {
    chosen = true; show(i); tick();
    if (pinned()) {
      var r = track.getBoundingClientRect();
      if (r.top <= 0 && r.bottom >= window.innerHeight) {
        var span = r.height - window.innerHeight, top = window.scrollY + r.top + span * (i + .5) / names.length;
        scrollIdx = i;
        window.scrollTo({ top: top, behavior: reduced ? 'auto' : 'smooth' });
      }
    }
  };
  names.forEach(function (b, i) {
    b.addEventListener('click', function () { goTo(i); });
    b.addEventListener('keydown', function (e) {
      var n = names.length, k = e.key, to = null;
      if (k === 'ArrowDown') to = (i + 1) % n; else if (k === 'ArrowUp') to = (i - 1 + n) % n;
      if (to !== null) { e.preventDefault(); goTo(to); names[to].focus({ preventScroll: true }); }
    });
    if (canHover) b.addEventListener('mouseenter', function () { show(i); });
  });
  if (canHover) {
    ix.addEventListener('mouseenter', function () { hovering = true; tick(); });
    ix.addEventListener('mouseleave', function () { hovering = false; tick(); });
  }
  ix.addEventListener('focusin', function () { hovering = true; tick(); });
  ix.addEventListener('focusout', function () { hovering = false; tick(); });
  document.addEventListener('visibilitychange', tick);
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { visible = es[0].isIntersecting; tick(); }, { threshold: .35 }).observe(ix);
  } else { visible = true; tick(); }
})();
