/* The Playground: the collection page (unofficial.html) and the entry detail page (entry.html).
   Data comes from playground/entries.js (window.PLAYGROUND), helpers from playground/pg-core.js (window.PG).
   Runs before the rest of main.js so the cards exist when the cursor/tilt/page-transition code attaches. */
import gsap from 'gsap';

const entries = () => (Array.isArray(window.PLAYGROUND) ? window.PLAYGROUND : []);
const byDate = (a, b) => (b.date || '').localeCompare(a.date || '');

function cardHTML(e, asLink) {
  const PG = window.PG, tag = asLink ? 'a' : 'div';
  const href = asLink ? ` href="entry.html?id=${encodeURIComponent(e.id)}"` : '';
  return `<${tag} class="pg-card tilt" data-id="${PG.esc(e.id)}"${href}>
    <div class="pg-thumb">${PG.thumbHTML(e)}${e.featured ? '<span class="pg-badge">★ Featured</span>' : ''}${e.inProgress ? '<span class="pg-wip">In progress</span>' : ''}</div>
    <div class="pg-cb"><div class="pg-meta">${PG.esc((e.categories || [])[0] || '')}${e.type ? ' · ' + PG.esc(e.type) : ''}</div>
    <h3>${PG.esc(e.title)}</h3><p>${PG.esc(e.summary)}</p><div class="pg-date">${PG.fmtDate(e.date)}</div></div></${tag}>`;
}

// cards fade up the first time they scroll into view (they are built here, after the page's own reveal setup can see them)
function revealCards(root) {
  const io = new IntersectionObserver((list) => list.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } }), { rootMargin: '0px 0px -8% 0px' });
  root.querySelectorAll('.pg-card').forEach((c, i) => { c.style.transitionDelay = `${(i % 4) * 70}ms`; io.observe(c); });
}

/* ---------------- collection page ---------------- */
function initCollection() {
  const PG = window.PG, all = entries().slice().sort(byDate);
  const grid = document.getElementById('pgGrid');

  // grid: every card is built once; filtering hides/shows and sorting re-orders them (keeps hover/tilt listeners alive)
  grid.innerHTML = all.map((e) => cardHTML(e, false)).join('');
  PG.paintThumbs(grid, all);
  revealCards(grid);
  const cards = new Map([...grid.children].map((c) => [c.dataset.id, c]));

  const used = PG.CATEGORIES.filter((c) => all.some((e) => (e.categories || []).includes(c)));
  const extra = [...new Set(all.flatMap((e) => e.categories || []))].filter((c) => !PG.CATEGORIES.includes(c));
  const cats = ['All', ...PG.CATEGORIES, ...extra];
  const catBox = document.getElementById('pgCats');
  catBox.innerHTML = cats.map((c) => `<button type="button" class="${c === 'All' ? 'on' : ''}${c !== 'All' && !used.includes(c) && !extra.includes(c) ? ' dim' : ''}">${PG.esc(c)}</button>`).join('');
  let cat = 'All';
  const q = document.getElementById('pgQ'), sort = document.getElementById('pgSort');
  const count = document.getElementById('pgCount'), empty = document.getElementById('pgEmpty');

  function apply() {
    const term = q.value.trim().toLowerCase(), so = sort.value;
    const list = all.filter((e) => (cat === 'All' || (e.categories || []).includes(cat))
      && [e.title, e.summary, e.type, (e.categories || []).join(' '), e.body].join(' ').toLowerCase().includes(term));
    list.sort(so === 'old' ? (a, b) => -byDate(a, b) : so === 'az' ? (a, b) => a.title.localeCompare(b.title) : so === 'feat' ? (a, b) => (b.featured ? 1 : 0) - (a.featured ? 1 : 0) || byDate(a, b) : byDate);
    const show = new Set(list.map((e) => e.id));
    cards.forEach((c, id) => { c.hidden = !show.has(id); if (!c.hidden) c.classList.add('in'); });
    list.forEach((e) => grid.appendChild(cards.get(e.id)));
    count.innerHTML = `<b>${list.length}</b> ${list.length === 1 ? 'discovery' : 'discoveries'}${cat !== 'All' ? ' in ' + PG.esc(cat) : ''}${term ? ` for “${PG.esc(q.value.trim())}”` : ''}`;
    empty.hidden = list.length > 0;
    if (window.__lenis) window.__lenis.resize();
  }
  catBox.addEventListener('click', (ev) => {
    const b = ev.target.closest('button'); if (!b) return;
    cat = b.textContent; catBox.querySelectorAll('button').forEach((o) => o.classList.toggle('on', o === b)); apply();
  });
  q.addEventListener('input', apply); sort.addEventListener('change', apply);
  apply();

  // ---------- side panel ----------
  const drawer = document.getElementById('pgDrawer');
  // the panel lives inside <main>, whose stacking layer sits under the nav; move it up to <body> so it covers everything
  document.body.append(document.getElementById('pgVeil'), drawer);
  function openD(id) {
    const e = all.find((x) => x.id === id); if (!e) return;
    document.getElementById('pgDThumb').innerHTML = PG.thumbHTML(e);
    PG.paintThumbs(drawer, all);
    document.getElementById('pgDMeta').textContent = [...(e.categories || []), e.type].filter(Boolean).join(' · ');
    document.getElementById('pgDTitle').textContent = e.title;
    document.getElementById('pgDDate').textContent = PG.fmtDate(e.date) + (e.inProgress ? ' · in progress' : '');
    document.getElementById('pgDSum').textContent = e.summary || '';
    document.getElementById('pgDGo').setAttribute('href', `entry.html?id=${encodeURIComponent(e.id)}`);
    document.body.classList.add('pg-open');
    if (window.__lenis) window.__lenis.stop();
  }
  function closeD() { document.body.classList.remove('pg-open'); if (window.__lenis) window.__lenis.start(); }
  grid.addEventListener('click', (ev) => { const c = ev.target.closest('.pg-card'); if (c) openD(c.dataset.id); });
  document.getElementById('pgVeil').addEventListener('click', closeD);
  document.getElementById('pgDClose').addEventListener('click', closeD);
  addEventListener('keydown', (ev) => { if (ev.key === 'Escape') closeD(); });

  // ---------- featured carousel ----------
  let feat = all.filter((e) => e.featured);
  if (!feat.length) feat = all.slice(0, 3);
  const hero = document.getElementById('top');
  if (!feat.length) { hero.classList.add('pg-nofeat'); return; }
  const dots = document.getElementById('pgDots'), media = document.getElementById('pgMedia');
  dots.innerHTML = feat.map((e, i) => `<button type="button" aria-label="Slide ${i + 1}"></button>`).join('');
  const lab = document.getElementById('pgLab'), title = document.getElementById('pgTitle'), sub = document.getElementById('pgSub');
  let h = 0, timer;
  function fill(e) {
    lab.textContent = 'Featured' + (e.type ? ' · ' + e.type : '');
    title.textContent = e.title; sub.textContent = e.summary || '';
    media.innerHTML = e.image ? `<img src="${PG.esc(e.image)}" alt="">` : '';
    hero.classList.toggle('pg-has-img', !!e.image);
    dots.querySelectorAll('button').forEach((d, k) => d.classList.toggle('on', k === h));
  }
  function go(n, animate = true) {
    h = (n + feat.length) % feat.length;
    if (!animate) return fill(feat[h]);
    gsap.to([lab, title, sub], { opacity: 0, y: 14, duration: 0.3, stagger: 0.04, ease: 'power2.in', onComplete: () => {
      fill(feat[h]); gsap.fromTo([lab, title, sub], { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: 0.6, stagger: 0.06, ease: 'power3.out' });
    } });
    gsap.fromTo(media, { opacity: 0 }, { opacity: 1, duration: 0.9 });
  }
  const restart = () => { clearInterval(timer); if (feat.length > 1) timer = setInterval(() => go(h + 1), 7500); };
  document.getElementById('pgPrev').addEventListener('click', () => { go(h - 1); restart(); });
  document.getElementById('pgNext').addEventListener('click', () => { go(h + 1); restart(); });
  dots.addEventListener('click', (ev) => { const b = ev.target.closest('button'); if (!b) return; go([...dots.children].indexOf(b)); restart(); });
  document.getElementById('pgGo').addEventListener('click', () => openD(feat[h].id));
  if (feat.length < 2) hero.classList.add('pg-single');
  go(0, false); restart();
}

