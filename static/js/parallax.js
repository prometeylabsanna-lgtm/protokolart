(function () {
  let fixedRafId = null;

  function initParallax() {
    if (fixedRafId !== null) {
      cancelAnimationFrame(fixedRafId);
      fixedRafId = null;
    }

    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

    const fixedBgs = [...document.querySelectorAll('[data-parallax-fixed]')];
    if (!fixedBgs.length) return;

    let lastFixed = -1;

    function tickFixed() {
      const scrollY = window.scrollY;

      if (scrollY !== lastFixed) {
        lastFixed = scrollY;
        fixedBgs.forEach((bg) => {
          const speed = parseFloat(bg.dataset.parallaxFixedSpeed ?? '0.15');
          bg.style.transform = `translate3d(0, ${(-scrollY * speed).toFixed(2)}px, 0)`;
        });
      }

      fixedRafId = requestAnimationFrame(tickFixed);
    }

    fixedRafId = requestAnimationFrame(tickFixed);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initParallax);
  } else {
    initParallax();
  }

  window.paInitParallax = initParallax;
})();
