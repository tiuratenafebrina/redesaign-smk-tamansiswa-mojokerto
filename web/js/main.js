(function () {
  'use strict';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var WA = '6281330609207';

  /* ---------- Navigasi ---------- */
  var nav = $('#nav'), burger = $('#burger');
  if (burger) burger.addEventListener('click', function () {
    var o = nav.classList.toggle('open'); burger.setAttribute('aria-expanded', o);
  });
  function closeAll(except) { $$('.nav > li.open').forEach(function (li) { if (li !== except) { li.classList.remove('open'); var b = $('button', li); if (b) b.setAttribute('aria-expanded', 'false'); } }); }
  $$('.nav > li.has-sub').forEach(function (li) {
    var btn = $('button', li);
    btn.addEventListener('click', function (e) { e.stopPropagation(); var o = li.classList.toggle('open'); btn.setAttribute('aria-expanded', o); closeAll(li); });
    if (window.matchMedia('(hover:hover) and (min-width:981px)').matches) {
      li.addEventListener('mouseenter', function () { closeAll(li); li.classList.add('open'); btn.setAttribute('aria-expanded', 'true'); });
      li.addEventListener('mouseleave', function () { li.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); });
    }
  });
  document.addEventListener('click', function () { closeAll(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { closeAll(); closeSearch(); closeLight(); } });

  /* ---------- Carousel hero ---------- */
  var hero = $('.hero');
  if (hero) {
    var track = $('.slides', hero), slides = $$('.slide', hero), dotsBox = $('.dots', hero), idx = 0, timer;
    slides.forEach(function (_, i) {
      var b = document.createElement('button'); b.setAttribute('aria-label', 'Slide ' + (i + 1));
      b.addEventListener('click', function () { go(i); play(); }); dotsBox.appendChild(b);
    });
    function go(i) {
      idx = (i + slides.length) % slides.length; track.style.transform = 'translateX(-' + idx * 100 + '%)';
      $$('button', dotsBox).forEach(function (b, k) { b.classList.toggle('on', k === idx); });
      slides.forEach(function (s, k) { s.setAttribute('aria-hidden', k !== idx); });
    }
    function play() {
      clearInterval(timer);
      if (window.matchMedia('(prefers-reduced-motion:reduce)').matches) return;
      timer = setInterval(function () { go(idx + 1); }, 6500);
    }
    $('.prev', hero).addEventListener('click', function () { go(idx - 1); play(); });
    $('.next', hero).addEventListener('click', function () { go(idx + 1); play(); });
    hero.addEventListener('mouseenter', function () { clearInterval(timer); });
    hero.addEventListener('mouseleave', play);
    go(0); play();
  }

  /* ---------- Back to top ---------- */
  var up = $('#up');
  if (up) {
    window.addEventListener('scroll', function () { up.classList.toggle('show', window.scrollY > 500); });
    up.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });
  }

  /* ---------- Pencarian situs ---------- */
  var sl = $('#searchlay'), si = $('#searchinput'), sr = $('#searchres');
  function openSearch() { sl.classList.add('open'); si.value = ''; render(''); setTimeout(function () { si.focus(); }, 30); }
  function closeSearch() { if (sl) sl.classList.remove('open'); }
  function render(q) {
    q = q.toLowerCase().trim(); var list = (window.SITE_INDEX || []).filter(function (p) { return !q || (p.t + ' ' + p.g).toLowerCase().indexOf(q) > -1; }).slice(0, 12);
    sr.innerHTML = list.length ? list.map(function (p) { return '<li><a href="' + p.u + '"><b>' + p.t + '</b> <small style="color:#8a9b92">' + p.g + '</small></a></li>'; }).join('') : '<li style="padding:10px 12px;color:#4b5e54">Tidak ada hasil untuk "' + q.replace(/</g, '') + '".</li>';
  }
  if (sl) {
    $$('[data-search]').forEach(function (b) { b.addEventListener('click', openSearch); });
    si.addEventListener('input', function () { render(si.value); });
    sl.addEventListener('click', function (e) { if (e.target === sl) closeSearch(); });
  }

  /* ---------- Filter & cari berita ---------- */
  var newsGrid = $('#newsGrid');
  if (newsGrid) {
    var cur = 'all', qEl = $('#newsQ');
    function apply() {
      var q = (qEl.value || '').toLowerCase(), n = 0;
      $$('.card', newsGrid).forEach(function (c) {
        var ok = (cur === 'all' || c.dataset.cat === cur) && (!q || c.textContent.toLowerCase().indexOf(q) > -1);
        c.style.display = ok ? '' : 'none'; if (ok) n++;
      });
      $('#newsEmpty').style.display = n ? 'none' : 'block';
    }
    $$('.filters .chip').forEach(function (ch) { ch.addEventListener('click', function () { $$('.filters .chip').forEach(function (x) { x.classList.remove('on'); }); ch.classList.add('on'); cur = ch.dataset.cat; apply(); }); });
    qEl.addEventListener('input', apply);
  }

  /* ---------- Lightbox galeri ---------- */
  var lb = $('#lightbox');
  function closeLight() { if (lb) lb.classList.remove('open'); }
  if (lb) {
    $$('.gallery button').forEach(function (b) {
      b.addEventListener('click', function () {
        var im = $('img', b); $('img', lb).src = im ? im.src : ''; $('img', lb).style.display = im ? '' : 'none';
        $('figcaption', lb).textContent = b.dataset.cap || ''; lb.classList.add('open');
      });
    });
    lb.addEventListener('click', function (e) { if (e.target === lb || e.target.tagName === 'BUTTON') closeLight(); });
  }

  /* ---------- Form: validasi + kirim lewat WhatsApp ---------- */
  $$('form[data-wa]').forEach(function (f) {
    f.setAttribute('novalidate', '');
    f.addEventListener('submit', function (e) {
      e.preventDefault(); var ok = true, lines = [];
      $$('.field', f).forEach(function (fd) {
        var inp = $('input,select,textarea', fd), v = (inp.value || '').trim(), bad = false, m = $('.msg', fd);
        if (inp.required && !v) { bad = true; m.textContent = 'Kolom ini wajib diisi.'; }
        else if (inp.type === 'email' && v && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v)) { bad = true; m.textContent = 'Format email belum benar.'; }
        else if (inp.dataset.phone && v && !/^(\+62|62|0)8[0-9]{7,12}$/.test(v.replace(/[\s-]/g, ''))) { bad = true; m.textContent = 'Nomor WhatsApp belum benar, contoh 081234567890.'; }
        fd.classList.toggle('err', bad); if (bad) ok = false; else if (v) lines.push(fd.dataset.label + ': ' + v);
      });
      if (!ok) { var first = $('.field.err input,.field.err select,.field.err textarea', f); if (first) first.focus(); return; }
      var text = encodeURIComponent(f.dataset.wa + '\n\n' + lines.join('\n'));
      var s = $('.success', f.parentNode); s.classList.add('show');
      $('a', s).href = 'https://wa.me/' + WA + '?text=' + text; s.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
  });

  var y = $('#year'); if (y) y.textContent = new Date().getFullYear();
})();
