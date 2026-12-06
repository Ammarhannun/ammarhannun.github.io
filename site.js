// Scroll-driven animations: reveal on scroll, words lighting up, stacking
// project cards, doodle + timeline drawing, progress bar, and screenshot zoom.
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---- reveal on scroll ----
  var reveals = document.querySelectorAll('.r, .tl-item, .draw, .stack-item');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.05, rootMargin: '0px 0px -20px 0px' });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('in'); });
  }

  // ---- split the statement into words ----
  var statement = document.querySelector('.statement p');
  var words = [];
  if (statement) {
    var html = '';
    statement.innerHTML.split(/(<em>.*?<\/em>)|\s+/).forEach(function (part) {
      if (!part) return;
      if (part.indexOf('<em>') === 0) {
        part.replace(/<\/?em>/g, '').split(/\s+/).forEach(function (w) { html += '<span class="w hl">' + w + '</span> '; });
      } else {
        html += '<span class="w">' + part + '</span> ';
      }
    });
    statement.innerHTML = html;
    words = statement.querySelectorAll('.w');
  }

  var progress = document.querySelector('.progress');
  var nav = document.querySelector('.nav');
  var stmtSection = document.querySelector('.statement');
  var doodle = document.querySelector('.doodle path');
  var doodleLen = 0;
  if (doodle && doodle.getTotalLength) {
    doodleLen = doodle.getTotalLength();
    doodle.style.strokeDasharray = doodleLen;
    doodle.style.strokeDashoffset = reduce ? 0 : doodleLen;
  }
  var tl = document.querySelector('.tl');
  var tlFill = document.querySelector('.tl-fill');

  function clamp(v) { return Math.max(0, Math.min(1, v)); }

  function frame() {
    var y = window.scrollY, vh = window.innerHeight;
    var max = document.documentElement.scrollHeight - vh;
    if (progress) progress.style.transform = 'scaleX(' + (max > 0 ? y / max : 0) + ')';
    if (nav) nav.classList.toggle('scrolled', y > 10);
    if (reduce) return;

    // doodle draws over the first screen and a half
    if (doodle && doodleLen) {
      var p = clamp(0.25 + y / (vh * 1.2));
      doodle.style.strokeDashoffset = doodleLen * (1 - p);
    }

    // statement words light up one by one
    if (stmtSection && words.length) {
      var r = stmtSection.getBoundingClientRect();
      var t = clamp((-r.top + vh * 0.15) / (r.height - vh * 0.9));
      var n = Math.round(t * words.length);
      for (var i = 0; i < words.length; i++) words[i].classList.toggle('on', i < n);
    }

    // experience line fills as you read down
    if (tl && tlFill) {
      var tr = tl.getBoundingClientRect();
      tlFill.style.transform = 'scaleY(' + clamp((vh * 0.65 - tr.top) / tr.height) + ')';
    }
  }

  var ticking = false;
  function onScroll() {
    if (!ticking) { ticking = true; requestAnimationFrame(function () { frame(); ticking = false; }); }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  frame();

  // ---- homepage cards play their demo video while on screen ----
  var vids = document.querySelectorAll('.card-video');
  if (vids.length && 'IntersectionObserver' in window && !reduce) {
    var vio = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        var v = e.target;
        if (e.isIntersecting) {
          if (!v.src) { v.src = v.dataset.src; }
          var p = v.play();
          if (p && p.then) p.then(function () { v.classList.add('playing'); }).catch(function () {});
        } else {
          v.pause();
        }
      });
    }, { threshold: 0.35 });
    vids.forEach(function (v) { vio.observe(v); });
  }

  // ---- light / dark toggle (remembers the choice) ----
  var themeBtn = document.querySelector('.theme-btn');
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      var root = document.documentElement;
      var current = root.getAttribute('data-theme') ||
        (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
      var next = current === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('theme', next); } catch (e) {}
      themeBtn.setAttribute('aria-label', next === 'dark' ? 'Switch to light mode' : 'Switch to dark mode');
    });
  }

  // ---- screenshot zoom ----
  var zoomables = document.querySelectorAll('.shot img, .figures img');
  if (!zoomables.length) return;
  var box = document.createElement('div');
  box.className = 'lightbox';
  box.setAttribute('role', 'dialog');
  box.setAttribute('aria-label', 'Enlarged image');
  var big = document.createElement('img');
  box.appendChild(big);
  document.body.appendChild(box);
  function close() { box.classList.remove('open'); }
  zoomables.forEach(function (img) {
    img.tabIndex = 0;
    function open() { big.src = img.src; big.alt = img.alt; box.classList.add('open'); }
    img.addEventListener('click', open);
    img.addEventListener('keydown', function (e) { if (e.key === 'Enter') open(); });
  });
  box.addEventListener('click', close);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
})();

