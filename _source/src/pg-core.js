/* The Playground — shared helpers.
   Loaded as a plain script by unofficial.html, entry.html AND the private editor,
   so the cards, the generated art and the markdown look identical everywhere.
   Exposes window.PG. */
(function () {
  const CATEGORIES = ['VR & XR', 'Creative Technology', 'AI & Machine Learning', 'Software Engineering', 'Papers & Research', 'Art & Design', 'Inspiration & Ideas'];
  const TYPES = ['Essay', 'Project', 'Experiment', 'Concept', 'Research notes', 'Learning journal', 'Interactive experience', 'Artwork'];
  const ART_STYLES = ['sun', 'net', 'wave', 'rings', 'stars', 'grid'];

  const esc = (s) => String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

  function fmtDate(d) {
    if (!d) return '';
    const t = new Date(d + 'T12:00:00');
    return isNaN(t) ? d : t.toLocaleDateString('en-GB', { month: 'short', year: 'numeric' });
  }

  // turns a title into a URL-safe id: "A Love Letter" -> "a-love-letter"
  const slug = (s) => String(s || '').toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 60) || 'entry';

  // ---------- generated dot-art (used whenever an entry has no image) ----------
  function hashStr(s) { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return Math.abs(h) % 100000 + 1; }
  function drawArt(cv, art, seedText, w = 640, h = 400) {
    const style = (art && art.style) || 'stars';
    const pal = (art && art.colors && art.colors.length === 3) ? art.colors : ['#c23a2c', '#E8D2B5', '#1a0604'];
    const W = cv.width = w, H = cv.height = h, x = cv.getContext('2d');
    let s = hashStr(String(seedText || style)); const r = () => (s = (s * 9301 + 49297) % 233280) / 233280;
    const g = x.createLinearGradient(0, 0, W, H); g.addColorStop(0, pal[2]); g.addColorStop(1, '#0d0403'); x.fillStyle = g; x.fillRect(0, 0, W, H);
    const glow = x.createRadialGradient(W * .65, H * .45, 10, W * .65, H * .45, W * .55); glow.addColorStop(0, pal[0] + 'aa'); glow.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = glow; x.fillRect(0, 0, W, H);
    x.globalCompositeOperation = 'lighter';
    const k = W / 640;
    const dot = (px, py, rr, c, a) => { x.globalAlpha = a; x.fillStyle = c; x.beginPath(); x.arc(px, py, rr * k, 0, 7); x.fill(); };
    if (style === 'sun') { for (let i = 0; i < 1400; i++) { const a = r() * 7, rad = (60 + r() * 30) * k; dot(W * .65 + Math.cos(a) * rad, H * .42 + Math.sin(a) * rad, r() * 1.6, pal[1], .7); } for (let i = 0; i < 900; i++) { const px = r() * W, py = H * .72 + Math.sin(px / (40 * k)) * 12 * k + r() * 60 * k; dot(px, py, r() * 1.4, pal[0], .6); } }
    if (style === 'net') { const P = []; for (let l = 0; l < 5; l++) for (let j = 0; j < 4 + l % 2 * 2; j++) P.push([W * .25 + l * W * .13, H * .2 + j * (H * .6 / (4 + l % 2 * 2)) + 20 * k]); x.globalAlpha = .18; x.strokeStyle = pal[1]; P.forEach((a) => P.forEach((b) => { if (b[0] - a[0] > W * .1 && b[0] - a[0] < W * .15) { x.beginPath(); x.moveTo(a[0], a[1]); x.lineTo(b[0], b[1]); x.stroke(); } })); P.forEach((p) => { for (let i = 0; i < 60; i++) dot(p[0] + (r() - .5) * 14 * k, p[1] + (r() - .5) * 14 * k, r() * 1.5, i % 3 ? pal[1] : pal[0], .8); }); }
    if (style === 'wave') { for (let i = 0; i < 3000; i++) { const px = r() * W, b = Math.floor(r() * 6), py = H * .35 + b * 28 * k + Math.sin(px / (60 * k) + b) * 20 * k + (r() - .5) * 8 * k; dot(px, py, r() * 1.5, b % 2 ? pal[1] : pal[0], .55); } }
    if (style === 'rings') { for (let j = 0; j < 4; j++) for (let i = 0; i < 700; i++) { const a = r() * 7, rx = (60 + j * 38) * k, ry = rx * .42; dot(W * .62 + Math.cos(a) * rx, H * .5 + Math.sin(a) * ry, r() * 1.5, j % 2 ? pal[1] : pal[0], .65); } }
    if (style === 'stars') { for (let i = 0; i < 1600; i++) dot(r() * W, r() * H, r() * r() * 2.4, r() < .2 ? pal[0] : pal[1], .75); }
    if (style === 'grid') { for (let gx = 0; gx < 14; gx++) for (let gy = 0; gy < 9; gy++) { const px = W * .3 + (gx * 26 + (gy % 2) * 13) * k, py = H * .15 + gy * 30 * k; for (let i = 0; i < 14; i++) dot(px + (r() - .5) * 6 * k, py + (r() - .5) * 6 * k, r() * 1.3, (gx + gy) % 4 ? pal[1] : pal[0], .7); } }
    x.globalCompositeOperation = 'source-over'; x.globalAlpha = 1;
  }

  // thumbnail markup: the entry's own image if it has one, otherwise a canvas for generated art
  function thumbHTML(e, base) {
    if (e.image) return `<img src="${esc((base || '') + e.image)}" alt="" loading="lazy">`;
    return `<canvas data-art="${esc(e.id)}"></canvas>`;
  }
  function paintThumbs(root, entries) {
    root.querySelectorAll('canvas[data-art]').forEach((cv) => {
      const e = entries.find((x) => x.id === cv.dataset.art); if (e) drawArt(cv, e.art, e.id);
    });
  }

  // ---------- tiny markdown -> HTML (headings, bold, italic, links, images/videos, quotes, lists, rules) ----------
  function inline(t, base) {
    t = esc(t);
    t = t.replace(/!\[([^\]]*)\]\(([^)\s]+)\)/g, (m, alt, src) => media(src, alt, base));
    t = t.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (m, txt, href) => `<a href="${href}" target="_blank" rel="noopener">${txt}</a>`);
    t = t.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>').replace(/\*(.+?)\*/g, '<em>$1</em>').replace(/`([^`]+)`/g, '<code>$1</code>');
    return t.replace(/♡/g, '<span class="hrt">♡</span>');
  }
  function media(src, alt, base) {
    const u = /^(https?:|data:|\/)/.test(src) ? src : (base || '') + src;
    if (/\.(mp4|webm|mov)(\?|$)/i.test(src)) return `<video src="${u}" controls playsinline preload="metadata"></video>`;
    return `<img src="${u}" alt="${alt}" loading="lazy">`;
  }
  function youtube(line) {
    const m = line.trim().match(/^https?:\/\/(?:www\.)?(?:youtube\.com\/watch\?v=|youtu\.be\/)([\w-]{6,})\S*$/);
    return m ? `<div class="pg-embed"><iframe src="https://www.youtube-nocookie.com/embed/${m[1]}" allowfullscreen loading="lazy" title="Video"></iframe></div>` : null;
  }
  function markdown(src, base) {
    const lines = String(src || '').replace(/\r/g, '').split('\n');
    let out = '', para = [], list = null;
    const flushP = () => { if (para.length) { const t = para.join(' '); const only = /^!\[[^\]]*\]\([^)]+\)$/.test(t.trim()); out += only ? `<figure>${inline(t, base)}</figure>` : `<p>${inline(t, base)}</p>`; para = []; } };
    const flushL = () => { if (list) { out += `<${list.t}>${list.items.map((i) => `<li>${inline(i, base)}</li>`).join('')}</${list.t}>`; list = null; } };
    for (const raw of lines) {
      const l = raw.trimEnd();
      if (!l.trim()) { flushP(); flushL(); continue; }
      const yt = youtube(l); if (yt) { flushP(); flushL(); out += yt; continue; }
      let m;
      if ((m = l.match(/^(#{1,3})\s+(.*)$/))) { flushP(); flushL(); const n = m[1].length + 1; out += `<h${n}>${inline(m[2], base)}</h${n}>`; continue; }
      if (/^(-{3,}|\*{3,})$/.test(l.trim())) { flushP(); flushL(); out += '<hr>'; continue; }
      if ((m = l.match(/^>\s?(.*)$/))) { flushP(); flushL(); out += `<blockquote>${inline(m[1], base)}</blockquote>`; continue; }
      if ((m = l.match(/^\s*[-*]\s+(.*)$/))) { flushP(); if (!list || list.t !== 'ul') { flushL(); list = { t: 'ul', items: [] }; } list.items.push(m[1]); continue; }
      if ((m = l.match(/^\s*\d+[.)]\s+(.*)$/))) { flushP(); if (!list || list.t !== 'ol') { flushL(); list = { t: 'ol', items: [] }; } list.items.push(m[1]); continue; }
      flushL(); para.push(l.trim());
    }
    flushP(); flushL();
    return out;
  }

  window.PG = { CATEGORIES, TYPES, ART_STYLES, esc, fmtDate, slug, drawArt, thumbHTML, paintThumbs, markdown };
})();
