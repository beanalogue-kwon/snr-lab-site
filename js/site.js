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
    // Any sentence quoting the paper count reads the same stats.total as the cards above.
    if (map.total) {
      Array.prototype.forEach.call(document.querySelectorAll('[data-paper-count]'), function (el) {
        el.textContent = Number(map.total).toLocaleString();
      });
    }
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
  /* ------------------------------------------------------------ briefings */
  var briefBoard = $('[data-brief-board]');
  if (briefBoard) initBriefings(briefBoard);

  function initBriefings(board) {
    var CATS = ['all', 'mental', 'digital', 'policy'];
    var PER = 10;
    var lang = document.documentElement.lang === 'ko' ? 'ko' : 'en';
    var listHost = board.querySelector('[data-brief-list]');
    var pager = board.querySelector('[data-brief-pager]');
    var status = board.querySelector('[data-brief-status]');
    var catHost = board.querySelector('[data-brief-cats]');
    var search = board.querySelector('[data-brief-search]');
    var note = board.querySelector('[data-brief-note]');
    var emptyText = board.getAttribute('data-empty') || '';
    var labels = parseCatLabels(board.getAttribute('data-cats'));
    var state = { items: [], cat: 'all', q: '', page: 1 };

    function parseCatLabels(raw) {
      var out = {};
      String(raw || '').split('|').forEach(function (pair) {
        var i = pair.indexOf(':');
        if (i > 0) out[pair.slice(0, i).trim()] = pair.slice(i + 1).trim();
      });
      return out;
    }

    function txt(v) {
      if (v == null) return '';
      if (typeof v === 'string') return v;
      return v[lang] || v.en || v.ko || '';
    }

    function dotDate(iso) {
      return String(iso || '').replace(/-/g, '.');
    }

    function fill(template, vars) {
      return String(template || '').replace(/\{(\w+)\}/g, function (m, k) {
        return k in vars ? vars[k] : m;
      });
    }

    function matches() {
      var q = state.q;
      return state.items.filter(function (it) {
        if (state.cat !== 'all' && it.cat !== state.cat) return false;
        if (!q) return true;
        var hay = [txt(it.title), txt(it.summary), txt(it.source)].join(' ').toLowerCase();
        return hay.indexOf(q) >= 0;
      });
    }

    function buildCats() {
      if (!catHost) return;
      var counts = { all: state.items.length, mental: 0, digital: 0, policy: 0 };
      state.items.forEach(function (it) {
        if (Object.prototype.hasOwnProperty.call(counts, it.cat)) counts[it.cat] += 1;
      });
      catHost.innerHTML = CATS.map(function (key) {
        return '<button type="button" class="brief-cat" data-cat="' + key + '" aria-pressed="' +
          (state.cat === key ? 'true' : 'false') + '">' + esc(labels[key] || key) +
          '<span class="count">' + counts[key] + '</span></button>';
      }).join('');
    }

    function render() {
      var rows = matches();
      var pages = Math.max(1, Math.ceil(rows.length / PER));
      if (state.page > pages) state.page = pages;
      var start = (state.page - 1) * PER;
      var slice = rows.slice(start, start + PER);

      if (status) {
        status.textContent = fill(board.getAttribute('data-status'), {
          shown: rows.length, total: state.items.length
        });
      }

      if (!slice.length) {
        listHost.innerHTML = '<li class="brief-empty">' + esc(emptyText) + '</li>';
      } else {
        listHost.innerHTML = slice.map(function (it, i) {
          var pid = 'brief-panel-' + state.page + '-' + i;
          var points = (it.points && (it.points[lang] || it.points.en || it.points.ko)) || [];
          var badge = labels[it.cat] || it.cat;
          var url = it.url || '';
          return '<li class="brief-item">' +
            '<button type="button" class="brief-head" aria-expanded="false" aria-controls="' + pid + '">' +
              '<span class="brief-top">' +
                '<span class="brief-badge" data-cat="' + esc(it.cat) + '">' + esc(badge) + '</span>' +
                '<time class="brief-time" datetime="' + esc(it.date) + '">' + esc(dotDate(it.date)) + '</time>' +
                '<span>' + esc(it.source) + '</span>' +
              '</span>' +
              '<span class="brief-title">' + esc(txt(it.title)) + '</span>' +
              '<span class="brief-excerpt">' + esc(txt(it.summary)) + '</span>' +
              '<span class="brief-hit">' + esc(board.getAttribute('data-detail') || '') +
                ' <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></span>' +
            '</button>' +
            '<div class="brief-panel" id="' + pid + '" hidden>' +
              '<p class="brief-summary">' + esc(txt(it.summary)) + '</p>' +
              '<p class="brief-sub">' + esc(board.getAttribute('data-points') || '') + '</p>' +
              '<ul class="brief-points">' + points.map(function (p) {
                return '<li>' + esc(p) + '</li>';
              }).join('') + '</ul>' +
              '<div class="brief-foot">' +
                '<span class="src">' + esc(board.getAttribute('data-source') || '') + ': ' + esc(it.source) +
                  ' \u00b7 <time datetime="' + esc(it.date) + '">' + esc(dotDate(it.date)) + '</time></span>' +
                (url ? '<a class="brief-link" href="' + esc(url) + '" target="_blank" rel="noopener">' +
                  esc(board.getAttribute('data-origin') || '') + ' \u2197</a>' : '') +
              '</div>' +
            '</div>' +
          '</li>';
        }).join('');
      }

      if (pager) {
        if (pages <= 1) {
          pager.innerHTML = '';
        } else {
          var items = [];
          items.push('<button type="button" data-page="' + (state.page - 1) + '"' +
            (state.page === 1 ? ' disabled' : '') + '>' + esc(board.getAttribute('data-prev') || '') + '</button>');
          pageNumbers(state.page, pages).forEach(function (n) {
            if (n === '…') { items.push('<span class="brief-gap">…</span>'); return; }
            items.push('<button type="button" data-page="' + n + '"' +
              (n === state.page ? ' aria-current="page"' : '') + '>' + n + '</button>');
          });
          items.push('<button type="button" data-page="' + (state.page + 1) + '"' +
            (state.page === pages ? ' disabled' : '') + '>' + esc(board.getAttribute('data-next') || '') + '</button>');
          pager.innerHTML = items.join('');
        }
      }
    }

    function pageNumbers(current, total) {
      var out = [];
      var i;
      if (total <= 7) {
        for (i = 1; i <= total; i += 1) out.push(i);
        return out;
      }
      out.push(1);
      var start = Math.max(2, current - 1);
      var end = Math.min(total - 1, current + 1);
      if (start > 2) out.push('…');
      for (i = start; i <= end; i += 1) out.push(i);
      if (end < total - 1) out.push('…');
      out.push(total);
      return out;
    }

    if (catHost) {
      catHost.addEventListener('click', function (e) {
        var btn = e.target.closest('[data-cat]');
        if (!btn) return;
        state.cat = btn.getAttribute('data-cat');
        state.page = 1;
        Array.prototype.forEach.call(catHost.querySelectorAll('[data-cat]'), function (b) {
          b.setAttribute('aria-pressed', b === btn ? 'true' : 'false');
        });
        render();
      });
    }

    if (search) {
      var timer = null;
      search.addEventListener('input', function () {
        clearTimeout(timer);
        timer = setTimeout(function () {
          state.q = search.value.trim().toLowerCase();
          state.page = 1;
          render();
        }, 120);
      });
    }

    if (pager) {
      pager.addEventListener('click', function (e) {
        var btn = e.target.closest('button[data-page]');
        if (!btn || btn.disabled) return;
        var n = parseInt(btn.getAttribute('data-page'), 10);
        if (!n || n === state.page) return;
        state.page = n;
        render();
        var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        var top = board.getBoundingClientRect().top + window.pageYOffset - 88;
        if (reduce) window.scrollTo(0, top);
        else if (window.scrollTo) window.scrollTo({ top: top, behavior: 'smooth' });
      });
    }

    listHost.addEventListener('click', function (e) {
      var head = e.target.closest('.brief-head');
      if (!head) return;
      var open = head.getAttribute('aria-expanded') === 'true';
      head.setAttribute('aria-expanded', open ? 'false' : 'true');
      var panel = document.getElementById(head.getAttribute('aria-controls'));
      if (panel) panel.hidden = open;
    });

    getJSON('/data/briefings.json').then(function (data) {
      state.items = ((data && data.items) || []).slice().sort(function (a, b) {
        return String(b.date).localeCompare(String(a.date));
      });
      if (note) {
        var tpl = (note.getAttribute('data-template') || '').trim();
        note.textContent = fill(tpl, { date: fmtDate((data && data.updated) || '') });
      }
      buildCats();
      render();
    }).catch(function () {
      if (status) status.textContent = '';
      listHost.innerHTML = '<li class="brief-empty">' + esc(emptyText) + '</li>';
    });
  }
})();
