/* Designwright page checks. Measures the page as it is now. It may scroll a little while it
   measures, scrolls back, and changes nothing else.
   Load it once per page, then call designwrightPageChecks() for each width, theme, and state.
   Returns { size, checked, failed, notMeasured }. references/optional-tests.md says how to load it.
   A finding is a lead, not a verdict: look at the spot before you fix it. */
window.designwrightPageChecks = () => {
  const doc = document, W = doc.documentElement.clientWidth, H = window.innerHeight;
  const failed = {}, notMeasured = {};
  const add = (list, name, item) => {
    const l = (list[name] ||= []), same = l.find((x) => x.what === item.what && x.why === item.why);
    if (same) same.times = (same.times || 1) + 1;
    else l.push(item);
  };
  const short = (s) => (s || '').replace(/\s+/g, ' ').trim().slice(0, 50);
  const cssOf = new Map();
  const css = (e) => cssOf.get(e) || (cssOf.set(e, getComputedStyle(e)), cssOf.get(e));
  const chain = (e) => { const c = []; for (; e; e = e.parentElement) c.push(e); return c; };
  const seen = new Map();
  const visible = (e) => {
    if (!e) return true;
    if (seen.has(e)) return seen.get(e);
    const s = css(e), r = e.getBoundingClientRect();
    const clippedAway = (r.width <= 1.5 && r.height <= 1.5 && /hidden|clip/.test(s.overflowX)) || (s.clipPath && /inset\(50%|inset\(100%/.test(s.clipPath));
    const v = s.display !== 'none' && parseFloat(s.opacity) !== 0 && !clippedAway && visible(e.parentElement);
    seen.set(e, v);
    return v;
  };
  const shownNow = (e) => visible(e) && css(e).visibility !== 'hidden';
  const layer = (e) => chain(e).find((x) => /fixed|sticky/.test(css(x).position)) || null;

  // Every visible line of text with its box.
  const lines = [], walk = doc.createTreeWalker(doc.body, 4);
  for (let n = walk.nextNode(); n; n = walk.nextNode()) {
    const el = n.parentElement;
    if (!/[\p{L}\p{N}]/u.test(n.data) || !el || el.closest('script,style,noscript,template,option,svg') || !shownNow(el)) continue;
    const range = doc.createRange();
    range.selectNodeContents(n);
    for (const r of range.getClientRects()) if (r.width > 1 && r.height > 1) lines.push({ el, text: short(n.data), l: r.left, t: r.top, r: r.right, b: r.bottom });
  }

  // 1. Text cut off, unless it ends in an ellipsis. What a scrolling box hides is not cut off.
  for (const x of lines) {
    for (const e of chain(x.el)) {
      if (e === doc.body || e === doc.documentElement) break;
      const s = css(e), b = e.getBoundingClientRect(), slack = (x.b - x.t) * 0.22;
      if (/auto|scroll/.test(s.overflowX + s.overflowY)) { x.box = b; break; }
      const hx = /hidden|clip/.test(s.overflowX), hy = /hidden|clip/.test(s.overflowY);
      if ((hx || hy) && b.height > 1) {
        x.box = b;
        if (s.textOverflow === 'ellipsis' || (s.webkitLineClamp && s.webkitLineClamp !== 'none')) break;
        const gone = x.t + slack >= b.bottom || x.b - slack <= b.top || x.l >= b.right || x.r <= b.left;
        if (gone) { x.gone = true; break; }
        if (hx && (x.r > b.right + 2 || x.l < b.left - 2)) { add(failed, 'text cut off', { what: x.text, why: 'at the side' }); break; }
        if (hy && (x.b - slack > b.bottom + 1 || x.t + slack < b.top - 1)) { add(failed, 'text cut off', { what: x.text, why: 'at the top or bottom' }); break; }
      }
    }
  }
  // Text under a fixed bar or an open sheet is not on show there.
  const covered = (x) => {
    const px = (Math.max(x.l, x.box?.left ?? x.l) + Math.min(x.r, x.box?.right ?? x.r)) / 2, py = (x.t + x.b) / 2;
    if (px < 0 || py < 0 || px >= W || py >= H) return false;
    const top = doc.elementFromPoint(px, py);
    return !!top && !top.contains(x.el) && !x.el.contains(top) && !top.closest('label')?.contains(x.el);
  };
  const live = lines.filter((x) => !x.gone && (!x.box || (x.r > x.box.left && x.l < x.box.right && x.b > x.box.top && x.t < x.box.bottom)) && !covered(x));

  // 2. Text on top of other text in the same layer.
  const plate = (e) => chain(e).find((x) => /absolute|fixed/.test(css(x).position) && css(x).backgroundColor !== 'rgba(0, 0, 0, 0)') || null;
  const sorted = [...live].sort((a, b) => a.t - b.t);
  for (let i = 0; i < sorted.length; i++) {
    const a = sorted[i], k = (a.b - a.t) * 0.24;
    for (let j = i + 1; j < sorted.length && sorted[j].t < a.b; j++) {
      const b = sorted[j], q = (b.b - b.t) * 0.24;
      if (a.el === b.el || layer(a.el) !== layer(b.el) || plate(a.el) !== plate(b.el)) continue;
      if (Math.min(a.r, b.r) - Math.max(a.l, b.l) > 3 && Math.min(a.b - k, b.b - q) - Math.max(a.t + k, b.t + q) > 2) add(failed, 'text overlaps text', { what: `${a.text} / ${b.text}` });
    }
  }

  // 3. The page scrolls sideways.
  if (doc.documentElement.scrollWidth > W + 1) {
    const wide = live.filter((x) => !x.box && x.r > W + 1).sort((a, b) => b.r - a.r)[0];
    add(failed, 'page scrolls sideways', { what: wide ? wide.text : 'a box without text', why: `${doc.documentElement.scrollWidth - W}px too wide` });
  }

  // 4. Contrast against the nearest painted background color (WCAG AA).
  const pen = (() => { try { return doc.createElement('canvas').getContext('2d', { willReadFrequently: true }); } catch { return null; } })();
  const rgba = (c) => {
    const m = c.match(/^rgba?\(([^)]+)\)$/);
    if (m) { const v = m[1].split(/[\s,/]+/).filter(Boolean).map((x) => (x.endsWith('%') ? parseFloat(x) / 100 : parseFloat(x))); return [v[0], v[1], v[2], v[3] ?? 1]; }
    if (!pen) return null;
    pen.clearRect(0, 0, 1, 1); pen.fillStyle = c; pen.fillRect(0, 0, 1, 1);
    const d = pen.getImageData(0, 0, 1, 1).data;
    return [d[0], d[1], d[2], d[3] / 255];
  };
  const mix = (f, b, a) => [0, 1, 2].map((i) => f[i] * a + b[i] * (1 - a));
  const lum = (c) => c.map((v) => ((v /= 255) <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4)).reduce((s, v, i) => s + v * [0.2126, 0.7152, 0.0722][i], 0);
  const backs = new Map();
  const back = (e) => {
    if (!e) return /dark/.test(css(doc.documentElement).colorScheme) && matchMedia('(prefers-color-scheme: dark)').matches ? null : [255, 255, 255];
    if (backs.has(e)) return backs.get(e);
    const s = css(e), c = rgba(s.backgroundColor);
    let v;
    if (s.backgroundImage !== 'none' || !c) v = null;
    else if (c[3] >= 0.999) v = c.slice(0, 3);
    else { const under = back(e.parentElement); v = under && mix(c, under, c[3]); }
    backs.set(e, v);
    return v;
  };
  for (const x of live) {
    if (x.el.closest('[disabled],[aria-disabled=true],[aria-hidden=true]')) continue;
    const s = css(x.el), bg = back(x.el), ink = rgba(s.color);
    if (!bg || !ink) { add(notMeasured, 'contrast over a picture or gradient', { what: x.text }); continue; }
    const fade = chain(x.el).reduce((o, e) => o * parseFloat(css(e).opacity || 1), 1), fg = mix(ink, bg, ink[3] * fade);
    const [p, q] = [lum(fg), lum(bg)], ratio = (Math.max(p, q) + 0.05) / (Math.min(p, q) + 0.05);
    const px = parseFloat(s.fontSize), large = px >= 24 || (px >= 18.66 && +s.fontWeight >= 700);
    if (ratio < (large ? 3 : 4.5) - 0.05) add(failed, 'low contrast', { what: x.text, why: `${ratio.toFixed(2)} to 1, needs ${large ? 3 : 4.5}` });
    if (px < 11.5) add(failed, 'text under 12px', { what: x.text, why: `${px}px` });
  }

  // 5. Controls: a name, and room for a finger or pointer.
  const controls = [...doc.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[role=link],[role=tab],[role=checkbox],[role=switch],[role=menuitem],[role=option]')]
    .filter((e) => shownNow(e) && !e.disabled && !e.closest('[inert]')).map((e) => {
      const e0 = e.getBoundingClientRect();
      let { left: l, top: t, right: r, bottom: b } = e0;
      if (/^(checkbox|radio)$/.test(e.type)) for (const x of e.labels || []) { const q = x.getBoundingClientRect(); if (q.height) { l = Math.min(l, q.left); t = Math.min(t, q.top); r = Math.max(r, q.right); b = Math.max(b, q.bottom); } }
      return { e, e0, l, t, r, b };
    }).filter((c) => c.r > c.l && c.b > c.t);
  const phone = W < 600, from = [window.scrollX, window.scrollY];
  for (const c of controls) {
    const { e } = c, by = e.getAttribute('aria-labelledby');
    const name = e.getAttribute('aria-label') || (by && by.split(/\s+/).map((id) => doc.getElementById(id)?.textContent).join(' ')) || (e.labels && [...e.labels].map((x) => x.textContent).join(' ')) || e.getAttribute('title')
      || (/^(input|select|textarea)$/.test(e.localName) ? (/submit|button|reset/.test(e.type) ? e.value : '') : e.textContent) || [...e.querySelectorAll('img[alt],[aria-label],svg title')].map((x) => x.getAttribute('alt') || x.getAttribute('aria-label') || x.textContent).join(' ');
    if (!short(name)) add(failed, 'control has no name', { what: e.outerHTML.slice(0, 80) });
    if (e.localName === 'a' && css(e).display === 'inline' && short(e.parentElement.textContent).length > short(e.textContent).length + 8) continue; // a link inside a sentence
    const w = c.r - c.l, h = c.b - c.t, what = short(name) || e.localName, size = `${Math.round(w)} by ${Math.round(h)}`;
    // Big enough by its own box, or because the taps around it land on it too: a larger tap area, its label, or a row that is itself the target.
    const lands = (n) => {
      if (w >= n - 0.6 && h >= n - 0.6) return true;
      const row = e.closest('li,tr,[role=row],[role=listitem]'), rowTaps = row && css(row).cursor === 'pointer';
      const mine = (t) => !!t && (e === t || e.contains(t) || [...(e.labels || [])].some((l) => l.contains(t)) || (rowTaps && row.contains(t) && !t.closest('button,a,input,select')));
      const spots = () => {
        const q = e.getBoundingClientRect(), x = c.l + (c.r - c.l) / 2 + q.left - c.e0.left, y = c.t + (c.b - c.t) / 2 + q.top - c.e0.top, d = n / 2 - 1.5;
        const all = [[x, y - d], [x, y + d], [x - d, y], [x + d, y]];
        return all.every(([i, j]) => i >= 0 && j >= 0 && i < W && j < H) ? all : null;
      };
      const ok = (at) => !!at && at.every(([i, j]) => mine(doc.elementFromPoint(i, j)));
      if (ok(spots())) return true;
      e.scrollIntoView({ block: 'center', inline: 'nearest', behavior: 'instant' }); // it may be off screen or half under a fixed bar
      return ok(spots());
    };
    const mx = (c.l + c.r) / 2, my = (c.t + c.b) / 2;
    const alone = !controls.some((o) => o !== c && !o.e.contains(e) && !e.contains(o.e) && o.l < mx + 12 && o.r > mx - 12 && o.t < my + 12 && o.b > my - 12);
    if (!alone && !lands(24)) add(failed, 'control under 24px', { what, why: size });
    else if (phone && !lands(44)) add(failed, 'small for a thumb (44px)', { what, why: size });
  }
  window.scrollTo({ left: from[0], top: from[1], behavior: 'instant' });

  // 6. The parts every page needs.
  if (!doc.documentElement.lang) add(failed, 'page structure', { what: 'no language set' });
  if (!short(doc.title)) add(failed, 'page structure', { what: 'no title' });
  if (!doc.querySelector('h1')) add(failed, 'page structure', { what: 'no main heading' });
  if (!doc.querySelector('main,[role=main]')) add(failed, 'page structure', { what: 'no main region' });

  const broken = live.find((x) => /\b(NaN|undefined|Infinity)\b|\[object /.test(x.el.textContent));
  if (broken) add(failed, 'broken value on screen', { what: short(broken.el.textContent) });

  // 7. Wide desktop (4K at 150% is 2560 CSS px): unrestrained prose wider than 90ch.
  if (W >= 2000) {
    const probe = doc.createElement('span');
    probe.setAttribute('aria-hidden', 'true');
    probe.style.cssText = 'position:absolute;visibility:hidden;white-space:nowrap;';
    doc.body.appendChild(probe);
    const prose = [...doc.querySelectorAll('p,li,blockquote,article,dd')].filter((e) => shownNow(e) && short(e.textContent).length > 40);
    for (const e of prose) {
      if (e.closest('[data-layout="split"],[data-wide-evidence]')) continue;
      const s = css(e);
      probe.style.font = s.font;
      probe.textContent = '0'.repeat(90);
      const max = probe.getBoundingClientRect().width;
      const width = e.getBoundingClientRect().width;
      const maxWidth = s.maxWidth;
      const unrestrained = !maxWidth || maxWidth === 'none' || parseFloat(maxWidth) > W * 0.9;
      if (unrestrained && width > max + 1) {
        add(failed, 'prose wider than 90ch', { what: short(e.textContent), why: `${Math.round(width)}px on a ${W}px desktop` });
      }
    }
    probe.remove();
  }

  for (const l of [failed, notMeasured]) for (const k in l) l[k] = l[k].slice(0, 12);
  return { size: `${W} by ${H}`, checked: { textLines: live.length, controls: controls.length }, failed, notMeasured };
}
