/* Ny design för magello.se: beteenden för artikelsidan.
   Kräver magello.js. Varje del letar upp sina egna element och gör ingenting om de saknas. */
/* Videon: växer fram när den kommer in i bild, och byts mot YouTube-spelaren först när man klickar */
document.querySelectorAll('.art-video').forEach(function (box) {
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (entries, obs) {
      entries.forEach(function (e) { if (e.isIntersecting) { box.classList.add('is-in'); obs.disconnect(); } });
    }, { threshold: .35 }).observe(box);
  } else { box.classList.add('is-in'); }
  box.querySelector('.art-video__poster').addEventListener('click', function () {
    var f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + box.dataset.yt + '?autoplay=1&rel=0';
    f.title = this.getAttribute('aria-label');
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    this.replaceWith(f);
    box.classList.add('is-playing');
  });
});
/* Ljudspelaren: vågform av polygonstaplar som fylls med magenta när ljudet spelas */
document.querySelectorAll('.art-audio').forEach(function (box) {
  var a = box.querySelector('audio'), play = box.querySelector('.art-audio__play'),
      wave = box.querySelector('.art-audio__wave'), time = box.querySelector('.art-audio__time'),
      speed = box.querySelector('.art-audio__speed'), N = 64, bars = [], seed = 7;
  function rnd() { seed = (seed * 9301 + 49297) % 233280; return seed / 233280; }
  for (var i = 0; i < N; i++) {
    var b = document.createElement('span');
    var h = 25 + Math.round((Math.sin(i / 5) * .5 + .5) * 45 + rnd() * 30);
    b.style.height = Math.min(h, 100) + '%';
    wave.appendChild(b); bars.push(b);
  }
  function fmt(t) { t = Math.floor(t || 0); return Math.floor(t / 60) + ':' + String(t % 60).padStart(2, '0'); }
  function draw() {
    var d = a.duration || 0, p = d ? a.currentTime / d : 0, k = Math.round(p * N);
    bars.forEach(function (b, i) { b.classList.toggle('is-on', i < k); });
    time.textContent = fmt(a.currentTime) + ' / ' + fmt(d);
    wave.setAttribute('aria-valuemax', Math.floor(d)); wave.setAttribute('aria-valuenow', Math.floor(a.currentTime));
    wave.setAttribute('aria-valuetext', fmt(a.currentTime) + ' av ' + fmt(d));
  }
  a.addEventListener('loadedmetadata', draw); a.addEventListener('timeupdate', draw);
  a.addEventListener('play', function () { box.classList.add('is-playing'); play.setAttribute('aria-label', 'Pausa'); });
  a.addEventListener('pause', function () { box.classList.remove('is-playing'); play.setAttribute('aria-label', 'Spela upp artikeln'); });
  a.addEventListener('ended', function () { a.currentTime = 0; draw(); });
  play.addEventListener('click', function () { a.paused ? a.play() : a.pause(); });
  wave.addEventListener('click', function (e) {
    var r = wave.getBoundingClientRect(); if (a.duration) { a.currentTime = (e.clientX - r.left) / r.width * a.duration; draw(); }
  });
  wave.addEventListener('keydown', function (e) {
    if (!a.duration) return;
    if (e.key === 'ArrowRight') a.currentTime = Math.min(a.duration, a.currentTime + 5);
    else if (e.key === 'ArrowLeft') a.currentTime = Math.max(0, a.currentTime - 5);
    else if (e.key === 'Home') a.currentTime = 0;
    else if (e.key === 'End') a.currentTime = a.duration;
    else if (e.key === ' ' || e.key === 'Enter') { a.paused ? a.play() : a.pause(); }
    else return;
    e.preventDefault(); draw();
  });
  var rates = [1, 1.25, 1.5, 2], ri = 0;
  speed.addEventListener('click', function () {
    ri = (ri + 1) % rates.length; a.playbackRate = rates[ri];
    var t = String(rates[ri]).replace('.', ','); speed.textContent = t + '×';
    speed.setAttribute('aria-label', 'Uppspelningshastighet ' + t + ' gånger');
  });
  draw();
});
document.querySelectorAll('.art-share__copy').forEach(function (b) {
  var status = b.closest('.art-share').querySelector('.art-share__status');
  b.addEventListener('click', function () {
    var can = document.querySelector('link[rel=canonical]'), url = can ? can.href : location.href;
    function fallback() {
      var t = document.createElement('textarea'); t.value = url; t.setAttribute('readonly', '');
      t.style.position = 'fixed'; t.style.opacity = '0'; document.body.appendChild(t); t.select();
      var ok = document.execCommand('copy'); t.remove(); b.focus();
      return ok ? Promise.resolve() : Promise.reject();
    }
    (navigator.clipboard ? navigator.clipboard.writeText(url).catch(fallback) : fallback()).then(function () {
      status.textContent = 'Länken är kopierad'; b.classList.add('is-done');
      setTimeout(function () { status.textContent = ''; b.classList.remove('is-done'); }, 2500);
    }, function () { status.textContent = 'Kunde inte kopiera. Kopiera adressen i webbläsaren.'; });
  });
});

/* Flera artiklar: varje bild får en av designspråkets bildpolygoner (image-a, b, c), lugnad till halva avvikelsen, slumpad per bild */
(function () {
  var corners = [
    'polygon(3.5% 0%, 97% 1%, 100% 5%, 99% 95%, 96.5% 100%, 2.5% 98.5%, 0% 94%, 1% 4%)',
    'polygon(3% 0%, 98.5% 1.5%, 100% 7.5%, 98% 98%, 94% 100%, 1% 99%, 0% 92%, 2% 2%)',
    'polygon(0% 2.5%, 2% 0%, 99% 1%, 100% 6%, 98% 100%, 1% 98%)'
  ];
  document.querySelectorAll('.art-more-c img').forEach(function (img) {
    img.style.clipPath = corners[Math.floor(Math.random() * corners.length)];
  });
})();

