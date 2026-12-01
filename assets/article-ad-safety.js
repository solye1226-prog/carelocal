/* Auto ads are excluded for hospital.hbuby.com in AdSense (2026-12-01).
 * No auto refresh, click handlers, ad iframe inspection, or repeated requests.
 * Keep the reserved space even when unfilled to avoid moving nearby controls.
 */
(() => {
  'use strict';
  const boot = () => {
    // Preview/local QA must never create real advertising traffic.
    if (location.hostname !== 'hospital.hbuby.com') return;
    const placement = document.querySelector('.carelocal-ad-safety');
    const unit = placement && placement.querySelector('ins.adsbygoogle');
    if (!unit || document.querySelectorAll('ins.adsbygoogle').length !== 1) return;
    let requested = false;
    let observer;
    const requestOnce = () => {
      if (requested || unit.getBoundingClientRect().width < 300 ||
          placement.getBoundingClientRect().width < 300 || window.innerWidth < 300) return;
      requested = true;
      if (observer) observer.disconnect();
      const loader = document.createElement('script');
      loader.async = true;
      loader.crossOrigin = 'anonymous';
      loader.src = 'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-2258793659580551';
      loader.addEventListener('load', () => {
        (window.adsbygoogle = window.adsbygoogle || []).push({});
      }, {once: true});
      // On failure leave the reading experience intact; do not retry.
      document.head.appendChild(loader);
    };
    if ('IntersectionObserver' in window) {
      observer = new IntersectionObserver(entries => {
        if (entries.some(entry => entry.isIntersecting)) requestOnce();
      }, {rootMargin: '200px 0px', threshold: 0});
      observer.observe(placement);
    } else {
      requestOnce();
    }
  };
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot, {once: true});
  } else {
    boot();
  }
})();
