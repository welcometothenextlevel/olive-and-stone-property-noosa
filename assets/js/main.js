/* Olive & Stone Property Noosa: menu, scroll reveals and enquiry forms. No dependencies. */
(function () {
  'use strict';
  var doc = document;

  /* Sticky header hairline */
  var header = doc.querySelector('.site-header');
  if (header) {
    var onScroll = function () { header.classList.toggle('is-stuck', window.scrollY > 8); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* Mobile menu */
  var toggle = doc.querySelector('.menu-toggle');
  var menu = doc.getElementById('mobile-menu');
  if (toggle && menu) {
    var setMenu = function (open) {
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      menu.classList.toggle('is-open', open);
      doc.body.classList.toggle('menu-open', open);
      if (open) { menu.removeAttribute('inert'); } else { menu.setAttribute('inert', ''); }
    };
    setMenu(false);
    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') !== 'true';
      setMenu(open);
      if (open) { var first = menu.querySelector('a'); if (first) { first.focus(); } }
    });
    doc.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') { setMenu(false); toggle.focus(); }
    });
    menu.addEventListener('click', function (e) { if (e.target.closest('a')) { setMenu(false); } });
    window.addEventListener('resize', function () { if (window.innerWidth > 1180) { setMenu(false); } });
  }

  /* Subtle scroll reveals */
  var items = doc.querySelectorAll('.reveal');
  var showAll = function () { for (var i = 0; i < items.length; i++) { items[i].classList.add('is-in'); } };
  if (!('IntersectionObserver' in window) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    showAll();
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0.05 });
    for (var i = 0; i < items.length; i++) { io.observe(items[i]); }
    /* Never leave content hidden if the observer is throttled (background tab, print) */
    window.addEventListener('beforeprint', showAll);
    window.addEventListener('pagehide', showAll);
  }

  /* Pre-select the enquiry type from links such as contact.html?interest=appraisal */
  try {
    var want = new URLSearchParams(window.location.search).get('interest');
    var opt = want ? doc.querySelector('select[name="interest"] option[data-key="' + want.replace(/[^a-z]/g, '') + '"]') : null;
    if (opt) { opt.selected = true; }
  } catch (err) { /* older browsers: leave the default */ }

  /* Enquiry forms: validation, honeypot, inline success, mailto fallback */
  var EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  var setError = function (field, msg) {
    var wrap = field.closest('.field');
    var err = wrap ? wrap.querySelector('.err') : null;
    if (msg) { field.setAttribute('aria-invalid', 'true'); } else { field.removeAttribute('aria-invalid'); }
    if (err) { err.textContent = msg || ''; }
  };
  var validate = function (field) {
    var v = (field.value || '').trim();
    var msg = '';
    if (field.required && !v) {
      msg = 'Please complete this field.';
    } else if (field.type === 'email' && v && !EMAIL.test(v)) {
      msg = 'Please enter a valid email address.';
    } else if (field.type === 'tel' && v && v.replace(/[^\d]/g, '').length < 8) {
      msg = 'Please enter a valid phone number.';
    }
    setError(field, msg);
    return !msg;
  };

  var forms = doc.querySelectorAll('form[data-enquiry]');
  Array.prototype.forEach.call(forms, function (form) {
    var status = form.querySelector('.form-status');
    var button = form.querySelector('button[type="submit"]');
    var fields = form.querySelectorAll('input:not([type="hidden"]):not(.hp-input), select, textarea');
    form.setAttribute('novalidate', '');

    Array.prototype.forEach.call(fields, function (f) {
      f.addEventListener('blur', function () { validate(f); });
      f.addEventListener('input', function () { if (f.getAttribute('aria-invalid')) { validate(f); } });
    });

    var say = function (html, isError) {
      status.hidden = false;
      status.classList.toggle('is-error', !!isError);
      status.innerHTML = html;
      status.focus();
    };

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = true, firstBad = null;
      Array.prototype.forEach.call(fields, function (f) {
        if (!validate(f)) { ok = false; if (!firstBad) { firstBad = f; } }
      });
      if (!ok) { firstBad.focus(); return; }

      var trap = form.querySelector('.hp-input');
      if (trap && trap.value) { form.reset(); say('Thank you. Your message has been sent.'); return; }

      var data = new FormData(form);
      var mail = 'mailto:mandy@oliveandstoneproperty.com.au?subject=' + encodeURIComponent('Website enquiry: ' + (data.get('interest') || 'General')) +
        '&body=' + encodeURIComponent(
          'Name: ' + (data.get('name') || '') + '\nPhone: ' + (data.get('phone') || '') + '\nEmail: ' + (data.get('email') || '') +
          (data.get('suburb') ? '\nSuburb: ' + data.get('suburb') : '') + '\n\n' + (data.get('message') || ''));
      var fallback = 'Sorry, your message could not be sent from this page. Please <a href="' + mail + '">send it by email</a> or call Mandy on <a href="tel:+61411572605">0411 572 605</a>.';

      /* The form ID is set at launch (see GO-LIVE.md). Until then, offer email instead. */
      if (form.action.indexOf('FORM_ID') !== -1) { say(fallback, true); return; }

      button.disabled = true;
      var label = button.textContent;
      button.textContent = 'Sending';
      fetch(form.action, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
        .then(function (res) {
          if (!res.ok) { throw new Error('send failed'); }
          form.reset();
          say('Thank you. Your message has been sent to Mandy.');
        })
        .catch(function () { say(fallback, true); })
        .then(function () { button.disabled = false; button.textContent = label; });
    });
  });
})();
