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
    const pages = [['index.html', 'Find parts', 'home'], ['connections.html', 'How connections work', 'connections'], ['lookup.html', 'Walk-in lookup', 'lookup'], ['instruments.html', 'My instruments', 'instruments'], ['print/index.html', 'Print', 'print']];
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

  // ---------- parts card (the main view): implant -> platform -> what to order ----------
  const KINDS = [['scan-body', 'Scan body'], ['ti-base', 'Ti-base'], ['analog', 'Analog (printed model)'], ['driver', 'Driver']];
  function partsFor(data, sysId, platId) {
    const out = {};
    for (const [k] of KINDS) out[k] = [];
    for (const i of data.instruments) {
      const f = (i.fitsPlatforms || []).find((x) => x.systemId === sysId && x.platformId === platId);
      if (f && out[i.kind] && !f.claim?.humanRejected && !f.claim?.auditFailed) out[i.kind].push({ i, f }); // parts Max rejected or that failed the independent audit are not shown
    }
    const sys = data.systems.find((x) => x.id === sysId);
    const own = new Set(inv.load());
    for (const k in out) out[k].sort((a, b) => (own.has(b.i.id) - own.has(a.i.id)) || (a.i.manufacturer === sys.manufacturer ? 0 : 1) - (b.i.manufacturer === sys.manufacturer ? 0 : 1) || a.i.name.localeCompare(b.i.name));
    return out;
  }
  function partHTML(data, sys, { i, f, only }) {
    const c = f.claim, st = statusOf(c);
    const arts = i.articleNumbers?.length ? i.articleNumbers : (i.articleNumber ? [i.articleNumber] : []);
    const shown = arts.slice(0, 3).map((a) => `<code class="art">${esc(a)}</code>`).join(' ');
    const more = arts.length > 3 ? ` <span class="muted">+${arts.length - 3} more</span>` : '';
    const third = (i.manufacturer !== sys.manufacturer ? `<span class="tag">${esc(i.manufacturer)}</span> ` : '') + (c?.relationship === 'third-party' ? '<span class="tag warnTag" title="Only the part maker says this fits; the implant maker does not.">Third-party only</span> ' : '');
    const flag = isConfirmed(c) ? '<span class="dot ok" title="Confirmed">✔</span>' : '';
    const owned = new Set(inv.load()).has(i.id) ? '<span class="tag own">You own this</span> ' : '';
    const fits = i.fitsPlatforms || [];
    const nSys = new Set(fits.map((x) => x.systemId)).size;
    const reach = fits.length > 1 ? `<span class="reach">Fits ${fits.length} platforms${nSys > 1 ? ` on ${nSys} implant lines` : ''}</span>` : '';
    const reachList = fits.length > 1 ? `<p><strong>One part, ${fits.length} platforms:</strong> ${[...new Set(fits.map((x) => { const ss = data.systems.find((y) => y.id === x.systemId); return `${ss?.line} ${ss?.platforms.find((pp) => pp.id === x.platformId)?.label.replace(/ \(.*\)$/, '')}`; }))].map(esc).join(', ')}</p>` : '';
    return `<details class="part ${st.cls}"><summary>${flag}${shown}${more}<span class="pname">${owned}${third}${esc(i.name)}</span>${only ? `<span class="only">Listed only for ${esc(only)}</span>` : ''}${reach}</summary>
      ${reachList}${arts.length > 3 ? `<p class="arts">${arts.map((a) => `<code class="art">${esc(a)}</code>`).join(' ')}</p>` : ''}${i.note ? `<p class="muted">${esc(i.note)}</p>` : ''}${evidenceBlock(data, c)}${reportLink(`${i.name} on ${sys.manufacturer} ${sys.line}`)}</details>`;
  }
  const platKey = (label) => label.replace(/ \(.*\)$/, '').trim();
  function connCardHTML(data, conn) {
    const systems = data.systems.filter((s) => s.connectionId === conn.id);
    const mf = [...new Set(systems.map((s) => s.manufacturer))].join(' / ');
    const keys = [...new Set(systems.flatMap((s) => s.platforms.map((p) => platKey(p.label))))];
    const own = new Set(inv.load());
    const plats = keys.map((key) => {
      const members = systems.flatMap((s) => s.platforms.filter((p) => platKey(p.label) === key).map((p) => ({ s, p })));
      const diam = [...new Set(members.flatMap(({ p }) => (p.implantDiametersMm || []).filter((x) => x !== 'FILL_ME')))];
      const cols = KINDS.map(([k, label]) => {
        const byInst = new Map();
        for (const { s, p } of members) for (const x of partsFor(data, s.id, p.id)[k]) { if (!byInst.has(x.i.id)) byInst.set(x.i.id, { ...x, lines: [] }); byInst.get(x.i.id).lines.push(s.line); }
        const list = [...byInst.values()].map((x) => ({ ...x, only: members.length > 1 && x.lines.length < members.length ? x.lines.join(', ') : '' }));
        list.sort((a, b) => (own.has(b.i.id) - own.has(a.i.id)) || (!!a.only - !!b.only) || (systems[0].manufacturer === a.i.manufacturer ? 0 : 1) - (systems[0].manufacturer === b.i.manufacturer ? 0 : 1) || a.i.name.localeCompare(b.i.name));
        const pseudo = { id: null, manufacturer: systems[0].manufacturer, line: `${conn.name} ${key}` };
        return `<div class="kind k-${k}"><h4>${label}</h4>${list.length ? list.map((x) => partHTML(data, pseudo, x)).join('') : '<p class="muted empty">Not listed yet</p>'}</div>`;
      }).join('');
      const lines = systems.length > 1 ? `<span class="muted diam">${members.length === 1 ? `${esc(members[0].s.line)} only` : members.map(({ s }) => esc(s.line)).join(', ')}</span>` : '';
      return `<section class="plat"><h3>${esc(key)}${diam.length ? ` <span class="muted diam">implant Ø ${diam.map(esc).join(', ')} mm</span>` : ''}${lines ? `<br>${lines}` : ''}</h3><div class="kinds">${cols}</div></section>`;
    }).join('');
    return `<article class="syscard" style="--tc:var(--t-${esc(conn.type)})" id="card-${esc(conn.id)}"><header class="syshead"><span class="ticon">${connSVG(conn.type, 56)}</span><div><h2>${esc(mf)}: ${esc(conn.name)}</h2><p class="muted"><a href="${ROOT}/connections.html#${esc(conn.id)}">What the manufacturer says about this connection</a></p></div></header>
      <p class="lines"><strong>Implant lines with this connection:</strong> ${systems.map((s) => `${esc(s.line)}${s.productStatus !== 'current' ? ' <span class="muted">(older)</span>' : ''}`).join(', ')}</p>${plats}</article>`;
  }
  const unconfirmedNote = (data) => {
    const all = data.instruments.flatMap((i) => i.fitsPlatforms || []);
    const n = all.filter((f) => isConfirmed(f.claim)).length;
    return n === all.length ? '' : `<div class="notice slim"><strong>${n === 0 ? 'Nothing here is confirmed yet.' : `${n} of ${all.length} part fits are confirmed (✔).`}</strong> Parts come from manufacturer catalogs; always check the article number before ordering. Tap a part to see the catalog quote and page.</div>`;
  };

  // ---------- pages ----------
  const TYPE_NAMES = { 'external-hex': 'External hex', 'internal-hex': 'Internal hex', 'conical-hex': 'Conical with internal hex', 'conical-torx': 'Conical with star (Torx-style)', 'trioval-conical': 'Conical with trioval', 'tri-channel': 'Tri-channel', conical: 'Conical', octagon: 'Internal octagon' };
  const typeName = (t) => TYPE_NAMES[t] || t;
  function typeGroups(data) {
    const order = Object.keys(TYPE_NAMES);
    const types = [...new Set(data.connections.filter((c) => data.systems.some((s) => s.connectionId === c.id)).map((c) => c.type))];
    types.sort((x, y) => (order.indexOf(x) + 1 || 99) - (order.indexOf(y) + 1 || 99));
    return types.map((t) => ({ type: t, conns: data.connections.filter((c) => c.type === t && data.systems.some((s) => s.connectionId === c.id)) }));
  }
  function typeIntroHTML(data, g) {
    const [what, why] = CONN_EXPLAIN[g.type] || ['', ''];
    const brands = [...new Set(g.conns.flatMap((c) => data.systems.filter((s) => s.connectionId === c.id).map((s) => s.manufacturer)))];
    const crossLinks = data.links.filter((l) => g.conns.some((c) => data.systems.find((s) => s.id === l.from)?.connectionId === c.id));
    const cross = brands.length > 1
      ? `<div class="notice slim"><strong>${brands.length} brands use this type of connection: ${brands.map(esc).join(', ')}.</strong> ${crossLinks.length ? `${crossLinks.length} cross-brand match(es) are documented below.` : 'No manufacturer document in this reference says their parts are interchangeable yet, so each brand\'s parts are listed separately. Same type does not mean same size.'}</div>`
      : `<p class="muted">Only ${esc(brands[0])} in this reference so far. As more brands are added, they will appear here.</p>`;
    return `<header class="typehead" style="--tc:var(--t-${esc(g.type)})"><span class="ticon">${connSVG(g.type, 64)}</span><div><h2>${esc(typeName(g.type))}</h2>${what ? `<p>${esc(what)}</p>` : ''}${why ? `<p class="muted">${esc(why)}</p>` : ''}</div></header>${cross}`;
  }
  function pageHome(data) {
    const m = $('#main');
    const groups = typeGroups(data);
    m.innerHTML = `<h1>Find the parts for an implant</h1><p class="lead">Implants are grouped by the type of connection. Pick a type to see every implant that uses it, from any brand, with the scan body, ti-base, analog and driver for each platform.</p>
      <div class="picker no-print"><label for="q">Implant or article number</label><input id="q" type="search" placeholder="e.g. NobelActive, BLX, Certain, 036.3230" autocomplete="off"></div>
      <div id="pick"></div><div id="card" aria-live="polite"></div>`;
    const pick = $('#pick'), card = $('#card');
    const showList = (q) => {
      const hit = (s) => !q || `${s.manufacturer} ${s.line} ${s.platforms.map((p) => p.label).join(' ')}`.toLowerCase().includes(q)
        || data.instruments.some((i) => (i.fitsPlatforms || []).some((f) => f.systemId === s.id) && (i.articleNumbers || []).some((a) => a.toLowerCase().includes(q)));
      const html = groups.map((g) => {
        const all = data.systems.filter((s) => g.conns.some((c) => c.id === s.connectionId)), list = all.filter(hit);
        if (!list.length && !(q && typeName(g.type).toLowerCase().includes(q))) return '';
        const shown = list.length ? list : all;
        const brands = [...new Set(shown.map((s) => s.manufacturer))];
        return `<a class="conntile" style="--tc:var(--t-${esc(g.type)})" href="#type-${esc(g.type)}"><span class="ticon">${connSVG(g.type, 48)}</span><span><strong class="tt">${esc(typeName(g.type))}</strong><br>${brands.map((b) => `<span class="tl"><span class="muted">${esc(b)}:</span> ${shown.filter((s) => s.manufacturer === b).map((s) => esc(s.line)).join(' · ')}</span>`).join('<br>')}</span></a>`;
      }).join('');
      pick.innerHTML = html ? `<div class="conntiles">${html}</div>` : '<p>No implant matches. This site does not cover it yet; check with the manufacturer.</p>';
    };
    const route = () => {
      const id = decodeURIComponent(location.hash.slice(1));
      const sysConn = data.systems.find((s) => s.id === id)?.connectionId;
      const conn = data.connections.find((x) => x.id === id || x.id === sysConn);
      const type = id.startsWith('type-') ? id.slice(5) : conn?.type;
      const g = groups.find((x) => x.type === type);
      if (g) {
        pick.hidden = true; $('.picker').hidden = true;
        const conns = conn ? [conn, ...g.conns.filter((c) => c.id !== conn.id)] : g.conns;
        card.innerHTML = `<p class="no-print"><a href="#">← All connection types</a></p>${typeIntroHTML(data, g)}${unconfirmedNote(data)}${conns.map((c) => connCardHTML(data, c)).join('')}`;
        window.scrollTo(0, 0);
      } else { pick.hidden = false; $('.picker').hidden = false; card.innerHTML = ''; showList($('#q').value.trim().toLowerCase()); }
    };
    $('#q').addEventListener('input', (e) => showList(e.target.value.trim().toLowerCase()));
    window.addEventListener('hashchange', route);
    route();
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
    m.innerHTML = `<h1>ImplantMatch parts cards</h1><p class="muted">Printed ${new Date().toISOString().slice(0, 10)}. Data last updated ${esc(data.meta.lastUpdated)}.</p><p class="no-print"><button type="button" onclick="window.print()">Print / save as PDF</button></p>${unconfirmedNote(data)}${typeGroups(data).map((g) => `<section class="typesec">${typeIntroHTML(data, g)}${g.conns.map((c) => connCardHTML(data, c)).join('')}</section>`).join('')}${sourcesSection(data)}`;
    m.querySelectorAll('details.part').forEach((d) => { d.open = false; });
  }


  // ---------- connections explainer ----------
  // Plain-language descriptions of each generic connection type. General explanation, not a compatibility claim:
  // the brand-specific facts underneath each one come from the cited source quote.
  const CONN_EXPLAIN = {
    'external-hex': ['A short hexagon sticks up from the top of the implant. The abutment or scan body slips over it, and the six flat sides stop it from turning.', 'The hex size, its height and the platform diameter all have to match. A part made for a 4.1 mm platform will not seat on a 3.4 mm one even though both are external hex.'],
    'internal-hex': ['A hexagon-shaped recess sits inside the implant. The part has a matching hex that drops into it, which stops rotation.', 'Internal hexes differ in size, depth and in whether there is a second (12-point) hex, so a part only fits implants whose recess matches exactly.'],
    'conical': ['The inside of the implant is a cone. The part has a matching taper that wedges in, which gives a tight seal.', 'The cone angle and the anti-rotation feature below it have to match.'],
    'conical-hex': ['A cone at the top for the seal, with a hexagon below it that stops rotation.', 'Parts made for one cone and hex size fit every implant line that shares that exact connection, which is why one part can cover several lines.'],
    'conical-torx': ['A cone for the seal, with a star-shaped (Torx-style) feature that stops rotation.', 'Parts must match the platform (for example RB vs WB) as well as the connection.'],
    'trioval-conical': ['A cone with a rounded three-lobed (trioval) shape that stops rotation.', 'This is a different shape from a hex or star, so parts for other connections cannot fit.'],
    'tri-channel': ['Three channels (slots) inside the implant. Three lobes on the part drop into them to stop rotation.', 'Channel spacing and platform size have to match.'],
  };
  function pageConnections(data) {
    const m = $('#main');
    const cards = data.connections.map((c) => {
      const systems = data.systems.filter((s) => s.connectionId === c.id);
      if (!systems.length) return '';
      const [what, why] = CONN_EXPLAIN[c.type] || ['The source does not describe the shape in detail.', ''];
      const shared = data.instruments.filter((i) => new Set((i.fitsPlatforms || []).map((f) => f.systemId).filter((id) => systems.some((s) => s.id === id))).size > 1);
      const ev = c.claim ? [c.claim.evidence, ...(c.claim.additionalEvidence || [])].filter((e) => e?.quote) : [];
      return `<section class="conncard" style="--tc:var(--t-${esc(c.type)})" id="${esc(c.id)}"><div class="connhead"><span class="ticon">${connSVG(c.type, 72)}</span><div><h2>${esc(c.name)}</h2><p class="muted">Used by: ${systems.map((s) => `${esc(s.line)}`).join(', ')}. <a href="${ROOT}/index.html#${esc(c.id)}">See the parts</a></p></div></div>
        <p><strong>What it is.</strong> ${esc(what)}</p>${why ? `<p><strong>What has to match.</strong> ${esc(why)}</p>` : ''}
        ${systems.length > 1 ? `<p><strong>Shared parts.</strong> ${shared.length ? `${shared.length} part(s) in this reference fit more than one of these lines, because they share this connection.` : 'No part in this reference is listed for more than one of these lines yet.'}</p>` : ''}
        ${ev.length ? `<details><summary>What the manufacturer documents say</summary>${ev.map((e) => `<blockquote>“${esc(e.quote)}” <span class="muted">(${esc(e.location || '')})</span></blockquote>`).join('')}<div>Sources: ${sourceLinks(data, c.claim.sources)}</div></details>` : ''}</section>`;
    }).join('');
    m.innerHTML = `<h1>How implant connections work</h1>
      <p class="lead">Why a part fits one implant and not another.</p>
      <div class="panel"><h2 style="margin-top:0">A part fits only when three things match</h2><ol>
        <li><strong>The connection</strong>: the shape where the part meets the implant (hex, cone, star, channels). It seats the part and stops it from turning.</li>
        <li><strong>The platform size</strong>: the same connection usually comes in several sizes (for example NP, RP, WP). A part for one size will not seat on another.</li>
        <li><strong>The screw</strong>: the screw thread inside the implant and the driver tip that turns it.</li></ol>
        <p><strong>Engaging or non-engaging?</strong> Engaging parts lock into the anti-rotation shape, which a single crown needs. Non-engaging parts skip it, so several implants can be joined in a bridge.</p>
        <p><strong>Looks the same is not the same.</strong> Two brands can use a similar-looking connection with small differences in size or angle. On this site a cross-brand match is only listed when a manufacturer document says so.</p></div>
      ${cards}<p class="muted">The drawings are simplified schematics to show the idea, not to scale.</p>`;
  }

  // ---------- claims list (keys match scripts/audit-prepare.mjs and data/confirmations.json) ----------
  function allClaims(data) {
    const out = [], sysById = new Map(data.systems.map((s) => [s.id, s]));
    const kindLabel = { 'scan-body': 'Scan body', 'ti-base': 'Ti-base', analog: 'Analog', driver: 'Driver', other: 'Other part' };
    for (const c of data.connections) if (c.claim) out.push({ key: `conn:${c.id}`, group: 'Connections', kind: 'Connection', asserts: `${c.name}: the connection shape is described correctly (filed as "${c.type}"). Used by: ${data.systems.filter((s) => s.connectionId === c.id).map((s) => `${s.manufacturer} ${s.line}`).join('; ') || 'no line yet'}`, c: c.claim });
    for (const s of data.systems) {
      const g = `${s.manufacturer} ${s.line}`;
      (s.claims || []).forEach((c, i) => out.push({ key: `sys:${s.id}:${i}`, group: g, sysId: s.id, kind: 'System', asserts: `${g}: ${s.productStatus === 'current' ? 'current line' : 'older line, still restored'}`, c }));
      for (const p of s.platforms) out.push({ key: `plat:${s.id}/${p.id}`, group: g, sysId: s.id, kind: 'Platform', asserts: `${g} has platform ${p.label}${(p.implantDiametersMm || []).filter((x) => x !== 'FILL_ME').length ? ` (implant Ø ${p.implantDiametersMm.filter((x) => x !== 'FILL_ME').join(', ')} mm)` : ''}`, c: p.claim });
    }
    for (const i of data.instruments) for (const f of i.fitsPlatforms || []) {
      const s = sysById.get(f.systemId), p = s?.platforms.find((x) => x.id === f.platformId);
      const arts = (i.articleNumbers || []).join(', ');
      out.push({ key: `fit:${i.id}@${f.platformId}`, group: `${s?.manufacturer} ${s?.line}`, sysId: f.systemId, kind: kindLabel[i.kind] || i.kind, asserts: `${i.name}${arts ? ` (art. ${arts})` : ''} fits the ${p?.label || f.platformId} platform of ${s?.line}`, maker: i.manufacturer, c: f.claim });
    }
    return out.filter((x) => x.c);
  }
  function srcLink(data, c) {
    const s = data.sources.find((x) => x.id === c.sources?.[0]);
    if (!s) return '';
    const pg = ((c.evidence?.location || '').match(/p(?:age|\.)?\s*(\d+)/i) || [])[1];
    return s.url ? `<a href="${esc(s.url)}${pg && /\.pdf($|\?)/i.test(s.url) ? '#page=' + pg : ''}" target="_blank" rel="noopener noreferrer">Open source${pg ? `, p. ${pg}` : ''}</a> <span class="muted">${esc(s.title)}</span>` : `<span class="muted">${esc(s.title)} (file provided by you)</span>`;
  }
  function pageAdmin(data) {
    const m = $('#main');
    const claims = allClaims(data);
    const KEY = 'implantmatch.review.v2';
    let dec = {}; try { dec = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch { /* memory only */ }
    const save = () => { try { localStorage.setItem(KEY, JSON.stringify(dec)); } catch { /* memory only */ } draw(); };
    const already = (x) => x.c.humanConfirmed ? 'confirmed' : x.c.humanRejected ? 'rejected' : null;
    const state = (x) => dec[x.key]?.decision || already(x);
    const groups = [...new Set(claims.map((x) => x.group))];
    const kinds = [...new Set(claims.map((x) => x.kind))];
    // Spot check (Max 2026-11-29): a fixed random sample of 40 audited catalog claims, spread across brands.
    // If all 40 hold, one button confirms the whole pool; each bulk entry records that it came from the spot check.
    const sysMaker = new Map(data.systems.map((s) => [s.id, s.manufacturer]));
    const pool = claims.filter((x) => x.c.relationship !== 'third-party' && !(x.maker && x.maker !== sysMaker.get(x.sysId)) && (x.c.meetsVerifiedBar === true || x.c.humanRejected) && !x.c.auditFailed && x.c.evidence?.quote);
    const SPOT_N = 40;
    // Stable sample: items already answered stay in it (they were drawn at random earlier); the rest is filled by a
    // per-key hash order, round-robin across brands, so adding or removing other claims never reshuffles it.
    const sample = (() => {
      const hash = (s) => { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; };
      const out = pool.filter((x) => already(x) || dec[x.key]).slice(0, SPOT_N), have = new Set(out.map((x) => x.key));
      const byMaker = new Map();
      for (const x of pool) { if (have.has(x.key)) continue; const mk = x.group.split(' ')[0]; if (!byMaker.has(mk)) byMaker.set(mk, []); byMaker.get(mk).push(x); }
      const lists = [...byMaker.values()].map((l) => l.slice().sort((a, b) => hash(a.key) - hash(b.key)));
      for (let r = 0; out.length < SPOT_N && lists.some((l) => l.length > r); r++) for (const l of lists) if (l[r] && out.length < SPOT_N) out.push(l[r]);
      return out;
    })();
    const sampleKeys = new Set(sample.map((x) => x.key));
    m.innerHTML = `<h1>Confirm parts</h1>
      <p class="lead">For each item, open the source, check the quote says exactly this (right part, right platform), then tap <strong>Confirm</strong> or <strong>Reject</strong>. Your answers save on this device as you go.</p>
      <div class="panel adm-howto"><strong>When you're done (or want to stop):</strong> tap <em>Download my answers</em> at the bottom and attach that file in our thread. I'll apply it to the site. Nothing changes on the public site until then. To continue on another device, load that file here: <label class="adm-load">Load answers<input id="ld" type="file" accept=".json,application/json" hidden></label></div>
      <div class="adm-filters no-print">
        <div><label for="fg">Implant</label><select id="fg"><option value="">All (${claims.length})</option>${groups.map((g) => `<option>${esc(g)}</option>`).join('')}</select></div>
        <div><label for="fk">Type</label><select id="fk"><option value="">All types</option>${kinds.map((k) => `<option>${esc(k)}</option>`).join('')}</select></div>
        <div><label for="fs">Show</label><select id="fs"><option value="spot">Spot check (40)</option><option value="todo">Still to check</option><option value="confirmed">Confirmed</option><option value="rejected">Rejected</option><option value="">Everything</option></select></div>
      </div>
      <div id="spot" class="panel"></div>
      <p id="prog" class="adm-prog" aria-live="polite"></p>
      <div id="rev"></div>
      <div class="adm-bar"><button id="dl" type="button">Download my answers</button><button id="cp" type="button" class="secondary">Copy</button><span id="msg" class="muted" aria-live="polite"></span></div>`;
    let limit = 30;
    const draw = () => {
      const g = $('#fg').value, k = $('#fk').value, sh = $('#fs').value;
      const list = sh === 'spot' ? sample : claims.filter((x) => (!g || x.group === g) && (!k || x.kind === k) && (sh === '' || (sh === 'todo' ? !state(x) : state(x) === sh)));
      const done = claims.filter(state).length, conf = claims.filter((x) => state(x) === 'confirmed').length, rej = claims.filter((x) => state(x) === 'rejected').length;
      $('#prog').innerHTML = `<strong>${done} of ${claims.length} checked</strong> · ${conf} confirmed · ${rej} rejected<span class="adm-meter"><span style="width:${(100 * done / claims.length).toFixed(1)}%"></span></span>`;
      const sDone = sample.filter(state).length, sRej = sample.filter((x) => state(x) === 'rejected').length;
      const bulkLeft = pool.filter((x) => !state(x)).length;
      $('#spot').innerHTML = sh !== 'spot' ? `<a href="#" id="tospot">Back to the spot check</a>` : `<h2 style="margin-top:0">Spot check: ${sDone} of ${sample.length} done</h2>
        <p>These ${sample.length} were picked at random from the ${pool.length} catalog claims that passed the independent audit, a few from each brand. Check each one like any other item; if you can't tell, tap <em>Not sure</em> and I'll look at it. If all of them hold up, the button below confirms the rest of those ${pool.length} in one go. Third-party parts and items marked below your verified bar are not included; you can review those under <em>Still to check</em> whenever you like.</p>
        ${sRej ? `<p class="notice"><strong>You rejected ${sRej} of the sample.</strong> Download your answers and send them to me first: I'll find out what went wrong before anything is bulk-confirmed.</p>` : ''}
        <button type="button" id="bulk" ${sDone < sample.length || sRej || !bulkLeft ? 'disabled' : ''}>Confirm the other ${bulkLeft} audited catalog claims</button>
        ${!bulkLeft ? '<p class="muted">Done. Now tap <em>Download my answers</em> and attach the file in our thread.</p>' : sDone < sample.length ? `<p class="muted">Finish the ${sample.length - sDone} left in the sample to unlock this.</p>` : ''}`;
      const tospot = $('#tospot'); if (tospot) tospot.addEventListener('click', (e) => { e.preventDefault(); $('#fs').value = 'spot'; limit = 30; draw(); });
      const bulk = $('#bulk'); if (bulk) bulk.addEventListener('click', () => {
        const day = new Date().toISOString().slice(0, 10);
        for (const x of pool) if (!state(x)) dec[x.key] = { decision: 'confirmed', date: day, quote: x.c.evidence?.quote || null, via: `bulk after spot check of ${sample.length}` };
        save(); say(`Confirmed ${bulkLeft}. Now tap Download my answers and attach the file in our thread.`);
      });
      $('#rev').innerHTML = list.slice(0, sh === 'spot' ? sample.length : limit).map((x) => {
        const st = state(x), d = dec[x.key] || {};
        const flags = [x.c.relationship === 'third-party' ? '<span class="tag">Third-party part</span>' : '', x.c.meetsVerifiedBar === false ? '<span class="tag warnTag">Below your verified bar</span>' : '', x.c.auditFailed ? '<span class="tag warnTag">Failed audit</span>' : ''].join(' ');
        return `<article class="adm-card ${st || ''}" data-key="${esc(x.key)}">
          <p class="muted adm-meta">${esc(x.group)} · ${esc(x.kind)} ${flags}</p>
          <p class="adm-claim">${esc(x.asserts)}</p>
          ${x.c.evidence?.quote ? `<blockquote>“${esc(x.c.evidence.quote)}” <span class="muted">(${esc(x.c.evidence.location)})</span></blockquote>` : '<p class="muted">No quote.</p>'}
          <p class="adm-src">${srcLink(data, x.c)}</p>
          ${x.c.note ? `<p class="muted adm-note">Note: ${esc(x.c.note)}</p>` : ''}
          <div class="adm-actions"><button type="button" data-d="confirmed" class="${st === 'confirmed' ? '' : 'secondary'}">✓ Confirm</button><button type="button" data-d="rejected" class="${st === 'rejected' ? 'bad' : 'secondary'}">✗ Reject</button><button type="button" data-d="unsure" class="${st === 'unsure' ? '' : 'secondary'}">? Not sure</button>${dec[x.key] ? '<button type="button" data-d="undo" class="secondary">Undo</button>' : ''}</div>
          ${st === 'rejected' || d.note ? `<label class="adm-notelabel">Why? (optional)<input type="text" data-note value="${esc(d.note || '')}" placeholder="e.g. wrong platform"></label>` : ''}
        </article>`;
      }).join('') + (sh !== 'spot' && list.length > limit ? `<button type="button" id="more" class="secondary adm-more">Show more (${list.length - limit} left)</button>` : '') || '<p class="muted">Nothing here. Change the filters above.</p>';
      $('#rev').querySelectorAll('.adm-card').forEach((card) => {
        const key = card.dataset.key;
        card.querySelectorAll('[data-d]').forEach((b) => b.addEventListener('click', () => {
          if (b.dataset.d === 'undo') delete dec[key];
          else dec[key] = { ...(dec[key] || {}), decision: b.dataset.d, date: new Date().toISOString().slice(0, 10), quote: claims.find((x) => x.key === key).c.evidence?.quote || null };
          save();
        }));
        const n = card.querySelector('[data-note]');
        if (n) n.addEventListener('change', () => { if (!dec[key]) return; dec[key].note = n.value.trim(); save(); });
      });
      const more = $('#more'); if (more) more.addEventListener('click', () => { limit += 30; draw(); });
    };
    ['#fg', '#fk', '#fs'].forEach((s) => $(s).addEventListener('change', () => { limit = 30; draw(); }));
    const exportJson = () => JSON.stringify({ format: 'implantmatch-confirmations-v1', exported: new Date().toISOString(), by: 'Max', confirmations: Object.entries(dec).map(([key, v]) => ({ key, ...v })) }, null, 1);
    const say = (t) => { $('#msg').textContent = t; };
    $('#dl').addEventListener('click', () => {
      const a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob([exportJson()], { type: 'application/json' }));
      a.download = `implantmatch-answers-${new Date().toISOString().slice(0, 10)}.json`;
      document.body.appendChild(a); a.click(); a.remove();
      say(`Saved ${Object.keys(dec).length} answers. Attach the file in our thread.`);
    });
    $('#cp').addEventListener('click', async () => { try { await navigator.clipboard.writeText(exportJson()); say('Copied. Paste it in our thread.'); } catch { say('Copy is blocked here. Use Download instead.'); } });
    $('#ld').addEventListener('change', async (e) => {
      try { const j = JSON.parse(await e.target.files[0].text()); for (const x of j.confirmations || []) { const { key, ...v } = x; dec[key] = v; } save(); say(`Loaded ${(j.confirmations || []).length} answers.`); } catch { say('That file could not be read.'); }
    });
    draw();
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
    ({ home: pageHome, instruments: pageInstruments, lookup: pageLookup, print: pagePrint, connections: pageConnections, admin: pageAdmin }[PAGE] || pageHome)(data);
  }
  boot();
  window.ImplantMatch = { connSVG, statusOf, isConfirmed };
})();