// ================= sophistication layer =================
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(pointer: fine)').matches;

  // ---- live particle field in the hero ----
  var canvas = document.querySelector('.field');
  if (canvas && !reduce) {
    var ctx = canvas.getContext('2d');
    var hero = canvas.parentElement;
    var W = 0, H = 0, dpr = Math.min(window.devicePixelRatio || 1, 2);
    var pts = [], mouse = { x: -9999, y: -9999 }, running = true, t = 0;
    var css = getComputedStyle(document.documentElement);
    function colors() { return { a: css.getPropertyValue('--accent').trim() || '#f5c518', ink: css.getPropertyValue('--ink').trim() || '#161412' }; }
    var col = colors();
    function size() {
      var r = hero.getBoundingClientRect();
      W = r.width; H = r.height;
      canvas.width = W * dpr; canvas.height = H * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var n = Math.round(Math.min(140, (W * H) / 9000));
      pts = [];
      for (var i = 0; i < n; i++) {
        pts.push({ x: Math.random() * W, y: Math.random() * H, vx: 0, vy: 0, m: Math.random() < .18 ? 2.6 : 1.1 });
      }
    }
    function step() {
      if (!running) return;
      t += 0.0035;
      ctx.clearRect(0, 0, W, H);
      for (var i = 0; i < pts.length; i++) {
        var p = pts[i];
        // smooth flow field
        var ang = Math.sin(p.x * 0.0021 + t) * 1.6 + Math.cos(p.y * 0.0027 - t * 1.3) * 1.6;
        p.vx += Math.cos(ang) * 0.018; p.vy += Math.sin(ang) * 0.018;
        // the cursor pushes particles away
        var dx = p.x - mouse.x, dy = p.y - mouse.y, d2 = dx * dx + dy * dy;
        if (d2 < 22000) { var f = (22000 - d2) / 22000; p.vx += dx * f * 0.0022; p.vy += dy * f * 0.0022; }
        p.vx *= 0.96; p.vy *= 0.96;
        p.x += p.vx * (2 / p.m); p.y += p.vy * (2 / p.m);
        if (p.x < -20) p.x = W + 20; if (p.x > W + 20) p.x = -20;
        if (p.y < -20) p.y = H + 20; if (p.y > H + 20) p.y = -20;
      }
      ctx.lineWidth = 0.6;
      for (var a = 0; a < pts.length; a++) {
        for (var b = a + 1; b < pts.length; b++) {
          var ex = pts[a].x - pts[b].x, ey = pts[a].y - pts[b].y, dd = ex * ex + ey * ey;
          if (dd < 9000) {
            ctx.globalAlpha = (1 - dd / 9000) * 0.22;
            ctx.strokeStyle = col.ink;
            ctx.beginPath(); ctx.moveTo(pts[a].x, pts[a].y); ctx.lineTo(pts[b].x, pts[b].y); ctx.stroke();
          }
        }
      }
      for (var k = 0; k < pts.length; k++) {
        var q = pts[k];
        ctx.globalAlpha = q.m > 2 ? 0.95 : 0.5;
        ctx.fillStyle = q.m > 2 ? col.a : col.ink;
        ctx.beginPath(); ctx.arc(q.x, q.y, q.m, 0, Math.PI * 2); ctx.fill();
      }
      ctx.globalAlpha = 1;
      requestAnimationFrame(step);
    }
    size();
    window.addEventListener('resize', size);
    hero.addEventListener('mousemove', function (e) { var r = hero.getBoundingClientRect(); mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top; });
    hero.addEventListener('mouseleave', function () { mouse.x = mouse.y = -9999; });
    new IntersectionObserver(function (en) {
      var vis = en[0].isIntersecting;
      if (vis && !running) { running = true; requestAnimationFrame(step); } else if (!vis) { running = false; }
    }).observe(hero);
    new MutationObserver(function () { css = getComputedStyle(document.documentElement); col = colors(); })
      .observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
    requestAnimationFrame(step);
  }

  // ---- cursor ring ----
  var ring = document.querySelector('.cursor-ring');
  if (ring && fine && !reduce) {
    var mx = 0, my = 0, rx = 0, ry = 0;
    document.addEventListener('mousemove', function (e) { mx = e.clientX; my = e.clientY; ring.classList.add('on'); });
    document.addEventListener('mouseleave', function () { ring.classList.remove('on'); });
    (function loop() {
      rx += (mx - rx) * 0.18; ry += (my - ry) * 0.18;
      ring.style.transform = 'translate(' + rx + 'px,' + ry + 'px)';
      requestAnimationFrame(loop);
    })();
    document.addEventListener('mouseover', function (e) {
      var card = e.target.closest('.pcard, .mini');
      var link = e.target.closest('a, button, .shot img');
      ring.classList.toggle('view', !!card);
      ring.classList.toggle('link', !card && !!link);
    });
  }

  // ---- magnetic buttons ----
  if (fine && !reduce) {
    document.querySelectorAll('.btn, .pill, .theme-btn').forEach(function (el) {
      el.addEventListener('mousemove', function (e) {
        var r = el.getBoundingClientRect();
        var x = (e.clientX - r.left - r.width / 2) * 0.25, y = (e.clientY - r.top - r.height / 2) * 0.35;
        el.style.transform = 'translate(' + x + 'px,' + y + 'px)';
      });
      el.addEventListener('mouseleave', function () { el.style.transform = ''; });
    });

    // ---- gentle 3D tilt on project cards ----
    document.querySelectorAll('.pcard').forEach(function (card) {
      card.addEventListener('mousemove', function (e) {
        var r = card.getBoundingClientRect();
        var px = (e.clientX - r.left) / r.width - 0.5, py = (e.clientY - r.top) / r.height - 0.5;
        card.style.transform = 'perspective(1400px) rotateY(' + (px * 3) + 'deg) rotateX(' + (-py * 3) + 'deg) translateY(-4px)';
      });
      card.addEventListener('mouseleave', function () { card.style.transform = ''; });
    });
  }

  // ---- page transitions between my own pages ----
  var curtain = document.querySelector('.curtain');
  if (curtain && !reduce) {
    document.addEventListener('click', function (e) {
      var a = e.target.closest('a');
      if (!a || a.target === '_blank' || e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
      var url = new URL(a.href, location.href);
      if (url.origin !== location.origin || url.pathname === location.pathname || /\.(pdf|mp4|jpg|png)$/i.test(url.pathname)) return;
      e.preventDefault();
      curtain.classList.add('leaving');
      setTimeout(function () { location.href = a.href; }, 420);
    });
    window.addEventListener('pageshow', function (e) { if (e.persisted) curtain.classList.remove('leaving'); });
  }
})();
