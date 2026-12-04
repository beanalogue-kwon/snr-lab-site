/* S&R Lab site — small enhancements: mobile menu, live paper/video feeds. */
(function () {
  'use strict';

  /* -------------------------------------------------------- service worker */
  if ('serviceWorker' in navigator) {
    window.addEventListener('load', function () {
      navigator.serviceWorker.register('/sw.js').catch(function () {});
    });
  }

  /* ---------------------------------------------------------------- menu */
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.getElementById('primary-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') {
        nav.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
      }
    });
  }

  /* -------------------------------------------------- story: press tabs */
  var pressTabs = document.querySelector('[data-press-tabs]');
  if (pressTabs) {
    var tabs = pressTabs.querySelectorAll('[data-press-tab]');
    var panels = document.querySelectorAll('[data-press-panel]');
    var show = function (name) {
      Array.prototype.forEach.call(tabs, function (tab) {
        var on = tab.getAttribute('data-press-tab') === name;
        tab.classList.toggle('is-active', on);
        tab.setAttribute('aria-selected', on ? 'true' : 'false');
      });
      Array.prototype.forEach.call(panels, function (panel) {
        panel.hidden = panel.getAttribute('data-press-panel') !== name;
      });
    };
    pressTabs.addEventListener('click', function (e) {
      var tab = e.target.closest('[data-press-tab]');
      if (tab) show(tab.getAttribute('data-press-tab'));
    });
    // a link to #press-columns opens on the columns, everything else on press
    show(location.hash === '#press-columns' ? 'columns' : 'media');
  }

  /* --------------------------------------------------------------- utils */
  function $(sel, root) { return (root || document).querySelector(sel); }
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function fmtDate(iso) {
    if (!iso) return '';
    var d = new Date(iso);
    if (isNaN(d.getTime())) return '';
    var lang = document.documentElement.lang === 'ko' ? 'ko-KR' : 'en-US';
    return d.toLocaleDateString(lang, { year: 'numeric', month: 'short', day: 'numeric' });
  }
  function getJSON(url) {
    return fetch(url, { cache: 'no-cache' }).then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.json();
    });
  }

  /* ------------------------------------------------------- publications */
  var papersHost = $('[data-papers]');
  var statsHost = $('[data-stats]');
  if (papersHost || statsHost) {
    getJSON('/data/papers.json').then(function (data) {
      var papers = (data && data.papers) || [];
      if (statsHost && data && data.stats) fillStats(data.stats, papers);
      if (papersHost) renderPapers(papersHost, papers);
    }).catch(function () {
      if (papersHost) papersHost.innerHTML = '<li class="feed-empty">' +
        esc(papersHost.getAttribute('data-empty') || '') + '</li>';
    });
  }

  function fillStats(stats, papers) {
    var map = {
      total: stats.total || papers.length,
      scie: stats.scie_ssci || stats.scie || 0,
      kci: stats.kci || 0,
      year: stats.this_year || 0
    };
    Object.keys(map).forEach(function (k) {
      var el = document.querySelector('[data-stat="' + k + '"]');
      if (el && map[k]) el.textContent = Number(map[k]).toLocaleString();
    });
    var note = document.querySelector('[data-stat-updated]');
    if (note && stats.updated) note.textContent = fmtDate(stats.updated);
  }

  function renderPapers(host, papers) {
    var limit = parseInt(host.getAttribute('data-papers'), 10) || 3;
    var empty = host.getAttribute('data-empty') || '';
    if (!papers.length) { host.innerHTML = '<li class="feed-empty">' + esc(empty) + '</li>'; return; }
    host.innerHTML = papers.slice(0, limit).map(function (p) {
      var href = p.url || (p.doi ? 'https://doi.org/' + p.doi : '');
      var meta = [];
      if (p.journal) meta.push('<span>' + esc(p.journal) + '</span>');
      if (p.year) meta.push('<span>' + esc(p.year) + '</span>');
      if (p.index_type) meta.push('<span>' + esc(p.index_type) + '</span>');
      var inner = '<div class="feed-title">' + esc(p.title) + '</div>' +
        '<div class="feed-meta">' + meta.join('') + '</div>';
      return '<li class="feed-item">' + (href
        ? '<a href="' + esc(href) + '" target="_blank" rel="noopener noreferrer">' + inner + '</a>'
        : inner) + '</li>';
    }).join('');
  }

  /* -------------------------------------------------------------- videos */
  var videoHost = $('[data-videos]');
  if (videoHost) {
    getJSON('/data/videos.json').then(function (data) {
      var vids = (data && data.videos) || [];
      var limit = parseInt(videoHost.getAttribute('data-videos'), 10) || 3;
      var empty = videoHost.getAttribute('data-empty') || '';
      if (!vids.length) { videoHost.innerHTML = '<li class="feed-empty">' + esc(empty) + '</li>'; return; }
      videoHost.innerHTML = vids.slice(0, limit).map(function (v) {
        return '<li class="feed-item"><a class="video-row" href="' + esc(v.url) +
          '" target="_blank" rel="noopener noreferrer">' +
          (v.thumbnail ? '<img class="video-thumb" src="' + esc(v.thumbnail) + '" alt="" loading="lazy" width="100" height="56">' : '') +
          '<span><span class="feed-title">' + esc(v.title) + '</span>' +
          '<span class="feed-meta"><span>' + esc(fmtDate(v.published)) + '</span></span></span>' +
          '</a></li>';
      }).join('');
    }).catch(function () {
      videoHost.innerHTML = '<li class="feed-empty">' +
        esc(videoHost.getAttribute('data-empty') || '') + '</li>';
    });
  }
})();
