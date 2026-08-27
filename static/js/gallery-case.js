(function () {
  function nearestSlideIndex(track, slides) {
    const trackRect = track.getBoundingClientRect();
    const center = trackRect.left + trackRect.width / 2;
    let closestIndex = 0;
    let minDist = Infinity;

    slides.forEach((slide, index) => {
      const rect = slide.getBoundingClientRect();
      const slideCenter = rect.left + rect.width / 2;
      const dist = Math.abs(slideCenter - center);
      if (dist < minDist) {
        minDist = dist;
        closestIndex = index;
      }
    });

    return closestIndex;
  }

  document.querySelectorAll('[data-case-slider]').forEach((track) => {
    const caseEl = track.closest('.gallery-case');
    const stripesWrap = caseEl?.querySelector('[data-case-stripes]');
    const stripes = stripesWrap ? Array.from(stripesWrap.querySelectorAll('.gallery-case__stripe')) : [];
    const slides = Array.from(track.querySelectorAll('.gallery-case__slide'));
    if (!slides.length) return;

    let ticking = false;
    let activeIndex = 0;

    function setActiveIndex(index) {
      if (index === activeIndex) return;
      activeIndex = index;

      stripes.forEach((stripe, i) => {
        const isActive = i === index;
        stripe.classList.toggle('is-active', isActive);
        stripe.setAttribute('aria-selected', isActive ? 'true' : 'false');
      });
    }

    function updateUI() {
      ticking = false;
      setActiveIndex(nearestSlideIndex(track, slides));
    }

    function onScroll() {
      if (ticking) return;
      ticking = true;
      window.requestAnimationFrame(updateUI);
    }

    function goToSlide(index) {
      const slide = slides[index];
      if (!slide) return;
      slide.scrollIntoView({ behavior: 'smooth', inline: 'start', block: 'nearest' });
      setActiveIndex(index);
    }

    stripes.forEach((stripe) => {
      stripe.addEventListener('click', () => {
        const index = Number(stripe.dataset.stripeIndex);
        if (!Number.isNaN(index)) goToSlide(index);
      });
    });

    track.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll, { passive: true });
    updateUI();
  });
})();
