// Blockers: the per-type blocker table (one row per unsigned type: die, type, blocker class, owner lane, status, what changed).
// Data: GET /api/v1/blockers, the hourly files of the TABLE-AUTO lane (CLASS-OWNERS.tsv + SUMMARY.txt) read by the server.
// Nothing is published by hand: when the hourly run replaces the files this view shows them at its next poll (60 s).
import { h, clear, fmt, fmtAge, fmtTime, debounce, dieShort } from '../core/dom.js';

const COLS = [['die', 'Die'], ['type', 'Type'], ['class', 'Blocker class'], ['live', 'Live lane'], ['owner_lane', 'Table owner (stale)'], ['status', 'Status (table)'], ['changed', 'Changed since last refresh'], ['last_change', 'Last change']];
const STALE_S = 150 * 60;   // the table is hourly: older than two and a half hours means a missed run
const statusOf = (r) => String(r.owner_state || '').replace(/\s*[(\[].*$/, '').trim() || 'none';
const changedOf = (r) => { const c = String(r.changed_since_last_refresh || '').trim(); return c === '-' ? '' : c; };
const NOLIVE = 'no live lane';
const liveNames = (r) => (r.live_lanes && r.live_lanes.length) ? r.live_lanes.map((x) => x.lane) : [NOLIVE];
const ageTxt = (h) => h == null ? 'post time unknown' : h < 1.5 ? 'post <1 h ago' : h < 48 ? `post ${Math.round(h)} h ago` : `post ${Math.round(h / 24)} d ago`;
const dash = (v) => (v == null || v === '' || v === '-') ? '' : v;
const DETAIL = [['family', 'Family'], ['action', 'Action'], ['stage_reached', 'Stage reached'], ['blocker_stage', 'Blocker stage'], ['evidence_kind', 'Evidence'], ['evidence_setup_ps', 'Setup ps'], ['evidence_metrics', 'Metrics'],
  ['cause_full', 'Cause'], ['latest_lane_result', 'Latest lane result'], ['measured_progress', 'Measured progress'], ['waits_on_rep', 'Waits on'], ['build_id', 'Build'], ['eta', 'ETA'], ['in_agidock_index', 'In AGIdock index'],
  ['verified_events', 'Verified events'], ['evidence_source', 'Evidence source'], ['failure_ids', 'Failure ids']];

export default {
  id: 'blockers', title: 'Blockers', short: 'Blockers', icon: 'blockers', datasets: ['blockers'],
  async mount(ctx) {
    const { host, tools, api } = ctx;
    host.classList.add('scroll');
    const S = { data: null, err: null, die: '', cls: '', owner: '', status: '', changed: false, q: '', sort: 'die', dir: 1, sel: null, shown: [], timer: 0, dead: false, now: Date.now() / 1000 };
    const page = h('div.page.blockerspage', { testid: 'blockers-page' }); host.append(page);
    const banner = h('div', { testid: 'blockers-banner' }), head = h('div.card', { testid: 'blockers-summary' }), dies = h('div.cards.diecards', { testid: 'blockers-dies' });
    const ctl = h('div.ctlrow', { testid: 'blockers-controls', style: { top: '0', margin: '0 -16px', padding: '8px 16px', flexWrap: 'wrap' } }), box = h('div', { testid: 'blockers-table-box' });
    page.append(banner, head, h('h2.sect', 'Blocker classes per die'), dies, h('h2.sect', 'Types'), ctl, box);

    const sel = (id, label, onchange) => h('select.field', { 'aria-label': label, title: label, testid: 'blockers-' + id, onchange });
    const fDie = sel('die', 'Filter by die', () => { S.die = fDie.value; S.cls = ''; paintAll(); });
    const fCls = sel('class', 'Filter by blocker class', () => { S.cls = fCls.value; paintAll(); });
    const fOwner = sel('owner', 'Filter by live lane', () => { S.owner = fOwner.value; paintAll(); });
    const fStatus = sel('status', 'Filter by status', () => { S.status = fStatus.value; paintAll(); });
    const fChanged = h('button.chip', { type: 'button', 'aria-pressed': 'false', title: 'Show only the rows that changed since the last hourly refresh', testid: 'blockers-changed', onclick: () => { S.changed = !S.changed; paintAll(); } }, 'Changed only');
    const fText = h('input.field', { type: 'search', placeholder: 'Filter: type, class, owner, evidence, cause', 'aria-label': 'Filter the table by text', style: { width: '280px' }, spellcheck: false, testid: 'blockers-filter' });
    fText.addEventListener('input', debounce(() => { S.q = fText.value.trim().toLowerCase(); paintAll(); }, 120));
    const reset = h('button.btn.sm', { type: 'button', testid: 'blockers-reset', title: 'Clear every filter', onclick: () => { S.die = S.cls = S.owner = S.status = S.q = ''; S.changed = false; fText.value = ''; paintAll(); } }, 'Clear filters');
    const count = h('span.muted', { role: 'status', 'aria-live': 'polite', style: { marginLeft: 'auto', fontSize: 'var(--fs-s)' }, testid: 'blockers-count' });
    ctl.append(fDie, fCls, fOwner, fStatus, fChanged, fText, reset, count);
    const live = h('span.chip', { testid: 'blockers-live' });
    const refreshBtn = h('button.btn', { type: 'button', testid: 'blockers-refresh', title: 'Reload now (the view polls every 60 s; the table itself is rebuilt hourly)', onclick: () => load(true) }, 'Refresh');
    tools.append(refreshBtn, live);

    const rows = () => (S.data && S.data.rows) || [];
    const key = { die: (r) => r.die, type: (r) => r.type, class: (r) => r.class, live: (r) => liveNames(r).join(','), owner_lane: (r) => r.owner_lane, status: (r) => statusOf(r), changed: (r) => changedOf(r) || '~', last_change: (r) => r.last_change || '' };
    function filtered() {
      const k = key[S.sort] || key.die, q = S.q;
      return rows().filter((r) => (!S.die || r.die === S.die) && (!S.cls || r.class === S.cls) && (!S.owner || liveNames(r).includes(S.owner)) && (!S.status || statusOf(r) === S.status) && (!S.changed || changedOf(r))
        && (!q || [r.die, r.type, r.family, r.class, r.owner_lane, r.live_lane, r.owner_state, r.action, r.stage_reached, r.blocker_stage, r.evidence_metrics, r.cause_full, r.changed_since_last_refresh].join(' ').toLowerCase().includes(q)))
        .sort((a, b) => { const x = k(a), y = k(b); return (x < y ? -1 : x > y ? 1 : (a.type < b.type ? -1 : a.type > b.type ? 1 : 0)) * (x === y ? 1 : S.dir); });
    }
    function fillSelect(el, label, values, cur, counts) {
      clear(el).append(h('option', { value: '' }, 'All ' + label), ...values.map((v) => h('option', { value: v, selected: v === cur }, counts ? `${v} (${counts[v]})` : v)));
      el.value = cur;
    }
    function paintFilters() {
      const R = rows(), cnt = (f) => R.reduce((m, r) => { const v = f(r); m[v] = (m[v] || 0) + 1; return m; }, {});
      const inDie = S.die ? R.filter((r) => r.die === S.die) : R;
      const dc = cnt((r) => r.die), cc = inDie.reduce((m, r) => { m[r.class] = (m[r.class] || 0) + 1; return m; }, {}), oc = R.reduce((m, r) => { for (const n of liveNames(r)) m[n] = (m[n] || 0) + 1; return m; }, {}), sc = cnt(statusOf);
      const names = (o) => Object.keys(o).filter(Boolean).sort((a, b) => o[b] - o[a] || (a < b ? -1 : 1));
      fillSelect(fDie, 'dies', Object.keys(dc).sort(), S.die, dc); fillSelect(fCls, 'classes', names(cc), S.cls, cc);
      fillSelect(fOwner, 'live lanes', names(oc), S.owner, oc); fillSelect(fStatus, 'statuses', names(sc), S.status, sc);
      fChanged.setAttribute('aria-pressed', String(S.changed));
    }
    function paintBanner() {
      const d = S.data; clear(banner);
      if (S.err) banner.append(h('div.banner.bad', { style: { marginBottom: '12px' }, role: 'alert' }, h('div', h('b', 'The blocker table could not be loaded. '), S.err + (d ? '. The rows below are the last ones received.' : ''))));
      if (d && d.state !== 'ok') banner.append(h('div.banner' + (d.state === 'empty' ? '.info' : '.bad'), { style: { marginBottom: '12px' }, role: 'status', testid: 'blockers-state-' + d.state }, h('div', h('b', { missing: 'No blocker table yet. ', empty: 'The blocker table is empty. ', unreadable: 'The blocker table is unreadable. ' }[d.state] || 'Blocker table: '), d.message || '')));
      else if (d && d.generated && S.now - d.generated > STALE_S) banner.append(h('div.banner', { style: { marginBottom: '12px' }, testid: 'blockers-stale' }, h('div', h('b', 'The table is stale. '), `It was last written ${fmtAge(S.now - d.generated)} (${fmtTime(d.generated)}); the hourly run (table-auto, :12 on the hub) has missed at least one refresh.`)));
    }
    function paintLive() {
      const d = S.data, age = d && d.generated ? S.now - d.generated : null, ok = d && d.state === 'ok' && age != null && age < STALE_S && !S.err;
      clear(live).append(h('span.st.fresh-' + (ok ? 'fresh' : (!d || d.state === 'missing' || S.err) ? 'missing' : 'stale'), h('i.dot')), d && d.generated ? `table ${fmtAge(age)}` : S.err ? 'unreachable' : d ? 'no table' : 'loading');
    }
    const delta = (n) => n ? h('span.' + (n > 0 ? 'neg' : 'pos'), { title: 'change since the previous hourly refresh' }, (n > 0 ? '+' : '') + n) : h('span.muted', '0');
    function paintSummary() {
      const d = S.data, sm = d && d.summary; clear(head); clear(dies);
      if (!d || d.state === 'missing') { head.append(h('p.note', { style: { margin: 0 } }, d ? 'Nothing to summarise yet.' : S.err ? '' : 'Loading the blocker table…')); return; }
      const lv = d.live, total = rows().length, changed = rows().filter(changedOf).length;
      const un = sm && sm.unsigned != null ? sm.unsigned : total;
      head.append(h('div.pair', { style: { gridTemplateColumns: 'repeat(auto-fit, minmax(170px, 1fr))' } },
        h('div', h('div.big', fmt(un), h('small', 'unsigned types')), sm && sm.unsigned_prev != null ? h('div.muted', { style: { fontSize: 'var(--fs-xs)' } }, 'previous refresh ', fmt(sm.unsigned_prev), ' (', delta(un - sm.unsigned_prev), ')') : null),
        h('div', { testid: 'blockers-ownerless' }, lv && lv.state === 'ok' ? [h('div.big' + (lv.ownerless ? '.neg' : ''), fmt(lv.ownerless), h('small', `of ${fmt(lv.rows)} types have no live lane`)),
          h('div.muted', { style: { fontSize: 'var(--fs-xs)' }, title: 'live_map.tsv + LIVE-LANES.tsv; HBM is parked and not counted' }, Object.entries(lv.by_die || {}).map(([k, v]) => `${k} ${v}`).join(' · ') || 'every type has a live lane', ` · the table's own stale owner count is ${fmt(lv.table_owner_ownerless)}`)]
          : [h('div.big', '–', h('small', 'no live lane')), h('div.muted', { style: { fontSize: 'var(--fs-xs)' } }, (lv && lv.message) || 'live lanes not delivered')]),
        h('div', h('div.big', fmt(sm && sm.changed != null ? sm.changed : changed), h('small', 'changed since last refresh')),
          sm && Object.keys(sm.changed_kinds || {}).length ? h('div.muted', { style: { fontSize: 'var(--fs-xs)' }, title: 'what changed' }, Object.entries(sm.changed_kinds).slice(0, 6).map(([k, v]) => `${k} ${v}`).join(' · ')) : null),
        h('div', h('div.big', sm && sm.refresh ? sm.refresh : (d.generated ? fmtTime(d.generated) : 'unknown'), h('small', 'last refresh')), h('div.muted', { style: { fontSize: 'var(--fs-xs)' } }, sm && sm.previous ? 'previous ' + sm.previous : '', d.generated ? ` · file written ${fmtAge(S.now - d.generated)}` : '')),
        h('div', h('div.big', fmt((sm && sm.dies || []).length || new Set(rows().map((r) => r.die)).size), h('small', 'dies with unsigned types')), sm && sm.type_status ? h('div.muted', { style: { fontSize: 'var(--fs-xs)' } }, 'type status ' + sm.type_status) : null)),
        sm && sm.notes && sm.notes.length ? h('ul.note', { style: { margin: 0, paddingLeft: '18px' } }, sm.notes.map((n) => h('li', n.length > 220 ? n.slice(0, 220) + '…' : n))) : null);
      const list = sm && sm.dies && sm.dies.length ? sm.dies : Object.entries(rows().reduce((m, r) => { (m[r.die] = m[r.die] || {})[r.class] = (m[r.die][r.class] || 0) + 1; return m; }, {})).map(([die, c]) => ({ die, unsigned: Object.values(c).reduce((a, b) => a + b, 0), classes: Object.entries(c).map(([cls, count]) => ({ cls, count, delta: 0 })) }));
      for (const x of list) {
        const on = S.die === x.die;
        dies.append(h('article.card.diecard' + (on ? '.on' : ''), { tabIndex: 0, role: 'button', 'aria-pressed': String(on), title: 'Filter the table to ' + x.die, dataset: { die: x.die, testid: 'blockers-die-' + x.die },
          onclick: (e) => { if (e.target.closest('button.cls')) return; S.die = on ? '' : x.die; S.cls = ''; paintAll(); }, onkeydown: (e) => { if (e.target === e.currentTarget && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); S.die = on ? '' : x.die; S.cls = ''; paintAll(); } } },
          h('h3', dieShort(x.die), h('small', `${fmt(x.unsigned)} unsigned${x.note ? ' · ' + x.note : ''}`)),
          h('div.clslist', x.classes.slice(0, 12).map((c) => h('button.cls' + (S.cls === c.cls && on ? '.on' : ''), { type: 'button', title: 'Filter the table to ' + c.cls, 'aria-pressed': String(S.cls === c.cls && S.die === x.die),
            onclick: () => { const same = S.cls === c.cls && S.die === x.die; S.die = same ? '' : x.die; S.cls = same ? '' : c.cls; paintAll(); } }, h('span.nm', c.cls), h('b.num', fmt(c.count)), delta(c.delta))),
            x.classes.length > 12 ? h('span.muted', { style: { fontSize: 'var(--fs-xs)' } }, `+ ${x.classes.length - 12} more classes (use the class filter)`) : null)));
      }
    }
    function liveCell(r) {
      const L = r.live_lanes || [];
      if (!L.length) return h('span.neg', { title: 'Nothing in live_map.tsv or LIVE-LANES.tsv covers this row' }, S.data && S.data.live && S.data.live.state === 'ok' ? NOLIVE : 'live lanes not delivered');
      return L.slice(0, 3).map((x, i) => h('span', { title: `${x.lane}: ${ageTxt(x.age_h)}${x.last_post ? ' (' + x.last_post + ')' : ''}; ${x.listed ? 'listed in LIVE-LANES' : 'named by live_map.tsv only'}`, style: { marginRight: '8px' } }, x.lane, x.age_h != null && x.age_h > 12 ? h('small.muted', ' quiet') : null)).concat(L.length > 3 ? [h('span.muted', `+${L.length - 3}`)] : []);
    }
    function paintTable() {
      if (!S.data) { clear(box).append(h('p.note', S.err ? '' : 'Loading the blocker table…')); count.textContent = ''; return; }
      const all = rows(), R = filtered(), show = R.slice(0, 1000); S.shown = show;
      count.textContent = `${fmt(R.length)} of ${fmt(all.length)} types${R.length > 1000 ? ' · first 1000 shown' : ''}`;
      const thead = h('tr', COLS.map(([id, label]) => h('th', { 'aria-sort': S.sort === id ? (S.dir > 0 ? 'ascending' : 'descending') : 'none', dataset: { testid: 'blockers-sort-' + id } },
        h('button.thbtn', { type: 'button', title: 'Sort by ' + label.toLowerCase(), onclick: () => { if (S.sort === id) S.dir = -S.dir; else { S.sort = id; S.dir = id === 'last_change' ? -1 : 1; } paintTable(); ctx.setParams({ sort: S.sort === 'die' && S.dir > 0 ? null : (S.dir < 0 ? '-' : '') + S.sort }); } }, label, S.sort === id ? h('span.arr', S.dir > 0 ? '▲' : '▼') : null))));
      const tb = h('tbody');
      const pick = (i) => { S.sel = show[i]; ctx.inspector.show('row'); paintTable(); const t = box.querySelector('tr[aria-selected="true"]'); if (t) t.focus({ preventScroll: true }); };
      show.forEach((r, i) => { const ch = changedOf(r), on = S.sel && S.sel.die === r.die && S.sel.type === r.type;
        tb.append(h('tr', { tabIndex: 0, dataset: { i }, 'aria-selected': on ? 'true' : null, title: r.cause_full || r.action || '', onkeydown: (e) => { if (e.target === e.currentTarget && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); pick(i); } } },
          h('td', dieShort(r.die)), h('td', h('a.mono', { href: '/#/element/' + encodeURIComponent(String(r.die).toLowerCase() + '.t.' + String(r.type).replace(/__pv[0-9a-f]+$/, '')), title: 'Open this type in the Element view (when the design index knows it)', onclick: (e) => e.stopPropagation() }, r.type)),
          h('td', r.class), h('td', liveCell(r)), h('td.muted', { title: 'The lane the table maps this family to (stale mapping from the old refloor effort); not who works the type' }, r.owner_lane || 'none'), h('td', { title: r.owner_state || '' }, h('span.' + (/OWNERLESS|DEAD/i.test(r.owner_state || '') ? 'neg' : /PARKED/i.test(r.owner_state || '') ? 'muted' : ''), statusOf(r))),
          h('td' + (ch ? '' : '.muted'), { title: ch }, ch || '–'), h('td.muted', dash(r.last_change) || '–'))); });
      tb.addEventListener('click', (e) => { if (e.target.closest('a')) return; const tr = e.target.closest('tr'); if (tr) pick(+tr.dataset.i); });
      clear(box).append(h('div.card.sticky-head', { style: { padding: 0 } }, h('table.grid', { testid: 'blockers-table', 'aria-label': 'Unsigned types and their blockers' }, h('thead', thead), tb)),
        R.length ? null : h('p.note', { testid: 'blockers-nomatch' }, all.length ? 'No type matches the filters.' : 'The table has no rows.'));
    }
    function paintAll() { paintFilters(); paintBanner(); paintLive(); paintSummary(); paintTable(); sync(); ctx.setScope(S.data && S.data.state === 'ok' ? `${fmt(rows().length)} unsigned types · rebuilt hourly` : 'per-type blocker table'); }
    function sync() { ctx.setParams({ die: S.die, cls: S.cls, owner: S.owner, status: S.status, changed: S.changed ? '1' : null, q: S.q }); }
    function rowTab(el) {
      const r = S.sel;
      if (!r) { el.append(h('section.sec', h('p.note', { style: { margin: 0 } }, 'Select a row of the table (click, or Enter on a focused row) to see the whole record here.'))); return; }
      const ch = changedOf(r);
      el.append(h('section.sec', { dataset: { testid: 'blockers-row-card' } }, h('h1.mono', { style: { overflowWrap: 'anywhere' } }, r.type), h('p.sub', `${dieShort(r.die)} · ${r.class}`),
        h('dl.kv', h('dt', 'live lane'), h('dd', (r.live_lanes || []).length ? r.live_lanes.map((x) => `${x.lane} (${ageTxt(x.age_h)}; ${x.via})`).join('; ') : NOLIVE), h('dt', 'table owner (stale)'), h('dd', r.owner_lane || 'none'), h('dt', 'status'), h('dd', r.owner_state || 'none'), h('dt', 'changed'), h('dd', ch || 'no change since the last refresh'), h('dt', 'last change'), h('dd', dash(r.last_change) || '–'),
          DETAIL.filter(([k]) => dash(r[k])).map(([k, l]) => [h('dt', l), h('dd', { style: { overflowWrap: 'anywhere' } }, String(r[k]))]))));
    }
    function sumTab(el) {
      const t = S.data && S.data.summary_text;
      el.append(h('section.sec', h('h3', 'Hourly summary'), t ? h('pre.cmd', { testid: 'blockers-summary-text' }, t) : h('p.note', { style: { margin: 0 } }, 'No summary text was delivered with the table.')),
        S.data && S.data.comment ? h('section.sec', h('h3', 'Table header'), h('p.note', { style: { margin: 0, overflowWrap: 'anywhere' } }, S.data.comment)) : null);
    }
    ctx.inspector.setTabs([{ id: 'row', label: 'Row', render: rowTab }, { id: 'summary', label: 'Summary', render: sumTab }]);

    async function load(fresh) {
      if (S.dead || (!fresh && document.visibilityState === 'hidden')) return;
      try { const d = await api.get('blockers', { fresh: true }); if (S.dead) return; const same = S.data && S.data.generated === d.generated && S.data.state === d.state && S.data.rows.length === d.rows.length; S.data = d; S.err = null; S.now = Date.now() / 1000; if (!same || fresh) paintAll(); else { paintBanner(); paintLive(); } }
      catch (e) { S.err = (e.detail || e.message || 'request failed') + (e.status ? ` (HTTP ${e.status})` : ''); S.now = Date.now() / 1000; paintAll(); }
      if (!S.dead && ctx.inspector.current() === 'summary') ctx.inspector.show('summary');
    }
    S.timer = setInterval(() => load(false), 60000);
    paintAll();
    await load(true);
    return {
      update(st) {
        const p = st.params || {};
        S.die = p.die || ''; S.cls = p.cls || ''; S.owner = p.owner || ''; S.status = p.status || ''; S.changed = p.changed === '1'; S.q = (p.q || '').toLowerCase(); fText.value = p.q || '';
        const sk = p.sort || 'die'; S.dir = sk.startsWith('-') ? -1 : 1; S.sort = sk.replace(/^-/, ''); if (!key[S.sort]) S.sort = 'die';
        paintFilters(); paintTable(); paintSummary(); ctx.setScope(S.data && S.data.state === 'ok' ? `${fmt(rows().length)} unsigned types · rebuilt hourly` : 'per-type blocker table');
      },
      destroy() { S.dead = true; clearInterval(S.timer); },
    };
  },
};
