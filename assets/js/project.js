// Vardir — project pages: language switch (same rules as the home page).
// Norwegian is in the markup; English sits in data-en on the same element.
// Page title and description in English live on <html data-title-en / data-desc-en>.

(function () {
  'use strict';

  var html = document.documentElement;
  var lang = html.getAttribute('data-lang') === 'en' ? 'en' : 'no';
  var btn = document.getElementById('langToggle');
  var meta = document.querySelector('meta[name="description"]');
  var titleNo = document.title;
  var descNo = meta ? meta.getAttribute('content') : '';

  function apply() {
    var els = document.querySelectorAll('[data-en]');
    for (var i = 0; i < els.length; i++) {
      var el = els[i];
      if (!el.hasAttribute('data-no')) el.setAttribute('data-no', el.textContent);
      el.textContent = el.getAttribute(lang === 'en' ? 'data-en' : 'data-no');
    }
    html.setAttribute('lang', lang === 'en' ? 'en' : 'nb');
    html.setAttribute('data-lang', lang);
    document.title = lang === 'en' ? (html.getAttribute('data-title-en') || titleNo) : titleNo;
    if (meta) meta.setAttribute('content', lang === 'en' ? (html.getAttribute('data-desc-en') || descNo) : descNo);
    if (btn) {
      btn.textContent = lang === 'en' ? 'NO' : 'EN';
      btn.setAttribute('aria-label', lang === 'en' ? 'Vis siden på norsk' : 'View this page in English');
      btn.setAttribute('lang', lang === 'en' ? 'nb' : 'en');
    }
  }

  if (lang === 'en') apply();

  if (btn) {
    btn.addEventListener('click', function () {
      lang = lang === 'en' ? 'no' : 'en';
      try { localStorage.setItem('vardirLang', lang); } catch (e) { /* not remembered */ }
      apply();
    });
  }
})();
