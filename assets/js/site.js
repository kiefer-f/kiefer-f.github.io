// Site-wide vanilla JS (DESIGN.md §13). No frameworks.
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var SVGNS = 'http://www.w3.org/2000/svg';

  function el(tag, cls, parent) { var e = document.createElement(tag); if (cls) e.className = cls; if (parent) parent.appendChild(e); return e; }
  function sel(tag, attrs, parent) {
    var e = document.createElementNS(SVGNS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e); return e;
  }
  function months(s) { var p = s.split('-'); return (+p[0]) * 12 + (+p[1] - 1); }

  // ---- Reduced motion: stop autoplaying card videos -------------------------
  if (reduce) {
    document.querySelectorAll('video[autoplay]').forEach(function (v) {
      v.removeAttribute('autoplay'); v.pause(); v.setAttribute('controls', '');
    });
  }

  // ---- Hero: aerial photo → raster, driven by scroll ----------------------------
  // At the top of the page the banner is an aerial photo (own, SE Alaska) with faint
  // contour lines. As the banner scrolls up, cells take over from right to left: first the
  // cell's average photo color, then a classified green ramp from a visible-band vegetation
  // index. The photo dims and the contours strengthen. Nothing moves on its own.
  (function aerial() {
    var hero = document.querySelector('.hero'), cv = hero && hero.querySelector('.hero-canopy');
    if (!cv || !cv.getContext) return;
    var ctx = cv.getContext('2d');
    var SEED = 11, W, H, dpr, cell, img = null, fit, cells = [], contours = null, last = -1, ticking = false;

    function hash(x, y, s) {
      var h = (Math.imul(x, 374761393) + Math.imul(y, 668265263) + Math.imul(s, 1442695041)) | 0;
      h = Math.imul(h ^ (h >>> 13), 1274126177);
      return ((h ^ (h >>> 16)) >>> 0) / 4294967296;
    }
    function vnoise(x, y, s) {
      var xi = Math.floor(x), yi = Math.floor(y), fx = x - xi, fy = y - yi;
      fx = fx * fx * (3 - 2 * fx); fy = fy * fy * (3 - 2 * fy);
      var a = hash(xi, yi, s), b = hash(xi + 1, yi, s), c = hash(xi, yi + 1, s), d = hash(xi + 1, yi + 1, s);
      return a + (b - a) * fx + (c - a) * fy + (a - b - c + d) * fx * fy;
    }
    function fbm(x, y) { return 0.6 * vnoise(x, y, SEED) + 0.3 * vnoise(x * 2.1, y * 2.1, SEED + 1) + 0.1 * vnoise(x * 4.3, y * 4.3, SEED + 2); }
    function sstep(a, b, v) { var t = Math.max(0, Math.min(1, (v - a) / (b - a))); return t * t * (3 - 2 * t); }

    // Classified green ramp (dark → light), plus pale gravel/water
    var RAMP = [[22, 48, 40], [30, 68, 50], [44, 90, 58], [66, 116, 66], [100, 146, 80], [146, 180, 110]];
    var PALE = [196, 212, 186];
    function classify(r, g, b) {
      var lum = (0.3 * r + 0.59 * g + 0.11 * b) / 255, vi = (g - r) / (g + r + 1);   // visible-band greenness
      if (lum > 0.55 && vi < 0.08) return PALE;
      var k = Math.max(0, Math.min(RAMP.length - 1, Math.round(sstep(0.0, 0.2, vi) * 2.2 + lum * 4.2 - 0.6)));
      return RAMP[k];
    }

    function coverFit(iw, ih) {   // object-fit: cover, focus slightly right of center (the river)
      var s = Math.max(W / iw, H / ih), dw = iw * s, dh = ih * s;
      return { x: (W - dw) * 0.6, y: (H - dh) * 0.5, w: dw, h: dh };
    }

    function buildCells() {
      cells = [];
      var cols = Math.ceil(W / cell), rows = Math.ceil(H / cell);
      var sm = document.createElement('canvas'); sm.width = cols; sm.height = rows;
      var sx = sm.getContext('2d'); sx.imageSmoothingQuality = 'high';
      // two-step downscale so each cell gets a fair average
      var mid = document.createElement('canvas'); mid.width = cols * 4; mid.height = rows * 4;
      var mx = mid.getContext('2d'); mx.imageSmoothingQuality = 'high';
      mx.drawImage(img, fit.x * cols * 4 / W, fit.y * rows * 4 / H, fit.w * cols * 4 / W, fit.h * rows * 4 / H);
      sx.drawImage(mid, 0, 0, cols, rows);
      var d = sx.getImageData(0, 0, cols, rows).data;
      for (var y = 0; y < rows; y++) for (var x = 0; x < cols; x++) {
        var k = (y * cols + x) * 4, xn = (x + 0.5) / cols;
        var avg = [d[k], d[k + 1], d[k + 2]], cls = classify(d[k], d[k + 1], d[k + 2]);
        // turn-over point: right side first, ragged edge
        var t0 = 0.05 + 0.55 * (1 - xn) + 0.22 * (hash(x, y, SEED + 9) - 0.5) + 0.12 * (fbm(x / 6, y / 6) - 0.5);
        cells.push({ x: x * cell, y: y * cell, avg: avg, cls: cls, t0: t0 });
      }
    }

    // Decorative contour lines (marching squares on a smooth noise field), drawn once
    function buildContours() {
      var c = document.createElement('canvas'); c.width = Math.round(W * dpr); c.height = Math.round(H * dpr);
      var g = c.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0);
      g.strokeStyle = '#fff'; g.lineWidth = 0.8; g.lineJoin = 'round';
      var st = 8, nx = Math.ceil(W / st) + 1, ny = Math.ceil(H / st) + 1, f = new Float32Array(nx * ny), i, j;
      for (j = 0; j < ny; j++) for (i = 0; i < nx; i++) f[j * nx + i] = fbm(i * st / 260 + 3, j * st / 190);
      g.beginPath();
      for (var lv = 0.2; lv < 0.85; lv += 0.035) {
        for (j = 0; j < ny - 1; j++) for (i = 0; i < nx - 1; i++) {
          var a = f[j * nx + i], b = f[j * nx + i + 1], cc = f[(j + 1) * nx + i + 1], dd = f[(j + 1) * nx + i];
          var code = (a > lv ? 8 : 0) | (b > lv ? 4 : 0) | (cc > lv ? 2 : 0) | (dd > lv ? 1 : 0);
          if (code === 0 || code === 15) continue;
          var x0 = i * st, y0 = j * st;
          var T = [x0 + st * (lv - a) / (b - a), y0], R = [x0 + st, y0 + st * (lv - b) / (cc - b)],
              B = [x0 + st * (lv - dd) / (cc - dd), y0 + st], L = [x0, y0 + st * (lv - a) / (dd - a)];
          var segs = { 1: [L, B], 2: [B, R], 3: [L, R], 4: [T, R], 5: [L, T, B, R], 6: [T, B], 7: [L, T], 8: [L, T],
                       9: [T, B], 10: [L, B, T, R], 11: [T, R], 12: [L, R], 13: [B, R], 14: [L, B] }[code];
          for (var s = 0; s < segs.length; s += 2) { g.moveTo(segs[s][0], segs[s][1]); g.lineTo(segs[s + 1][0], segs[s + 1][1]); }
        }
      }
      g.stroke();
      return c;
    }

    function progress() {
      var r = hero.getBoundingClientRect();
      return Math.max(0, Math.min(1, -r.top / (r.height * 0.65)));
    }
    function mixc(a, b, t) { return 'rgb(' + ((a[0] + (b[0] - a[0]) * t) | 0) + ',' + ((a[1] + (b[1] - a[1]) * t) | 0) + ',' + ((a[2] + (b[2] - a[2]) * t) | 0) + ')'; }

    function draw(p) {
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.globalAlpha = 1; ctx.fillStyle = '#1A2416'; ctx.fillRect(0, 0, W, H);
      ctx.globalAlpha = 1 - 0.55 * p;
      ctx.drawImage(img, fit.x, fit.y, fit.w, fit.h);
      for (var i = 0; i < cells.length; i++) {
        var c = cells[i], on = (p - c.t0) / 0.18;
        if (on <= 0) continue;
        var a = Math.min(1, on), q = sstep(0.15, 0.9, p - c.t0);   // cell appears, then classifies
        ctx.globalAlpha = 0.25 + 0.65 * a;
        ctx.fillStyle = mixc(c.avg, c.cls, q);
        ctx.fillRect(c.x, c.y, cell, cell);
        ctx.globalAlpha = 0.12 * a; ctx.fillStyle = '#fff';             // faint grid lines
        ctx.fillRect(c.x, c.y, cell, 1); ctx.fillRect(c.x, c.y, 1, cell);
      }
      ctx.globalAlpha = 0.22 + 0.14 * p;
      ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(contours, 0, 0);
      ctx.globalAlpha = 1;
      hero.style.setProperty('--hp', p.toFixed(3));
    }

    function update() {
      ticking = false;
      if (!img) return;
      var p = Math.round(progress() * 400) / 400;
      if (p !== last) { last = p; draw(p); }
    }
    function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(update); } }

    function setup() {
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      W = hero.clientWidth; H = hero.clientHeight; cell = W < 600 ? 16 : 22;
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
      cv.style.width = W + 'px'; cv.style.height = H + 'px';
      if (!img) return;
      fit = coverFit(img.naturalWidth, img.naturalHeight);
      buildCells(); contours = buildContours(); last = -1; update();
    }
    function load() {
      var tall = hero.clientHeight > hero.clientWidth * 0.75;
      var src = cv.getAttribute(tall ? 'data-src-tall' : 'data-src-wide');
      if (img && img.dataset.src === src) return setup();
      var im = new Image(); im.decoding = 'async';
      im.onload = function () { img = im; img.dataset.src = src; setup(); hero.classList.add('is-ready'); };
      im.src = src;
    }
    load();
    window.addEventListener('scroll', onScroll, { passive: true });
    var lastSize = '', timer = 0;
    var onResize = function () {
      clearTimeout(timer);
      timer = setTimeout(function () {
        var size = hero.clientWidth + 'x' + hero.clientHeight;
        if (size !== lastSize) { lastSize = size; load(); }
      }, 200);
    };
    lastSize = hero.clientWidth + 'x' + hero.clientHeight;
    if ('ResizeObserver' in window) new ResizeObserver(onResize).observe(hero); else window.addEventListener('resize', onResize);
  })();

  // ---- Contact form (Web3Forms): send in the background, show the result under the button --
  var form = document.querySelector('.contact-form');
  if (form) {
    var note = form.querySelector('.cf-sent'), sendBtn = form.querySelector('button[type="submit"]');
    var THANKS = "Thank you, your message is on its way. I'll get back to you by email.";
    var say = function (text, isError) { note.textContent = text; note.classList.toggle('is-error', !!isError); note.hidden = false; };
    var back = form.querySelector('input[name="redirect"]');   // no-JS fallback: Web3Forms redirects here
    if (back && /^https?:$/.test(location.protocol)) back.value = location.origin + location.pathname + '?sent=1#contact';
    if (/[?&]sent=1/.test(location.search)) {
      say(THANKS);
      history.replaceState(null, '', location.pathname + '#contact');   // a reload won't show it again
    }
    if (window.fetch && window.FormData) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        var label = sendBtn.textContent;
        sendBtn.disabled = true; sendBtn.textContent = 'Sending…'; note.hidden = true;
        fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
          .then(function (r) { return r.json().catch(function () { return {}; }).then(function (d) { return r.ok && d.success !== false; }); })
          .then(function (ok) {
            if (ok) { form.reset(); say(THANKS); }
            else say('Sorry, the message could not be sent. Please try again in a moment, or reach me on LinkedIn.', true);
          })
          .catch(function () { say('Sorry, the message could not be sent. Please check your connection and try again, or reach me on LinkedIn.', true); })
          .then(function () { sendBtn.disabled = false; sendBtn.textContent = label; });
      });
    }
  }

  // ---- Photo viewer (native <dialog>; Esc and backdrop click close it) -------
  var dialog = null;
  function openPhoto(btn) {
    if (!dialog) {
      dialog = el('dialog', 'photo-dialog', document.body);
      dialog.innerHTML = '<button type="button" class="photo-close" aria-label="Close photo">×</button>' +
        '<img alt=""><p class="photo-caption"></p>';
      dialog.addEventListener('click', function (e) {
        if (e.target === dialog || e.target.classList.contains('photo-close')) dialog.close();
      });
    }
    var thumb = btn.querySelector('img'), img = dialog.querySelector('img');
    img.src = btn.dataset.full; img.alt = thumb ? thumb.alt : '';
    dialog.querySelector('.photo-caption').textContent = btn.dataset.caption || '';
    dialog.showModal();
  }
  document.addEventListener('click', function (e) {
    var btn = e.target.closest && e.target.closest('.tl-photo');
    if (btn) openPhoto(btn);
  });

  // ---- Experience: scroll-driven chapters + pinned map (index.qmd #experience)
  // The chapters are plain content that reads fine without JS. With JS, the chapter
  // crossing the middle of the viewport becomes "active": the pinned map glides to
  // its data-view, its markers and route leg light up, and the mini timeline marks
  // its years. Photos drift at different speeds (data-depth) for a layered feel.
  document.querySelectorAll('.xp').forEach(function (xp) {
    var chapters = Array.prototype.slice.call(xp.querySelectorAll('.xp-ch'));
    var svg = xp.querySelector('.xp-map svg');
    var W = 1234.2, H = 570;
    var lon0 = +svg.dataset.lon0, latTop = +svg.dataset.latTop, kx = +svg.dataset.kx, ky = +svg.dataset.ky;
    var xy = function (lon, lat) { return [(lon - lon0) * kx, (latTop - lat) * ky]; };

    // Inline the land paths so they stay crisp when the map zooms (the <image> is the no-JS fallback)
    var img = svg.querySelector('image');
    fetch(img.getAttribute('href')).then(function (r) { return r.text(); }).then(function (txt) {
      var doc = new DOMParser().parseFromString(txt, 'image/svg+xml');
      var g = svg.querySelector('.xp-land');
      doc.querySelectorAll('path').forEach(function (p) { g.appendChild(document.importNode(p, true)); });
      img.remove();
    }).catch(function () {});

    // Markers (sized in screen pixels; rescaled whenever the viewBox changes)
    var gMarks = svg.querySelector('.xp-markers'), gRoute = svg.querySelector('.xp-route');
    var marks = [];
    chapters.forEach(function (ch, i) {
      ch._places = JSON.parse(ch.dataset.places || '[]').map(function (pl, j) {
        var p = xy(pl[0], pl[1]);
        var g = sel('g', { 'class': 'xp-marker lane-' + ch.dataset.lane.toLowerCase() + (j ? ' secondary' : '') }, gMarks);
        sel('circle', { r: 14, 'class': 'hit' }, g);
        sel('rect', { x: -5, y: -5, width: 10, height: 10, 'class': 'dot' }, g);
        var t = sel('text', { x: 10, y: 4 }, g); t.textContent = pl[2];
        g.addEventListener('click', function () {
          ch.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
        });
        var m = { g: g, x: p[0], y: p[1], ch: ch, text: t };
        marks.push(m); return m;
      });
    });

    // Route in chronological order (chapters are newest-first in the DOM)
    var chrono = chapters.slice().sort(function (a, b) { return months(a.dataset.start) - months(b.dataset.start); });
    function arc(p0, p1) {
      var mx = (p0.x + p1.x) / 2, my = (p0.y + p1.y) / 2;
      var lift = Math.min(90, Math.hypot(p1.x - p0.x, p1.y - p0.y) * 0.18);
      return 'M' + p0.x.toFixed(1) + ',' + p0.y.toFixed(1) + 'Q' + mx.toFixed(1) + ',' + (my - lift).toFixed(1) + ' ' + p1.x.toFixed(1) + ',' + p1.y.toFixed(1);
    }
    var full = '';
    for (var r = 1; r < chrono.length; r++) full += arc(chrono[r - 1]._places[0], chrono[r]._places[0]);
    sel('path', { d: full, 'class': 'route' }, gRoute);
    var leg = sel('path', { d: '', 'class': 'leg' }, gRoute), legAnim = null;
    var spur = sel('path', { d: '', 'class': 'spur' }, gRoute);

    // viewBox animation
    var vb = { x: 0, y: 0, w: W, h: H }, anim = null;
    function setVB(v) {
      vb = v;
      svg.setAttribute('viewBox', v.x.toFixed(2) + ' ' + v.y.toFixed(2) + ' ' + v.w.toFixed(2) + ' ' + v.h.toFixed(2));
      var upp = v.w / (svg.clientWidth || 600); // map units per screen pixel
      marks.forEach(function (m) {
        m.g.setAttribute('transform', 'translate(' + m.x.toFixed(1) + ',' + m.y.toFixed(1) + ') scale(' + upp.toFixed(4) + ')');
        var left = (m.x - v.x) / v.w > 0.6; // keep labels inside the frame near the right edge
        m.text.setAttribute('x', left ? -10 : 10);
        m.text.setAttribute('text-anchor', left ? 'end' : 'start');
      });
      svg.style.setProperty('--upp', upp);
    }
    function viewFor(ch) {
      var v = JSON.parse(ch.dataset.view);
      var a = xy(v[0], v[3]), b = xy(v[2], v[1]);
      var x = a[0], y = a[1], w = b[0] - a[0], h = b[1] - a[1];
      var aspect = (svg.clientWidth || 4) / (svg.clientHeight || 3);
      if (w / h < aspect) { var nw = h * aspect; x -= (nw - w) / 2; w = nw; } else { var nh = w / aspect; y -= (nh - h) / 2; h = nh; }
      return { x: x, y: y, w: w, h: h };
    }
    function flyTo(target) {
      if (anim) cancelAnimationFrame(anim);
      if (reduce) { setVB(target); return; }
      var from = vb, t0 = performance.now(), dur = 900;
      var ease = function (t) { return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
      (function step(now) {
        var t = Math.min(1, (now - t0) / dur), e = ease(t);
        setVB({ x: from.x + (target.x - from.x) * e, y: from.y + (target.y - from.y) * e,
                w: from.w + (target.w - from.w) * e, h: from.h + (target.h - from.h) * e });
        if (t < 1) anim = requestAnimationFrame(step);
      })(t0);
    }

    // Mini timeline under the map
    var mini = xp.querySelector('.xp-mini'), a0 = months(xp.dataset.axisStart), a1 = months(xp.dataset.axisEnd);
    var pct = function (m) { return (m - a0) / (a1 - a0) * 100; };
    var lanes = [];
    chrono.forEach(function (ch) { if (lanes.indexOf(ch.dataset.lane) < 0) lanes.push(ch.dataset.lane); });
    lanes.sort(function (a, b) { return ['Education', 'Research', 'Work'].indexOf(a) - ['Education', 'Research', 'Work'].indexOf(b); });
    var track = el('div', 'xp-mini-track', mini);
    track.style.setProperty('--lanes', lanes.length);
    chapters.forEach(function (ch) {
      var b = el('span', 'xp-mini-bar lane-' + ch.dataset.lane.toLowerCase(), track);
      b.style.left = pct(months(ch.dataset.start)) + '%';
      b.style.width = (pct(months(ch.dataset.end) + 1) - pct(months(ch.dataset.start))) + '%';
      b.style.top = 'calc(' + lanes.indexOf(ch.dataset.lane) + ' * var(--lane-h))';
      ch._bar = b;
    });
    var ticks = el('div', 'xp-mini-ticks', mini);
    for (var y = Math.ceil(a0 / 12); y * 12 < a1; y += 2) {
      var t = el('span', '', ticks); t.style.left = pct(y * 12) + '%'; t.textContent = '’' + String(y).slice(2);
    }
    var nowLabel = xp.querySelector('.xp-now');

    var active = null;
    function activate(ch) {
      if (ch === active) return;
      var prev = active;
      active = ch;
      chapters.forEach(function (c) { c.classList.toggle('is-active', c === ch); c._bar.classList.toggle('is-active', c === ch); });
      marks.forEach(function (m) {
        var on = m.ch === ch;
        m.g.classList.toggle('is-active', on);
        if (on) gMarks.appendChild(m.g);
      });
      // Route leg drawn in the direction of travel: from the chapter just left to this one, along the
      // chronological route (several hops if the reader skipped chapters). Scrolling down goes back in time,
      // so the line runs newer -> older; scrolling up it runs older -> newer. First view: from the older neighbour.
      var i = chrono.indexOf(ch), p = ch._places[0];
      var from = prev ? chrono.indexOf(prev) : i - 1, d = '';
      if (from >= 0 && from !== i) {
        var step = from < i ? 1 : -1;
        for (var k = from; k !== i; k += step) d += arc(chrono[k]._places[0], chrono[k + step]._places[0]);
      }
      leg.setAttribute('d', d);
      spur.setAttribute('d', ch._places.slice(1).map(function (q) { return 'M' + p.x.toFixed(1) + ',' + p.y.toFixed(1) + 'L' + q.x.toFixed(1) + ',' + q.y.toFixed(1); }).join(''));
      // Draw the leg once over its measured length: one dash exactly as long as the path, revealed by the
      // offset. (A fixed dash length cut long legs short or left a gap between two orange pieces.)
      if (legAnim) { legAnim.cancel(); legAnim = null; }
      var len = d ? leg.getTotalLength() : 0;
      leg.style.strokeDasharray = len ? len + ' ' + len : 'none';
      leg.style.strokeDashoffset = 0;
      if (len && !reduce && leg.animate) {
        legAnim = leg.animate([{ strokeDashoffset: len }, { strokeDashoffset: 0 }], { duration: 1100, easing: 'ease-out' });
      }
      nowLabel.textContent = ch.querySelector('.xp-when').textContent + ' · ' + JSON.parse(ch.dataset.places)[0][2];
      flyTo(viewFor(ch));
    }

    xp.classList.add('is-live');
    setVB({ x: 0, y: 0, w: W, h: H });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) activate(en.target); });
    }, { rootMargin: '-45% 0px -50% 0px' });
    chapters.forEach(function (ch) { io.observe(ch); });
    activate(chapters[0]);
    window.addEventListener('resize', function () { if (active) setVB(viewFor(active)); });

    // Parallax drift for collage photos
    if (!reduce) {
      var photos = Array.prototype.slice.call(xp.querySelectorAll('.xp-collage .tl-photo'));
      var ticking = false;
      var drift = function () {
        ticking = false;
        var vh = window.innerHeight;
        photos.forEach(function (ph) {
          var box = ph.parentNode.getBoundingClientRect();
          if (box.bottom < -200 || box.top > vh + 200) return;
          var prog = ((box.top + box.height / 2) - vh / 2) / vh; // -1 … 1 around the viewport centre
          ph.style.setProperty('--py', (-prog * (+ph.dataset.depth || 0.6) * 70).toFixed(1) + 'px');
        });
      };
      window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(drift); } }, { passive: true });
      drift();
    }
  });

  // ---- Section rail: menu toggle (phones), current section, scroll progress --
  var rail = document.querySelector('.rail');
  if (rail) {
    var toggle = rail.querySelector('.rail-toggle');
    toggle.addEventListener('click', function () {
      var open = rail.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    rail.querySelectorAll('.rail-links a').forEach(function (a) {
      a.addEventListener('click', function () { rail.classList.remove('is-open'); toggle.setAttribute('aria-expanded', 'false'); });
    });

    var links = Array.prototype.slice.call(rail.querySelectorAll('.rail-links a'))
      .filter(function (a) { return a.hash && document.getElementById(a.hash.slice(1)); });
    if (links.length && 'IntersectionObserver' in window) {
      var visible = {};
      var io2 = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) { visible[en.target.id] = en.isIntersecting; });
        var current = null;
        links.forEach(function (a) { var id = a.hash.slice(1); if (visible[id] && !current) current = id; });
        links.forEach(function (a) {
          var on = a.hash.slice(1) === current;
          a.classList.toggle('active', on);
          if (on) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current');
        });
      }, { rootMargin: '-35% 0px -60% 0px' });
      links.forEach(function (a) { io2.observe(document.getElementById(a.hash.slice(1))); });

      var prog = el('span', 'rail-progress', rail.querySelector('.rail-links')); prog.setAttribute('aria-hidden', 'true');
      var update = function () {
        var h = document.documentElement.scrollHeight - window.innerHeight;
        prog.style.transform = 'scaleY(' + (h > 0 ? window.scrollY / h : 0) + ')';
      };
      window.addEventListener('scroll', update, { passive: true }); update();
    }
  }
})();
