/* DCO Group — behaviour and motion
   Lenis smooth scroll · GSAP + ScrollTrigger + SplitText
   Three deliberate moments: the mark assembling in the hero, the division panel
   that follows the index, and the timeline drawing itself. Everything else stays still. */
(function () {
  'use strict';

  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var head = document.querySelector('.head');
  var burger = document.querySelector('.burger');
  var drawer = document.querySelector('.drawer');

  /* -------------------------------------------------------- header + menu */
  function onScroll() {
    if (head) head.classList.toggle('is-stuck', window.scrollY > 10);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  if (burger && drawer) {
    burger.addEventListener('click', function () {
      var open = !drawer.classList.contains('is-open');
      drawer.classList.toggle('is-open', open);
      burger.setAttribute('aria-expanded', String(open));
      burger.firstChild.nodeValue = open ? (document.documentElement.lang === 'sr' ? 'Zatvori' : 'Close') : (document.documentElement.lang === 'sr' ? 'Meni' : 'Menu');
      document.documentElement.style.overflow = open ? 'hidden' : '';
      if (lenis) open ? lenis.stop() : lenis.start();
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && drawer.classList.contains('is-open')) burger.click();
    });
  }

  /* ----------------------------------------------- divisions menu (desktop) */
  var hm = document.querySelector('.has-mega');
  if (hm) {
    var hb = hm.querySelector('.nav__btn'), t0;
    function setMega(open) { hm.classList.toggle('is-open', open); hb.setAttribute('aria-expanded', String(open)); }
    hb.addEventListener('click', function () { setMega(!hm.classList.contains('is-open')); });
    hm.addEventListener('mouseenter', function () { clearTimeout(t0); setMega(true); });
    hm.addEventListener('mouseleave', function () { t0 = setTimeout(function () { setMega(false); }, 160); });
    document.addEventListener('click', function (e) { if (!hm.contains(e.target)) setMega(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMega(false); });
  }
  if (drawer) drawer.addEventListener('click', function (e) { if (e.target.closest('a[href*="#"]') && burger) burger.click(); });

  /* ------------------------------------------- reading progress + back to top */
  var bar = document.querySelector('.progress i'), top = document.querySelector('.totop');
  function onProgress() {
    var max = document.documentElement.scrollHeight - innerHeight, y = scrollY;
    if (bar) bar.style.transform = 'scaleX(' + (max > 0 ? y / max : 0) + ')';
    if (top) top.classList.toggle('is-on', y > innerHeight);
  }
  addEventListener('scroll', onProgress, { passive: true }); onProgress();
  if (top) top.addEventListener('click', function (e) {
    e.preventDefault();
    if (window.__lenis) window.__lenis.scrollTo(0, { duration: 1.2 }); else scrollTo({ top: 0, behavior: 'smooth' });
  });

  /* ----------------------------------------------------- contact form */
  var form = document.getElementById('cform');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var f = form.elements, err = form.querySelector('.ferr'), st = form.querySelector('.fstatus');
    var ok = f.name.value.trim().length > 1 && /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(f.email.value.trim()) && f.msg.value.trim().length > 3;
    err.hidden = ok;
    if (!ok) return;
    var subject = 'DCO Group: ' + f.to.options[f.to.selectedIndex].text;
    var body = f.name.value.trim() + ' <' + f.email.value.trim() + '>\n\n' + f.msg.value.trim();
    location.href = 'mailto:' + f.to.value + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
    st.textContent = form.dataset.ok;
  });

  var gsap = window.gsap;
  var lenis = null;
  if (!gsap || !window.ScrollTrigger || reduced) return;

  var ST = window.ScrollTrigger;
  gsap.registerPlugin(ST);
  if (window.SplitText) gsap.registerPlugin(window.SplitText);

  /* ---------------------------------------------------------- smooth scroll */
  if (window.Lenis) {
    lenis = new window.Lenis({ lerp: 0.1 });
    window.__lenis = lenis;
    lenis.on('scroll', ST.update);
    gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
    gsap.ticker.lagSmoothing(0);
    document.addEventListener('click', function (e) {
      var a = e.target.closest('a[href^="#"]');
      if (!a || a.getAttribute('href').length < 2) return;
      var el = document.querySelector(a.getAttribute('href'));
      if (!el) return;
      e.preventDefault();
      lenis.scrollTo(el, { offset: -80, duration: 1.3 });
    });
  }

  /* ------------------------------------------------- hero: headline + mark */
  var h1 = document.querySelector('[data-split]');
  var intro = gsap.timeline({ defaults: { ease: 'power4.out' } });
  if (h1 && window.SplitText) {
    var split = new window.SplitText(h1, { type: 'lines', mask: 'lines', linesClass: 'line' });
    intro.from(split.lines, { yPercent: 105, duration: 1.15, stagger: 0.09 }, 0.15);
  }
  var after = document.querySelectorAll('[data-after]');
  if (after.length) intro.from(after, { opacity: 0, y: 14, duration: 0.9, stagger: 0.08, ease: 'power2.out' }, 0.7);

  var mark = document.querySelector('[data-mark]');
  if (mark) {
    var p = mark.querySelectorAll('[data-piece]');
    // the three pieces of the sign arrive from their own directions and lock together
    intro.from(p[0], { x: 60, y: -70, rotate: 8, opacity: 0, duration: 1.4 }, 0.25)
         .from(p[1], { x: 40, y: 80, rotate: -6, opacity: 0, duration: 1.4 }, 0.38)
         .from(p[2], { x: -70, y: 10, rotate: -10, opacity: 0, duration: 1.4 }, 0.5)
         .from(mark.querySelectorAll('[data-shade]'), { opacity: 0, duration: 0.6 }, 1.5);
    // a very slow drift as the hero scrolls away
    gsap.to(mark, {
      yPercent: 12, rotate: -4, ease: 'none',
      scrollTrigger: { trigger: mark, start: 'top 30%', end: 'bottom top', scrub: true }
    });
  }

  /* ---------------------------------- divisions: panel follows the index */
  var blocks = gsap.utils.toArray('.div-block');
  var faces = gsap.utils.toArray('.panel-face');
  if (blocks.length && faces.length && window.matchMedia('(min-width: 901px)').matches) {
    var current = 0;
    function show(i) {
      if (i === current) return;
      var from = faces[current], to = faces[i];
      var dir = i > current ? 1 : -1;
      current = i;
      gsap.killTweensOf([from, to, from.querySelector('svg'), to.querySelector('svg')]);
      to.classList.add('is-on');
      gsap.fromTo(to, { clipPath: dir > 0 ? 'inset(100% 0 0 0)' : 'inset(0 0 100% 0)' },
        { clipPath: 'inset(0% 0 0 0)', duration: 0.9, ease: 'power3.inOut', onComplete: function () {
          faces.forEach(function (f) { if (f !== to) f.classList.remove('is-on'); });
          gsap.set(to, { clearProps: 'clipPath' });
        } });
      gsap.fromTo(to.querySelector('svg'), { scale: 0.86, rotate: dir * -8 }, { scale: 1, rotate: 0, duration: 1.1, ease: 'power3.out' });
      gsap.set(to, { zIndex: 2 }); gsap.set(from, { zIndex: 1 });
    }
    blocks.forEach(function (b, i) {
      ST.create({
        trigger: b, start: 'top 55%', end: 'bottom 55%',
        onEnter: function () { show(i); }, onEnterBack: function () { show(i); }
      });
    });
  }

  /* ------------------------------------------- timeline: the rail draws in */
  var fill = document.querySelector('.timeline__fill');
  if (fill) {
    var vertical = window.matchMedia('(max-width: 860px)').matches;
    gsap.fromTo(fill, vertical ? { scaleY: 0 } : { scaleX: 0 }, {
      scaleX: 1, scaleY: 1, ease: 'none',
      scrollTrigger: { trigger: '.timeline', start: 'top 80%', end: 'bottom 60%', scrub: 0.6 }
    });
  }

  /* --------------------------------- statement: words light up as you read */
  gsap.utils.toArray('[data-read]').forEach(function (el) {
    if (!window.SplitText) return;
    var s = new window.SplitText(el, { type: 'words', wordsClass: 'w' });
    gsap.fromTo(s.words, { opacity: 0.18 }, {
      opacity: 1, stagger: 0.06, ease: 'none',
      scrollTrigger: { trigger: el, start: 'top 80%', end: 'bottom 45%', scrub: true }
    });
  });

  /* ---------------------------------------- division hero art: slow parallax */
  var art = document.querySelector('.dhero__art svg');
  if (art) {
    gsap.from(art, { scale: 0.8, rotate: -10, opacity: 0, duration: 1.4, ease: 'power3.out', delay: 0.2 });
    gsap.to(art, { yPercent: 10, ease: 'none', scrollTrigger: { trigger: '.dhero', start: 'top top', end: 'bottom top', scrub: true } });
  }

  /* =============================================================== v4: calm motion */
  gsap.utils.toArray('[data-count]').forEach(function (el) {
    var to = +el.dataset.count, from = +(el.dataset.from || 0), suf = el.dataset.suffix || '';
    var o = { v: from };
    el.textContent = from + suf;
    gsap.to(o, { v: to, duration: to > 1000 ? 1.4 : 1.8, ease: 'power2.out',
      scrollTrigger: { trigger: el, start: 'top 90%', once: true },
      onUpdate: function () { el.textContent = Math.round(o.v) + suf; } });
  });
  gsap.utils.toArray('.aura i').forEach(function (b, i) {
    gsap.to(b, { xPercent: gsap.utils.random(-12, 12), yPercent: gsap.utils.random(-10, 10),
      duration: gsap.utils.random(12, 18), repeat: -1, yoyo: true, ease: 'sine.inOut', delay: i * .5 });
  });
  gsap.to('.orbit.o1', { rotate: 360, duration: 120, repeat: -1, ease: 'none' });
  var sats = gsap.utils.toArray('.sat');
  if (sats.length) intro.from(sats, { scale: 0, opacity: 0, duration: .7, stagger: .08, ease: 'power3.out' }, 1.2);
  gsap.utils.toArray('[data-reveal]').forEach(function (el) {
    gsap.from(el, { y: 24, opacity: 0, duration: .8, ease: 'power2.out', scrollTrigger: { trigger: el, start: 'top 88%', once: true } });
  });
  ['.figures > div', '.pc', '.pcard2', '.tl', '.grid4 > div', '.prod2'].forEach(function (sel) {
    var els = gsap.utils.toArray(sel);
    if (!els.length) return;
    gsap.set(els, { y: 24, opacity: 0 });
    ST.batch(els, { start: 'top 92%', once: true, onEnter: function (b) {
      gsap.to(b, { y: 0, opacity: 1, duration: .8, stagger: .08, ease: 'power2.out', clearProps: 'transform,opacity' });
    } });
  });

  window.addEventListener('load', function () { ST.refresh(); });
})();
