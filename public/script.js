/* Velacore Health — interactivity */
(function () {
  'use strict';

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Logo, Nov 19 2026: Dourado found that tapping it on the home page only inched the page up and added #top to the
  // address, because #top pointed at the sticky header. The logo now links home, and when you are already on the
  // home page it glides to the very top with a clean address. A new-tab click still opens the page normally.
  document.querySelectorAll('a.brand').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button) return;
      var to = new URL(a.getAttribute('href'), window.location.href);
      var path = function (p) { return p.replace(/index(\.html)?$/, '').replace(/\/$/, ''); };
      if (to.origin !== window.location.origin || path(to.pathname) !== path(window.location.pathname)) return;
      e.preventDefault();
      window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
      if (window.location.hash) history.replaceState(null, '', window.location.pathname + window.location.search);
    });
  });

  // Learn page: peptide walk-through
  Array.prototype.forEach.call(document.querySelectorAll('[data-pepwalk]'), function (w) {
    var steps = w.querySelectorAll('.pw-step');
    var btns = w.querySelectorAll('[data-go]');
    var cap = w.querySelector('.pw-cap');
    Array.prototype.forEach.call(btns, function (b, i) {
      b.addEventListener('click', function () {
        Array.prototype.forEach.call(steps, function (s, k) { s.classList.toggle('is-on', k === i); });
        Array.prototype.forEach.call(btns, function (x, k) { x.setAttribute('aria-pressed', String(k === i)); });
        cap.textContent = b.getAttribute('data-cap');
      });
    });
  });

  // Year in footer
  var yearEl = document.getElementById('year');
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  // Slide-in menu, Nov 17 2026. One panel on every page; nothing stored, nothing sent.
  (function () {
    var btn = document.getElementById('menuBtn'), panel = document.getElementById('sidePanel'), overlay = document.getElementById('panelOverlay'), closeBtn = document.getElementById('panelClose');
    if (!btn || !panel || !overlay || !closeBtn) return;
    var timer = null;
    function focusables() { return Array.prototype.filter.call(panel.querySelectorAll('a[href], button'), function (el) { return el.offsetParent !== null; }); }
    function open() {
      clearTimeout(timer); panel.hidden = false; overlay.hidden = false;
      panel.setAttribute('aria-hidden', 'false'); btn.setAttribute('aria-expanded', 'true'); document.body.classList.add('panel-open');
      requestAnimationFrame(function () { panel.classList.add('is-open'); overlay.classList.add('is-open'); });
      closeBtn.focus();
    }
    function close(returnFocus) {
      panel.classList.remove('is-open'); overlay.classList.remove('is-open');
      panel.setAttribute('aria-hidden', 'true'); btn.setAttribute('aria-expanded', 'false'); document.body.classList.remove('panel-open');
      timer = setTimeout(function () { panel.hidden = true; overlay.hidden = true; }, reduce ? 0 : 320);
      if (returnFocus) btn.focus();
    }
    btn.addEventListener('click', function () { panel.classList.contains('is-open') ? close(true) : open(); });
    closeBtn.addEventListener('click', function () { close(true); });
    overlay.addEventListener('click', function () { close(true); });
    panel.addEventListener('click', function (e) { if (e.target.closest('a')) close(false); });
    // Mouse drag scroll, Nov 18 2026 at Dourado's request, the same feel as the program row. Pull a row of cards sideways
    // to slide it, or pull anywhere up or down to scroll the menu. Touch and the wheel scroll natively.
    // A drag never counts as a click on a link.
    var x0 = null, y0 = 0, row = null, sx = 0, sy = 0, axis = null;
    panel.addEventListener('pointerdown', function (e) {
      if (e.pointerType !== 'mouse' || e.button !== 0 || e.target.closest('button')) return;
      x0 = e.clientX; y0 = e.clientY; axis = null;
      row = e.target.closest('.panel-progs'); sx = row ? row.scrollLeft : 0; sy = panel.scrollTop;
    });
    panel.addEventListener('pointermove', function (e) {
      if (x0 === null) return;
      var dx = e.clientX - x0, dy = e.clientY - y0;
      if (!axis && Math.max(Math.abs(dx), Math.abs(dy)) > 6) {
        axis = row && Math.abs(dx) >= Math.abs(dy) ? 'x' : 'y';
        (axis === 'x' ? row : panel).classList.add('is-dragging');
        panel.classList.add('is-grabbing');
        panel.setPointerCapture(e.pointerId);
      }
      if (axis === 'x') row.scrollLeft = sx - dx;
      else if (axis === 'y') panel.scrollTop = sy - dy;
    });
    function dragEnd() {
      if (x0 === null) return;
      x0 = null;
      if (axis) {
        (axis === 'x' ? row : panel).classList.remove('is-dragging');
        panel.classList.remove('is-grabbing');
        var block = function (ev) { ev.preventDefault(); ev.stopPropagation(); };
        panel.addEventListener('click', block, true);
        setTimeout(function () { panel.removeEventListener('click', block, true); }, 60);
      }
      axis = null;
    }
    panel.addEventListener('pointerup', dragEnd); panel.addEventListener('pointercancel', dragEnd);
    panel.addEventListener('dragstart', function (e) { e.preventDefault(); });
    document.addEventListener('keydown', function (e) {
      if (!panel.classList.contains('is-open')) return;
      if (e.key === 'Escape') { close(true); return; }
      if (e.key !== 'Tab') return;
      var f = focusables(); if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
  })();

  // Stepper on How it works, Nov 17 2026: the word for the step nearest the middle of the screen is lit
  var stepper = document.querySelector('[data-stepper]');
  if (stepper && 'IntersectionObserver' in window) {
    var words = [].slice.call(stepper.children), stepEls = [].slice.call(document.querySelectorAll('.hw-step'));
    var light = function (i) { words.forEach(function (w, k) { w.classList.toggle('is-on', k === i); if (k === i) w.querySelector('a').setAttribute('aria-current', 'step'); else w.querySelector('a').removeAttribute('aria-current'); }); };
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) light(stepEls.indexOf(e.target)); });
    }, { rootMargin: '-40% 0px -40% 0px', threshold: 0 });
    stepEls.forEach(function (el) { io.observe(el); });
  }

  // Phone footer as an accordion, Nov 17 2026: the script adds the class, so links stay visible without it
  var fgrid = document.querySelector('.footer-grid');
  if (fgrid && window.matchMedia('(max-width:640px)').matches) {
    fgrid.classList.add('footer-acc');
    fgrid.querySelectorAll('.footer-col h4').forEach(function (h) {
      var col = h.parentNode; h.setAttribute('role', 'button'); h.tabIndex = 0; h.setAttribute('aria-expanded', 'false');
      var flip = function () { var open = col.classList.toggle('is-open'); h.setAttribute('aria-expanded', open ? 'true' : 'false'); };
      h.addEventListener('click', flip);
      h.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); flip(); } });
    });
  }

  // Treatments dropdown: tap to open on phones, keyboard friendly everywhere
  document.querySelectorAll('.has-mega > a').forEach(function (trigger) {
    trigger.addEventListener('click', function (e) {
      var narrow = window.matchMedia('(max-width: 780px)').matches;
      var item = trigger.parentNode;
      if (narrow || !item.classList.contains('open') && e.detail === 0) {
        e.preventDefault();
        e.stopPropagation();
        var open = item.classList.toggle('open');
        item.classList.toggle('is-dismissed', !open);
        syncMega(item);
      }
    });
  });
  document.addEventListener('click', function (e) {
    document.querySelectorAll('.has-mega.open').forEach(function (item) {
      if (!item.contains(e.target)) { item.classList.remove('open'); syncMega(item); }
    });
  });

  // Keep aria-expanded true to what is on screen, and let Escape close the dropdown and return focus to Treatments
  function megaShown(item) {
    if (item.classList.contains('open')) return true;
    if (item.classList.contains('is-dismissed') || window.matchMedia('(max-width: 780px)').matches) return false;
    return item.matches(':hover') || item.matches(':focus-within');
  }
  function syncMega(item) { item.querySelector('a').setAttribute('aria-expanded', String(megaShown(item))); }
  document.querySelectorAll('.has-mega').forEach(function (item) {
    item.addEventListener('mouseenter', function () { syncMega(item); });
    item.addEventListener('mouseleave', function () { item.classList.remove('is-dismissed'); syncMega(item); });
    item.addEventListener('focusin', function () { syncMega(item); });
    item.addEventListener('focusout', function (e) {
      if (!item.contains(e.relatedTarget)) { item.classList.remove('open', 'is-dismissed'); }
      setTimeout(function () { syncMega(item); }, 0);
    });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    document.querySelectorAll('.has-mega').forEach(function (item) {
      if (!megaShown(item)) return;
      var hadFocus = item.contains(document.activeElement);
      item.classList.remove('open');
      item.classList.add('is-dismissed');
      if (hadFocus) item.querySelector('a').focus();
      syncMega(item);
    });
  });

  // FAQ: one open at a time
  var faq = document.getElementById('faqList');
  if (faq) {
    var items = faq.querySelectorAll('details');
    items.forEach(function (item) {
      item.addEventListener('toggle', function () {
        if (item.open) items.forEach(function (o) { if (o !== item) o.open = false; });
      });
    });
  }

  // Treatment filter
  var filterBtns = document.querySelectorAll('[data-filter]');
  var cards = document.querySelectorAll('#tgrid .tcard');
  filterBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var f = btn.getAttribute('data-filter');
      // Dec 1 2026: pressing the goal that is already on goes back to every program
      if (f !== 'all' && btn.classList.contains('is-active')) { var allBtn = document.querySelector('[data-filter="all"]'); if (allBtn) { allBtn.click(); return; } }
      // the Show all button hides once pressed, so keyboard focus moves to the first goal card instead of being lost
      if (f === 'all' && document.activeElement === btn) { var firstCat = document.querySelector('.cat[data-filter]'); if (firstCat) firstCat.focus(); }
      filterBtns.forEach(function (b) { b.classList.toggle('is-active', b === btn); b.setAttribute('aria-pressed', String(b === btn)); });
      if (btn.scrollIntoView) btn.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: reduce ? 'auto' : 'smooth' });
      cards.forEach(function (card) {
        var cat = card.getAttribute('data-cat');
        var show = f === 'all' || cat === f || cat === 'all';
        card.style.display = show ? '' : 'none';
      });
    });
  });

  // Program row that slides, Nov 17 2026: drag with a mouse, swipe with a thumb, the two arrows, or arrow keys on the row.
  document.querySelectorAll('[data-prow]').forEach(function (root) {
    var track = root.querySelector('.prow-track'), prev = root.querySelector('[data-prev]'), next = root.querySelector('[data-next]');
    if (!track) return;
    function step() { var c = [].filter.call(track.querySelectorAll('.tcard'), function (x) { return x.offsetParent; })[0]; return c ? c.getBoundingClientRect().width + 18 : 300; }
    function sync() {
      var max = track.scrollWidth - track.clientWidth;
      if (prev) prev.disabled = track.scrollLeft <= 2;
      if (next) next.disabled = track.scrollLeft >= max - 2;
      root.classList.toggle('at-end', track.scrollLeft >= max - 2);
      root.classList.toggle('at-start', track.scrollLeft <= 2);
    }
    function by(dx) { track.scrollBy({ left: dx, behavior: reduce ? 'auto' : 'smooth' }); }
    if (prev) prev.addEventListener('click', function () { by(-step()); });
    if (next) next.addEventListener('click', function () { by(step()); });
    track.addEventListener('scroll', sync); window.addEventListener('resize', sync); window.addEventListener('load', sync); sync();
    track.addEventListener('keydown', function (e) {
      if (e.target !== track) return;
      if (e.key === 'ArrowRight') { e.preventDefault(); by(step()); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); by(-step()); }
    });
    // Mouse drag. Touch scrolls natively. A drag never counts as a click on a card.
    var x0 = null, s0 = 0, moved = false;
    track.addEventListener('pointerdown', function (e) {
      if (e.pointerType !== 'mouse' || e.button !== 0) return;
      x0 = e.clientX; s0 = track.scrollLeft; moved = false;
    });
    track.addEventListener('pointermove', function (e) {
      if (x0 === null) return;
      var dx = e.clientX - x0;
      if (!moved && Math.abs(dx) > 6) { moved = true; track.classList.add('is-dragging'); track.setPointerCapture(e.pointerId); }
      if (moved) track.scrollLeft = s0 - dx;
    });
    function end() {
      if (x0 === null) return;
      x0 = null;
      if (moved) {
        track.classList.remove('is-dragging');
        var block = function (ev) { ev.preventDefault(); ev.stopPropagation(); };
        track.addEventListener('click', block, true);
        setTimeout(function () { track.removeEventListener('click', block, true); }, 60);
      }
    }
    track.addEventListener('pointerup', end); track.addEventListener('pointercancel', end);
    track.addEventListener('dragstart', function (e) { e.preventDefault(); });
    // Nov 19 2026, per vc-reviewer: when Tab lands on a link in a card, bring that whole card to its snap spot,
    // centered on phones, so the focused link and its ring are always on screen. Mouse drags are left alone.
    track.addEventListener('focusin', function (e) {
      var card = e.target.closest && e.target.closest('.tcard');
      if (!card || x0 !== null) return;
      try { if (!e.target.matches(':focus-visible')) return; } catch (err) {}
      var r = card.getBoundingClientRect(), t = track.getBoundingClientRect(), cs = getComputedStyle(card);
      var left = cs.scrollSnapAlign.indexOf('center') > -1
        ? r.left + r.width / 2 - t.left + track.scrollLeft - track.clientWidth / 2
        : r.left - t.left + track.scrollLeft - (parseFloat(getComputedStyle(track).scrollPaddingLeft) || 0);
      track.scrollTo({ left: Math.max(0, left), behavior: reduce ? 'auto' : 'smooth' });
    });
    filterBtns.forEach(function (b) { b.addEventListener('click', function () { track.scrollTo({ left: 0, behavior: 'auto' }); setTimeout(sync, 30); }); });
  });

  // One chooser, Dec 1 2026: a goal card filters the program cards under it. A link that carries a goal, on this page
  // or arriving from another page as #goals-<goal>, presses the matching card.
  (function () {
    var sec = document.getElementById('goals');
    if (!sec) return;
    function pick(goal) {
      var btn = sec.querySelector('[data-filter="' + goal + '"]');
      if (!btn) return false;
      if (!btn.classList.contains('is-active')) btn.click();
      sec.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
      return true;
    }
    // Dec 1 2026: the goal tiles sit at the top with the picture under them, so pressing one brings the program row up.
    var row = document.getElementById('programs');
    if (row) Array.prototype.forEach.call(sec.querySelectorAll('.cat[data-filter]'), function (b) {
      b.addEventListener('click', function (e) {
        if (!e.isTrusted) return;
        row.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
      });
    });
    Array.prototype.forEach.call(document.querySelectorAll('a[data-pick-goal]'), function (a) {
      a.addEventListener('click', function (e) { if (pick(a.getAttribute('data-pick-goal'))) e.preventDefault(); });
    });
    var m = /^#goals-([a-z]+)$/.exec(window.location.hash);
    if (m && pick(m[1]) && history.replaceState) history.replaceState(null, '', '#goals');
  })();

  // Start pages: carry the ad's UTM tags into the partner's intake link.
  (function () {
    var q = window.location.search;
    if (!q || q.indexOf('utm_') === -1) return;
    var keep = q.slice(1).split('&').filter(function (kv) { return kv.indexOf('utm_') === 0; }).join('&');
    if (!keep) return;
    Array.prototype.forEach.call(document.querySelectorAll('a[data-intake], a[data-start]'), function (a) {
      var href = a.getAttribute('href');
      if (!href || href === '#') return;
      a.setAttribute('href', href + (href.indexOf('?') === -1 ? '?' : '&') + keep);
    });
  })();

  // Intake links: placeholders stay put until the hosted intake URLs are set; real links fire a GA4 event
  document.querySelectorAll('a[data-intake]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (a.getAttribute('aria-disabled') === 'true' || a.getAttribute('href') === '#') {
        e.preventDefault();
        return;
      }
      if (typeof gtag === 'function') {
        gtag('event', 'start_visit_click', { product: a.getAttribute('data-intake'), link_url: a.href });
      }
    });
  });

  // Start pages, Nov 20 2026: a plan picked on the program page arrives as ?plan= and is selected here.
  (function () {
    var spPlans = document.querySelectorAll('.sp-plan input');
    if (!spPlans.length) return;
    var m = /[?&]plan=([a-z0-9]+)/.exec(window.location.search);
    if (!m) return;
    Array.prototype.forEach.call(spPlans, function (inp) { if (inp.value === m[1]) inp.checked = true; });
  })();

  // Program pages: plan selector updates the price box
  var planInputs = document.querySelectorAll('.plan-option input');
  if (planInputs.length) {
    var priceEl = document.getElementById('planPrice');
    var unitEl = document.getElementById('planUnit');
    var noteEl = document.getElementById('planNote');
    planInputs.forEach(function (inp) {
      inp.addEventListener('change', function () {
        if (!inp.checked) return;
        priceEl.childNodes[0].nodeValue = inp.getAttribute('data-price');
        unitEl.textContent = inp.getAttribute('data-unit');
        noteEl.textContent = inp.getAttribute('data-note');
        var thumb = document.querySelector('.pb-thumb');
        if (thumb && inp.getAttribute('data-thumb')) thumb.src = inp.getAttribute('data-thumb');
        // Nov 19 2026: a plan tied to one form, such as Semaglutide oral, sends every Start button to that form's
        // Start page, so the patient lands on the intake for what they picked. Any UTM tags already on a link stay on it.
        var to = inp.getAttribute('data-start-href');
        if (to) {
          var own = document.querySelector('#priceBox a[data-start]'), slug = own && own.getAttribute('data-start');
          document.querySelectorAll('a[data-start="' + slug + '"]:not([data-form-pick])').forEach(function (a) {
            var href = a.getAttribute('href') || '', q = href.indexOf('?');
            a.setAttribute('href', to + (q > -1 ? href.slice(q) : ''));
          });
        }
        // Nov 20 2026: the phone bar follows the selected plan on every program.
        var bar = document.querySelector('#mobileCta .mcta-price');
        if (bar && inp.getAttribute('data-bar')) bar.innerHTML = inp.getAttribute('data-bar');
        // Nov 20 2026: the plan picked here is the one selected on the Start page. Its id rides in the Start link;
        // the default plan and a plan with its own Start page carry nothing. UTM tags on the link stay.
        var pbox = document.querySelector('#priceBox a[data-start]'), pslug = pbox && pbox.getAttribute('data-start');
        var pp = inp.getAttribute('data-plan-param');
        if (pslug) document.querySelectorAll('a[data-start="' + pslug + '"]:not([data-form-pick])').forEach(function (a) {
          var href = a.getAttribute('href') || '', hash = '', hi = href.indexOf('#');
          if (hi > -1) { hash = href.slice(hi); href = href.slice(0, hi); }
          var qi = href.indexOf('?'), path = qi > -1 ? href.slice(0, qi) : href;
          var keep = qi > -1 ? href.slice(qi + 1).split('&').filter(function (kv) { return kv && kv.indexOf('plan=') !== 0; }) : [];
          if (pp) keep.push('plan=' + encodeURIComponent(pp));
          a.setAttribute('href', path + (keep.length ? '?' + keep.join('&') : '') + hash);
        });
      });
    });
  }

  // Sticky mobile CTA: shown only after the hero scrolls away, hidden again on the start section
  var mobileCta = document.getElementById('mobileCta');
  var heroSec = document.querySelector('.hero, .hub, .prog-hero');
  var intakeSec = document.getElementById('intake') || document.getElementById('start');
  if (mobileCta && 'IntersectionObserver' in window) {
    var heroVisible = !!heroSec, intakeVisible = false, carVisible = false, btnsVisible = false, chVisible = false; // pages without a hero show the bar at once
    var carSec = document.querySelector('[data-prow]');
    var update = function () {
      var chRes = document.getElementById('chResults');
      var show = !heroVisible && !intakeVisible && !carVisible && !btnsVisible && !(chVisible && chRes && chRes.children.length);
      mobileCta.classList.toggle('is-shown', show);
      mobileCta.classList.toggle('is-hidden', !show);
    };
    if (heroSec) new IntersectionObserver(function (e) { heroVisible = e[0].isIntersecting; update(); }, { threshold: 0.1 }).observe(heroSec);
    if (intakeSec) new IntersectionObserver(function (e) { intakeVisible = e[0].isIntersecting; update(); }, { threshold: 0.05 }).observe(intakeSec);
    if (carSec) new IntersectionObserver(function (e) { carVisible = e[0].isIntersecting; update(); }, { threshold: 0.05 }).observe(carSec);
    // the chooser's results are the answer to Find your program, so the bar steps aside while they are on screen
    var chResEl = document.getElementById('chResults');
    if (chResEl) new IntersectionObserver(function (e) { chVisible = e[0].isIntersecting; update(); }).observe(chResEl);
    // Nov 19 2026, one main button per screen: the bar also steps aside while any other green button in the page is in view.
    // Buttons added later, like the chooser's result cards, are watched too, and removed ones stop counting.
    var inView = [], mainEl = document.querySelector('main');
    if (mainEl) {
      var recount = function () {
        inView = inView.filter(function (b) { return document.documentElement.contains(b); });
        btnsVisible = inView.length > 0; update();
      };
      var btnObs = new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          var i = inView.indexOf(e.target);
          if (e.isIntersecting && i < 0) inView.push(e.target);
          if (!e.isIntersecting && i >= 0) inView.splice(i, 1);
        });
        recount();
      });
      var watchIn = function (node) {
        if (node.nodeType !== 1 || mobileCta.contains(node)) return;
        if (node.matches('.btn-primary')) btnObs.observe(node);
        Array.prototype.forEach.call(node.querySelectorAll('.btn-primary'), function (b) { btnObs.observe(b); });
      };
      watchIn(mainEl);
      if ('MutationObserver' in window) new MutationObserver(function (ms) {
        ms.forEach(function (m) { Array.prototype.forEach.call(m.addedNodes, watchIn); });
        recount();
      }).observe(mainEl, { childList: true, subtree: true });
    }
    update();
  }

  // Email links, Nov 18 2026: on a computer with no mail app set up, a mailto link does nothing. Every email link
  // also copies the address and says so, and still opens the mail app where there is one. Nothing is sent anywhere.
  (function () {
    if (!document.querySelector('a[href^="mailto:"]')) return;
    // the empty live region exists from page load so screen readers announce the first message
    var note = document.createElement('div'), hide = null;
    note.className = 'copy-note'; note.setAttribute('role', 'status'); note.setAttribute('aria-live', 'polite');
    document.body.appendChild(note);
    function say(text) {
      note.textContent = text; note.classList.add('is-on');
      clearTimeout(hide); hide = setTimeout(function () { note.classList.remove('is-on'); }, 3200);
    }
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href^="mailto:"]');
      if (!a) return;
      var addr = a.getAttribute('href').slice(7).split('?')[0];
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(addr).then(function () { say('Email address copied: ' + addr); }, function () { say('Our email: ' + addr); });
      } else { say('Our email: ' + addr); }
    });
  })();

})();