/* ---------------- entry detail page ---------------- */
function initEntry() {
  const PG = window.PG, all = entries().slice().sort(byDate);
  const id = new URLSearchParams(location.search).get('id');
  const e = all.find((x) => x.id === id);
  const $ = (i) => document.getElementById(i);
  if (!e) {
    $('enKick').textContent = 'The Playground'; $('enTitle').textContent = 'This entry wandered off.';
    $('enSum').textContent = 'It may have been renamed or removed — have a look around the Playground instead.';
    $('read').hidden = true; return;
  }
  document.title = `${e.title} — Vanessa Atta-Fynn`;
  $('enKick').textContent = [...(e.categories || []), e.type].filter(Boolean).join(' · ');
  $('enTitle').textContent = e.title;
  $('enSum').textContent = e.summary || '';
  $('enMeta').innerHTML = `<span>${PG.fmtDate(e.date)}</span>${e.inProgress ? '<span class="pg-wip">In progress</span>' : ''}`;
  $('enCover').innerHTML = PG.thumbHTML(e); PG.paintThumbs($('enCover'), all);
  const body = PG.markdown(e.body);
  $('enBody').innerHTML = body || '<p class="en-soon">More on this one soon.</p>';
  const acts = [];
  if (e.experience) acts.push(`<button type="button" class="pg-btn" id="enLaunch">▶ Launch the experience</button>`);
  (e.links || []).filter((l) => l && l.url).forEach((l) => acts.push(`<a class="pg-btn ghost" href="${PG.esc(l.url)}" target="_blank" rel="noopener">${PG.esc(l.label || 'Link')} ↗</a>`));
  $('enActions').innerHTML = acts.join('');
  if (e.experience) {
    const box = $('enExp'), frame = $('enExpFrame');
    document.body.append(box); // above the nav, like the Playground panel
    $('enLaunch').addEventListener('click', () => { frame.src = e.experience; box.hidden = false; document.body.classList.add('pg-open'); if (window.__lenis) window.__lenis.stop(); });
    $('enExpClose').addEventListener('click', () => { box.hidden = true; frame.src = 'about:blank'; document.body.classList.remove('pg-open'); if (window.__lenis) window.__lenis.start(); });
  }
  const more = all.filter((x) => x.id !== e.id);
  const related = more.filter((x) => (x.categories || []).some((c) => (e.categories || []).includes(c)));
  const pick = [...related, ...more.filter((x) => !related.includes(x))].slice(0, 3);
  if (!pick.length) { $('enMoreWrap').hidden = true; return; }
  $('enMore').innerHTML = pick.map((x) => cardHTML(x, true)).join('');
  PG.paintThumbs($('enMore'), all); revealCards($('enMore'));
}

export function initPlayground() {
  if (!window.PG) return;
  if (document.getElementById('pgGrid')) initCollection();
  if (document.getElementById('enBody')) initEntry();
}
