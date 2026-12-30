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
    // Orden tänds ett i taget när påståendet kommer in i bild, eftersom sidan snäpper till avsnittet i stället för att skrolla igenom det
    var st = document.querySelector('.sd-statement'), lit = false;
    words.forEach(function (w) { w.style.color = 'var(--mg-grey-300)'; });
    var light = function () {
      if (lit) return; lit = true;
      words.forEach(function (w, i) { setTimeout(function () { w.style.color = ''; }, 200 + i * 70); });
    };
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es, o) { if (es[0].isIntersecting) { light(); o.disconnect(); } }, { threshold: .5 }).observe(st);
    } else light();
  }
  var rev = document.querySelectorAll('.sd-reveal');
  if (rev.length && 'IntersectionObserver' in window && !reduced) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }); }, { threshold: .15 });
    rev.forEach(function (el) { io.observe(el); });
  } else { rev.forEach(function (el) { el.classList.add('is-in'); }); }
})();

/* Områdena: på dator står avsnittet still medan man skrollar igenom de sex områdena, ett i taget. Skrollen snäpper till
   ett stopp per område (.sd-ix-stop), så varje område blir en egen bild i presentationen.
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
    var r = track.getBoundingClientRect(), step = (r.height - window.innerHeight) / (names.length - 1);
    if (r.top > 1 || r.bottom < window.innerHeight - 1) { scrollIdx = -1; return; }
    var i = Math.max(0, Math.min(names.length - 1, Math.round(-r.top / step)));
    lastScroll = Date.now();
    if (i !== scrollIdx || i !== cur) { scrollIdx = i; show(i); }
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
        var step = (r.height - window.innerHeight) / (names.length - 1), top = window.scrollY + r.top + step * i;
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

/* Var man är: en diskret kolumn med små polygoner till vänster, en per bild i presentationen (W-27).
   Den aktuella bilden är mörkare och längre, och dess namn står i liten text under. Polygonerna är knappar som går till bilden. Bara på dator */
(function () {
  var main = document.querySelector('.sd-slides');
  if (!main) return;
  var sel = '.sd-hero, .sd-ix-stop, .sd-cases, .sd-statement, .sd-duo, .sd-slides > .art-cta, .sd-slides > .art-more';
  var targets = Array.prototype.slice.call(document.querySelectorAll(sel));
  var areaNames = Array.prototype.slice.call(document.querySelectorAll('.sd-ix__name span'));
  var label = function (el, i) {
    if (el.classList.contains('sd-ix-stop')) return areaNames[Number(el.style.getPropertyValue('--i'))].textContent;
    if (el.classList.contains('sd-statement')) return 'Sedan 1996';
    if (el.classList.contains('sd-duo')) return 'Torsdagsfika och jobb';
    var h = el.querySelector('h1') || el.querySelector('h2') || el.querySelector('p');
    return h ? h.textContent.replace(/\s+/g, ' ').trim().replace(/\.$/, '') : 'Del ' + (i + 1);
  };
  var nav = document.createElement('nav');
  nav.className = 'sd-where';
  nav.setAttribute('aria-label', 'Delar av sidan');
  var now = document.createElement('span');
  now.className = 'sd-where__now';
  now.setAttribute('aria-hidden', 'true');
  var say = function (text) {
    if (now.textContent === text) return;
    now.classList.remove('is-in');
    void now.offsetWidth;
    now.textContent = text;
    now.classList.add('is-in');
  };
  var dots = targets.map(function (el, i) {
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'sd-where__dot' + (el.classList.contains('sd-ix-stop') ? ' sd-where__dot--area' : '');
    b.setAttribute('aria-label', label(el, i));
    b.title = label(el, i);
    b.addEventListener('click', function () {
      var top = el.getBoundingClientRect().top + window.scrollY;
      window.scrollTo({ top: top, behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    });
    b.removeAttribute('title');
    // Rubriken visas bredvid polygonen när man pekar eller fokuserar, så att man ser vart man hamnar (CSS ::after)
    b.dataset.label = label(el, i);
    nav.appendChild(b);
    return b;
  });
  // Namnet på bilden man är på, i liten text under polygonerna
  nav.appendChild(now);
  document.body.appendChild(nav);
  var cur = -1, ticking = false;
  var update = function () {
    ticking = false;
    var at = 0, mid = window.innerHeight * .4;
    targets.forEach(function (el, i) { if (el.getBoundingClientRect().top <= mid) at = i; });
    if (at === cur) return;
    if (cur >= 0) dots[cur].removeAttribute('aria-current');
    dots[at].setAttribute('aria-current', 'true');
    cur = at;
    say(dots[at].getAttribute('aria-label'));
  };
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
  window.addEventListener('resize', update);
  update();
})();
