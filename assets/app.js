(function () {
  var bar = document.querySelector('.progress');
  if (bar) {
    addEventListener('scroll', function () {
      var h = document.documentElement;
      bar.style.width = (h.scrollTop / (h.scrollHeight - h.clientHeight) * 100) + '%';
    }, { passive: true });
  }
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('lit'); io.unobserve(e.target); } });
    }, { threshold: 1 });
    document.querySelectorAll('mark').forEach(function (m) { io.observe(m); });
  } else {
    document.querySelectorAll('mark').forEach(function (m) { m.classList.add('lit'); });
  }
  var body = document.querySelector('.article-body');
  if (body) {
    var size = +(localStorage.getItem('fs') || 0);
    var apply = function () { body.style.fontSize = (1.25 + size * 0.125) + 'rem'; };
    apply();
    document.querySelectorAll('[data-fs]').forEach(function (b) {
      b.addEventListener('click', function () {
        size = Math.max(-1, Math.min(3, size + +b.dataset.fs));
        localStorage.setItem('fs', size); apply();
      });
    });
    var toolbar = document.querySelector('.toolbar');
    if (toolbar) addEventListener('scroll', function () {
      toolbar.classList.toggle('visible', scrollY > 400);
    }, { passive: true });
  }
  var share = document.querySelector('[data-share]');
  if (share) share.addEventListener('click', function () {
    var u = 'https://wa.me/?text=' + encodeURIComponent(document.title + '\n' + location.href);
    open(u, '_blank', 'noopener');
  });
})();
