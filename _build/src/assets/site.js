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
      document.documentElement.style.overflow = open ? 'hidden' : '';
      if (lenis) open ? lenis.stop() : lenis.start();
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && drawer.classList.contains('is-open')) burger.click();
    });
  }

  var gsap = window.gsap;
  var lenis = null;
  if (!gsap || !window.ScrollTrigger || reduced) return;

  var ST = window.ScrollTrigger;
  gsap.registerPlugin(ST);
  if (window.SplitText) gsap.registerPlugin(window.SplitText);

  /* ---------------------------------------------------------- smooth scroll */
  if (window.Lenis) {
    lenis = new window.Lenis({ lerp: 0.09 });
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

  /* =============================================================== v3: life */
  /* counters: numbers roll up digit by digit when they come into view */
  gsap.utils.toArray('[data-count]').forEach(function (el) {
    var to = +el.dataset.count, from = +(el.dataset.from || 0), suf = el.dataset.suffix || '';
    var o = { v: from };
    el.textContent = from + suf;
    gsap.to(o, {
      v: to, duration: to > 1000 ? 1.6 : 2, ease: 'power2.out',
      scrollTrigger: { trigger: el, start: 'top 88%', once: true },
      onUpdate: function () { el.textContent = Math.round(o.v) + suf; }
    });
  });

  /* aura: soft colour fields drift slowly */
  gsap.utils.toArray('.aura i').forEach(function (b, i) {
    gsap.to(b, { xPercent: gsap.utils.random(-25, 25), yPercent: gsap.utils.random(-20, 20), scale: gsap.utils.random(.85, 1.2),
      duration: gsap.utils.random(7, 12), repeat: -1, yoyo: true, ease: 'sine.inOut', delay: i * .4 });
  });

  /* orbits and rings turn */
  gsap.to('.orbit.o1', { rotate: 360, duration: 60, repeat: -1, ease: 'none' });
  gsap.to('.orbit.o2, .ring.r2', { rotate: -360, duration: 80, repeat: -1, ease: 'none' });
  var sats = gsap.utils.toArray('.sat');
  sats.forEach(function (s, i) {
    gsap.to(s, { y: i % 2 ? 14 : -14, x: i % 2 ? -8 : 8, duration: 2.4 + i * .4, repeat: -1, yoyo: true, ease: 'sine.inOut' });
  });
  if (sats.length) intro.from(sats, { scale: 0, opacity: 0, duration: .8, stagger: .1, ease: 'back.out(2)' }, 1.2);
  var hp = document.querySelectorAll('.hpill');
  if (hp.length) intro.from(hp, { y: 16, opacity: 0, duration: .7, stagger: .06, ease: 'power3.out' }, 1);

  /* section heads and groups rise in */
  gsap.utils.toArray('[data-reveal]').forEach(function (el) {
    gsap.from(el, { y: 40, opacity: 0, duration: 1, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 85%', once: true } });
  });
  ['.figures > div', '.principles > div', '.pcard', '.pcard2', '.tl', '.grid4 > div', '.row', '.mails a', '.city', '.ig a', '.prod2', '.facts > div']
    .forEach(function (sel) {
      var els = gsap.utils.toArray(sel);
      if (!els.length) return;
      gsap.set(els, { y: 34, opacity: 0 });
      ST.batch(els, { start: 'top 90%', once: true, onEnter: function (b) {
        gsap.to(b, { y: 0, opacity: 1, duration: .9, stagger: .09, ease: 'power3.out', clearProps: 'transform,opacity' });
      } });
    });

  /* product mock-ups come alive */
  gsap.utils.toArray('.pcard--wms .bar, .pcard .bar').forEach(function (b, i) {
    gsap.from(b, { scaleY: 0, transformOrigin: '50% 100%', duration: 1, delay: i * .07, ease: 'power3.out',
      scrollTrigger: { trigger: b.closest('svg'), start: 'top 85%', once: true } });
  });
  gsap.utils.toArray('.nfc').forEach(function (n) {
    gsap.fromTo(n, { opacity: .25 }, { opacity: 1, duration: 1.1, repeat: -1, yoyo: true, ease: 'sine.inOut' });
  });
  gsap.utils.toArray('.stars path').forEach(function (s, i) {
    gsap.from(s, { scale: 0, transformOrigin: 'center', duration: .5, delay: .2 + i * .12, ease: 'back.out(3)',
      scrollTrigger: { trigger: s.closest('svg'), start: 'top 85%', once: true } });
  });
  gsap.utils.toArray('.mock-card').forEach(function (c) {
    gsap.to(c, { y: -6, rotate: -1.5, transformOrigin: 'center', duration: 3, repeat: -1, yoyo: true, ease: 'sine.inOut' });
  });

  /* panel mark breathes a little */
  gsap.utils.toArray('.panel-face svg, .dhero__art svg').forEach(function (s) {
    gsap.to(s, { y: -10, duration: 3.2, repeat: -1, yoyo: true, ease: 'sine.inOut' });
  });

  /* magnetic buttons + cursor glow (pointer devices only) */
  if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
    gsap.utils.toArray('.magnetic, .head .btn').forEach(function (b) {
      var xTo = gsap.quickTo(b, 'x', { duration: .5, ease: 'power3' }), yTo = gsap.quickTo(b, 'y', { duration: .5, ease: 'power3' });
      b.addEventListener('mousemove', function (e) {
        var r = b.getBoundingClientRect();
        xTo((e.clientX - r.left - r.width / 2) * .28); yTo((e.clientY - r.top - r.height / 2) * .35);
      });
      b.addEventListener('mouseleave', function () { xTo(0); yTo(0); });
    });
    var glow = document.createElement('div');
    glow.className = 'cursor-glow'; document.body.appendChild(glow);
    var gx = gsap.quickTo(glow, 'x', { duration: .8, ease: 'power3' }), gy = gsap.quickTo(glow, 'y', { duration: .8, ease: 'power3' });
    window.addEventListener('mousemove', function (e) { document.body.classList.add('has-cursor'); gx(e.clientX); gy(e.clientY); });
    document.addEventListener('mouseleave', function () { document.body.classList.remove('has-cursor'); });

    /* cards tilt toward the pointer */
    gsap.utils.toArray('.pcard, .dhero__art, .divs__panel').forEach(function (c) {
      c.addEventListener('mousemove', function (e) {
        var r = c.getBoundingClientRect(), px = (e.clientX - r.left) / r.width - .5, py = (e.clientY - r.top) / r.height - .5;
        gsap.to(c, { rotateY: px * 6, rotateX: -py * 6, transformPerspective: 900, duration: .6, ease: 'power3.out' });
      });
      c.addEventListener('mouseleave', function () { gsap.to(c, { rotateX: 0, rotateY: 0, duration: .8, ease: 'power3.out' }); });
    });
  }

  window.addEventListener('load', function () { ST.refresh(); });
})();
