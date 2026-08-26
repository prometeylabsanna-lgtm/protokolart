(function () {
  const lightbox = document.getElementById('lightbox');
  const stage = document.getElementById('lightbox-stage');
  const labelEl = document.getElementById('lightbox-label');
  if (!lightbox || !stage) return;

  let items = [];
  let index = 0;

  function collectItems() {
    return Array.from(document.querySelectorAll('[data-lightbox-item]')).map((node) => ({
      label: node.dataset.label || '',
      src: node.dataset.src || '',
    }));
  }

  function render() {
    const item = items[index];
    if (!item) return;
    labelEl.textContent = item.label;
    stage.innerHTML = '';
    if (item.src) {
      const img = document.createElement('img');
      img.className = 'lightbox__image';
      img.src = item.src;
      img.alt = item.label;
      stage.appendChild(img);
    } else {
      const placeholder = document.createElement('div');
      placeholder.className = 'lightbox__placeholder';
      placeholder.textContent = item.label;
      stage.appendChild(placeholder);
    }
  }

  function openAt(i) {
    items = collectItems();
    if (!items.length) return;
    index = ((i % items.length) + items.length) % items.length;
    lightbox.hidden = false;
    lightbox.classList.add('is-open');
    lightbox.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    render();
  }

  function close() {
    lightbox.hidden = true;
    lightbox.classList.remove('is-open');
    lightbox.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }

  document.querySelectorAll('[data-lightbox-item]').forEach((node, i) => {
    node.addEventListener('click', () => openAt(i));
  });

  document.querySelector('[data-lightbox-close]')?.addEventListener('click', close);
  document.querySelector('[data-lightbox-prev]')?.addEventListener('click', () => openAt(index - 1));
  document.querySelector('[data-lightbox-next]')?.addEventListener('click', () => openAt(index + 1));

  lightbox.addEventListener('click', (event) => {
    if (event.target === lightbox) close();
  });

  let touchStartX = 0;
  lightbox.addEventListener('touchstart', (event) => {
    touchStartX = event.changedTouches[0].screenX;
  }, { passive: true });

  lightbox.addEventListener('touchend', (event) => {
    const delta = event.changedTouches[0].screenX - touchStartX;
    if (Math.abs(delta) < 40) return;
    openAt(delta > 0 ? index - 1 : index + 1);
  }, { passive: true });

  document.addEventListener('keydown', (event) => {
    if (!lightbox.classList.contains('is-open')) return;
    if (event.key === 'Escape') close();
    if (event.key === 'ArrowLeft') openAt(index - 1);
    if (event.key === 'ArrowRight') openAt(index + 1);
  });
})();
