// Vardir — splash lifecycle, language, mobile menu, project toggle.

(function () {
  'use strict';

  // ── Splash ────────────────────────────────────────────────────────────────
  // The <html class="splash"> flag is set by an inline <head> script before
  // paint (once per session, skipped for reduced motion). Here we just end it:
  // fade out after the reveal finishes, or immediately on click/Escape.
  var splash = document.getElementById('splash');
  var html = document.documentElement;

  function endSplash() {
    if (!splash || splash.classList.contains('splash-out')) return;
    splash.classList.add('splash-out');
    setTimeout(function () {
      html.classList.remove('splash');
      if (splash.parentNode) splash.parentNode.removeChild(splash);
    }, 500);
  }

  if (html.classList.contains('splash') && splash) {
    var timer = setTimeout(endSplash, 2700);
    splash.addEventListener('click', function () { clearTimeout(timer); endSplash(); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' || e.key === 'Enter') { clearTimeout(timer); endSplash(); }
    });
  } else if (splash && splash.parentNode) {
    splash.parentNode.removeChild(splash);
  }

  // ── Language ──────────────────────────────────────────────────────────────
  // Norwegian is in the markup; English sits in data-en on the same element.
  // The <head> script has already picked a language into <html data-lang>.
  var TEXT = {
    no: {
      title: 'Vardir — Web og programvare fra Halden',
      description: 'Vardir er et uavhengig utviklingsstudio i Halden. Programvare som varer, fra én utvikler — web, mobil og desktop, fra idé til ferdig produkt. Lokal-først der det gir mening.',
      more: 'Vis flere prosjekter', fewer: 'Vis færre prosjekter', menu: 'Meny', skip: 'Klikk for å hoppe over',
      toggle: 'EN', toggleLabel: 'View this page in English', toggleLang: 'en'
    },
    en: {
      title: 'Vardir — Web and software from Halden, Norway',
      description: 'Vardir is an independent software studio in Halden, Norway. Software that lasts, from one developer — web, mobile and desktop, from idea to finished product. Local-first where it makes sense.',
      more: 'Show more projects', fewer: 'Show fewer projects', menu: 'Menu', skip: 'Click to skip',
      toggle: 'NO', toggleLabel: 'Vis siden på norsk', toggleLang: 'nb'
    }
  };
  var lang = html.getAttribute('data-lang') === 'en' ? 'en' : 'no';
  var toggle = document.getElementById('projectsToggle');
  var more = document.getElementById('moreProjects');
  var langToggle = document.getElementById('langToggle');
  var metaDesc = document.querySelector('meta[name="description"]');

  function projectsLabel() {
    var open = more && more.classList.contains('open');
    return open ? TEXT[lang].fewer : TEXT[lang].more + ' (' + toggle.getAttribute('data-count') + ')';
  }

  function applyLanguage() {
    var t = TEXT[lang];
    var els = document.querySelectorAll('[data-en]');
    for (var i = 0; i < els.length; i++) {
      var el = els[i];
      if (!el.hasAttribute('data-no')) el.setAttribute('data-no', el.textContent);
      el.textContent = el.getAttribute(lang === 'en' ? 'data-en' : 'data-no');
    }
    html.setAttribute('lang', lang === 'en' ? 'en' : 'nb');
    html.setAttribute('data-lang', lang);
    document.title = t.title;
    if (metaDesc) metaDesc.setAttribute('content', t.description);
    if (toggle) toggle.textContent = projectsLabel();
    if (burgerBtn) burgerBtn.setAttribute('aria-label', t.menu);
    if (splash) splash.setAttribute('title', t.skip);
    if (langToggle) {
      langToggle.textContent = t.toggle;
      langToggle.setAttribute('aria-label', t.toggleLabel);
      langToggle.setAttribute('lang', t.toggleLang);
    }
  }

  var burgerBtn = document.getElementById('burger');
  if (lang === 'en') applyLanguage();

  if (langToggle) {
    langToggle.addEventListener('click', function () {
      lang = lang === 'en' ? 'no' : 'en';
      try { localStorage.setItem('vardirLang', lang); } catch (e) { /* not remembered */ }
      applyLanguage();
    });
  }

  // ── Mobile menu ───────────────────────────────────────────────────────────
  var burger = document.getElementById('burger');
  var menu = document.getElementById('mobileMenu');

  if (burger && menu) {
    burger.addEventListener('click', function () {
      var open = menu.classList.toggle('open');
      burger.setAttribute('aria-expanded', String(open));
    });
    menu.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') {
        menu.classList.remove('open');
        burger.setAttribute('aria-expanded', 'false');
      }
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth >= 860) {
        menu.classList.remove('open');
        burger.setAttribute('aria-expanded', 'false');
      }
    });
  }

  // ── Show more projects ────────────────────────────────────────────────────
  if (toggle && more) {
    toggle.addEventListener('click', function () {
      var open = more.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(open));
      toggle.textContent = projectsLabel();
    });
  }
})();
