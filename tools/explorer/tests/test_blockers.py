"""Blockers view (per-type blocker table): API contract, the empty / missing / unreadable states, the view renders from a fixture.
The server under test is a private explorer process started on a free port with EXPLORER_BLOCKERS_DIR pointing at a fixture
directory, so the tests never depend on (or touch) the hourly production file."""
import json, os, pathlib, socket, subprocess, sys, time, urllib.request
import pytest

SRC = pathlib.Path(os.environ.get('EXPLORER_SRC', str(pathlib.Path(__file__).resolve().parent.parent)))
HEAD = ['die', 'type', 'family', 'class', 'owner_lane', 'action', 'owner_state', 'last_change', 'changed_since_last_refresh', 'cause_full']
ROWS = [
    ['S81', 'col_a__t1', 'col_a', 'WAITS-FAMILY-ROUTE', 'REFLOOR-S81', 'wait for the representative', 'OWNERLESS (last post 24 h ago) [FLAG OWNERLESS]', '2026-12-05 00:12', '-', 'cause one'],
    ['S81', 'leaf__t9', 'leaf', 'S81-LEAF-WAITS-REP', 'LEAF-LANE', 'none', 'QUIET (post 7 h ago)', '2026-12-05 01:12', 'NEW OWNER A->B', 'cause two'],
    ['KV', 'kv_core__t3', 'kv', 'KV-SETUP', 'KV-LANE', 'fix setup', 'PARKED', '2026-12-04 23:00', 'stage regressed cts->none', 'cause three'],
    ['HBM', 'hbm_x__t1', 'hbm', 'HBM-PARKED', '', 'none', 'PARKED', '2026-12-04 23:00', '-', ''],
]
SUMMARY = """PROBLEMS FIRST (refresh 2026-12-05 01:12 PST; previous 2026-12-05 00:12; TYPE-STATUS 2026-12-05 00:42)
Unsigned rows 4 now vs 5 previous. Blocker classes per die (count, delta vs previous):
  S81: 2 unsigned
    WAITS-FAMILY-ROUTE                   1  (0)
    S81-LEAF-WAITS-REP                   1  (+1)
  KV: 1 unsigned
    KV-SETUP                             1  (-1)
  HBM: 1 unsigned (PARKED by owner)
    HBM-PARKED                           1  (0)
Ownerless (no owner-lane post in 12 h): 1 rows {'REFLOOR-S81': 1}
Changed since last refresh: 2 rows; {'NEW OWNER': 1, 'stage regressed': 1}
"""


LIVE = "lane\tdie\tclasses\tagent\tlast_post\tstatus\tintegrator\nKV-LANE\tKV\tkv\t-\t2026-12-05 00:30\tlive\tKV-INT\nS81-COL-REP\tS81\tcol\t-\t2026-12-01 00:00\tlive\tS81-COL-REP\nS81-INT\tS81\tall\t-\t2026-12-05 00:30\tlive\tS81-INT\n"
MAP = "# map fixture\nfield\tregex\tlanes\tnote\nfamily\t^col_\tS81-COL-REP\tcolumn\nany\tcause three\tKV-X,KV-Y\tx\n"


def write_fixture(d, rows=ROWS, summary=SUMMARY, live=True):
    d.mkdir(parents=True, exist_ok=True)
    (d / 'CLASS-OWNERS.tsv').write_text('# CLASS-OWNERS fixture\n' + '\t'.join(HEAD) + '\n' + ''.join('\t'.join(r) + '\n' for r in rows))
    if summary is not None: (d / 'SUMMARY.txt').write_text(summary)
    if live: (d / 'LIVE-LANES.tsv').write_text(LIVE); (d / 'live_map.tsv').write_text(MAP)


def free_port():
    s = socket.socket(); s.bind(('127.0.0.1', 0)); p = s.getsockname()[1]; s.close(); return p


