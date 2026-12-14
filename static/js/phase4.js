/* Phase 4 accessibility and interaction enhancements. Safe alongside main.js. */
(() => {
  const toggle = document.querySelector('.menu-toggle');
  const nav = document.querySelector('.primary-nav');
  if (toggle && nav) {
    const closeMenu = () => {
      nav.classList.remove('is-open');
      toggle.setAttribute('aria-expanded', 'false');
      toggle.setAttribute('aria-label', 'Open navigation');
      document.body.classList.remove('menu-open');
    };
    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && nav.classList.contains('is-open')) {
        closeMenu();
        toggle.focus();
      }
    });
    document.addEventListener('click', (event) => {
      if (nav.classList.contains('is-open') && !nav.contains(event.target) && !toggle.contains(event.target)) closeMenu();
    });
    window.addEventListener('resize', () => {
      if (window.innerWidth > 700) closeMenu();
    }, { passive: true });
  }

  // Give unlabeled form controls a useful accessible name when a visible label exists.
  document.querySelectorAll('input, select, textarea').forEach((control) => {
    if (control.getAttribute('aria-label') || control.labels?.length) return;
    const placeholder = control.getAttribute('placeholder');
    if (placeholder) control.setAttribute('aria-label', placeholder);
  });

  // Add descriptive loading behavior to content images without overriding explicit settings.
  document.querySelectorAll('img:not([loading])').forEach((image) => {
    image.loading = 'lazy';
    image.decoding = 'async';
  });
})();
