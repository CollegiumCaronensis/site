// Menu mobile
(function () {
  var toggle = document.querySelector('.menu-toggle');
  var side = document.querySelector('.sidebar');
  var scrim = document.querySelector('.scrim');
  function set(open) {
    side.classList.toggle('show', open);
    scrim.classList.toggle('show', open);
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
  }
  if (toggle) {
    toggle.addEventListener('click', function () { set(!side.classList.contains('show')); });
    scrim.addEventListener('click', function () { set(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') set(false); });
  }
})();

// Anno nel piè di pagina
document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

// Galleria con ingrandimento
(function () {
  var items = Array.prototype.slice.call(document.querySelectorAll('.gallery button'));
  var box = document.querySelector('.lightbox');
  if (!items.length || !box) return;
  var img = box.querySelector('img');
  var cur = 0;
  function show(i) {
    cur = (i + items.length) % items.length;
    img.src = items[cur].getAttribute('data-full');
    img.alt = items[cur].querySelector('img').alt;
    box.classList.add('show');
  }
  function hide() { box.classList.remove('show'); img.src = ''; }
  items.forEach(function (b, i) { b.addEventListener('click', function () { show(i); }); });
  box.querySelector('.lb-close').addEventListener('click', hide);
  box.querySelector('.lb-prev').addEventListener('click', function (e) { e.stopPropagation(); show(cur - 1); });
  box.querySelector('.lb-next').addEventListener('click', function (e) { e.stopPropagation(); show(cur + 1); });
  box.addEventListener('click', function (e) { if (e.target === box) hide(); });
  document.addEventListener('keydown', function (e) {
    if (!box.classList.contains('show')) return;
    if (e.key === 'Escape') hide();
    if (e.key === 'ArrowLeft') show(cur - 1);
    if (e.key === 'ArrowRight') show(cur + 1);
  });
})();
