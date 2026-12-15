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

  window.addEventListener('load', function () { ST.refresh(); });
})();
