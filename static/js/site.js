(function () {
  const menu = document.getElementById('mobile-menu');
  const menuToggle = document.querySelector('[data-menu-toggle]');
  const menuClose = document.querySelector('[data-menu-close]');
  const leadModal = document.getElementById('lead-modal');
  const leadSourceInput = document.querySelector('[data-lead-source-input]');
  const geoSheet = document.getElementById('geo-sheet');
  const geoPicker = document.getElementById('geo-picker');

  function openMenu() {
    if (!menu) return;
    menu.hidden = false;
    menu.classList.add('is-open');
    menuToggle?.setAttribute('aria-expanded', 'true');
    document.body.style.overflow = 'hidden';
  }

  function closeMenu() {
    if (!menu) return;
    menu.hidden = true;
    menu.classList.remove('is-open');
    menuToggle?.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = '';
  }

  function openLeadModal(source) {
    if (!leadModal) return;
    if (source && leadSourceInput) leadSourceInput.value = source;
    leadModal.hidden = false;
    leadModal.classList.add('is-open');
    leadModal.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    closeMenu();
  }

  function closeLeadModal() {
    if (!leadModal) return;
    leadModal.hidden = true;
    leadModal.classList.remove('is-open');
    leadModal.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }

  function closeNavDropdown() {
    const panel = document.getElementById('header-services-menu');
    const toggle = document.querySelector('[data-nav-dropdown-toggle]');
    if (!panel || !toggle) return;
    panel.hidden = true;
    toggle.setAttribute('aria-expanded', 'false');
  }

  function toggleNavDropdown() {
    const panel = document.getElementById('header-services-menu');
    const toggle = document.querySelector('[data-nav-dropdown-toggle]');
    if (!panel || !toggle) return;
    const expanded = toggle.getAttribute('aria-expanded') === 'true';
    panel.hidden = expanded;
    toggle.setAttribute('aria-expanded', expanded ? 'false' : 'true');
  }

  document.querySelector('[data-nav-dropdown-toggle]')?.addEventListener('click', (event) => {
    event.stopPropagation();
    toggleNavDropdown();
  });

  document.addEventListener('click', (event) => {
    if (!(event.target instanceof Element)) return;
    if (!event.target.closest('[data-nav-dropdown]')) closeNavDropdown();
  });

  menuToggle?.addEventListener('click', openMenu);
  menuClose?.addEventListener('click', closeMenu);

  document.querySelectorAll('[data-lead-open]').forEach((button) => {
    button.addEventListener('click', () => {
      openLeadModal(button.dataset.leadSource || 'home');
    });
  });

  document.querySelectorAll('[data-lead-close]').forEach((button) => {
    button.addEventListener('click', closeLeadModal);
  });

  leadModal?.addEventListener('click', (event) => {
    if (event.target === leadModal) closeLeadModal();
  });

  document.querySelectorAll('[data-faq-toggle]').forEach((button) => {
    button.addEventListener('click', () => {
      const answer = button.parentElement?.querySelector('.faq-item__answer');
      const expanded = button.getAttribute('aria-expanded') === 'true';
      button.setAttribute('aria-expanded', expanded ? 'false' : 'true');
      if (answer) answer.hidden = expanded;
      const sign = button.querySelector('.faq-item__sign');
      if (sign) sign.textContent = expanded ? '+' : '−';
    });
  });

  function openGeoSheet() {
    if (geoSheet) geoSheet.hidden = false;
  }

  function closeGeoSheet() {
    if (geoSheet) geoSheet.hidden = true;
    if (geoPicker) geoPicker.hidden = true;
  }

  document.querySelectorAll('[data-geo-open]').forEach((button) => {
    button.addEventListener('click', openGeoSheet);
  });
  document.querySelectorAll('[data-geo-close]').forEach((button) => {
    button.addEventListener('click', closeGeoSheet);
  });
  document.querySelectorAll('[data-geo-pick]').forEach((button) => {
    button.addEventListener('click', () => {
      if (geoSheet) geoSheet.hidden = true;
      if (geoPicker) geoPicker.hidden = false;
    });
  });

  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') {
      closeMenu();
      closeLeadModal();
      closeGeoSheet();
      closeNavDropdown();
    }
  });
})();
