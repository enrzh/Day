// The home page's small extras: the time on the red line, today's date in the drawn widget, the Quick Add example and the
// highlighted entry in the list of contents. The page is complete without them. Nothing is sent or loaded.
(function () {
  var lang = document.documentElement.lang, $ = function (s) { return document.querySelector(s); };

  // The language picked before, on either page.
  var link = $('header a[hreflang]');
  link.addEventListener('click', function () { try { localStorage.setItem('dayLang', link.hreflang); } catch (e) {} });
  try { if (localStorage.getItem('dayLang') === link.hreflang) { location.replace(link.href); return; } } catch (e) {}

  function tick() { $('[data-now]').textContent = new Date().toLocaleTimeString(lang, { hour: 'numeric', minute: '2-digit' }); }
  tick(); setInterval(tick, 10000);
  $('[data-weekday]').textContent = new Date().toLocaleDateString(lang, { weekday: 'short' });
  $('[data-day]').textContent = new Date().getDate();

  var parts = {}, timer, calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('[data-demo]').forEach(function (e) { parts[e.dataset.demo] = e; });
  function play(button) {
    clearInterval(timer);
    document.querySelectorAll('.picks button').forEach(function (b) { b.setAttribute('aria-pressed', b === button); });
    var d = button.dataset, i = 0;
    function show() {
      parts.say.textContent = d.say; parts.kind.textContent = d.kind; parts.title.textContent = d.title; parts.when.textContent = d.when;
      parts.got.dataset.color = d.color; parts.got.classList.remove('waiting');
    }
    if (calm) return show();
    parts.got.classList.add('waiting');
    timer = setInterval(function () {
      parts.say.textContent = d.say.slice(0, ++i);
      if (i >= d.say.length) { clearInterval(timer); timer = setTimeout(show, 250); }
    }, 38);
  }
  document.querySelectorAll('.picks button').forEach(function (b) { b.addEventListener('click', function () { play(b); }); });

  if (!('IntersectionObserver' in window)) return;
  var seen = new IntersectionObserver(function (entries) {
    if (entries[0].isIntersecting) { seen.disconnect(); if (!calm) play($('.picks button')); }
  }, { threshold: 0.6 });
  seen.observe($('.quick'));

  var bar = $('.toc .wrap'), current;
  var spy = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      var a = bar.querySelector('a[href="#' + e.target.id + '"]');
      if (!a || !e.isIntersecting) return;
      if (current) current.removeAttribute('aria-current');
      current = a; a.setAttribute('aria-current', 'true');
      bar.scrollTo({ left: a.offsetLeft - (bar.clientWidth - a.offsetWidth) / 2, behavior: calm ? 'auto' : 'smooth' });
    });
  }, { rootMargin: '-30% 0px -65% 0px' });
  document.querySelectorAll('.part').forEach(function (s) { spy.observe(s); });
})();