/* Bildvisning: klicka på en bild i artikeln för att se den i full storlek och ladda ner den.
   Esc stänger, piltangenterna bläddrar. */
(function () {
  var figs = Array.prototype.slice.call(document.querySelectorAll('.mg-prose .art-fig'));
  var dlg = document.querySelector('.art-lightbox');
  if (!figs.length || !dlg || !dlg.showModal) return;
  var img = dlg.querySelector('.art-lightbox__img'), cap = dlg.querySelector('.art-lightbox__caption'),
      dl = dlg.querySelector('.art-lightbox__download'), count = dlg.querySelector('.art-lightbox__count'), cur = 0;
  function show(i) {
    cur = (i + figs.length) % figs.length;
    var src = figs[cur].querySelector('img'), fc = figs[cur].querySelector('figcaption');
    img.src = src.currentSrc || src.src; img.alt = src.alt;
    cap.textContent = fc ? fc.textContent : '';
    dl.href = src.getAttribute('src'); dl.setAttribute('download', src.getAttribute('src').split('/').pop());
    count.textContent = 'Bild ' + (cur + 1) + ' av ' + figs.length;
    meta(figs[cur], src);
  }
  /* Metadata: fotograf och datum från figurens data-attribut, mått, format och filstorlek från själva filen */
  var metaEl = dlg.querySelector('.art-lightbox__meta'), credit = dlg.querySelector('.art-lightbox__credit-text'), copied = dlg.querySelector('.art-lightbox__copied');
  function attribution(fig) { return 'Foto: ' + (fig.dataset.credit || 'Magello') + ', magello.se, CC BY 4.0'; }
  dlg.querySelector('.art-lightbox__copy').addEventListener('click', function () {
    var t = attribution(figs[cur]);
    function done() { copied.textContent = 'Kopierad'; setTimeout(function () { copied.textContent = ''; }, 2000); }
    if (navigator.clipboard) navigator.clipboard.writeText(t).then(done, function () { fallback(t); done(); }); else { fallback(t); done(); }
  });
  function fallback(t) { var a = document.createElement('textarea'); a.value = t; document.body.appendChild(a); a.select(); try { document.execCommand('copy'); } catch (e) {} a.remove(); }
  var datum = new Intl.DateTimeFormat('sv-SE', { day: 'numeric', month: 'long', year: 'numeric' });
  function row(k, v) { return v ? '<div><dt>' + k + '</dt><dd>' + v + '</dd></div>' : ''; }
  function meta(fig, src) {
    var file = src.getAttribute('src').split('/').pop(), ext = file.split('.').pop().toUpperCase().replace('JPEG', 'JPG');
    var d = fig.dataset.date ? datum.format(new Date(fig.dataset.date)) : '';
    var w = src.naturalWidth || src.getAttribute('width'), h = src.naturalHeight || src.getAttribute('height');
    var base = row('Foto', fig.dataset.credit) + row('Datum', d) + row('Storlek', w && h ? w + '\u00a0×\u00a0' + h + '\u00a0px' : '') + row('Format', ext);
    var lic = fig.dataset.license === 'CC BY 4.0' ? '<a href="https://creativecommons.org/licenses/by/4.0/deed.sv" rel="license">CC BY 4.0</a>' : (fig.dataset.license || '');
    base += row('Licens', lic);
    credit.textContent = 'Fri att använda, även kommersiellt, om du anger källan: ' + attribution(fig);
    metaEl.innerHTML = base;
    fetch(src.getAttribute('src'), { method: 'HEAD' }).then(function (r) {
      var b = +r.headers.get('content-length'); if (!b) return;
      var mb = b > 1e6 ? (b / 1e6).toFixed(1).replace('.', ',') + '\u00a0MB' : Math.round(b / 1e3) + '\u00a0kB';
      if (figs[cur] === fig) metaEl.innerHTML = base + row('Fil', mb);
    }).catch(function () {});
  }
  figs.forEach(function (fig, i) {
    var im = fig.querySelector('img'), fc = fig.querySelector('figcaption');
    var btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'art-zoom';
    btn.setAttribute('aria-label', 'Visa bilden i full storlek' + (fc ? ': ' + fc.textContent : ''));
    im.parentNode.insertBefore(btn, im); btn.appendChild(im);
    var ic = document.createElement('span'); ic.className = 'art-zoom__icon'; ic.setAttribute('aria-hidden', 'true'); btn.appendChild(ic);
    btn.addEventListener('click', function () { show(i); dlg.showModal(); document.documentElement.classList.add('art-noscroll'); });
  });
  dlg.querySelector('.art-lightbox__close').addEventListener('click', function () { dlg.close(); });
  dlg.querySelector('.art-lightbox__nav--prev').addEventListener('click', function () { show(cur - 1); });
  dlg.querySelector('.art-lightbox__nav--next').addEventListener('click', function () { show(cur + 1); });
  dlg.addEventListener('close', function () { document.documentElement.classList.remove('art-noscroll'); figs[cur].querySelector('.art-zoom').focus(); });
  dlg.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowRight') { show(cur + 1); e.preventDefault(); }
    if (e.key === 'ArrowLeft') { show(cur - 1); e.preventDefault(); }
  });
  dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
})();
