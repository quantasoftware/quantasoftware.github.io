(function () {
    /* header shadow once the page moves */
    var bar = document.getElementById('topbar');
    var onScroll = function () { if (bar) bar.classList.toggle('scrolled', scrollY > 8); };
    addEventListener('scroll', onScroll, { passive: true }); onScroll();

    /* mega menus: click or Enter opens, Escape or a click elsewhere closes */
    var menuBtns = [].slice.call(document.querySelectorAll('.menu-btn'));
    var closeMenus = function (except) {
      menuBtns.forEach(function (b) {
        if (b === except) return;
        b.setAttribute('aria-expanded', 'false');
        document.getElementById(b.getAttribute('aria-controls')).hidden = true;
      });
    };
    menuBtns.forEach(function (b) {
      b.addEventListener('click', function () {
        var open = b.getAttribute('aria-expanded') === 'true';
        closeMenus(b);
        b.setAttribute('aria-expanded', open ? 'false' : 'true');
        document.getElementById(b.getAttribute('aria-controls')).hidden = open;
      });
    });
    var menus = document.getElementById('menus'), toggle = document.getElementById('menu-toggle');
    if (toggle) toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', open ? 'false' : 'true');
      menus.classList.toggle('open', !open);
      if (open) closeMenus();
    });
    document.addEventListener('click', function (e) {
      if (!e.target.closest('.menu') && !e.target.closest('#menu-toggle')) {
        closeMenus();
        if (toggle && !e.target.closest('#menus')) { toggle.setAttribute('aria-expanded', 'false'); menus.classList.remove('open'); }
      }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape') return;
      var openBtn = menuBtns.filter(function (b) { return b.getAttribute('aria-expanded') === 'true'; })[0];
      closeMenus();
      if (openBtn) openBtn.focus();
      else if (toggle && menus.classList.contains('open')) { toggle.setAttribute('aria-expanded', 'false'); menus.classList.remove('open'); toggle.focus(); }
    });

    /* theme toggle, remembered per browser */
    var root = document.documentElement, btn = document.getElementById('theme');
    var mq = matchMedia('(prefers-color-scheme: dark)');
    var current = function () { return root.dataset.theme || (mq.matches ? 'dark' : 'light'); };
    var relabel = function () { btn.setAttribute('aria-label', current() === 'dark' ? btn.dataset.toLight : btn.dataset.toDark); };
    btn.addEventListener('click', function () {
      root.dataset.theme = current() === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem('quanta-theme', root.dataset.theme); } catch (e) {}
      relabel();
    });
    relabel();

    /* speak to the visitor's platform, as firefox.com does */
    var ua = navigator.userAgent;
    var platform = /Android/.test(ua) ? 'android' : /iPhone|iPad|iPod/.test(ua) ? 'ios'
                 : /Linux|X11|CrOS/.test(ua) ? 'linux' : 'other';
    var note = document.getElementById('os-note');
    if (note) {
      /* the wording lives on the element, so each language carries its own */
      var msg = platform === 'linux' ? '' : note.dataset[platform];
      if (msg) { note.textContent = msg; note.hidden = false; }
      /* the note already says Android is coming, so don't repeat it in the pill */
      var pill = document.getElementById('soon-pill');
      if (pill && !note.hidden) pill.hidden = true;
    }
    /* on the download page, mark the card for this device */
    var mine = document.querySelector('.fit[data-platform~="' + platform + '"]');
    if (mine) mine.classList.add('mine');

    /* scroll reveal */
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
      }, { rootMargin: '0px 0px -6% 0px', threshold: .08 });
      document.querySelectorAll('.reveal').forEach(function (el) { io.observe(el); });
    } else {
      document.querySelectorAll('.reveal').forEach(function (el) { el.classList.add('in'); });
    }

    /* screenshot slots fill themselves once the file exists (.webp, then .png) */
    document.querySelectorAll('.shot[data-src]').forEach(function (slot) {
      var exts = ['webp', 'png'];
      (function tryNext(i) {
        if (i >= exts.length) return;
        var img = new Image();
        img.alt = slot.dataset.alt || ''; img.decoding = 'async';
        img.onload = function () { slot.prepend(img); slot.classList.add('loaded'); };
        img.onerror = function () { tryNext(i + 1); };
        img.src = slot.dataset.src + '.' + exts[i];
      })(0);
    });

    /* copy buttons */
    document.querySelectorAll('.copy').forEach(function (b) {
      b.addEventListener('click', function () {
        if (!navigator.clipboard) return;
        navigator.clipboard.writeText(b.dataset.copy).then(function () {
          var label = b.textContent;
          b.textContent = b.dataset.copied || 'Copied';
          setTimeout(function () { b.textContent = label; }, 1600);
        });
      });
    });
    /* step demo: advances on its own until the visitor takes over */
    document.querySelectorAll('.demo').forEach(function (demo) {
      var tabs = [].slice.call(demo.querySelectorAll('[role="tab"]'));
      var reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
      var select = function (tab, focus) {
        tabs.forEach(function (t) {
          var on = t === tab;
          t.setAttribute('aria-selected', on ? 'true' : 'false');
          t.tabIndex = on ? 0 : -1;
          document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
        });
        if (focus) tab.focus();
      };
      var stopAuto = function () { demo.classList.remove('auto'); };
      tabs.forEach(function (t, i) {
        t.addEventListener('click', function () { stopAuto(); select(t); });
        t.addEventListener('keydown', function (e) {
          var d = e.key === 'ArrowDown' || e.key === 'ArrowRight' ? 1 : e.key === 'ArrowUp' || e.key === 'ArrowLeft' ? -1 : 0;
          if (!d) return;
          e.preventDefault(); stopAuto(); select(tabs[(i + d + tabs.length) % tabs.length], true);
        });
        t.querySelector('.fill').addEventListener('animationend', function () {
          if (!demo.classList.contains('auto')) return;
          select(tabs[(i + 1) % tabs.length]);
        });
      });
      if (!reduced) demo.classList.add('auto');
      demo.addEventListener('mouseenter', function () { demo.classList.add('paused'); });
      demo.addEventListener('mouseleave', function () { demo.classList.remove('paused'); });
      demo.addEventListener('focusin', function () { demo.classList.add('paused'); });
      demo.addEventListener('focusout', function () { demo.classList.remove('paused'); });
    });

    /* roadmap filter chips */
    document.querySelectorAll('.filters').forEach(function (bar) {
      var list = document.getElementById(bar.dataset.for);
      bar.addEventListener('click', function (e) {
        var b = e.target.closest('.filter'); if (!b) return;
        bar.querySelectorAll('.filter').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        var f = b.dataset.f;
        list.querySelectorAll('li').forEach(function (li) { li.hidden = f !== 'all' && li.dataset.p.split(' ').indexOf(f) < 0; });
      });
    });
})();

  /* "Get Kolapata on your phone": closed once, it stays closed on this browser */
  (function () {
    var card = document.querySelector('#phonecard details');
    if (!card) return;
    try { if (localStorage.getItem('quanta-phonecard') === 'closed') card.open = false; } catch (e) {}
    card.addEventListener('toggle', function () {
      try { localStorage.setItem('quanta-phonecard', card.open ? 'open' : 'closed'); } catch (e) {}
    });
  })();
