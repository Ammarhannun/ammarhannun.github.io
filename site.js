// Scroll-driven animations: reveal on scroll, words lighting up, stacking
// project cards, doodle + timeline drawing, progress bar, and screenshot zoom.
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---- reveal on scroll ----
  var reveals = document.querySelectorAll('.r, .tl-item, .draw');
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
  var cards = Array.prototype.slice.call(document.querySelectorAll('.stack-item'));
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

    // stacking cards: earlier cards shrink and dim as the next slides over
    for (var k = 0; k < cards.length - 1; k++) {
      var cur = cards[k], nxt = cards[k + 1];
      var cr = cur.getBoundingClientRect(), nr = nxt.getBoundingClientRect();
      var overlap = clamp((cr.bottom - nr.top) / cr.height);
      var card = cur.firstElementChild;
      card.style.transform = 'scale(' + (1 - overlap * 0.06) + ')';
      card.style.filter = 'brightness(' + (1 - overlap * 0.12) + ')';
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
