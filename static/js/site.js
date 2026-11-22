/* Qash Compass website: the phone menu, the enlarged-screenshot view and the guide search.
   No tracking, no third-party code. Everything works without it except these three helpers. */
(function () {
  'use strict';

  // Menu button on narrow screens.
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // Enlarged screenshots: buttons with data-full open a dialog; Escape, arrows and Tab stay inside.
  var box = document.getElementById('lightbox');
  var shots = Array.prototype.slice.call(document.querySelectorAll('[data-full]'));
  if (box && shots.length) {
    var img = box.querySelector('img');
    var caption = box.querySelector('#lightbox-caption');
    var closeBtn = box.querySelector('.lightbox-close');
    var current = -1;
    var opener = null;

    function show(i) {
      // Only step within the same gallery (desktop or Android).
      var group = shots[current >= 0 ? current : i].getAttribute('data-group');
      var same = shots.filter(function (s) { return s.getAttribute('data-group') === group; });
      var pos = same.indexOf(shots[i]);
      if (pos < 0) { return; }
      current = i;
      var s = shots[i];
      img.src = s.getAttribute('data-full');
      img.alt = s.querySelector('img').alt;
      caption.textContent = s.getAttribute('data-caption') || '';
    }
    function open(i, from) {
      opener = from;
      current = -1;
      show(i);
      box.hidden = false;
      document.body.style.overflow = 'hidden';
      closeBtn.focus();
    }
    function close() {
      box.hidden = true;
      document.body.style.overflow = '';
      img.removeAttribute('src');
      if (opener) { opener.focus(); }
    }
    function step(d) {
      var group = shots[current].getAttribute('data-group');
      var same = shots.filter(function (s) { return s.getAttribute('data-group') === group; });
      var pos = (same.indexOf(shots[current]) + d + same.length) % same.length;
      show(shots.indexOf(same[pos]));
    }
    shots.forEach(function (s, i) {
      s.addEventListener('click', function () { open(i, s); });
    });
    closeBtn.addEventListener('click', close);
    box.querySelectorAll('[data-step]').forEach(function (b) {
      b.addEventListener('click', function () { step(parseInt(b.getAttribute('data-step'), 10)); });
    });
    box.addEventListener('click', function (e) { if (e.target === box) { close(); } });
    document.addEventListener('keydown', function (e) {
      if (box.hidden) { return; }
      if (e.key === 'Escape') { close(); }
      else if (e.key === 'ArrowRight') { step(1); }
      else if (e.key === 'ArrowLeft') { step(-1); }
      else if (e.key === 'Tab') {
        var f = Array.prototype.slice.call(box.querySelectorAll('button'));
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { last.focus(); e.preventDefault(); }
        else if (!e.shiftKey && document.activeElement === last) { first.focus(); e.preventDefault(); }
      }
    });
  }

  // Guide search: a small index built with the site (search-index.json), searched in the browser.
  var input = document.getElementById('guide-search');
  var results = document.getElementById('guide-results');
  if (input && results) {
    var index = null;
    function load(then) {
      if (index) { then(); return; }
      fetch('/search-index.json').then(function (r) { return r.json(); }).then(function (data) {
        index = data; then();
      }).catch(function () { results.innerHTML = '<li>Search is not available right now. Use the guide menu.</li>'; });
    }
    function escapeHtml(s) {
      return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; });
    }
    function run() {
      var q = input.value.trim().toLowerCase();
      if (q.length < 2) { results.innerHTML = ''; return; }
      var words = q.split(/\s+/);
      var found = index.map(function (e) {
        var t = e.t.toLowerCase(), x = e.x.toLowerCase(), score = 0;
        for (var i = 0; i < words.length; i++) {
          if (t.indexOf(words[i]) >= 0) { score += 3; }
          else if (x.indexOf(words[i]) >= 0) { score += 1; }
          else { return null; }
        }
        return { e: e, score: score };
      }).filter(Boolean).sort(function (a, b) { return b.score - a.score; }).slice(0, 12);
      if (!found.length) {
        results.innerHTML = '<li>No guide section matches "' + escapeHtml(input.value) + '". Try another word, or see <a href="/help/">Help</a>.</li>';
        return;
      }
      results.innerHTML = found.map(function (f) {
        var x = f.e.x, at = x.toLowerCase().indexOf(words[0]);
        var start = Math.max(0, at - 60);
        var snippet = (start > 0 ? '… ' : '') + x.slice(start, start + 170) + ' …';
        return '<li><a href="' + f.e.u + '">' + escapeHtml(f.e.t) + '</a><p>' + escapeHtml(snippet) + '</p></li>';
      }).join('');
    }
    input.addEventListener('input', function () { load(run); });
    input.addEventListener('focus', function () { load(function () {}); });
  }
})();
