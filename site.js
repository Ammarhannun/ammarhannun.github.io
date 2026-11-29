// Scroll reveal, nav shadow, and click-to-zoom for screenshots.
(function () {
  var reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('in'); });
  }
  // Safety net: never leave content hidden (e.g. print, odd browsers).
  setTimeout(function () { reveals.forEach(function (el) { el.classList.add('in'); }); }, 2500);

  var nav = document.querySelector('.nav');
  var onScroll = function () { if (nav) nav.classList.toggle('scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  var zoomables = document.querySelectorAll('.shot img, .figures img');
  if (!zoomables.length) return;
  var box = document.createElement('div');
  box.className = 'lightbox';
  box.setAttribute('role', 'dialog');
  box.setAttribute('aria-label', 'Enlarged screenshot');
  var big = document.createElement('img');
  box.appendChild(big);
  document.body.appendChild(box);
  var close = function () { box.classList.remove('open'); };
  zoomables.forEach(function (img) {
    img.setAttribute('tabindex', '0');
    var open = function () { big.src = img.src; big.alt = img.alt; box.classList.add('open'); };
    img.addEventListener('click', open);
    img.addEventListener('keydown', function (e) { if (e.key === 'Enter') open(); });
  });
  box.addEventListener('click', close);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
})();
