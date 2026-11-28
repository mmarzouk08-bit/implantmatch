/* ImplantMatch: static, no backend, no third-party scripts.
   Reads only data/compat.json. Inventory lives in localStorage (with in-memory fallback). */
(() => {
  'use strict';
  const ROOT = document.documentElement.dataset.root || '.';
  const REPORT_TO = 'mmarzouk08@gmail.com';
  const INV_KEY = 'implantmatch.inventory.v1';
  const PAGE = document.body.dataset.page;

  // ---------- storage ----------
  let memInv = [];
  const inv = {
    load() { try { const v = JSON.parse(localStorage.getItem(INV_KEY) || '[]'); return Array.isArray(v) ? v : []; } catch { return memInv.slice(); } },
    save(ids) { memInv = ids.slice(); try { localStorage.setItem(INV_KEY, JSON.stringify(ids)); } catch { /* memory only */ } },
  };

  // ---------- helpers ----------
  const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const $ = (sel, el = document) => el.querySelector(sel);
  const isConfirmed = (c) => !!c && c.confidence === 'verified' && c.humanConfirmed === true;
  function statusOf(c) {
    if (!c) return { cls: 'none', icon: '○', label: 'No data' };
    if (isConfirmed(c)) return { cls: 'ok', icon: '✔', label: 'Confirmed match' };
    if (c.needsInput) return { cls: 'none', icon: '?', label: 'Missing info. Check manufacturer' };
    return { cls: 'warn', icon: '!', label: 'Not yet confirmed, check manufacturer' };
  }
  const badge = (c, override) => { const s = override || statusOf(c); return `<span class="badge ${s.cls}" role="img" aria-label="${esc(s.label)}"><span aria-hidden="true">${s.icon}</span> ${esc(s.label)}</span>`; };
  const relLabel = { 'manufacturer-claimed': 'Manufacturer-claimed', 'third-party': 'Third-party', 'same-geometry-not-official': 'Same geometry, not official' };
  const mailto = (item) => `mailto:${REPORT_TO}?subject=${encodeURIComponent(`ImplantMatch error report: ${document.title} | ${item}`)}`;
  const reportLink = (item) => `<a class="no-print" href="${mailto(item)}">Report an error</a>`;

  function sourceLinks(data, ids) {
    const map = new Map(data.sources.map((s) => [s.id, s]));
    return (ids || []).map((id) => {
      const s = map.get(id); if (!s) return esc(id);
      const t = `${esc(s.title)} (${esc(s.documentVersionOrDate)})`;
      return s.url ? `<a href="${esc(s.url)}" rel="noopener noreferrer">${t}</a>` : `${t} [file: ${esc(s.filename)}]`;
    }).join('; ') || '<span class="muted">none</span>';
  }
  function evidenceBlock(data, c) {
    if (!c) return '';
    const ev = c.evidence?.quote ? `<blockquote>“${esc(c.evidence.quote)}” <span class="muted">(${esc(c.evidence.location)})</span></blockquote>` : '<p class="muted">No evidence quote.</p>';
    const audit = c.auditFailed ? `<p class="audit-fail"><strong>Failed independent audit:</strong> ${esc(c.auditFailed)}</p>` : '';
    return `${ev}${audit}<div class="muted">Relationship: ${esc(relLabel[c.relationship] || c.relationship)} · Confidence: ${esc(c.confidence)}${c.humanConfirmed ? ` · Confirmed by ${esc(c.confirmedBy)} on ${esc(c.confirmedDate)}` : ''}</div><div>Sources: ${sourceLinks(data, c.sources)}</div>`;
  }

  // ---------- generic connection illustrations (original, schematic) ----------
  function connSVG(type, size = 56) {
    const s = size, c = s / 2, r = s * 0.36;
    const poly = (n, rot = 0, rr = r) => Array.from({ length: n }, (_, i) => { const a = rot + (i * 2 * Math.PI) / n; return `${(c + rr * Math.cos(a)).toFixed(1)},${(c + rr * Math.sin(a)).toFixed(1)}`; }).join(' ');
    const outer = `<circle cx="${c}" cy="${c}" r="${s * 0.46}" fill="none" stroke="currentColor" stroke-width="2"/>`;
    let inner = '';
    switch (type) {
      case 'internal-hex': inner = `<polygon points="${poly(6)}" fill="none" stroke="currentColor" stroke-width="2.5"/>`; break;
      case 'external-hex': inner = `<polygon points="${poly(6, 0, s * 0.3)}" fill="currentColor" opacity=".35" stroke="currentColor" stroke-width="2"/>`; break;
      case 'octagon': inner = `<polygon points="${poly(8, Math.PI / 8)}" fill="none" stroke="currentColor" stroke-width="2.5"/>`; break;
      case 'tri-channel': inner = `<circle cx="${c}" cy="${c}" r="${r}" fill="none" stroke="currentColor" stroke-width="2"/>` + [0, 1, 2].map((i) => { const a = -Math.PI / 2 + (i * 2 * Math.PI) / 3; return `<rect x="${c + r * Math.cos(a) - 4}" y="${c + r * Math.sin(a) - 4}" width="8" height="8" fill="currentColor"/>`; }).join(''); break;
      case 'trioval-conical': inner = `<circle cx="${c}" cy="${c}" r="${r}" fill="none" stroke="currentColor" stroke-width="1.5" stroke-dasharray="3 3"/><path d="${(() => { const pt = (a, rr) => `${(c + rr * Math.cos(a)).toFixed(1)},${(c + rr * Math.sin(a)).toFixed(1)}`; const v = (i) => -Math.PI / 2 + (i * 2 * Math.PI) / 3; return `M${pt(v(0) + Math.PI / 3, r * 0.5)} Q${pt(v(1), r * 0.95)} ${pt(v(1) + Math.PI / 3, r * 0.5)} Q${pt(v(2), r * 0.95)} ${pt(v(2) + Math.PI / 3, r * 0.5)} Q${pt(v(0), r * 0.95)} ${pt(v(0) + Math.PI / 3, r * 0.5)} Z`; })()}" fill="none" stroke="currentColor" stroke-width="2.5"/>`; break; // rounded three-lobed "trioval", not a sharp triangle
      case 'conical-torx': { const pts = Array.from({ length: 12 }, (_, i) => { const a = -Math.PI / 2 + (i * Math.PI) / 6, rr = i % 2 ? r * 0.42 : r * 0.68; return `${(c + rr * Math.cos(a)).toFixed(1)},${(c + rr * Math.sin(a)).toFixed(1)}`; }).join(' '); inner = `<circle cx="${c}" cy="${c}" r="${r}" fill="none" stroke="currentColor" stroke-width="2.5"/><polygon points="${pts}" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>`; break; }
      case 'conical-hex': inner = `<circle cx="${c}" cy="${c}" r="${r}" fill="none" stroke="currentColor" stroke-width="2.5"/><polygon points="${poly(6, 0, r * 0.6)}" fill="none" stroke="currentColor" stroke-width="2"/>`; break;
      case 'conical': inner = `<circle cx="${c}" cy="${c}" r="${r}" fill="none" stroke="currentColor" stroke-width="2.5"/><circle cx="${c}" cy="${c}" r="${r * 0.55}" fill="none" stroke="currentColor" stroke-width="1.5"/>`; break;
      default: inner = `<circle cx="${c}" cy="${c}" r="${r}" fill="none" stroke="currentColor" stroke-width="1.5" stroke-dasharray="2 4"/>`; // geometry not stated in sources
    }
    return `<svg class="conn-ill" viewBox="0 0 ${s} ${s}" width="${s}" height="${s}" role="img" aria-label="Generic schematic of ${esc(type)} connection">${outer}${inner}</svg>`;
  }

  // ---------- chrome ----------
  function chrome(data) {
    const pages = [['index.html', 'Chart & table', 'home'], ['lookup.html', 'Walk-in lookup', 'lookup'], ['instruments.html', 'My instruments', 'instruments'], ['print/index.html', 'Print', 'print']];
    const nav = pages.map(([href, label, id]) => `<li><a href="${ROOT}/${href}"${PAGE === id ? ' aria-current="page"' : ''}>${label}</a></li>`).join('');
    document.body.insertAdjacentHTML('afterbegin', `
      <a class="skip" href="#main">Skip to content</a>
      <div class="banner" role="note"><strong>Community reference, not manufacturer-endorsed.</strong> Always confirm with the manufacturer before clinical use. Data may be incomplete or out of date. <span class="muted">Last updated: ${esc(data?.meta?.lastUpdated || 'unknown')}</span></div>
      <header class="top"><a class="brand" href="${ROOT}/index.html">ImplantMatch</a><nav aria-label="Main"><ul>${nav}</ul></nav></header>`);
    document.body.insertAdjacentHTML('beforeend', `
      <footer class="site"><div class="inner">
        <p>All product and company names are trademarks of their respective owners and are used for identification only. No affiliation or endorsement is implied. No manufacturer logos or images are used.</p>
        <p>Last updated ${esc(data?.meta?.lastUpdated || 'unknown')} · data version ${esc(data?.meta?.version || '?')} · <a href="${mailto('general')}">Report an error</a></p>
      </div></footer>`);
  }

  function sourcesSection(data) {
    if (!data.sources.length) return `<h2 id="sources">Sources</h2><p class="muted">No sources are cited yet because no data entries exist.</p>`;
    const rows = data.sources.map((s) => `<li>${s.url ? `<a href="${esc(s.url)}" rel="noopener noreferrer">${esc(s.title)}</a>` : esc(s.title) + ` [${esc(s.filename)}]`}. ${esc(s.publisher)}, ${esc(s.documentVersionOrDate)}. Accessed ${esc(s.accessed)}.${s.staleFlag ? ` <span class="badge warn"><span aria-hidden="true">!</span> ${esc(s.staleFlag)}</span>` : ''}</li>`).join('');
    return `<h2 id="sources">Sources</h2><ol>${rows}</ol>`;
  }

  const emptyNotice = (data) => (data.systems.length === 0
    ? `<div class="notice" role="status"><strong>No compatibility data yet.</strong> The site is waiting for the source set to be confirmed before any entries are added. Nothing on this page implies that any instrument fits any implant.</div>`
    : `<div class="notice" role="status"><strong>Sparse data.</strong> This reference covers ${data.systems.length} system line(s) so far (Stage ${esc(data.meta.stage)}). A missing line or link means "not yet researched", not "incompatible".</div>`);

  // ---------- data indexing ----------
  function index(data) {
    const sys = new Map(data.systems.map((s) => [s.id, s]));
    const conn = new Map(data.connections.map((c) => [c.id, c]));
    return { sys, conn };
  }

  // ---------- chart ----------
  function renderChart(el, data, onSelect) {
    const { conn } = index(data);
    const groups = data.connections.map((c) => ({ c, systems: data.systems.filter((s) => s.connectionId === c.id) })).filter((g) => g.systems.length);
    if (!groups.length) { el.innerHTML = `<div class="notice">Chart is empty: no systems entered yet.</div>`; return; }
    const colW = 220, rowH = 64, top = 90, W = Math.max(640, groups.length * colW + 40);
    const H = top + Math.max(...groups.map((g) => g.systems.length)) * rowH + 30;
    const pos = new Map();
    let body = '';
    groups.forEach((g, gi) => {
      const x = 20 + gi * colW;
      body += `<g transform="translate(${x + colW / 2 - 28},8)" style="color:var(--fg)">${connSVG(g.c.type)}</g><text x="${x + colW / 2}" y="80" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">${esc(g.c.name)}</text>`;
      g.systems.forEach((s, si) => {
        const y = top + si * rowH; pos.set(s.id, { x: x + 10, y, w: colW - 20 });
        body += `<g class="node" tabindex="0" role="button" aria-label="${esc(s.manufacturer + ' ' + s.line)}" data-sys="${esc(s.id)}"><rect x="${x + 10}" y="${y}" width="${colW - 20}" height="44" rx="6" fill="var(--bg)" stroke="var(--line)" stroke-width="1.5" ${s.productStatus !== 'current' ? 'stroke-dasharray="4 3"' : ''}/><text x="${x + colW / 2}" y="${y + 18}" text-anchor="middle" font-size="12" fill="currentColor">${esc(s.manufacturer)}</text><text x="${x + colW / 2}" y="${y + 34}" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">${esc(s.line)}</text></g>`;
      });
    });
    let lines = '';
    data.links.forEach((l) => {
      const a = pos.get(l.from), b = pos.get(l.to); if (!a || !b) return;
      const st = statusOf(l.claim);
      const color = st.cls === 'ok' ? 'var(--ok)' : st.cls === 'warn' ? 'var(--warn)' : 'var(--none)';
      const dash = l.claim?.relationship === 'manufacturer-claimed' ? '' : l.claim?.relationship === 'third-party' ? '8 5' : '2 4';
      const x1 = a.x + a.w, y1 = a.y + 22, x2 = b.x, y2 = b.y + 22;
      const [sx, sy, ex, ey] = x1 <= x2 ? [x1, y1, x2, y2] : [a.x, y1, b.x + b.w, y2];
      const bow = 26 + Math.abs(ex - sx) * 0.08;
      const d = `M${sx},${sy} C${sx + 30},${sy + bow} ${ex - 30},${ey + bow} ${ex},${ey}`;
      lines += `<g class="link" tabindex="0" role="button" aria-label="Link ${esc(l.from)} to ${esc(l.to)}: ${esc(st.label)}" data-link="${esc(l.id)}" style="cursor:pointer"><path d="${d}" fill="none" stroke="transparent" stroke-width="16"/><path d="${d}" fill="none" stroke="${color}" stroke-width="3" ${dash ? `stroke-dasharray="${dash}"` : ''}/></g>`;
    });
    const linkList = data.links.length ? `<ul class="no-print" style="margin:8px 12px">${data.links.map((l) => `<li><button type="button" class="secondary" data-link="${esc(l.id)}">${esc(index(data).sys.get(l.from)?.line)} ↔ ${esc(index(data).sys.get(l.to)?.line)}</button> ${badge(l.claim)}</li>`).join('')}</ul>` : '<p class="muted" style="margin:8px 12px">No system-to-system links recorded.</p>';
    el.innerHTML = `<svg viewBox="0 0 ${W} ${H + 30}" role="group" aria-label="Compatibility chart: systems grouped by connection type" style="color:var(--fg)">${lines}${body}</svg>${linkList}`;
    el.querySelectorAll('[data-sys],[data-link]').forEach((n) => {
      const go = () => onSelect(n.dataset.sys ? { sys: n.dataset.sys } : { link: n.dataset.link });
      n.addEventListener('click', go); n.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(); } });
    });
  }

  function detailHTML(data, sel) {
    const { sys, conn } = index(data);
    if (sel.sys) {
      const s = sys.get(sel.sys);
      const plats = s.platforms.map((p) => `<li><strong>${esc(p.label)}</strong> · Ø ${p.diameterMm === 'FILL_ME' ? '<span class="badge none">FILL_ME</span>' : esc(p.diameterMm) + ' mm'} ${badge(p.claim)}<details><summary>Evidence</summary>${evidenceBlock(data, p.claim)}</details></li>`).join('');
      return `<h3>${esc(s.manufacturer)} ${esc(s.line)}</h3><p>${esc(conn.get(s.connectionId)?.name)} · ${esc(s.level)} · ${s.productStatus === 'current' ? 'Current line' : '<span class="badge warn">! Discontinued, still restored</span>'}</p><ul>${plats}</ul>${reportLink(`${s.manufacturer} ${s.line}`)}`;
    }
    const l = data.links.find((x) => x.id === sel.link);
    const a = sys.get(l.from), b = sys.get(l.to);
    const pl = (sid, pid) => sys.get(sid)?.platforms.find((p) => p.id === pid)?.label || pid;
    return `<h3>${esc(a.manufacturer + ' ' + a.line)} ↔ ${esc(b.manufacturer + ' ' + b.line)}</h3>${badge(l.claim)}<p>Platforms: ${l.platforms.map((p) => `${esc(pl(l.from, p.from))} → ${esc(pl(l.to, p.to))}`).join(', ')}</p>${evidenceBlock(data, l.claim)}${reportLink(`link ${l.id}`)}`;
  }

  // ---------- table ----------
  function tableRows(data) {
    const { sys, conn } = index(data);
    return data.systems.map((s) => {
      const links = data.links.filter((l) => l.from === s.id || l.to === s.id);
      const compat = links.map((l) => { const o = sys.get(l.from === s.id ? l.to : l.from); return { text: `${o.manufacturer} ${o.line}`, c: l.claim }; });
      const srcIds = [...new Set([...(s.claims || []).flatMap((c) => c.sources || []), ...s.platforms.flatMap((p) => p.claim?.sources || [])])];
      return { s, system: `${s.manufacturer} ${s.line}`, connection: conn.get(s.connectionId)?.name || '', platforms: s.platforms.map((p) => p.label).join(', '), compat, srcIds };
    });
  }
  function renderTable(el, data) {
    let rows = tableRows(data), sortKey = 'system', dir = 1, q = '';
    if (!rows.length) { el.innerHTML = `<p class="muted">Table is empty: no systems entered yet.</p>`; return; }
    const draw = () => {
      const f = rows.filter((r) => !q || JSON.stringify([r.system, r.connection, r.platforms, r.compat.map((c) => c.text)]).toLowerCase().includes(q));
      f.sort((a, b) => String(a[sortKey]).localeCompare(String(b[sortKey])) * dir);
      const th = (k, label) => `<th scope="col" aria-sort="${sortKey === k ? (dir > 0 ? 'ascending' : 'descending') : 'none'}"><button data-k="${k}">${label}${sortKey === k ? (dir > 0 ? ' ▲' : ' ▼') : ''}</button></th>`;
      $('#tbl', el).innerHTML = `<thead><tr>${th('system', 'System')}${th('connection', 'Connection')}${th('platforms', 'Platforms')}<th scope="col">Compatible with</th><th scope="col">Source</th></tr></thead><tbody>${f.map((r) => `<tr><td>${esc(r.system)}${r.s.productStatus !== 'current' ? ' <span class="badge warn">! Discontinued</span>' : ''}</td><td>${esc(r.connection)}</td><td>${esc(r.platforms)}</td><td>${r.compat.length ? r.compat.map((c) => `${esc(c.text)} ${badge(c.c)}`).join('<br>') : '<span class="muted">None recorded</span>'}</td><td>${sourceLinks(data, r.srcIds)}</td></tr>`).join('')}</tbody>`;
      el.querySelectorAll('th button').forEach((b) => b.addEventListener('click', () => { const k = b.dataset.k; dir = sortKey === k ? -dir : 1; sortKey = k; draw(); }));
    };
    el.innerHTML = `<div class="row no-print"><div><label for="tblq">Filter table</label><input id="tblq" type="search" placeholder="System, connection, platform…"></div></div><div class="table-wrap"><table id="tbl"></table></div>`;
    $('#tblq', el).addEventListener('input', (e) => { q = e.target.value.trim().toLowerCase(); draw(); });
    draw();
  }

  // ---------- pages ----------
  function pageHome(data) {
    const m = $('#main');
    m.innerHTML = `<h1>Implant connection compatibility</h1><p>Digital workflow only: scan bodies, ti-bases, drivers and analogs for printed models.</p>${emptyNotice(data)}
      <h2>Chart</h2><div class="legend" aria-label="Legend">
        <span><svg width="40" height="10"><line x1="0" y1="5" x2="40" y2="5" stroke="var(--ok)" stroke-width="3"/></svg> Confirmed (verified + human-confirmed)</span>
        <span><svg width="40" height="10"><line x1="0" y1="5" x2="40" y2="5" stroke="var(--warn)" stroke-width="3"/></svg> Not yet confirmed</span>
        <span><svg width="40" height="10"><line x1="0" y1="5" x2="40" y2="5" stroke="var(--fg)" stroke-width="3"/></svg> solid = manufacturer-claimed</span>
        <span><svg width="40" height="10"><line x1="0" y1="5" x2="40" y2="5" stroke="var(--fg)" stroke-width="3" stroke-dasharray="8 5"/></svg> dashed = third-party</span>
        <span><svg width="40" height="10"><line x1="0" y1="5" x2="40" y2="5" stroke="var(--fg)" stroke-width="3" stroke-dasharray="2 4"/></svg> dotted = same geometry, not official</span></div>
      <div class="chart-wrap" id="chart"></div><div id="detail" class="panel" aria-live="polite" hidden></div>
      <h2>Table</h2><div id="table"></div>${sourcesSection(data)}`;
    renderChart($('#chart'), data, (sel) => { const d = $('#detail'); d.hidden = false; d.innerHTML = detailHTML(data, sel); d.focus?.(); });
    renderTable($('#table'), data);
  }

  function pageInstruments(data) {
    const m = $('#main');
    let owned = new Set(inv.load());
    const kinds = { driver: 'Drivers', 'scan-body': 'Scan bodies', 'ti-base': 'Ti-bases', analog: 'Analogs (printed models)', other: 'Other' };
    m.innerHTML = `<h1>My instruments</h1><p>Tick what you own. Saved only on this device (browser storage). Never sent anywhere.</p>${data.instruments.length ? '' : emptyNotice(data)}
      <div class="row no-print"><div style="flex:1;min-width:220px"><label for="iq">Search instruments</label><input id="iq" type="search" placeholder="Name, manufacturer, article no."></div><button class="secondary" id="clear" type="button">Clear all</button></div>
      <p id="count" aria-live="polite" class="muted"></p><div id="list"></div>`;
    const draw = (q = '') => {
      const items = data.instruments.filter((i) => !q || `${i.name} ${i.manufacturer} ${i.articleNumber || ''}`.toLowerCase().includes(q));
      let html = '';
      for (const [k, label] of Object.entries(kinds)) {
        const ofKind = items.filter((i) => i.kind === k); if (!ofKind.length) continue;
        html += `<section class="inv-group"><h2>${label}</h2>`;
        for (const manu of [...new Set(ofKind.map((i) => i.manufacturer))].sort()) {
          html += `<h3>${esc(manu)}</h3>` + ofKind.filter((i) => i.manufacturer === manu).map((i) => `<div class="inv-item"><input type="checkbox" id="own-${esc(i.id)}" data-id="${esc(i.id)}" ${owned.has(i.id) ? 'checked' : ''}><label for="own-${esc(i.id)}" style="font-weight:400"><strong>${esc(i.name)}</strong>${i.articleNumber ? ` <span class="muted">· Art. ${esc(i.articleNumber)}</span>` : ''}</label></div>`).join('');
        }
        html += `</section>`;
      }
      $('#list').innerHTML = html || (data.instruments.length ? '<p>No instruments match.</p>' : '');
      $('#count').textContent = `${owned.size} instrument(s) marked as owned.`;
      $('#list').querySelectorAll('input[type=checkbox]').forEach((cb) => cb.addEventListener('change', () => { cb.checked ? owned.add(cb.dataset.id) : owned.delete(cb.dataset.id); inv.save([...owned]); $('#count').textContent = `${owned.size} instrument(s) marked as owned.`; }));
    };
    $('#iq').addEventListener('input', (e) => draw(e.target.value.trim().toLowerCase()));
    $('#clear').addEventListener('click', () => { owned = new Set(); inv.save([]); draw($('#iq').value.trim().toLowerCase()); });
    draw();
  }

  function pageLookup(data) {
    const m = $('#main');
    const owned = new Set(inv.load());
    const manus = [...new Set(data.systems.map((s) => s.manufacturer))].sort();
    m.innerHTML = `<h1>Walk-in implant lookup</h1><p>Pick the patient's implant. You'll see what you own that fits, what might fit but isn't confirmed, and what you'd need.</p>${emptyNotice(data)}
      <div class="panel row no-print">
        <div><label for="lm">Manufacturer</label><select id="lm"><option value="">Choose…</option>${manus.map((x) => `<option>${esc(x)}</option>`).join('')}</select></div>
        <div><label for="ll">Line</label><select id="ll" disabled><option value="">Choose…</option></select></div>
        <div><label for="lp">Platform</label><select id="lp" disabled><option value="">Choose…</option></select></div>
      </div>${(data.meta.notYetCovered || []).length ? `<div class="notice"><strong>Not covered yet:</strong> ${data.meta.notYetCovered.map(esc).join(', ')}. If your patient has one of these, this site has no information. Check with the manufacturer. A missing system does not mean no instruments fit.</div>` : ''}<div id="out" aria-live="polite"></div>`;
    const lm = $('#lm'), ll = $('#ll'), lp = $('#lp');
    lm.addEventListener('change', () => { const list = data.systems.filter((s) => s.manufacturer === lm.value); ll.innerHTML = `<option value="">Choose…</option>` + list.map((s) => `<option value="${esc(s.id)}">${esc(s.line)}</option>`).join(''); ll.disabled = !list.length; lp.innerHTML = '<option value="">Choose…</option>'; lp.disabled = true; $('#out').innerHTML = ''; });
    ll.addEventListener('change', () => { const s = data.systems.find((x) => x.id === ll.value); lp.innerHTML = `<option value="">Choose…</option>` + (s?.platforms || []).map((p) => `<option value="${esc(p.id)}">${esc(p.label)}${typeof p.diameterMm === 'number' ? ` (Ø ${p.diameterMm} mm)` : ''}</option>`).join(''); lp.disabled = !s; $('#out').innerHTML = ''; });
    lp.addEventListener('change', () => { if (lp.value) $('#out').innerHTML = lookupHTML(data, ll.value, lp.value, owned); });
  }

  function lookupHTML(data, sysId, platId, owned) {
    const s = data.systems.find((x) => x.id === sysId), p = s.platforms.find((x) => x.id === platId);
    const fitsHere = (i) => (i.fitsPlatforms || []).find((f) => f.systemId === sysId && f.platformId === platId);
    const ownA = [], maybeB = [], wrongPlat = [];
    for (const i of data.instruments) {
      const f = fitsHere(i);
      if (f && isConfirmed(f.claim)) { if (owned.has(i.id)) ownA.push({ i, f }); }
      else if (f) maybeB.push({ i, f });
      else if (owned.has(i.id) && (i.fitsConnectionIds || []).includes(s.connectionId)) wrongPlat.push(i);
    }
    const card = (i, f, st) => `<div class="result ${st.cls}"><div><strong>${esc(i.name)}</strong> <span class="muted">· ${esc(i.manufacturer)}${i.articleNumber ? ' · Art. ' + esc(i.articleNumber) : ''} · ${esc(i.kind)}</span>${owned.has(i.id) ? ' <span class="badge ok" style="border-style:solid"><span aria-hidden="true">■</span> You own this</span>' : ''}</div><div>${badge(null, st)}</div>${evidenceBlock(data, f.claim)}${reportLink(`${i.name} on ${s.manufacturer} ${s.line} ${p.label}`)}</div>`;
    const kinds = ['driver', 'scan-body', 'ti-base', 'analog'];
    const need = kinds.filter((k) => !ownA.some((x) => x.i.kind === k)).map((k) => {
      const opts = data.instruments.filter((i) => i.kind === k && isConfirmed(fitsHere(i)?.claim));
      return `<div class="result none"><strong>${esc(k)}</strong>: ${opts.length ? 'confirmed options you don\'t own: ' + opts.map((i) => `${esc(i.name)}${i.articleNumber ? ' (Art. ' + esc(i.articleNumber) + ')' : ''}`).join('; ') : 'no confirmed option in this reference yet. Check with the manufacturer.'}</div>`;
    }).join('');
    return `<h2>${esc(s.manufacturer)} ${esc(s.line)}, platform ${esc(p.label)}</h2>${p.claim && !isConfirmed(p.claim) ? `<p>${badge(p.claim)} Platform data itself is not yet confirmed.</p>` : ''}
      <h3>(a) You own, confirmed fit</h3>${ownA.length ? ownA.map((x) => card(x.i, x.f, statusOf(x.f.claim))).join('') : '<p class="muted">None.</p>'}
      <h3>(b) Possible, but not confirmed or third-party (don't treat as a match yet)</h3>${maybeB.length ? maybeB.map((x) => card(x.i, x.f, statusOf(x.f.claim))).join('') : '<p class="muted">None recorded.</p>'}
      ${wrongPlat.length ? `<h4>Owned, but fits the connection and not this platform: NOT a match</h4>` + wrongPlat.map((i) => `<div class="result bad"><strong>${esc(i.name)}</strong> ${badge(null, { cls: 'bad', icon: '✖', label: 'Wrong platform, not a match' })}</div>`).join('') : ''}
      <h3>(c) What you'd still need</h3>${need}`;
  }

  function pagePrint(data) {
    const m = $('#main');
    m.innerHTML = `<h1>ImplantMatch: printable chart and table</h1><p class="muted">Printed ${new Date().toISOString().slice(0, 10)}. Data last updated ${esc(data.meta.lastUpdated)}.</p><p class="no-print"><button type="button" onclick="window.print()">Print / save as PDF</button></p>${emptyNotice(data)}<div class="chart-wrap" id="chart"></div><h2>Table</h2><div id="table"></div>${sourcesSection(data)}`;
    renderChart($('#chart'), data, () => {});
    renderTable($('#table'), data);
  }

  function allClaims(data) {
    const out = [];
    for (const s of data.systems) { for (const p of s.platforms) out.push({ where: `platform ${s.id}/${p.id}`, path: `systems[id=${s.id}].platforms[id=${p.id}].claim`, c: p.claim }); (s.claims || []).forEach((c, i) => out.push({ where: `system ${s.id} claim ${i}`, path: `systems[id=${s.id}].claims[${i}]`, c })); }
    for (const i of data.instruments) (i.fitsPlatforms || []).forEach((f, k) => out.push({ where: `${i.id} on ${f.systemId}/${f.platformId}`, path: `instruments[id=${i.id}].fitsPlatforms[${k}].claim`, c: f.claim }));
    for (const l of data.links) out.push({ where: `link ${l.id}`, path: `links[id=${l.id}].claim`, c: l.claim });
    return out;
  }
  function pageAdmin(data) {
    const m = $('#main');
    const claims = allClaims(data), gaps = claims.filter((x) => x.c?.needsInput);
    const template = (x) => JSON.stringify({ ...x.c, sources: x.c.sources?.length ? x.c.sources : ['FILL_ME'], evidence: { quote: x.c.evidence?.quote || 'FILL_ME', location: x.c.evidence?.location || 'FILL_ME' }, needsInput: false, confidence: 'single-source-needs-review' }, null, 2);
    m.innerHTML = `<h1>Admin: gaps and review (dev only)</h1><p>Not linked from public navigation. Nothing here writes to the data file: copy the JSON into <code>data/compat.json</code>, then run <code>npm run validate</code>.</p>
      <h2>Needs input (${gaps.length})</h2>${gaps.length ? gaps.map((x) => `<details><summary>${esc(x.where)}</summary><p class="muted">${esc(x.path)}</p><pre>${esc(template(x))}</pre></details>`).join('') : '<p class="muted">None.</p>'}
      <h2>Evidence review (${claims.length} claims)</h2><p>Tick a claim once you've checked its quote against the source. Your ticks are saved in this browser only. "Generate patch" outputs the humanConfirmed fields for ticked claims.</p>
      <div class="row"><div><label for="who">Confirmed by</label><input id="who" type="text" value="Max"></div><button id="gen" type="button">Generate patch</button></div>
      <div id="rev"></div><pre id="patch" hidden></pre>`;
    const KEY = 'implantmatch.review.v1'; let ticks = {}; try { ticks = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch {}
    $('#rev').innerHTML = claims.map((x, n) => `<div class="result ${statusOf(x.c).cls}"><label style="font-weight:400"><input type="checkbox" data-n="${n}" ${ticks[x.path] ? 'checked' : ''}> <strong>${esc(x.where)}</strong></label> ${badge(x.c)}${evidenceBlock(data, x.c)}</div>`).join('') || '<p class="muted">No claims yet.</p>';
    $('#rev').querySelectorAll('input').forEach((cb) => cb.addEventListener('change', () => { ticks[claims[cb.dataset.n].path] = cb.checked; try { localStorage.setItem(KEY, JSON.stringify(ticks)); } catch {} }));
    $('#gen').addEventListener('click', () => {
      const today = new Date().toISOString().slice(0, 10), who = $('#who').value.trim() || 'FILL_ME';
      const patch = claims.filter((x) => ticks[x.path]).map((x) => ({ path: x.path, set: { humanConfirmed: true, confirmedBy: who, confirmedDate: today, ...(x.c.confidence === 'single-source-needs-review' && x.c.relationship === 'manufacturer-claimed' ? { confidence: 'verified' } : {}) } }));
      const pre = $('#patch'); pre.hidden = false; pre.textContent = JSON.stringify(patch, null, 2);
    });
  }

  // ---------- boot ----------
  async function boot() {
    let data;
    try {
      const r = await fetch(`${ROOT}/data/compat.json`, { cache: 'no-cache' });
      data = await r.json();
    } catch (e) {
      chrome(null);
      $('#main').innerHTML = `<div class="notice"><strong>Could not load data/compat.json.</strong> ${esc(e.message)}</div>`;
      return;
    }
    for (const k of ['connections', 'systems', 'instruments', 'links', 'sources']) data[k] = data[k] || [];
    chrome(data);
    ({ home: pageHome, instruments: pageInstruments, lookup: pageLookup, print: pagePrint, admin: pageAdmin }[PAGE] || pageHome)(data);
  }
  boot();
  window.ImplantMatch = { connSVG, statusOf, isConfirmed };
})();
