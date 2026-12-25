#!/usr/bin/env python3
"""Hourly ingest of new signed records into ~/coord/signed-store, no agent, independent of the ot-autoclean drive and
timers (COORD 11-09 01:1x).  Runs on localhost only: the AGIdock key never leaves it.

  scan     every host for sign-off records (the counter's own scan), read only
  select   records the store does not have, generated in the last OT_INGEST_WINDOW_H hours (default 96).  Every SIGNED
           record, versioned or not: entering the store grants nothing, the counter still applies its own rules.
  archive  the record's unit to AGIdock, host -> localhost -> archive, throttled; existing archive files are never rewritten
  verify   sha256 of every file, archive against a fresh hash on the host
  ingest   signed_store.ingest, then commit the new entries through coord-commit.sh
  sweep    a new DO_NOT_COUNT marker in a counted record's own sign-off / routed-DB dirs becomes a HOLD row in
           lanes/COUNT-DO-NOT-COUNT.tsv, which the counter reads (a dir already listed keeps its state)

A record that fails any step is logged and picked up again next run.  Exit 1 when anything failed.
Host paths appear here only as the source of a copy: the counter reads the store and never a host.
"""
import collections, fcntl, json, os, pathlib, re, shlex, subprocess, sys, time

os.environ['OT_COUNT_SOURCE'] = 'hosts'     # this tool's scan uses the counter's ssh; the counter itself stays on the store
TOOLS = str(pathlib.Path(__file__).resolve().parent)
sys.path.insert(0, TOOLS)
import release_tree_plan as rtp    # noqa: E402
import signed_store as ss          # noqa: E402

COORD = pathlib.Path(os.environ.get('OT_COORD_DIR') or pathlib.Path(TOOLS).parent)   # a copy under ~/coord/tools/<dir>/ sets OT_COORD_DIR=~/coord (the commit helper and the lanes live there)


def relto(path):
    """path relative to the coord checkout, symlinks resolved on both sides (~/coord is a link to /srv/.../hub-coord on the hub: the tool runs from
    the real path while the store paths name ~/coord; relative_to raised after the first host's entries were written and aborted the commit)"""
    return os.path.relpath(os.path.realpath(str(path)), os.path.realpath(str(COORD)))