@pytest.fixture
def srv(tmp_path, request):
    """-> factory(dir) -> base url of a private explorer on that fixture dir (stopped at teardown)"""
    procs = []

    def start(d):
        port = free_port(); env = dict(os.environ, EXPLORER_BLOCKERS_DIR=str(d))
        p = subprocess.Popen([sys.executable, '-I', 'server.py', '--port', str(port), '--bind', '127.0.0.1'], cwd=str(SRC), env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        procs.append(p); url = 'http://127.0.0.1:%d' % port; t0 = time.time()
        while time.time() - t0 < 180:
            try: urllib.request.urlopen(url + '/api/v1/meta', timeout=5).read(); return url
            except Exception: time.sleep(1)
        raise RuntimeError('private explorer did not start')
    yield start
    for p in procs: p.terminate()
    for p in procs:
        try: p.wait(20)
        except Exception: p.kill()


def jget(url, path): return json.loads(urllib.request.urlopen(url + path, timeout=30).read())


def test_api_contract(tmp_path, srv):
    write_fixture(tmp_path / 'b'); u = srv(tmp_path / 'b'); j = jget(u, '/api/v1/blockers')
    assert j['state'] == 'ok' and len(j['rows']) == 4 and j['generated'] and j['comment'].startswith('CLASS-OWNERS fixture')
    assert {'die', 'type', 'class', 'owner_lane', 'owner_state', 'last_change', 'changed_since_last_refresh'} <= set(j['rows'][0])
    s = j['summary']; assert (s['unsigned'], s['unsigned_prev'], s['refresh'], s['previous'], s['changed']) == (4, 5, '2026-12-05 01:12 PST', '2026-12-05 00:12', 2)
    assert [x['die'] for x in s['dies']] == ['S81', 'KV', 'HBM'] and s['dies'][0]['classes'][1] == dict(cls='S81-LEAF-WAITS-REP', count=1, delta=1)
    assert s['changed_kinds'] == {'NEW OWNER': 1, 'stage regressed': 1} and 'PROBLEMS FIRST' in j['summary_text']
    assert any(d['id'] == 'blockers' and d['state'] == 'fresh' for d in jget(u, '/api/v1/meta')['datasets'])


def test_live_lane_join(tmp_path, srv):
    d = tmp_path / 'b'; write_fixture(d); u = srv(d); j = jget(u, '/api/v1/blockers'); by = {r['type']: r for r in j['rows']}
    assert by['col_a__t1']['live_lane'] == 'S81-COL-REP' and by['col_a__t1']['live_lanes'][0]['listed'] and by['col_a__t1']['live_lanes'][0]["age_h"] > 24
    assert by['leaf__t9']['live_lane'] == 'no live lane'                       # LEAF-LANE is not in LIVE-LANES and no map rule covers it
    assert by['kv_core__t3']['live_lane'] == 'KV-LANE, KV-X, KV-Y'   # map rule on any column + the table owner, which LIVE-LANES lists as live (freshest post first)
    lv = j['live']; assert lv['state'] == 'ok' and (lv['rows'], lv['covered'], lv['ownerless'], lv['by_die']) == (3, 2, 1, {'S81': 1}) and lv['table_owner_ownerless'] == 1   # HBM is not counted
    (d / 'live_map.tsv').unlink(); time.sleep(1.1); (d / 'CLASS-OWNERS.tsv').touch()
    j = jget(u, '/api/v1/blockers'); assert j['live']['state'] == 'missing' and 'live_map.tsv' in j['live']['message'] and len(j['rows']) == 4


def test_api_is_fresh_after_the_file_is_replaced(tmp_path, srv):
    d = tmp_path / 'b'; write_fixture(d); u = srv(d); assert len(jget(u, '/api/v1/blockers')['rows']) == 4
    time.sleep(1.1); write_fixture(d, ROWS[:2]); assert len(jget(u, '/api/v1/blockers')['rows']) == 2   # no restart, no manual publish


@pytest.mark.parametrize('case', ['missing', 'empty', 'unreadable'])
def test_api_states(tmp_path, srv, case):
    d = tmp_path / 'b'; d.mkdir()
    if case == 'empty': write_fixture(d, rows=[], summary=None)
    if case == 'unreadable': f = d / 'CLASS-OWNERS.tsv'; f.write_text('x'); f.chmod(0)
    u = srv(d); j = jget(u, '/api/v1/blockers')
    assert j['state'] == case and j['rows'] == [] and len(j['message']) > 30


def open_view(browser, url, hash_='/#/blockers'):
    pg = browser.new_context(viewport={'width': 1600, 'height': 1000}, color_scheme='light').new_page(); pg.set_default_timeout(30000)
    pg.errors = []; pg.on('pageerror', lambda e: pg.errors.append(str(e))); pg.on('response', lambda r: pg.errors.append('HTTP %d %s' % (r.status, r.url)) if r.status >= 400 else None)
    pg.goto(url + hash_); pg.wait_for_selector('[data-testid=blockers-page]'); return pg


def test_view_renders_from_fixture(browser, tmp_path, srv):
    write_fixture(tmp_path / 'b'); pg = open_view(browser, srv(tmp_path / 'b'))
    pg.wait_for_selector('[data-testid=blockers-table] tbody tr')
    assert pg.eval_on_selector_all('[data-testid=blockers-table] tbody tr', 'e => e.length') == 4
    assert [x.strip().split('\n')[0].rstrip('▲▼') for x in pg.eval_on_selector_all('[data-testid=blockers-table] thead th', 'e => e.map(x => x.innerText)')][:7] == ['Die', 'Type', 'Blocker class', 'Live lane', 'Table owner (stale)', 'Status (table)', 'Changed since last refresh']
    txt = pg.inner_text('[data-testid=blockers-summary]'); assert '4' in txt and '2026-12-05 01:12 PST' in txt and 'changed since last refresh' in txt
    assert pg.inner_text('[data-testid=blockers-count]') == '4 of 4 types'
    assert 'have no live lane' in pg.inner_text('[data-testid=blockers-ownerless]') and pg.inner_text('[data-testid=blockers-ownerless]').startswith('1')
    assert pg.evaluate('otx.store.get().view') == 'blockers' and 'Blockers' in pg.inner_text('[data-testid=view-blockers]')
    assert not pg.errors, pg.errors


def test_filters_sort_and_keyboard(browser, tmp_path, srv):
    write_fixture(tmp_path / 'b'); pg = open_view(browser, srv(tmp_path / 'b')); pg.wait_for_selector('[data-testid=blockers-table] tbody tr')
    pg.select_option('[data-testid=blockers-die]', 'S81'); assert pg.inner_text('[data-testid=blockers-count]') == '2 of 4 types'
    pg.select_option('[data-testid=blockers-class]', 'WAITS-FAMILY-ROUTE'); assert pg.inner_text('[data-testid=blockers-count]') == '1 of 4 types'
    pg.click('[data-testid=blockers-reset]'); assert pg.inner_text('[data-testid=blockers-count]') == '4 of 4 types'
    pg.select_option('[data-testid=blockers-owner]', 'no live lane'); assert pg.inner_text('[data-testid=blockers-count]') == '2 of 4 types'; pg.click('[data-testid=blockers-reset]')
    pg.select_option('[data-testid=blockers-status]', 'PARKED'); assert pg.inner_text('[data-testid=blockers-count]') == '2 of 4 types'; pg.click('[data-testid=blockers-reset]')
    pg.click('[data-testid=blockers-changed]'); assert pg.inner_text('[data-testid=blockers-count]') == '2 of 4 types'; pg.click('[data-testid=blockers-reset]')
    pg.fill('[data-testid=blockers-filter]', 'cause three'); pg.wait_for_function("document.querySelector('[data-testid=blockers-count]').innerText.startsWith('1 of')")
    assert 'kv_core__t3' in pg.inner_text('[data-testid=blockers-table] tbody'); pg.click('[data-testid=blockers-reset]')
    pg.click('[data-testid=blockers-sort-type] button'); first = lambda: pg.eval_on_selector('[data-testid=blockers-table] tbody tr td:nth-child(2)', 'e => e.innerText')
    assert first() == 'col_a__t1'; pg.click('[data-testid=blockers-sort-type] button'); assert first() == 'leaf__t9'
    assert pg.get_attribute('[data-testid=blockers-sort-type]', 'aria-sort') == 'descending'
    pg.focus('[data-testid=blockers-table] tbody tr'); pg.keyboard.press('Enter')                      # keyboard: Enter selects the focused row
    pg.wait_for_selector('[data-testid=blockers-row-card]'); assert 'cause two' in pg.inner_text('[data-testid=blockers-row-card]')
    pg.focus('[data-testid=blockers-die-KV]'); pg.keyboard.press('Enter'); assert pg.inner_text('[data-testid=blockers-count]') == '1 of 4 types'   # die card filters
    assert not pg.errors, pg.errors


@pytest.mark.parametrize('theme', ['light', 'dark'])
def test_themes_render(browser, tmp_path, srv, theme):
    write_fixture(tmp_path / 'b'); pg = open_view(browser, srv(tmp_path / 'b')); pg.wait_for_selector('[data-testid=blockers-table] tbody tr')
    pg.evaluate("t => document.documentElement.setAttribute('data-theme', t)", theme)
    bg = pg.evaluate("getComputedStyle(document.querySelector('[data-testid=blockers-table]').closest('.card')).backgroundColor")
    assert bg != 'rgba(0, 0, 0, 0)'


@pytest.mark.parametrize('case,needle', [('missing', 'No blocker table yet'), ('empty', 'The blocker table is empty')])
def test_view_empty_and_missing_state_is_a_message(browser, tmp_path, srv, case, needle):
    d = tmp_path / 'b'; d.mkdir()
    if case == 'empty': write_fixture(d, rows=[], summary=None)
    pg = open_view(browser, srv(d)); pg.wait_for_selector('[data-testid=blockers-state-%s]' % case)
    assert needle in pg.inner_text('[data-testid=blockers-banner]')
    assert len(pg.inner_text('[data-testid=blockers-page]').strip()) > 60   # never a blank page
    assert not pg.errors, pg.errors


def test_old_blockers_page_redirects_into_the_tab(tmp_path, srv):
    write_fixture(tmp_path / 'b'); u = srv(tmp_path / 'b')
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k): return None
    for p in ('/blockers/', '/blockers/index.html', '/blockers'):
        try: urllib.request.build_opener(NoRedirect).open(u + p, timeout=20); assert False, p
        except urllib.error.HTTPError as e: assert e.code == 302 and 'legacy=blockers' in e.headers['Location'], (p, e.code, e.headers.get('Location'))
