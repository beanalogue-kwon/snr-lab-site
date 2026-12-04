/* S&R Lab brand intro — 1.1s, three beats.
 * Content is already rendered behind the overlay; this never delays it.
 * Skipped within 24h of the last visit, and reduced to a 200ms fade when the
 * visitor prefers reduced motion. */
(function () {
  var el = document.getElementById('boot');
  if (!el) return;
  var KEY = 'srlab.bootAt';
  var DAY = 24 * 60 * 60 * 1000;
  var now = Date.now();
  var last = 0;
  try { last = parseInt(localStorage.getItem(KEY) || '0', 10) || 0; } catch (e) {}
  /* ?boot=1 replays the intro (handy for checking the brand splash) */
  var force = /[?&]boot=1/.test(window.location.search);
  var reduce = false;
  try { reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}

  function finish() {
    el.classList.add('hide');
    document.documentElement.classList.add('booted');
    window.setTimeout(function () {
      if (el && el.parentNode) el.parentNode.removeChild(el);
    }, 240);
  }

  var hold = /[?&]hold=1/.test(window.location.search);
  if (!force && now - last < DAY) { finish(); return; }
  try { localStorage.setItem(KEY, String(now)); } catch (e) {}
  if (hold) {
    el.addEventListener('click', finish);
    window.addEventListener('keydown', finish);
    return;
  }
  window.setTimeout(finish, reduce ? 200 : 1100);
})();