WINDOW_H = float(os.environ.get('OT_INGEST_WINDOW_H', 96))
CHUNK_BYTES = float(os.environ.get('OT_INGEST_CHUNK_GB', 3)) * 1e9     # FLOW-CANARY-1121: new bytes per archive pass
HOUR_BYTES = float(os.environ.get('OT_INGEST_HOUR_GB', 0)) * 1e9        # COORD 12-23: cap on the NEW bytes streamed in ONE run (CHUNK_GB is per pass, passes repeat); 0 = no cap (old behaviour)
SENT_TOTAL = 0                                                          # bytes streamed to the archive by this run
DEADLINE_S = float(os.environ.get('OT_INGEST_DEADLINE_S', 2600))        # stop starting passes before the 3000 s unit cap
RATE = float(os.environ.get('OT_INGEST_MBPS', 40)) * 1e6
HOST_TOOL = '~/.local/share/ot-autoclean-auto/ot-autoclean.py'
LOCK = pathlib.Path.home() / '.local/state/fleet-viz/signed_store_ingest.lock'
LAST = pathlib.Path.home() / '.local/state/fleet-viz/signed_store_ingest_last.json'
SSH = ['ssh', '-o', 'ControlPath=none', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=20']
def host_cmd(h, remote):
    """ssh to host h, or the command run here when h is this machine (the hub cannot ssh to its own fleet name)"""
    return ['bash', '-c', remote] if rtp.is_local_host(h) else SSH + [h, remote]


AGI_KEY = os.path.expanduser('~/.ssh/agidock_ot')
AGI = SSH + ['-i', AGI_KEY, 'ubuntu@155.103.253.53']
LIVE = ('intel2', 'epyc7', 'epyc8', 'epyc9', 'epyc10', 'epyc13', 'epyc14', 'intel3')   # FLOW-CANARY-R2 11-21 (COORD): live gen hosts only
ORDER = tuple(h for h in ('intel2',) if h in rtp.HOSTS and h in LIVE) + tuple(h for h in rtp.HOSTS if h in LIVE and h not in ('intel2',))   # hosts that go away first come first; any host the counter scans (epyc7 11-09) is ingested too

PROBE = r'''
import importlib.util, json, os, sys
spec = importlib.util.spec_from_file_location('otac', os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else '~/.local/share/ot-autoclean-auto/ot-autoclean.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for p in sys.stdin.read().split('\n'):
    if not p: continue
    o = dict(path=p)
    try:
        o['files'] = m.unit_files(m.unit_of(p))
    except Exception as e:
        o['err'] = str(e)[:200]
    print(json.dumps(o), flush=True)
'''


def say(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def identity(r):
    return r.get('name'), r.get('top'), str(r.get('generated'))


def stored_identities(store=None):
    """Identity keys of the scan records without retaining aliases, file lists, or pins."""
    out = set()
    for e in ss.iter_entries(store):
        if not str(e.get('origin', '')).startswith('origin/main:'):
            out.add(identity(e.get('scan') or {}))
    return out


def select(recs, have, now, window_h=WINDOW_H):
    """-> {identity: [records]} not in the store and generated inside the window.  A record with no readable time is left
    to a backfill: 'recent' cannot be decided for it."""
    out = collections.defaultdict(list)
    for r in recs:
        k = identity(r)
        if k in have: continue
        t = rtp.gen_ts(r)
        if t is None or now - t > window_h * 3600: continue
        out[k].append(r)
    return dict(out)


MARKER_PY = r'''
import json, os, sys, time
o = {}
for d in sys.stdin.read().split('\n'):
    if not d: continue
    try:
        p = os.path.join(d, 'DO_NOT_COUNT')
        if os.path.isfile(p): o[d] = [open(p, errors='replace').read(160), time.strftime('%Y-%m-%d', time.localtime(os.path.getmtime(p)))]
    except Exception: pass
print(json.dumps(o))
'''
STOP = re.compile(r'/srv/opentallas-scratch\d*(/claude)?|/home/ubuntu(/scratch-root)?(/claude)?|/mnt.*')


def ancestors(p):
    out, d = [], os.path.dirname(p)
    while d and d != '/' and not STOP.fullmatch(d):
        out.append(d); d = os.path.dirname(d)
    return out


STRAP_PY = r'''
import json, os, sys
o = {}
for d in sys.stdin.read().split('\n'):
    if not d: continue
    try:
        e = json.load(open(os.path.join(d, 'count_strap_evidence.json')))
        t = e.get('tie_audit') or {}
        o[d] = [str(e.get('verification') or 'NO-VERDICT'), str(t.get('kit_plan_sha256') or ''), str(t.get('bind_plan_sha256') or '')]
    except FileNotFoundError: pass
    except Exception as x: o[d] = ['UNREADABLE', '', '']
print(json.dumps(o))
'''


def strap_sweep(fails, cache=None, runner=None):
    """STRAP-EVIDENCE-COUNT 11-24: the count-strap verdict of every signed record's kit (dir of its pins.json) -> lanes/COUNT-STRAP-EVIDENCE.tsv
    (rewritten whole; committed when it changed).  Read only on the hosts.  -> rows written"""
    runner = runner or run
    recs = json.load(open(cache or rtp.CACHE)).get('signed_records') or []
    need = collections.defaultdict(set)
    for r in recs:
        k = rtp.strap_kit(r)
        if k and r.get('scan_host') in (globals().get('LIVE') or ORDER): need[r['scan_host']].add(k)
    del recs
    rows, skipped = [], set()
    for h, ds in sorted(need.items()):
        try:
            r = runner(host_cmd(h, 'python3 -I -c ' + shlex.quote(STRAP_PY)), '\n'.join(sorted(ds)) + '\n', 600)
            if r.returncode != 0 or not r.stdout.strip():
                skipped.add(h); continue
            for d, (v, ks, bs) in sorted(json.loads(r.stdout).items()):
                rows.append('%s:%s\t%s\t%s\t%s\t%s' % (h, d, v, ks, bs, time.strftime('%Y-%m-%d')))
        except Exception as e:
            skipped.add(h); fails.append([h, '*', 'strap sweep', str(e)[:200]])
    old = rtp.strap_rows()
    for (h, d), v in sorted(old.items()):          # an unreachable host keeps its last rows (never upgraded, never dropped)
        if h in skipped: rows.append('%s:%s\t%s\t%s\t%s\tcarried' % (h, d, v['verification'], v['kit_sha'], v['bind_sha']))
    body = '# STRAP-EVIDENCE-COUNT: <scan_host>:<kit dir> verification kit_plan_sha256 bind_plan_sha256 date (signed_store_ingest strap_sweep)\n' + ''.join(x + '\n' for x in sorted(rows))
    try: same = rtp.COUNT_STRAP.read_text().split('\n')[1:] and {tuple(x.split('\t')[:4]) for x in rtp.COUNT_STRAP.read_text().splitlines()[1:]} == {tuple(x.split('\t')[:4]) for x in rows}
    except OSError: same = False
    if not same:
        rtp.COUNT_STRAP.write_text(body)
        c = runner([str(COORD / 'bin/coord-commit.sh'), 'COUNT-STRAP-EVIDENCE: %d kit verdicts' % len(rows), 'lanes/COUNT-STRAP-EVIDENCE.tsv'], None, 280)
        if c.returncode: fails.append(['coord', '*', 'strap commit rc %d' % c.returncode])
    return rows


def marker_dirs(plans, entries):
    """Own sign-off and DB directories for the exact counted references."""
    refs = set()
    for v in plans.values():
        for kind in ('signed_designs', 'signed_types', 'signed_cores'):
            for group in (v.get(kind) or {}).values():
                for ref in group:
                    m = re.match(r'(\S+?):(\S+signoff\.json)', ref if isinstance(ref, str) else '')
                    if m:
                        refs.add('%s:%s' % m.groups())
    by_alias = {}
    for e in entries:
        eid, origin = e['id'], e.get('origin')
        for alias in [origin] + (e.get('aliases') or []):
            if alias in refs and (alias not in by_alias or eid >= by_alias[alias][0]):
                by_alias[alias] = eid, origin, (e.get('scan') or {}).get('routed_db')
    need = collections.defaultdict(set)
    for _, origin, db in by_alias.values():
        if str(origin or '').startswith('origin/'):
            continue
        h, p = origin.split(':', 1)
        need[h].update(ancestors(p))
        if db:
            need[h].update(ancestors(db))
    return need


def marker_sweep(fails, cache=None):
    """-> new HOLD rows written.  Own dirs only: a marker on another copy of the view says nothing about this record."""
    with open(cache or rtp.CACHE) as fh:
        plans = json.load(fh)['plans']
    need = marker_dirs(plans, ss.iter_entries())
    known = {'%s:%s' % (r['host'], r['dir'].rstrip('/')) for r in rtp.dnc_rows()}
    add = []
    for h, ds in sorted(need.items()):
        if h not in LIVE:                                   # retired hosts (epyc1/3/4/5/6): never ssh them (epyc4 has a changed host key)
            continue
        try:
            r = run(host_cmd(h, 'python3 -I -c ' + shlex.quote(MARKER_PY)), '\n'.join(sorted(ds)) + '\n', 600)
            if r.returncode != 0 or not r.stdout.strip():          # a terminated / unreachable host has no markers to read
                say('marker sweep skipped, host unreachable:', h, 'rc', r.returncode, (r.stderr or '')[-160:].strip().replace(chr(10), ' | ')); continue
            found = json.loads(r.stdout)
        except Exception as e:
            fails.append([h, '*', 'marker sweep', str(e)[:200]]); continue
        for d, (text, date) in found.items():
            if '%s:%s' % (h, d) not in known:
                add.append('%s:%s\tHOLD\t%s\t%s' % (h, d, text.replace('\n', ' ').replace('\t', ' ')[:180], date))
    if add:
        with open(rtp.COUNT_DNC, 'a') as f:
            f.write('\n'.join(add) + '\n')
        c = run([str(COORD / 'bin/coord-commit.sh'), 'COUNT-DO-NOT-COUNT: %d new marker holds' % len(add), 'lanes/COUNT-DO-NOT-COUNT.tsv'], None, 280)
        if c.returncode: fails.append(['coord', '*', 'marker commit rc %d' % c.returncode])
        for a in add: say('HOLD', a[:160])
    return add


T_START = time.time()
HARD_S = float(os.environ.get("OT_INGEST_HARD_S", 2850))   # FLOW-CANARY-R2 11-21: one epyc2 chunk (35k files) hung 17 min past DEADLINE_S, the unit hit its 3000 s cap and last.json was never written: every step now stops at HARD_S


def run(cmd, inp=None, timeout=3600):
    return subprocess.run(cmd, input=inp, capture_output=True, text=True, timeout=min(timeout, max(30.0, T_START + HARD_S - time.time())))


LIB_ZST = os.environ.get('OT_INGEST_LIB_ZST', '0') == '1'      # COORD 12-23 (archive nearly full): 1 = new .lib files of the signed-1106 mirror are stored as .lib.zst.  DEFAULT OFF until one observed full pass streams nothing twice.  Reading always accepts .zst.
# runs ON the archive host; argv[1] = the host's archive base, stdin = JSON {path relative to base: plain sha256}.  Per file: zstd -3 to a temp name, decompress + sha256 against the
# given sha, rename over any stored .zst (a broken one is healed), then drop the plain file.  A failing file keeps its plain copy.  Prints "N of M".
ZST_LIBS_PY = r"""
import hashlib, json, os, subprocess, sys
base = sys.argv[1]
want = json.load(sys.stdin)
SUF = ".lib.zst.tmp"                       # the temp name only this tool writes: a leftover of a crashed pass is removed, nothing else is ever swept


def plain_sha(z):
    pr = subprocess.Popen(["zstd", "-dc", "--", z], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    h = hashlib.sha256()
    for b in iter(lambda: pr.stdout.read(1 << 22), b""):
        h.update(b)
    return h.hexdigest() if pr.wait() == 0 else None


def file_sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


# sweep of the directories this pass touches: our own leftover temp files, and a crash between rename and unlink (plain + .zst of EQUAL bytes) -> drop the plain copy
for d in sorted({os.path.dirname(os.path.join(base, r.lstrip("/"))) for r in want}):
    try:
        names = os.listdir(d)
    except OSError:
        continue
    for n in names:
        p = os.path.join(d, n)
        if n.endswith(SUF) and os.path.isfile(p) and not os.path.islink(p):
            os.unlink(p)
        elif n.endswith(".lib") and (n + ".zst") in names and os.path.isfile(p) and not os.path.islink(p) and not os.path.islink(p + ".zst"):
            z = plain_sha(p + ".zst")
            if z is not None and z == file_sha(p):
                os.unlink(p)
done = 0
for rel, sha in want.items():
    p = os.path.join(base, rel.lstrip("/"))
    t = p + ".zst.tmp"
    try:
        if os.path.islink(p) or not os.path.isfile(p):
            continue
        st = os.stat(p)
        with open(t, "wb") as out:                   # -c to a plain handle: zstd copies no attributes here, so the explicit utime/chmod below are what keep the original's mtime and mode
            subprocess.run(["zstd", "-q", "-3", "-c", "--", p], stdout=out, check=True)
        if plain_sha(t) != sha:
            os.unlink(t); continue
        os.utime(t, (st.st_atime, st.st_mtime))      # the .zst keeps the original's mtime and mode
        os.chmod(t, st.st_mode & 0o7777)
        os.replace(t, p + ".zst")
        os.unlink(p)
        done += 1
    except (OSError, subprocess.CalledProcessError):
        try:
            os.unlink(t)
        except OSError:
            pass
print("%d of %d" % (done, len(want)))
"""


MIN_FREE_B = float(os.environ.get('OT_INGEST_MIN_FREE_GB', 150)) * 1e9     # FLEET 12-25 (COORD): the archive filled to 0 inside one running pass; 0 = no floor
FREE_EVERY_S = float(os.environ.get('OT_INGEST_FREE_EVERY_S', 10))


def archive_free():
    """free bytes for our user on the archive disk, None when it cannot be read (the caller then stops: unknown is not 'enough')"""
    try:
        r = run(AGI + ['df -B1 --output=avail %s | tail -1' % shlex.quote(ss.ARCHIVE_ROOT.rsplit('/', 1)[0] or '/')], None, 60)
        return int(r.stdout.strip()) if r.returncode == 0 else None
    except Exception:     # noqa: BLE001
        return None


def below_floor(when):
    """True (and one log line) when the archive has less than OT_INGEST_MIN_FREE_GB free or its free space is unknown"""
    if not MIN_FREE_B: return False
    f = archive_free()
    if f is not None and f >= MIN_FREE_B: return False
    say('FLOOR', when, 'archive free', 'unknown' if f is None else '%.1f GB' % (f / 1e9), 'floor %.0f GB: nothing more is sent' % (MIN_FREE_B / 1e9))
    return True


def _kill(p):
    """end a pipeline started with start_new_session: the group is our own child's, never another process.
    Once the child is reaped its number may belong to another job: then no signal is sent."""
    if p.poll() is not None:
        return
    try:
        os.killpg(p.pid, 9)
    except (ProcessLookupError, PermissionError):
        pass


def stream(host, base, todo, overwrite=False):
    """tar on the host, zstd through localhost, untar on the archive with --skip-old-files.  -> True when both ends exit 0"""
    if below_floor('before the stream'): return False
    p1 = subprocess.Popen(host_cmd(host, 'set -o pipefail; nice -n 15 tar -C / --null -T - -cf - | nice -n 15 zstd -q -T2 -3 -c'),
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE, start_new_session=True)     # own group: _kill ends the whole pipeline, not only its shell
    import threading   # FLOW-CANARY-R2 11-21: the name list went in BEFORE the output was read; > 64 KB of paths (850+ files) deadlocked tar/zstd against this process (the epyc2 35k-file hang)

    def _feed(data=('\0'.join(todo) + '\0').encode()):
        try:
            p1.stdin.write(data)
        except OSError:
            pass
        finally:
            try:
                p1.stdin.close()
            except OSError:
                pass
    threading.Thread(target=_feed, daemon=True).start()
    q = shlex.quote(base)
    p2 = subprocess.Popen(AGI + ['set -o pipefail; mkdir -p %s && zstd -q -d -c | tar -C %s %s -xf -' % (q, q, '--unlink-first' if overwrite else '--skip-old-files')],
                          stdin=subprocess.PIPE, start_new_session=True)
    t0, sent = time.time(), 0
    # the watch runs in its own thread: the stream itself may sit in a blocking read or write
    stop, over = threading.Event(), threading.Event()

    def _watch():
        while not stop.wait(FREE_EVERY_S):
            low = below_floor('inside the stream')
            if stop.is_set():     # the query can take a minute: the transfer ended meanwhile, nothing is left to stop
                return
            if low:
                over.set(); _kill(p1); _kill(p2); return     # a cut-off file on the archive differs from the host hash and is replaced by the next pass
    if MIN_FREE_B: threading.Thread(target=_watch, daemon=True).start()
    try:
        ok = _pump(p1, p2, t0, sent)
    except OSError:     # broken pipe: the archive side ended (disk full, floor)
        _kill(p1); _kill(p2); p1.wait(); p2.wait(); ok = False
    finally:
        stop.set()
    return ok and not over.is_set()


def _pump(p1, p2, t0, sent):
    global SENT_TOTAL
    while True:
        if time.time() > T_START + HARD_S:
            _kill(p1); _kill(p2); p1.wait(); p2.wait(); return False
        b = p1.stdout.read(1 << 20)
        if not b: break
        p2.stdin.write(b); sent += len(b); SENT_TOTAL += len(b)
        wait = sent / RATE - (time.time() - t0)
        if wait > 0: time.sleep(wait)
    p2.stdin.close()
    return p1.wait() == 0 and p2.wait() == 0


SHIP_TOOL = '~/.cache/ot-signed-store/ot-autoclean.py'
LOCAL_TOOL = os.path.expanduser(HOST_TOOL)


def host_tool(h):
    """the unit/hash tool on host h: the installed one when its md5 equals localhost's, else a private copy shipped to
    ~/.cache/ot-signed-store (a host onboarded with autoclean off has none: epyc7 11-09, probe 'no answer')"""
    import hashlib
    want = hashlib.md5(open(LOCAL_TOOL, 'rb').read()).hexdigest()
    r = run(host_cmd(h, 'md5sum %s %s 2>/dev/null' % (HOST_TOOL, SHIP_TOOL)), None, 60)
    have = {ln.split()[1]: ln.split()[0] for ln in r.stdout.splitlines() if len(ln.split()) == 2}
    for t in (HOST_TOOL, SHIP_TOOL):
        if have.get(os.path.expanduser(t).replace(os.path.expanduser('~'), '/home/ubuntu')) == want or have.get(t) == want:
            return t
    c = run(host_cmd(h, 'mkdir -p ~/.cache/ot-signed-store && cat > %s.tmp && mv %s.tmp %s' % (SHIP_TOOL, SHIP_TOOL, SHIP_TOOL)), open(LOCAL_TOOL).read(), 120)
    if c.returncode: raise RuntimeError('cannot ship the unit tool to %s: %s' % (h, c.stderr[-200:]))
    return SHIP_TOOL


# OWNER split 11-18: the full routed DB lives on rtx-pro only; AGIdock gets metadata (sign-off, provenance, logs, reports).  OT_INGEST_FULL_DB=1 restores the old full copy.
DB_FILE = re.compile(r'\.(odb|def|gds|gds2|oas)(\.(zst|gz))?$')


def hour_cap_reached():
    """OT_INGEST_HOUR_GB: True once this run has streamed that many new bytes (0 = no cap)"""
    return bool(HOUR_BYTES) and SENT_TOTAL >= HOUR_BYTES


def metadata_only(files):
    """[(path, size, ...)] without the routed-DB files, unless OT_INGEST_FULL_DB is set.
    OT_INGEST_SKIP_RE (COORD 12-23, archive nearly full; unset = nothing more is skipped): a regex on the path; matching files are not archived
    either, like the routed DB files (e.g. '\\.(lib|spef)(\\.zst)?$' for the re-creatable sign-off kit libs); records still count"""
    if os.environ.get('OT_INGEST_FULL_DB'): return list(files)
    skip = os.environ.get('OT_INGEST_SKIP_RE')
    skip = re.compile(skip) if skip else None
    return [f for f in files if not DB_FILE.search(f[0]) and not (skip and skip.search(f[0]))]


def hash_on_archive(h, hash_cmd, lst, timeout):
    """the archive-side `hash` run; -> its stdout.  A stored .lib.zst that does not decompress is named BROKEN-ZST on the tool's stderr: it goes into the ingest log here (it counts as absent and is healed)"""
    r = run(AGI + [hash_cmd], lst, timeout)
    for ln in (r.stderr or '').splitlines():
        if ln.startswith('BROKEN-ZST'):
            say(h, ln)
    return r.stdout


def lib_zst_step(h, base, good, todo, free):
    """the one gate of the lib compression: nothing at all runs (no probe, no archive call) unless OT_INGEST_LIB_ZST=1"""
    if LIB_ZST:
        say(h, compress_new_libs(base, good, todo, free))


def archive_tool_reads_zst():
    """the archive host runs its OWN copy of ot-autoclean.py (HOST_TOOL, installed by the autoclean drive).  An old copy has no zst_plain: its `hash` would call a stored .lib.zst absent and every pass would
    stream the whole mirror again.  -> True only when the copy on the archive names zst_plain (capability probe on the file itself)"""
    try:
        return run(AGI + ['grep -q zst_plain %s' % HOST_TOOL], None, 60).returncode == 0
    except Exception:     # noqa: BLE001 -- unreachable archive: no compression this pass
        return False


def compress_new_libs(base, good, todo, free):
    """INGEST-LIB-ZST: only the .lib files THIS pass wrote (todo / stale replacements), after the host-vs-archive hash agreed, and only when the archive's tool copy can read them back.  -> a log line"""
    fresh = {p: good[p][1] for p in set(todo) | set(free) if p.endswith('.lib') and p in good}
    if not fresh:
        return 'no new libs to store as .zst'
    if not archive_tool_reads_zst():
        return 'libs stay plain: the archive host\'s %s has no zst_plain (not updated yet)' % HOST_TOOL
    try:
        r = run(AGI + ['python3 -I -c %s %s' % (shlex.quote(ZST_LIBS_PY), shlex.quote(base))], json.dumps(fresh), 7200)
        return 'libs stored as .zst: ' + (r.stdout.strip() or ('rc %s %s' % (r.returncode, r.stderr[-120:])))
    except Exception as e:     # noqa: BLE001 -- best effort: the plain files stay, nothing is lost
        return 'lib compress failed (plain kept): ' + type(e).__name__


def archive_host(h, cands, fails, max_bytes=None):
    """-> {path: {file: sha}} for the records whose every file is on the archive and equal to the host copy"""
    try:
        tool = host_tool(h)
    except Exception as e:
        fails.append([h, '*', 'tool', str(e)[:200]]); return {}, {}
    r = run(host_cmd(h, 'python3 -I -c ' + shlex.quote(PROBE) + ' ' + tool), '\n'.join(sorted({c[0]['path'] for c in cands})) + '\n', 1800)
    P = {}
    for ln in r.stdout.splitlines():
        o = json.loads(ln)
        if 'files' in o: o['files'] = metadata_only(o['files'])
        P[o['path']] = o
    files, recfiles = {}, {}
    for c in cands:
        o = P.get(c[0]['path'])
        if not o or 'files' not in o:
            fails.append([h, c[0]['path'], 'probe', (o or {}).get('err', 'no answer')]); continue
        recfiles[c[0]['path']] = {f[0]: f[1] for f in o['files']}
        files.update(recfiles[c[0]['path']])
    if not files: return {}, P
    base = ss.ARCHIVE_ROOT + '/' + h
    lst = '\n'.join(sorted(files)) + '\n'
    hash_ = 'nice -n 10 python3 -I %s hash --base %s' % (HOST_TOOL, shlex.quote(base))
    a0 = json.loads(hash_on_archive(h, hash_, lst, 3600))
    if max_bytes and len(recfiles) > 1:
        # FLOW-CANARY-1121 (COORD): one epyc2 pass of 84 records / 23 GB outlived the 3000 s unit cap every hour from 11-20 05:51, so no record of
        # any later host (epyc7/8/9/10) entered the store for 27 h.  Take the records smallest-first up to max_bytes of NEW bytes (at least
        # one); the rest stay unselected and the caller loops / the next run takes them.
        need = {p: sum(s for f, s in fs.items() if a0.get(f) is None) for p, fs in recfiles.items()}
        keep, tot = {}, 0
        for p in sorted(recfiles, key=lambda p: (need[p], p)):
            if keep and tot + need[p] > max_bytes: break
            keep[p] = recfiles[p]; tot += need[p]
        if len(keep) < len(recfiles):
            say(h, 'chunk: %d of %d records, %.2f GB new of %.2f GB' % (len(keep), len(recfiles), tot / 1e9, sum(need.values()) / 1e9))
        recfiles = keep
        files = {f: s for fs in keep.values() for f, s in fs.items()}
        P = {p: o for p, o in P.items() if p in keep or p not in need}
        lst = '\n'.join(sorted(files)) + '\n'
    todo = [p for p in sorted(files) if a0.get(p) is None]
    free = []
    say(h, 'files', len(files), '%.2f GB' % (sum(files.values()) / 1e9), 'to send', len(todo))
    if todo and not stream(h, base, todo):
        fails.append([h, '*', 'stream failed']); return {}, P
    # FLOW-CANARY-R2 11-21 (COORD item e): a kit re-signed or rewritten in place after its first archive (same absolute path, new content: .kw_inputs.json,
    # signoff.json, logs ...) leaves a STALE archive copy; --skip-old-files never replaced it, so every file of the record stayed "unverified" (intel1 4, intel2 75
    # files) and 57 records never entered the store.  A stale copy is replaced only when NO store entry of this archive lists that path with the archive's sha
    # (an entry that counts it keeps its bytes); then the host copy overwrites it and the verify below hashes both again.
    have_ = [p for p in sorted(files) if a0.get(p) is not None]
    if have_:
        H0 = json.loads(run(host_cmd(h, 'nice -n 15 ionice -c2 -n7 python3 -I %s hash' % tool), '\n'.join(have_) + '\n', 7200).stdout)
        diff_ = [p for p in have_ if H0.get(p) is not None and H0.get(p) != a0.get(p)]
        if diff_:
            ref = set()
            for e in ss.iter_entries():
                if e.get('archive') == ss.ARCHIVE_ROOT + '/' + h:
                    ref.update((f[0], f[2]) for f in e.get('files', []) if len(f) > 2)
            free = [p for p in diff_ if (p.lstrip('/'), a0[p][1]) not in ref and (p, a0[p][1]) not in ref]
            say(h, 'stale archive copies', len(diff_), 'replaceable', len(free))
            if free and not stream(h, base, free, overwrite=True):
                fails.append([h, '*', 'stale-copy overwrite failed']); return {}, P
    A = json.loads(hash_on_archive(h, hash_, lst, 7200))
    H = json.loads(run(host_cmd(h, 'nice -n 15 ionice -c2 -n7 python3 -I %s hash' % tool), lst, 7200).stdout)
    good = {p: A[p] for p in files if A.get(p) is not None and A.get(p) == H.get(p)}
    bad = [p for p in files if p not in good]
    if bad: say(h, 'hash differs on', len(bad), 'files, first', bad[0])
    lib_zst_step(h, base, good, todo, free)
    return good, P


class _ArchiveRtp:
    """the counter's scan code (SCAN_PY) with no host to ask for pins: an archive copy has no routed DEF to fetch pins from (entry pins stay None)"""
    def __init__(self):
        self.SCAN_PY = rtp.SCAN_PY
        self.HOSTS = []

    def fetch_rec_pins(self, recs):
        return {}


def sandbox_runner(local_dir):
    """run a command with <local_dir>/srv bind-mounted at /srv: the archive copy looks exactly like the fleet host's original paths"""
    def run_(cmd, inp=None):
        argv = ['bwrap', '--ro-bind', '/', '/', '--dev-bind', '/dev', '/dev', '--proc', '/proc', '--bind', os.path.join(local_dir, 'srv'), '/srv', 'bash', '-c', cmd]
        return subprocess.run(argv, input=inp, capture_output=True, text=True, timeout=1800)
    return run_


def archive_unit_paths(local_dir):
    """original absolute paths of every sign-off record file (signoff.json / *.signoff.json) of an archive copy rooted at <local_dir>/srv"""
    out = []
    for r, ds, fs in os.walk(os.path.join(local_dir, 'srv')):
        for f in fs:
            if f == 'signoff.json' or f.endswith('.signoff.json'):
                out.append('/' + os.path.relpath(os.path.join(r, f), local_dir))
    return sorted(out)


def sha_file(path):
    h = ss.hashlib.sha256()
    with open(path, 'rb') as fh:
        for b in iter(lambda: fh.read(1 << 24), b''):
            h.update(b)
    return h.hexdigest()


def from_archive(local_dir, host, archive_base, fails, runner=None, ingest=None, tool=None):
    """--from-archive: ingest the SIGNED records of an archive-only copy (e.g. _wave-recovery-1117/<host>).  Same validation as the host path
    (the counter's own scan + collect, the unit = ot-autoclean unit_files, every file sha256-hashed, unsigned records and known ids skipped); the
    entry's origin is host:<original path>, archive = archive_base, ingest.kind = archive-recovery, ingest.source = archive.  -> [new ids]"""
    runner = runner or sandbox_runner(local_dir)
    ingest = ingest or (lambda sh: ss.ingest(host, sh, archive_base, runner=runner, rtp=_ArchiveRtp(), kind='archive-recovery'))
    paths = archive_unit_paths(local_dir)
    if not paths:
        return []
    r = runner('python3 -I -c ' + shlex.quote(PROBE) + ' ' + (tool or LOCAL_TOOL), '\n'.join(paths) + '\n')
    new = []
    for ln in r.stdout.splitlines():
        o = json.loads(ln)
        if 'files' not in o:
            fails.append([host, o['path'], 'probe', o.get('err', 'no answer')]); continue
        sh, bad = {}, []
        for f in o['files']:
            lp = os.path.join(local_dir, f[0].lstrip('/'))
            if not os.path.isfile(lp):
                bad.append(f[0]); continue
            sh[f[0]] = [os.path.getsize(lp), sha_file(lp)]
        if bad:
            fails.append([host, o['path'], 'archive copy lacks %d unit files, first %s' % (len(bad), bad[0])]); continue
        new += ingest(sh)
    return new


def late_aliases(e):
    origin = str(e.get('origin'))
    yield origin
    yield from (str(alias) for alias in e.get('aliases') or [] if str(alias) != origin)


def late_record_key(r):
    if r.get('prov_file') and r.get('flow_tag') and r.get('src_commit'):
        return '%s:%s' % (r.get('scan_host'), r.get('path')), identity(r)
    return None


def late_manifest(recs, store=None):
    """Keep the exact unit file list only when an unversioned entry has a matching scan row."""
    keys = {key for r in recs if (key := late_record_key(r)) is not None}
    fields = ('id', 'name', 'top', 'generated', 'origin', 'aliases', 'files')
    entries = []
    for e in ss.iter_entries(store):
        if e.get('flow_tag') and e.get('src_commit'):
            continue
        k = identity(e)
        if any((alias, k) in keys for alias in late_aliases(e)):
            entries.append(dict({key: e.get(key) for key in fields}, pins=True if e.get('pins') is not None else None))
    return sorted(entries, key=lambda e: e['id'])


def select_late(recs, manifest):
    """-> [(entry, fresh record)]: a stored record that is not versioned whose origin copy now has a versioned provenance (a re-sign that wrote
    PROVENANCE.json after an ingest had already taken its signoff.json).  Origin copy, or (11-09 16:5x, HBM smk so_ho) an alias copy of the same
    sign-off: the ingest took a copy whose PROVENANCE names another host's routed DB (epyc7 signed2 -> intel1 kit), so that copy scans
    unversioned while the alias on the DB's host is versioned; the alias unit is then archived in full as the extra set."""
    by = {}
    for e in manifest:
        if e.get('flow_tag') and e.get('src_commit'): continue        # versioned already (11-09: not 'has any provenance')
        k = (e.get('name'), e.get('top'), str(e.get('generated')))
        for o in late_aliases(e):
            by.setdefault((o, k), e)
    out = []
    for r in recs:
        e = by.get(late_record_key(r))
        if e: out.append((e, r))
    return out


def host_pins(h, r):
    """the counter's pin fetch for one record on its host (routed DEF of its PROVENANCE routed_db first) -> stored form or None"""
    rtp = ss._rtp(); hosts0 = rtp.HOSTS; rtp.HOSTS = [h]
    try:
        return ss.pins_doc(rtp.fetch_rec_pins([dict(r, scan_host=h)]).get((h, r.get('pins_path'))))
    except Exception as x:
        say('pins', h, r.get('path'), str(x)[:200]); return None
    finally:
        rtp.HOSTS = hosts0


def pins_backfill(manifest, pinf=None, setter=None, limit=int(os.environ.get("OT_PINS_BACKFILL_LIMIT", 40)), live=None, tried=None, now=None, retry_s=6 * 3600):
    """FLOW-FLEET-R2 X1 (FABLE-FLOW-0600): a store entry ingested BEFORE its run dir could give pins (10 signed S81 prov_1119 cores: no PROVENANCE.json routed_db yet)
    keeps pins None for ever -- the counter reads the store, so it said 'pins not readable' after FAM-S81-NOWAVE-R1 wrote PROVENANCE.json.  Only 'late provenance' ever filled
    a pin table.  Now: every entry with pins None whose origin is a live host copy is asked again (host_pins: routed DEF of PROVENANCE routed_db first), at most LIMIT per run
    and once per RETRY_S per entry (TRIED {id: time}); a table that comes back is stored with set_pins (an existing one is never replaced).  -> [ids set]"""
    pinf, setter = pinf or host_pins, setter or ss.set_pins
    live = live or LIVE
    tried = {} if tried is None else tried
    now = time.time() if now is None else now
    out, n = [], 0
    for e in manifest:
        if e.get('pins') is not None: continue
        h, _, path = str(e.get('origin') or '').partition(':')
        if h not in live or not path.startswith('/'): continue
        if now - tried.get(e['id'], 0) < retry_s: continue
        if n >= limit: break
        n += 1; tried[e['id']] = now
        r = dict((e.get('scan') or {}), path=path, scan_host=h, direct=True)
        if not r.get('pins_path'): continue
        pins = pinf(h, r)
        # SIGNED-INGEST 12-16: host_pins() returns None both when the host holds no pin table and when the fetch simply came back
        # empty (.get(...) -> None raises nothing, so the except clause never logs).  A run that attempted N candidates and set
        # none therefore logged nothing at all and read exactly like 'there was nothing to do'.  Say which it was, and how many
        # of the limit were really attempted.
        if not pins:
            say('pins backfill: no table', e['id'][:12], h, r.get('pins_path') or path); continue
        if setter(e['id'], pins):
            out.append(e['id']); say('PINS BACKFILL', e['id'][:12], h, path)
    say('pins backfill: attempted', n, 'of limit', limit, 'candidates; set', len(out))
    return out


PINS_TRIED = pathlib.Path.home() / '.local/state/fleet-viz/signed_store_pins_tried.json'


def pin_backfill_manifest(store=None):
    """Entries eligible by pins/origin, in the original ID order for budgeting and retries."""
    return sorted(({key: e.get(key) for key in ('id', 'origin', 'scan')} for e in ss.iter_entries(store)
                   if e.get('pins') is None and str(e.get('origin') or '').partition(':')[0] in LIVE),
                  key=lambda e: e['id'])


def backfill_cli(dry=False):
    try: tried = json.loads(PINS_TRIED.read_text())
    except (OSError, ValueError): tried = {}
    manifest = pin_backfill_manifest()
    say('pins backfill: entries without pins on live hosts', len(manifest))
    if dry: return 0
    done = pins_backfill(manifest, tried=tried)
    try: PINS_TRIED.write_text(json.dumps(tried))
    except OSError: pass
    if done:
        c = run([str(COORD / 'bin/coord-commit.sh'), 'signed-store: pins backfill on %d entries' % len(done)] + [relto(ss.entry_path(i)) for i in done], None, 280)
        say('pins backfill committed', len(done), 'rc', c.returncode)
        return c.returncode
    say('pins backfill: nothing set')
    return 0


def late_pass(late, fails, archive=None, collect=None, pinf=None):
    """archive + verify the unit again (new files only are sent), require every stored file unchanged, then late_provenance"""
    archive = archive or archive_host
    collect = collect or (lambda h, p: json.loads(run(host_cmd(h, 'python3 -I -c ' + shlex.quote(ss.COLLECT_PY)), p + '\n', 300).stdout)[p])
    done = []
    byh = collections.defaultdict(list)
    for e, r in late: byh[r['scan_host']].append((e, r))
    for h, items in byh.items():
        good, P = archive(h, [[r] for e, r in items], fails)
        for e, r in items:
            unit = [f[0] for f in (P.get(r['path']) or {}).get('files', [])]
            # an alias copy (not the origin) has its own paths: none of the stored origin files is in its unit, so the whole alias
            # unit is the new, verified extra set; identity is still the signoff.json sha check below
            alias = '%s:%s' % (h, r['path']) != str(e.get('origin'))
            old = {} if alias else {'/' + f[0]: f[2] for f in e.get('files') or []}
            changed = [p for p, s in old.items() if p not in good or good[p][1] != s]
            # a re-sign's own log (lec.log, signoff.log) is rewritten after the first copy; the archive keeps the first version
            # (never rewritten) and the change is recorded.  Any other stored file that changed refuses.
            logs = [p for p in changed if p.endswith('.log')]
            changed = [p for p in changed if p not in logs]
            newf = [p for p in unit if p not in old]
            if changed:
                fails.append([h, r['path'], 'late: %d stored files changed or unverified, first %s' % (len(changed), changed[0])]); continue
            if any(p not in good for p in newf):
                fails.append([h, r['path'], 'late: new files unverified']); continue
            t = collect(h, r['path'])
            if not t.get('prov'):
                fails.append([h, r['path'], 'late: no PROVENANCE text']); continue
            if ss.hashlib.sha256(t['signoff'].encode()).hexdigest() != e['id']:
                fails.append([h, r['path'], 'late: signoff.json changed']); continue
            pins = (pinf or host_pins)(h, r) if e.get('pins') is None else None
            if ss.late_provenance(e['id'], r, json.loads(t['prov']), ss.ARCHIVE_ROOT + '/' + h,
                                  [[p.lstrip('/'), good[p][0], good[p][1]] for p in sorted(newf)], changed_logs=sorted(logs), pins=pins):
                done.append(e['id']); say('LATE PROVENANCE', e['id'][:12], r['path'])
    return done


def main():
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    lock = open(LOCK, 'w')
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        say('another ingest is running'); return 0
    if '--backfill-pins' in sys.argv:
        return backfill_cli('--dry' in sys.argv)
    if '--sweep-only' in sys.argv:
        fails = []
        add = marker_sweep(fails)
        say('marker sweep: new holds', len(add), 'fails', fails)
        return 1 if fails else 0
    if '--from-archive' in sys.argv:                        # FLEET-OPS-R (COORD 11-16): count archive-only SIGNED records
        a = sys.argv
        arg = lambda k: a[a.index(k) + 1] if k in a else None
        local_dir, host, base = arg('--from-archive'), arg('--host'), arg('--archive-base')
        if not (local_dir and host and base):
            say('usage: --from-archive LOCAL_DIR --host ORIGIN_HOST --archive-base ARCHIVE_DIR [--dry]'); return 2
        fails = []
        new = [] if '--dry' in a else from_archive(local_dir, host, base, fails)
        if '--dry' in a:
            say('dry: sign-off files', len(archive_unit_paths(local_dir)))
        if new:
            rel = [str(pathlib.Path(ss.entry_path(e)).relative_to(COORD)) for e in new]
            c = run([str(COORD / 'bin/coord-commit.sh'), 'signed-store: archive-recovery ingest %s, %d new entries' % (host, len(rel))] + rel, None, 280)
            if c.returncode: fails.append(['coord', host, 'store commit rc %d' % c.returncode])
        say('from-archive', host, 'new', len(new), 'fails', fails)
        return 1 if fails else 0
    dry = '--dry' in sys.argv
    # FLOW-HEALTH-1 11-15 (COORD): the ingest runs where the AGIdock key lives (localhost rtx-pro).  On a host without the key every archive
    # step used to die with a JSONDecodeError after a 7-minute scan, hourly, for three days (the store did not grow after 11-12 19:40).
    if not dry and not os.path.isfile(AGI_KEY):
        msg = 'AGIdock key missing on this host (%s): the signed-store ingest runs on localhost (rtx-pro), not here; nothing done' % AGI_KEY
        say(msg)
        try: LAST.write_text(json.dumps(dict(time=time.ctime(), fails=[[os.uname().nodename, '*', msg]], new=[], dry=dry), indent=1))
        except OSError: pass
        return 2
    t0 = time.time(); fails = []; new = []; unreachable = []; committed = 0; commit = None
    recs = []
    import concurrent.futures as cf
    with cf.ThreadPoolExecutor(len(ORDER)) as ex:
        futs = {ex.submit(rtp.scan_host, h): h for h in ORDER}
        t_scan = time.time()
        for f in cf.as_completed(futs):
            h = futs.pop(f)
            # SIGNED-INGEST 12-16: print the per-host scan wall time beside its budget.  The epyc10 scan crept 753 s -> 926 s over
            # 12 h and then crossed SCAN_SSH_S (1080 s) with no warning at all: a budget with no measured cost printed beside it
            # cannot tell 'fast' from 'about to fail'.
            try:
                r = f.result()
                recs += r
                say('scan ok', h, 'records', len(r), '%.0f s of budget %d s' % (time.time() - t_scan, rtp.SCAN_SSH_S),
                    'PARTIAL' if h in getattr(rtp, 'PARTIAL', ()) else '')
            except Exception as e:
                unreachable.append(h)
                say('SCAN FAILED', h, '%.0f s of budget %d s' % (time.time() - t_scan, rtp.SCAN_SSH_S),
                    type(e).__name__, str(e)[:200])
        del f
    have = stored_identities()
    sel = select(recs, have, time.time())
    say('scanned', len(recs), 'records, store has', len(have), 'identities, new inside %.0f h:' % WINDOW_H, len(sel))
    byh = collections.defaultdict(list)
    for v in sel.values():
        byh[v[0]['scan_host']].append(v)
    if not dry:
        for h in ORDER * 8:                              # one pass per chunk; a host with more than CHUNK_BYTES comes round again
            if not byh.get(h) or time.time() - t0 > DEADLINE_S: continue
            if hour_cap_reached():
                say('hour cap', HOUR_BYTES / 1e9, 'GB reached (sent %.2f GB): no further archive pass this run' % (SENT_TOTAL / 1e9)); break
            try:
                sha, P = archive_host(h, byh[h], fails, CHUNK_BYTES)
            except Exception as e:                      # one host's archive step never aborts the other hosts' records
                fails.append([h, '*', 'archive step: %s: %s' % (type(e).__name__, str(e)[:160])]); say(h, 'ARCHIVE STEP FAILED', type(e).__name__, str(e)[:160]); continue
            for v in byh[h]:
                r = v[0]; o = P.get(r['path']) or {}
                fl = [f[0] for f in o.get('files', [])]
                if not fl: continue
                if any(f not in sha for f in fl):
                    fails.append([h, r['path'], 'unverified']); continue
                try:
                    new += ss.ingest(h, {f: sha[f] for f in fl}, ss.ARCHIVE_ROOT + '/' + h,
                                     aliases={r['path']: ['%s:%s' % (x['scan_host'], x['path']) for x in v]})
                except Exception as e:
                    fails.append([h, r['path'], 'ingest', str(e)[:200]])
            byh[h] = [v for v in byh[h] if not (P.get(v[0]['path']) or {}).get('files')]   # processed (ingested or failed) this pass
            # COUNT-ARCHIVE-2 11-09: commit after every host, so a pass stopped at its time cap keeps what it ingested
            # (the 01:23 pass was killed at 40 min with 84 entries written and none committed)
            fresh = new[committed:]
            if fresh:
                rel = [relto(ss.entry_path(e)) for e in fresh]
                c = run([str(COORD / 'bin/coord-commit.sh'), 'signed-store: hourly ingest %s, %d new entries' % (h, len(rel))] + rel, None, 280)
                commit = max(commit or 0, c.returncode)
                if c.returncode: fails.append(['coord', h, 'store commit rc %d' % c.returncode])
                else: committed = len(new)
            say(h, 'ingested so far', len(new), 'fails', len(fails))
    scanned = len(recs)
    late = select_late(recs, late_manifest(recs))
    del recs
    say('late provenance candidates', len(late), [e['id'][:12] for e, r in late])
    lated = []
    if not dry:
        lated = late_pass(late, fails)
        if lated:
            rel = [relto(ss.entry_path(i)) for i in lated]
            c = run([str(COORD / 'bin/coord-commit.sh'), 'signed-store: late provenance on %d entries' % len(rel)] + rel, None, 280)
            if c.returncode: fails.append(['coord', '*', 'late commit rc %d' % c.returncode])
    if not dry:                                          # FLOW-FLEET-R2 X1: pins of entries ingested before their provenance could give them
        try: backfill_cli()
        except Exception as x: fails.append(['*', '*', 'pins backfill: %s: %s' % (type(x).__name__, str(x)[:160])])
    holds = [] if dry else marker_sweep(fails)
    if not dry:
        try: strap_sweep(fails)
        except Exception as x: fails.append(['*', '*', 'strap sweep: %s: %s' % (type(x).__name__, str(x)[:160])])
    res = dict(holds=holds, late=lated, late_candidates=[e['id'] for e, r in late], time=time.ctime(), secs=int(time.time() - t0), scanned=scanned, selected=len(sel), new=new, fails=fails,
               unreachable=unreachable, commit_rc=commit, dry=dry)
    LAST.write_text(json.dumps(res, indent=1))
    say('DONE new', len(new), 'fails', len(fails), 'unreachable', unreachable, 'commit rc', commit, '%d s' % res['secs'])
    # per-record fails stay listed in last.json; the unit fails only for infrastructure (store commit / a live host unreachable)
    return 1 if commit or [u for u in unreachable if u in LIVE] else 0


if __name__ == '__main__':
    sys.exit(main())
