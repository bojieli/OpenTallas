#!/usr/bin/env python3
"""auto_export.py: every R-MINIMAL sign-off goes to both signed stores with no lane step (AUTO-EXPORT-1118, OWNER r711).

Stores (OWNER export split 11-18: full records on rtx-pro only, AGIdock metadata + web-display export only):
  rtx-pro  /home/ubuntu/signed-export-1114/<die>/<unit>/   + INDEX.tsv   full record: 6_final.{odb,def,spef,v,sdc} + sign-off
           json; pulled by rtx-pro straight from the build host (the hub has no route to rtx-pro)
  AGIdock  /archive/opentallas-signed-1114/<die>/<unit>/   + INDEX.tsv   metadata only: signoff.json and the other sign-off
           json, MANIFEST.json (size + sha256 of every full-record file), display/ (renders + view pack: png/svg/webp,
           LEF, libs, pins/abstract json, layout_dump.json); no DB copy.  Reached from the hub, key ~/.ssh/agidock_ot.

Flow:
  1. hook   signoff.py cmd_run, after signoff.json is written: profile minimal + verdict SIGNED -> one spool file on the
            build host, ~/.local/state/ot-auto-export/spool/<record sha16>.json (host, signoff path, die/element/kind hints
            from OT_EXPORT_DIE / OT_EXPORT_ELEMENT / OT_EXPORT_KIND).  Never fails the sign-off.
  2. drain  hub (intel2) systemd --user timer every 5 min, flock: reads every build host's spool (and, every
            OT_AUTO_EXPORT_SCAN_H hours, a scan of the host's scratch roots for R-MINIMAL SIGNED signoff.json of the last
            OT_AUTO_EXPORT_WINDOW_H hours, which catches kits whose bundled signoff.py predates the hook), hashes the files
            on the host, skips any record whose ODB sha256 is already an INDEX row, streams the metadata + display files
            host -> AGIdock <unit>.meta-partial-<ts> (no fleet staging), verifies every sha256 there, renames to <unit>
            (never over an existing dir, never deletes on AGIdock), and lists the unit for rtx-pro.
  3. rtx    rtx-pro cron */5 (`rtx-pull --hub intel2`): streams each listed unit's full record host -> rtx-pro,
            verifies every sha256 against the hub's hashes, appends its INDEX row, reports back to the hub.
  4. index  next drain: appends the AGIdock INDEX row (status RTX-FULL-AGI-META), posts `AUTO-EXPORT <die>/<element>`
            via ~/coord/bin/post.sh, removes the host spool file.
  5. view   (EXPLORER-STORE-R1 11-22) every unit that reaches 'done' is queued for its routed-layout pack: a detached
            `auto_export.py view-packs` worker on the hub cuts it on the build host under ot-run (design_export.py cut,
            IDENTICAL round trip, at most VIEWPACK_PER_HOST per host) and publishes it into the explorer layout store on
            the store host (epyc8 LV_STORE), node id <die>.<t|c>.<element>, so every new sign-off is viewable with no lane step.
  Units exported before the split (ledger state 'agi': full copy already on AGIdock) finish the old way, ARCHIVED-BOTH.
Idempotent: an ODB sha already in the AGIdock INDEX is skipped at every step; the hub ledger keeps per-unit state.
Never modifies or deletes an existing archive file: new units only, <unit>.partial staging, append-only INDEX.

  auto_export.py enqueue SIGNOFF_JSON [--die D] [--element E] [--kind t|c]     (build host; the hook calls this logic)
  auto_export.py drain [--scan] [--list-only] [--hosts h,...] [--budget-s N]    (hub)
  auto_export.py rtx-pull [--hub intel2]                                        (rtx-pro)
  auto_export.py view-packs                                                     (hub; started by finish(), one at a time)
"""
import argparse, uuid, select, signal, collections, concurrent.futures, threading, datetime, fcntl, hashlib, inspect, json, os, re, shlex, shutil, socket, subprocess, sys, time

HOME = os.path.expanduser('~')
STATE = os.environ.get('OT_AUTO_EXPORT_STATE', os.path.join(HOME, '.local/state/ot-auto-export'))
SPOOL_REL = '.local/state/ot-auto-export/spool'
# 12-08: a timer drain ends after WALL_S whatever is left (one drain held the lock 2 h after its budget; intel3 records waited behind it)
WALL_S = float(os.environ.get('OT_AUTO_EXPORT_WALL_S', 900))
SPOOL_POLL_S = float(os.environ.get('OT_AUTO_EXPORT_SPOOL_POLL_S', 300))   # FLOW-FLEET-R1: spools re-read this often while a scan drain runs
AGI_ROOT = '/archive/opentallas-signed-1114'
AGI_BYSHA = '/archive/opentallas-trials-1223/by-sha'      # second place of counted databases, see agi_archive_path
RTX_ROOT = os.environ.get('OT_RTX_ROOT', '/home/ubuntu/signed-export-1114')
AGI = ['ssh', '-i', os.path.join(HOME, '.ssh/agidock_ot'), '-o', 'IdentitiesOnly=yes', '-o', 'ControlPath=none',
       '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=20', 'ubuntu@155.103.253.53']
SSH = ['ssh', '-o', 'ControlPath=none', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=20']
# FLOW-FLEET-R1 11-22 (FABLE-FLOW-0000 F9): intel2 is a build host too (capped); its own spool was never read (45 files, oldest 10:40)
HOSTS = ('intel2', 'epyc7', 'epyc8', 'epyc9', 'epyc10', 'epyc13', 'epyc14', 'intel3')
SPOOL_RETRY_AGE_S = float(os.environ.get('OT_AUTO_EXPORT_SPOOL_RETRY_H', 2)) * 3600   # F9: older -> retried once, then set aside
SPOOL_ASIDE_AFTER_S = 600                                                               # the retry gets at least one more drain
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fleet"))
from not_record import NOT_RECORD   # canary / test runs: never a sign-off of record (one shared predicate with ot_delete_guard)
DIES = ('s81_head', 's81', 'qwen_compute', 'qwen_kvsys', 'hbm')
# TOOLFIX 12-24 (COORD): the short die names the lanes type (`enqueue --die QC`) are aliases of the plan dies (physical/die_plan/<die>/), resolved at ENQUEUE
# time; the drain used to refuse such a record silently ("would be a NEW unit QC/...").  Case-insensitive.
DIE_ALIASES = {'qc': 'qwen_compute', 'compute': 'qwen_compute', 'head': 's81_head', 'hd': 's81_head', 's81head': 's81_head',
               'kv': 'qwen_kvsys', 'kvsys': 'qwen_kvsys', 's81': 's81', 'hbm': 'hbm'}


class UnknownDie(ValueError):
    pass


def canon_die(name):
    """-> the plan die for a die name or alias (None/'' -> None); UnknownDie (a ValueError) naming the accepted names otherwise"""
    if not name:
        return None
    if name in DIES:
        return name
    d = DIE_ALIASES.get(str(name).strip().lower())
    if d:
        return d
    raise UnknownDie('unknown die %r: accepted plan dies %s; aliases %s' % (
        name, ', '.join(DIES), ', '.join('%s=%s' % (k.upper() if len(k) < 5 else k, v) for k, v in sorted(DIE_ALIASES.items()))))
WINDOW_H = float(os.environ.get('OT_AUTO_EXPORT_WINDOW_H', 72))
SCAN_H = float(os.environ.get('OT_AUTO_EXPORT_SCAN_H', 6))
LANE = 'AUTO-EXPORT'
RESERVE_GB = float(os.environ.get('OT_RTX_RESERVE_GB', 0))   # OWNER 12-06: export is never blocked by disk space (0 = no reserve gate; compress still runs below 100 GB)
# OWNER 12-06 (COORD): the small record first.  A host unit's INDEX row (signoff json, hashes, metadata) is written as soon as its small files are copied
# and verified, with no disk or archive dependency; the bulk payload (database, DEF, SPEF, netlist, Liberty/LEF, reports) is copied afterwards, best effort,
# and never blocks the row or the count.  OT_RTX_SMALL_FIRST=0 restores the old all-or-nothing copy.
RTX_WORKERS = int(os.environ.get('OT_RTX_WORKERS', 4))
SMALL_FIRST = os.environ.get('OT_RTX_SMALL_FIRST', '1') != '0'
# TOOLFIX-E 12-21 (R94 item 25): the kit binding files.  The four small ones travel with the signoff json; kit_plan.json (a copy of the whole die plan, 9-300 MB) is rtx-only BULK and
# its path, size and sha256 are recorded in the AGIdock MANIFEST.json.  The files the probe ADDS to the record (u['kit_binding_files']; not those main already carried) are best effort
# after the INDEX row: they are live kit files, edited or removed while a unit is pending.
BULK_SUFFIX = ('.odb', '.def', '.spef', '.v', '.gds', '.lib', '.lef', '.gz', '.zst', '.rpt', '.log', '.png', '.svg', '.webp')
LOST_FILE = os.environ.get('OT_RTX_LOST', os.path.join(os.path.expanduser('~'), '.local/state/ot-auto-export/pending_lost.txt'))


def host_tar(d, fs):
    """the build-host side of every record stream: tar of files fs in dir d, symlinks DEREFERENCED (tar -h).  The drain hashes each listed file
    through its links (open() follows them), so a stream of the links themselves made the store's sha differ (KV-PV-STRAP 12-16: 'sha mismatch on
    AGIdock: land_slots.json, face_guard.json, display/plan_pins.json' for a kit whose views are a symlink farm).  Only regular-file targets
    are ever listed (the probe selects with os.path.isfile and sizes with os.path.getsize, both through the link, under its size caps), so -h
    never walks a linked directory; a link loop or a vanished target makes tar exit non-zero and the stream fails loudly."""
    return 'nice -n 10 tar chf - -C %s %s' % (shlex.quote(d), ' '.join(map(shlex.quote, fs)))


def is_bulk(name):
    return os.path.basename(name).lower().endswith(BULK_SUFFIX) or os.path.basename(name) == 'kit_plan.json'


def kit_binding_strict(environ=None):
    """OT_EXPORT_KIT_BINDING read on the HUB (the build hosts never see the drain's environment; probe_script() substitutes it): '1' or 'true' (any case) = strict, anything else = the default (listing).
    A typo is silently the default; documented in the PR."""
    return str((os.environ if environ is None else environ).get('OT_EXPORT_KIT_BINDING', '')).strip().lower() in ('1', 'true')


def deferred_binding(u):
    """the kit binding files this unit's probe ADDED to the record (u['kit_binding_files']): best effort, after the INDEX row.  A file that was already a record file on main (inputs.sdc,
    a sign-off-dir json) stays verified before the row, wherever its name is on the binding list"""
    return set(u.get('kit_binding_files') or ())


def sha_mismatches(shas, bulk_files, check_dir, stored=None):
    """the files of a pulled unit whose stored sha differs from the hub's.  Exactly the deferred files (bulk_files: the groups copied after the INDEX row) are not counted; every other
    file, including a database that is not deferred (small-first off, stage_only), is compared"""
    stored = stored or stored_sha
    deferred = {f for fs in bulk_files.values() for f in fs}
    return [f for f, s_ in shas.items() if f not in deferred and stored(check_dir, f) != s_]


def said_once(L, record, now=None):
    """True the first time a record is named in the KIT-BINDING ledger (L['kit_binding_said'], bounded like lane_hold_said: entries older than LANE_HOLD_SAY_S are dropped)"""
    now = time.time() if now is None else now
    said = L.setdefault('kit_binding_said', {})
    for k_ in [k_ for k_, t_ in said.items() if now - t_ > LANE_HOLD_SAY_S]:
        del said[k_]
    if record in said:
        return False
    said[record] = now
    return True


def binding_note(L, u, die, el):
    """the one KIT-BINDING log line of a unit (once per record, kept in the ledger), or None.  'kit gone' when its directory does not exist (a sealed job's sandbox path)"""
    miss, over = u.get('kit_binding_missing') or [], u.get('kit_binding_over_cap') or []
    if not (miss or over or u.get('kit_binding_fail')):
        return None
    if not said_once(L, u.get('record')):
        return None
    if u.get('kit_gone'):
        return 'KIT-BINDING %s/%s: kit gone (%s); its binding files are not archived with the record; export not blocked' % (die, el, u.get('kit_gone'))
    return 'KIT-BINDING %s/%s: kit files not archived with the record (missing: %s; over the small-file cap: %s); export %s' % (
        die, el, ', '.join(miss) or '-', ', '.join(over) or '-', 'REFUSED (OT_EXPORT_KIT_BINDING strict)' if u.get('kit_binding_fail') else 'not blocked (OT_EXPORT_KIT_BINDING=1 makes it strict)')


def source_missing(host, files, timeout=60):
    """files [(dir, name)] of a unit that the build host says do not exist.  [] = all there, or the host did not answer (unknown is not lost)."""
    paths = [os.path.join(d, f) for d, f in files]
    cmd = 'for p in %s; do [ -e "$p" ] || echo "$p"; done; echo PROBE-OK' % ' '.join(map(shlex.quote, paths))
    try:
        r = subprocess.run(SSH + [host, cmd], capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.SubprocessError):
        return []
    out = r.stdout.split('\n')
    return [p for p in out if p in paths] if r.returncode == 0 and 'PROBE-OK' in out else []


def mark_lost(key, why, path=None):
    path = path or LOST_FILE
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'a') as f:
        f.write('%s  # %s\n' % (key, why))


RTX_BULK_BUDGET_S = float(os.environ.get('OT_RTX_BULK_BUDGET_S', 3 * 3600))    # TOOLFIX-K: ONE copy_bulk CALL (one directory group of one unit, main or kit binding part) per pass; a partial file resumes in the next pass
RTX_BULK_STALL_S = float(os.environ.get('OT_RTX_BULK_STALL_S', 600))          # no byte for this long: the stream is killed (a 0.27 MB/s copy is slow, a silent one is dead)
RTX_BULK_TRIES = int(os.environ.get('OT_RTX_BULK_TRIES', 6))                  # passes WITHOUT progress after which the hub gives a unit's unfinished bulk up (bulk_lost)
RTX_BULK_SEEN = 64                                                            # receipt pass ids remembered per unit (a bounded list: finish() replays a batch, at most a few passes deep)
RTX_BULK_EOF_WAIT_S = float(os.environ.get('OT_RTX_BULK_EOF_WAIT_S', 60))     # after a clean end of file the ssh client gets this long to exit by itself (it closes stdout first)
# Parts and the record of finished files live in a directory whose name holds 'partial': the local archiver (ot-local-archive-hourly) and signed_compress skip such directories, so an idle
# part is never uploaded under its part name, and the done record is never taken away.
PARTDIR = '.rtx-partial'


def part_path(dest, f):
    return os.path.join(dest, PARTDIR, f.replace('/', '__') + '.part')


def read_done(dest):
    """{file name: sha256 it landed with} of the bulk files finished in this unit (kept, because the local archiver moves a finished file to AGIdock and deletes it here)"""
    try:
        with open(os.path.join(dest, PARTDIR, 'done.json')) as fh:
            got = json.load(fh)
        return got if isinstance(got, dict) else {}
    except (OSError, ValueError):
        return {}


def mark_done(dest, f, sha):
    d = os.path.join(dest, PARTDIR)
    os.makedirs(d, exist_ok=True)
    rec = read_done(dest)
    rec[f] = sha
    tmp = os.path.join(d, 'done.json.tmp')
    with open(tmp, 'w') as fh:
        json.dump(rec, fh, sort_keys=True)
    os.replace(tmp, os.path.join(d, 'done.json'))


def bulk_file_done(dest, f, sha=None):
    """a bulk file that is complete in the unit: recorded as finished with the hub's sha (the archiver may have moved it since), or its sha256 equals the hub's, or (no sha known:
    a deferred kit binding file) it is there or was recorded"""
    rec = read_done(dest)
    if sha:
        return rec.get(f) == sha or stored_sha(dest, f) == sha
    return f in rec or os.path.lexists(os.path.join(dest, f))


def bulk_progress(dest, files, shas):
    """{file: (finished, bytes in its part)}: what a pass changed shows file by file (see grew())"""
    out = {}
    for f in files:
        try:
            nb = os.path.getsize(part_path(dest, f))
        except OSError:
            nb = 0
        out[f] = (bool(bulk_file_done(dest, f, shas.get(f))), nb)
    return out


def grew(before, after):
    """a pass made progress when ANY file got finished or holds more part bytes than before: a DROPPED part (changed source, bad sha) is not progress, and it cannot hide another file's growth"""
    return any((d and not before.get(f, (False, 0))[0]) or nb > before.get(f, (False, 0))[1] for f, (d, nb) in after.items())


def copy_bulk_file(host, src_path, dest, f, sha, deadline, stall_s):
    """one bulk file host -> dest/f, RESUMABLE: bytes append to <dest>/.rtx-partial/<f>.part from the part's size (`tail -c +N` on the source), the sha256 is checked against the hub's
    before the rename; a wrong sha deletes the part (the source changed or the part is bad: next try starts again).  Bounded: `deadline` (epoch) and a stall of stall_s without a byte kill
    the ssh and keep the part.  A directory in the file name is created.  A finished file is recorded (done.json).  -> '' | error text ('source gone' when the source has no such file)"""
    final = os.path.join(dest, f)
    if bulk_file_done(dest, f, sha):
        return ''
    # a stored file that is not the hub's bytes (a truncated file of an old tar stream, an edited one) stays until the verified replacement is renamed over it (os.replace below):
    # a failed pass, a gone source or an exhausted budget never deletes it
    part = part_path(dest, f)
    os.makedirs(os.path.dirname(part), exist_ok=True)
    os.makedirs(os.path.dirname(final), exist_ok=True)
    off = os.path.getsize(part) if os.path.isfile(part) else 0
    proc = subprocess.Popen(SSH + [host, 'nice -n 10 tail -c +%d %s' % (off + 1, shlex.quote(src_path))], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                            start_new_session=True)       # own process group: a kill reaches the shell (and the tail behind it where they are local), not only the ssh
    last, err, clean, out, got = time.time(), '', False, None, off
    try:
        while True:
            now = time.time()
            if now > deadline:
                err = 'budget exhausted (%s kept at %d bytes)' % (f, got)
                break
            if now - last > stall_s:
                err = 'stalled %d s (%s kept at %d bytes)' % (int(now - last), f, got)
                break
            ready, _, _ = select.select([proc.stdout], [], [], min(5.0, max(0.1, deadline - now)))
            if not ready:
                continue
            chunk = os.read(proc.stdout.fileno(), 1 << 22)
            if not chunk:
                clean = True                                  # end of file: the stream is complete, the client is only about to exit
                break
            if out is None:
                out = open(part, 'ab')                        # created with the first byte: a missing source leaves no empty part
            out.write(chunk)
            got += len(chunk)
            last = time.time()
    finally:
        if out is not None:
            out.close()
        if clean:
            try:
                proc.wait(timeout=RTX_BULK_EOF_WAIT_S)       # an ssh client closes stdout a moment BEFORE it exits: never kill it for that
            except subprocess.TimeoutExpired:
                pass
        if proc.poll() is None:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except OSError:
                proc.kill()
        proc.stdout.close()
        rc = proc.wait()
    if err:
        return err
    if rc == 1 and got == off:
        return 'source gone (%s)' % f                          # tail: No such file (ssh itself says 255)
    if rc:
        return 'source rc %s (%s)' % (rc, f)
    landed = stored_sha(os.path.dirname(part), os.path.basename(part))
    if sha and landed != sha:
        os.unlink(part)
        return 'sha mismatch after resume (%s: part dropped, next pass restarts)' % f
    os.replace(part, final)
    mark_done(dest, f, sha or landed)
    return ''


def copy_bulk(host, d, fs, dest, tries=3, wait=30, shas=None, budget_s=None):
    """TOOLFIX-K: one bulk group (routed database, DEF, SPEF, ...) host -> dest, file by file, RESUMABLE and BOUNDED (copy_bulk_file); the budget is for this CALL.  A failed stream is repeated
    at once from where it stopped (the source is deleted soon after its job ends); a budget / stall error is not repeated (the part stays for the next pass) and a source that has no such file
    is not retried or waited for.  -> '' or the last error."""
    shas = shas or {}
    deadline = time.time() + (RTX_BULK_BUDGET_S if budget_s is None else budget_s)
    last = ''
    for f in fs:
        e = ''
        for n in range(tries):
            if n:
                time.sleep(wait)
            try:
                e = copy_bulk_file(host, os.path.join(d, f), dest, f, shas.get(f), deadline, RTX_BULK_STALL_S)
            except Exception as exc:       # noqa: BLE001
                e = str(exc)
            if not e or e.startswith(('budget', 'stalled', 'source gone', 'sha mismatch')) or time.time() > deadline:
                break
        if e:
            last = e
            if e.startswith('budget') or e.startswith('source rc 255') or time.time() > deadline:
                break                                         # out of time, or the host does not answer (ssh rc 255): the rest of the group would wait the same, per file
    return last if any(not bulk_file_done(dest, f, shas.get(f)) for f in fs) else ''


def pending_lost(path=None):
    """unit keys '<die>/<unit>' whose source is gone (terminated host / unreadable): the record stays pending, never retried"""
    try:
        return {ln.split('#')[0].strip() for ln in open(path or LOST_FILE) if ln.split('#')[0].strip()}
    except OSError:
        return set()
SRC_TAG = 'AUTO-EXPORT-1118'


def say(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


# ---- 1. hook / enqueue (build host) -----------------------------------------------------------------------------------
def r_minimal_measured(rec):
    """-> '' or the reason a record's own numbers fail R-MINIMAL (SHARED-GATES 11-29, FABLE-FLOW 2.25).  In an INDEX row FF is checks.hold_ff.wns_ps, the
    HOLD slack at the FF corner (TT is checks.setup_tt.wns_ps, setup).  R-MINIMAL: route DRC 0, TT setup >= -42 ps, INTERNAL FF hold >= 0.  A hold
    miss that starts only at input ports is deferred to the parent (hold_ff.verdict PASS + port_only_needs_parent, tools/fleet/count_signoff.py
    legacy_rminimal), so a negative hold_ff.wns_ps is refused unless the record itself says it is port-only and passed.  Unmeasured numbers do not
    refuse here (the sign-off judge already stamped the verdict); a definite violation does.  Same text is inside PROBE (remote unit())."""
    masked = timing_masked(rec)
    if masked:
        return masked
    ch = rec.get('checks') or {}
    def num(x):
        try:
            x = float(x)
        except (TypeError, ValueError):
            return None
        return x if abs(x) < 1e6 else None
    st, hf = ch.get('setup_tt') or {}, ch.get('hold_ff') or {}
    tt, ff = num(st.get('wns_ps')), num(hf.get('wns_ps'))
    drc = (ch.get('drc') or {}).get('count') if isinstance(ch.get('drc'), dict) else (rec.get('route') or {}).get('drc')
    if drc is not None and num(drc) not in (None, 0.0):
        return 'DRC %s != 0' % drc
    if tt is not None and tt < -42.0:
        return 'TT setup %s < -42 ps' % tt
    if ff is not None and ff < 0.0 and not (hf.get('verdict') == 'PASS' and hf.get('port_only_needs_parent') is True):
        return 'FF hold %s < 0 (internal)' % ff
    return ''


def timing_masked(rec):
    """COORD 12-03: an endpoint with no timing constraint has not passed timing.  -> '' or why the record's timing is incomplete: unconstrained
    endpoints, or an sdc_lint finding that removes or masks timing.  A lint finding that only says the linter could not read a line (parse / unknown
    non-exception command) or a period within 832.5..833.5 ps is report-only, and only while the STA's own unconstrained check passed."""
    import re
    ch = rec.get("checks") or {}
    un = ch.get("unconstrained") if isinstance(ch.get("unconstrained"), dict) else {}
    sl = ch.get("sdc_lint") if isinstance(ch.get("sdc_lint"), dict) else {}
    said = {str(r).partition(":")[0].strip() for r in rec.get("reasons") or [] if not str(r).partition(":")[2].strip().startswith("NOT RUN")}
    if un.get("verdict") == "FAIL" or "unconstrained" in said:
        return "unconstrained endpoints"
    if sl.get("verdict") != "FAIL" and "sdc_lint" not in said:
        return ""
    exceptions = ("set_false_path", "set_multicycle_path", "set_max_delay", "set_min_delay", "set_disable_timing", "set_clock_groups", "set_case_analysis")
    errors = sl.get("errors")
    if not errors or un.get("verdict") != "PASS":
        return "sdc_lint FAIL without a readable finding list or a passing unconstrained check"
    for e in map(str, errors):
        if (e.startswith("parse (fail-closed)") or e.startswith("forbidden / unknown")) and not any(x in e for x in exceptions):
            continue
        m = re.match(r"units/relaxation: clock \S+ period ([0-9.]+) x 1 ps", e)
        if m and 832.5 <= float(m.group(1)) <= 833.5:
            continue
        return "sdc_lint: " + e[:160]
    return ""


def metadata_only_pass(rec):
    """OWNER 12-03: sign off = timing pass & DRC 0 & detailed route exported to the web explorer.  True when the record's own numbers pass (TT
    setup >= -42 ps, internal FF hold clean, route DRC 0, all three measured, not timed at a relaxed clock) and no physical-defect check failed
    (full merged-layout DRC FAIL: OWNER 11-30; power-grid FAIL: unpowered cells / macros).  Verdict string, profile and every other check or reason
    (probe-through, port hold, LEC, drv, clock census, face guard, lint ...) are reported beside the record and never block.
    The same text runs on the build hosts (embedded in PROBE), so no percent formatting here."""
    ch = rec.get("checks") or {}
    def num(x):
        try:
            x = float(x)
        except (TypeError, ValueError):
            return None
        return x if abs(x) < 1e6 else None
    def get(name):
        return ch.get(name) if isinstance(ch.get(name), dict) else {}
    tt, ff = num(get("setup_tt").get("wns_ps")), num(get("hold_ff").get("wns_ps"))
    drc = num(get("drc").get("count"))
    if drc is None:
        drc = num((rec.get("route") or {}).get("drc"))
    ih = rec.get("internal_hold") or {}
    if ih.get("complete"):
        internal = ih.get("violators") == 0
    else:
        internal = ff is not None and (ff >= 0.0 or (get("hold_ff").get("verdict") == "PASS" and get("hold_ff").get("port_only_needs_parent") is True))
    if tt is None or tt < -42.0 or drc != 0.0 or not internal:
        return False
    if timing_masked(rec):
        return False
    period = num(rec.get("signed_period_ps"))
    if period is not None and not 832.5 <= period <= 833.5:
        return False
    physical = ("pg_connectivity", "route_layer")     # OWNER 12-06: merged-layout DRC is stage 3 and never gates the stage-1 export (the count still needs its PASS row)
    for name, c in ch.items():
        if name in physical and isinstance(c, dict) and c.get("verdict") == "FAIL":
            return False
    for reason in rec.get("reasons") or []:
        name, _, rest = str(reason).partition(":")
        if name.strip() in physical and not rest.strip().startswith("NOT RUN"):
            return False
    return True


def routed_tier_pass(rec, receipt_ok=False):
    """Apply the shared tier rule, including the historical per-record exception."""
    return routed_tier_check(rec, receipt_ok=receipt_ok)


def codex_lift_rows():
    """the lanes/CODEX-DNC-LIFT.tsv rows (codex_lift.read_lift); in the host probe, the hub's rows sent with the script (probe_script)"""
    return read_lift() if CODEX_LIFT is None else CODEX_LIFT


def record_of(so):
    try:
        with open(so, "rb") as fh:
            r = json.loads(fh.read())
        return r if isinstance(r, dict) else {}
    except (OSError, ValueError):
        return {}


def plan_errors_defect(so):
    """PLAN-SCOPE 12-24 (COORD): a kit generated with OT_PLAN_VALIDATE_SCOPE=type carries DO_NOT_COUNT_PLAN_ERRORS (the die plan has port-geometry errors that were set
    aside for the trial).  -> the marker path when it lies beside the sign-off, in its parent or in the parent's parent (the kit dir); else ''.  Never lifted, not
    even for a counted record: nothing generated on a plan with set-aside errors is exported for count."""
    sod = os.path.dirname(os.path.realpath(so))
    for d in (sod, os.path.dirname(sod), os.path.dirname(os.path.dirname(sod))):
        p = os.path.join(d, "DO_NOT_COUNT_PLAN_ERRORS")
        if os.path.isfile(p):
            return p
    return ""


def marker_defect(so, lift=None, rec=None):
    """OWNER 12-03: a DO_NOT_COUNT marker or a diagnostic receipt beside a sign-off no longer blocks by being there.  -> the marker text when it
    names a real defect (known defect, unpowered / open supply, power rail, proven LEC difference, short) or a canary copy; else ''.
    EXPORT-NOW 12-15 (OWNER 12-13 Codex lift): the Codex private-canary marker of a record whose database sha256 is lifted in
    lanes/CODEX-DNC-LIFT.tsv does not block (codex_lift.codex_lift_hit; the drain re-checks the hashed database).
    The same text runs on the build hosts (embedded in PROBE)."""
    sod = os.path.dirname(os.path.realpath(so))
    texts = []
    for d in (sod, os.path.dirname(sod)):
        try:
            with open(os.path.join(d, "DO_NOT_COUNT"), errors="replace") as fh:
                texts.append(fh.read(4000))
        except OSError:
            pass
    if texts and codex_lift_hit(sod, record_of(so) if rec is None else rec, codex_lift_rows() if lift is None else lift):
        texts = []           # every marker here is the Codex marker and the database is lifted: the evidence gates decide
    try:
        with open(os.path.join(sod, "SIGNOFF-DIAGNOSTIC-REF.json")) as fh:
            texts.append(str(json.load(fh).get("reason") or ""))
    except (OSError, ValueError, AttributeError):
        pass
    pattern = DEFECT_RE + r"|canary|never export"         # codex_lift.DEFECT_RE: one defect pattern for both
    for t in texts:
        if re.search(pattern, t, re.I):
            return t.strip()[:200]
    return ""


sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "die_plan"))
import export_gate as EG   # noqa: E402  EXPORT-GATE 12-11: the one rule shared with signoff.py
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from routed_tier_check import routed_tier_check  # noqa: E402
import grt_layer_table as GLT    # noqa: E402  GRT-LAYER 12-17: lanes/evidence/GRT-LAYER-FINDINGS.tsv
import codex_lift as CL    # noqa: E402  EXPORT-NOW 12-15: the one reader of lanes/CODEX-DNC-LIFT.tsv, shared with signoff.py
from codex_lift import read_lift, codex_lift_hit, DEFECT_RE   # noqa: E402  (bare names: the same marker_defect text runs in the host probe)
CODEX_LIFT = None          # None: read the lift file here; the host probe gets the hub's rows instead (probe_script)
CODEX_LIFT_HUB = False     # True only in a probe script that carries the hub's rows (it then refreshes the host copy, write_host_lift)


def write_host_lift(rows, path=None):
    """the build host's copy of the lift for the signoff.py hook and a host-side `auto_export.py enqueue` (they cannot read the hub's lanes/):
    ~/.local/state/ot-auto-export/CODEX-DNC-LIFT.tsv, written by the spool probe from the rows the hub sent; rewritten only when it changed,
    atomically.  The reference column cites the hub row (the drain re-reads the hub file for the exported citation)."""
    path = path or os.path.join(os.path.expanduser("~"), ".local/state/ot-auto-export/CODEX-DNC-LIFT.tsv")
    body = "# host copy of hub lanes/CODEX-DNC-LIFT.tsv, written by the auto_export spool probe; do not edit\n" + "".join(
        "\t".join((k, str(v.get("unit") or "").replace("\t", " "), "hub CODEX-DNC-LIFT.tsv:" + str(v.get("line")))) + "\n" for k, v in sorted(rows.items()))
    try:
        with open(path) as fh:
            if fh.read() == body:
                return False
    except OSError:
        pass
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        tmp = path + ".tmp" + str(os.getpid())
        with open(tmp, "w") as fh:
            fh.write(body)
        os.replace(tmp, path)
        return True
    except OSError:
        return False


def codex_lift_info(u_or_hit):
    """the lift fields a spool row / probe unit / ledger unit carries"""
    return {k: u_or_hit.get(k) for k in ('db_sha', 'unit', 'ref', 'file', 'line', 'markers') if u_or_hit.get(k) is not None}


def codex_lift_export_err(u, osha, lift=None):
    """EXPORT-NOW 12-15: a unit the probe let through on the Codex lift is exported only when its hashed 6_final.odb is the lifted sha and the
    hub's lanes/CODEX-DNC-LIFT.tsv still lists it; then u['codex_lift'] carries the hub's lift row (file:line, unit, reference).  -> '' or the refusal"""
    cl = u.get('codex_lift')
    if not cl:
        return ''
    db = cl.get('db_sha') or ''
    if osha != db:
        return 'Codex lift names database %s but the exported 6_final.odb hashes to %s; not exported' % (db[:12], str(osha)[:12])
    if lift is None:
        lift = CL.read_lift_file(CL.hub_lift_path())      # the hub file only: no fallback to a host copy
        if lift is None:
            return 'Codex DO_NOT_COUNT marker and the hub lift file %s is unreadable; not exported' % CL.hub_lift_path()
    row = lift.get(db)
    if not row:
        return 'Codex DO_NOT_COUNT marker and database %s is not in lanes/CODEX-DNC-LIFT.tsv on the hub; not exported' % db[:12]
    u['codex_lift'] = dict(codex_lift_info(row), db_sha=db, markers=cl.get('markers'))
    return ''


NOTREAL_TSV = os.environ.get('OT_NOTREAL_MASTER_TSV', os.path.join(os.path.expanduser('~'), 'coord/lanes/NOTREAL-MASTER.tsv'))


def notreal_err(u, hs):
    """NOTREAL-GATE 12-22 (COORD, review of #768): the host probe read every exported file's own bytes (hash mode, third value = the OT_NOTREAL_* master
    names in it).  -> None, or the mark text when ANY file of the unit (database, netlist, display files) holds such a master, or was not scanned
    (fail closed).  Every die, every tier, counted or not: no exemption, no environment opt-out (export_gate.notreal_mark)."""
    names, unscanned = {}, []
    for d, f in list(u.get('files') or ()) + list(u.get('display') or ()):
        v = hs.get(os.path.join(d, f))
        if not v or v[0] is None:
            continue                       # unreadable files are handled by unreadable() / the display drop
        if len(v) < 3 or not isinstance(v[2], list):
            return EG.notreal_mark(None)
        real = [m for m in v[2] if not m.startswith('UNSCANNED:')]
        if real:
            names[f] = real
        # COORD 12-23: the database itself is never compressed; a kit tarball must be readable as a stream; other compressed files are not refused
        if f == '6_final.odb' and 'UNSCANNED:compressed' in v[2]:
            unscanned.append('%s is compressed' % f)
        if 'UNSCANNED:tar-unreadable' in v[2]:
            unscanned.append('%s is an unreadable tarball' % f)
    if unscanned:
        return 'NOTREAL-NOT-SCANNED ' + '; '.join(sorted(unscanned))
    return EG.notreal_mark(sorted({m for ms in names.values() for m in ms})) if names else None


def notreal_refuse(L, u, hs, list_only=False, tsv=None, now=None):
    """True = the unit is refused (ledger state err, one row in lanes/NOTREAL-MASTER.tsv for the tally's second line); False = clean"""
    why = notreal_err(u, hs)
    if not why:
        return False
    key = '%s:%s' % (u.get('host'), u.get('odb'))
    odb = next((hs.get(os.path.join(d, f)) for d, f in u.get('files') or () if f == '6_final.odb'), None)
    osha = odb[0] if odb else None
    say('NOTREAL-GATE %s: %s; not exported' % (u.get('odb'), why))
    if not list_only:
        L['units'][key] = dict(state='err', err=why, odb_sha=osha, signoff=u.get('signoff'), at=time.time() if now is None else now,
                               tries=3)               # tries 3: not retried until the database changes (a new database is a new key / sha)
        path = tsv or NOTREAL_TSV
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, 'a') as fh:
                fh.write('%s\t%s\t%s\t%s\t%s\n' % (time.strftime('%FT%TZ', time.gmtime()), u.get('host'), u.get('odb'), osha or '-', why.replace('\t', ' ')[:200]))
        except OSError as e:
            say('NOTREAL-GATE: could not append %s: %s' % (path, e))
    return True


def signed_drc_gate(u, osha, die, final_v_sha=None):
    """EXPORT-GATE 12-11 (OWNER rule, review R46-04/06): a NEW HEAD or QC unit is exported as SIGNED only with a drc_truth record bound to the exported
    database sha, real = 0, and no recorded netlist identity that differs from the exported database (export_gate.gate).  -> None or the mark
    ('DRC-FAIL real N', 'DRC-NOT-RUN', 'NETLIST-MISMATCH ...').  Not subject: other dies, counted releases, tier ROUTED.  No opt-out."""
    return EG.gate(u, osha, die, final_v_sha, waived=edge_dismissed())


_EDGE_CACHE = []


def edge_dismissed():
    """COORD 12-23: {sha: markers} the owner's window-edge dismissal rows cover (tally_marks.edge_dismissed, the one check); {} when it cannot be read (fail closed)"""
    if not _EDGE_CACHE:
        try:
            try:
                import tally_marks            # the hub drain runs from the rt tree (all files); the archive host's rtx-pull never gates and does not ship it
            except ImportError:
                raise OSError('tally_marks is not in this install')
            _EDGE_CACHE.append(tally_marks.edge_dismissed(os.path.join(HOME, 'coord/lanes')))
        except Exception as e:           # no table, no waiver: the gate stays as strict as before
            say('edge waiver table not read: %s' % e)
            _EDGE_CACHE.append({})
    return _EDGE_CACHE[0]


RECEIPT_HANDOVER = os.environ.get('OT_RECEIPT_HANDOVER', os.path.join(os.path.expanduser('~'), 'coord/lanes/RECEIPT-HANDOVER.tsv'))


def receipt_handover(path=None):
    """lanes/RECEIPT-HANDOVER.tsv  record sha256 (or a 12+ hex prefix) <tab> lane / why: records an owner lane named for the ROUTED tier although they sit on a
    timing-ECO iteration path.  -> list of prefixes"""
    try:
        return [ln.split('\t')[0].strip() for ln in open(path or RECEIPT_HANDOVER) if ln.strip() and not ln.startswith('#') and len(ln.split('\t')[0].strip()) >= 12]
    except OSError:
        return []


EXPORT_HOLD = os.environ.get('OT_EXPORT_HOLD', os.path.join(os.path.expanduser('~'), 'coord/lanes/EXPORT-HOLD.tsv'))


def export_hold(path=None):
    """lanes/EXPORT-HOLD.tsv  record sha256 (or a 12+ hex prefix) <tab> who / why: records that must not be exported by ANY path (spool, host scan, counted list)
    until the owner rules (COORD 12-12: SIGNED records whose DRC rests on a route-binding receipt).  -> list of prefixes"""
    try:
        return [ln.split('\t')[0].strip() for ln in open(path or EXPORT_HOLD) if ln.strip() and not ln.startswith('#') and len(ln.split('\t')[0].strip()) >= 12]
    except OSError:
        return []


RETIRED_STATUS = ('RETIRED', 'RETRACTED')
MARKER_TIMEOUT_S = 20      # the refusal marker is best effort: a serial 120 s per refusal stalled the drain on an unreachable host


def index_row_retired(r):
    """an INDEX row whose STATUS column is exactly RETIRED / RETRACTED does not hold a unit name; free text (the src column, a note that mentions 'retired')
    never retires a live row"""
    return len(r) > 10 and str(r[10]).strip().upper() in RETIRED_STATUS


def counted_name_blocker(u, rows, osha):
    """-> the INDEX row that makes this scan record a SECOND database of an already exported name, else None.
    COORD R83 (4): a record the host SCAN / ROUTED-kit pass found by itself (via scan / stage1, not counted) whose HASHED database is not one the unit's
    name (die + element) already has an INDEX row for is not exported: a second database of a counted name is a swap and must be explicit, by its lane's
    own enqueue (spool) or the counter (via count).  Rule: ANY INDEX row of the die + element blocks, a ROUTED-tier row too, except a retired / retracted
    row.  kv3_pv_v3ne / v4e 12-18: the scan exported newer ungated 96 nm databases over counted ones.  The SAME database at a new path (the
    SUPERSEDE-RECORD flow) and a first export (no INDEX row of that name) are unaffected.  Repaired databases of a counted name go in by enqueue
    (spool), not by the scan."""
    if u.get('via') not in ('scan', 'stage1') or u.get('counted'):
        return None
    die, el, _kind, _how = infer(u, rows)
    same = [r for r in rows if r[0] == die and r[1] == el and not index_row_retired(r)]
    if same and not any(len(r) > 7 and r[7] == osha for r in same):
        return same[0]
    return None


def counted_name_err(u, rows, osha):
    """-> '' or the reason a scan record is refused as a second database of an exported name (see counted_name_blocker)"""
    r = counted_name_blocker(u, rows, osha)
    if r is None:
        return ''
    return 'unit %s %s already has an exported record %s on another database: the host scan does not export a second database; its lane enqueues it explicitly' % (
        r[0], r[1], str(r[3])[:12])


def refusal_text(u, rows, osha):
    """the text a lane needs: the reason, the blocking INDEX row and the exact enqueue command for this record"""
    r = counted_name_blocker(u, rows, osha)
    die, el, _k, _h = infer(u, rows)
    cmd = 'python3 -I %s enqueue %s --die %s --element %s' % (os.path.abspath(__file__), u.get('signoff'), die, el)
    return ('REFUSED-COUNTED-NAME: record %s (database %s) is a second database of %s %s, which already has INDEX record %s (database %s); the host scan does not '
            'export it.  To export it deliberately, on %s: %s   (a lane that wants it counted also needs its SWAP-ALLOWED.tsv / DIE-BOUND row from COORD)'
            % (str(u.get('record'))[:16], str(osha)[:12], die, el, str(r[3]) if r else '-', str(r[7])[:12] if r else '-', u.get('host'), cmd))


def prune_counted_name_blocked(L, rows):
    """drop the ledger's counted_name_blocked entries that must be re-evaluated: the record has an INDEX row now, or the blocking row retired / left"""
    blocked = L.get('counted_name_blocked') or {}
    for rec in list(blocked):
        ent = blocked[rec]
        if not isinstance(ent, dict):                        # an old-format entry is re-evaluated, never trusted
            del blocked[rec]
            continue
        blocker = ent.get('blocker')
        # an entry whose blocking row has an EMPTY record column cannot be matched back to a row: it is kept (pruning it re-hashed and re-logged every tick);
        # it is re-evaluated when the record gains its own INDEX row
        if any(r[3] == rec for r in rows) or (blocker and not any(r[3] == blocker and not index_row_retired(r) for r in rows)):
            del blocked[rec]


def export_hold_err(u, held=None):
    """-> '' or the reason.  An entry is a record sha256 prefix (that record) or "signed-db:<db sha prefix>" (any SIGNED record of that database,
    present or future: a rerun writes new bytes, so a record prefix alone cannot hold it)."""
    held = export_hold() if held is None else held
    rec = u.get('record')
    db = u.get('odb_sha') or u.get('short_sha')
    for x in held:
        if x.startswith('signed-db:'):
            if u.get('verdict') == 'SIGNED' and isinstance(db, str) and len(x) > 14 and db.startswith(x[len('signed-db:'):]):
                return 'SIGNED record of a database held by lanes/EXPORT-HOLD.tsv until the owner rules; not exported'
        elif isinstance(rec, str) and rec.startswith(x):
            return 'held by lanes/EXPORT-HOLD.tsv until the owner rules; not exported'
    return ''


def receipt_scope_err(u, named=None):
    """OWNER 12-12 / COORD: the receipt rule applies to records NOT on a timing-ECO iteration path (s2close/i<N>_clock|pads|setup|hold, eco, so_out) and to records an
    owner lane named in lanes/RECEIPT-HANDOVER.tsv.  A tier record that is only a tier record through its receipt and sits on such a path is not exported (167 of
    176 records the fleet scan found, 12-12).  -> '' or the reason"""
    if not (u.get('tier_receipt') and u.get('eco_path')):
        return ''
    named = receipt_handover() if named is None else named
    if any(isinstance(u.get('record'), str) and u['record'].startswith(x) for x in named):
        return ''
    return 'receipt-only ROUTED record on a timing-ECO iteration path, not exported (name it in lanes/RECEIPT-HANDOVER.tsv to export it)'


LANE_HOLD_SAY_S = 7 * 24 * 3600


def skip_note(L, u, now=None):
    """pick()'s log line for a unit it skips for its err, or None.  A spool unit is named on every tick (as before).  SCAN-HOLD 12-18: a record its
    lane holds (OT_AUTO_EXPORT=0 marker, unit lane_hold) is named ONCE per record sha256 (ledger lane_hold_said), not on every scan / stage1 tick
    of the 72 h window; the note is repeated after LANE_HOLD_SAY_S if the record is still held, and entries older than that are dropped."""
    if u.get('lane_hold') and isinstance(u.get('record'), str):
        now = time.time() if now is None else now
        said = L.setdefault('lane_hold_said', {})
        for k in [k for k, t in said.items() if now - t > LANE_HOLD_SAY_S]:
            del said[k]
        if u['record'] in said:
            return None
        said[u['record']] = now
        return '%s %s:%s skipped (record %s): %s' % (u.get('via'), u.get('host'), u.get('signoff'), u['record'][:16], u.get('err'))
    if u.get('kit_binding_fail') and isinstance(u.get('record'), str):
        # a strict refusal returns before the die / element are known: name the unit by host and path, once per record
        if not said_once(L, u['record'], now):
            return None
        return 'KIT-BINDING %s %s:%s skipped (strict, OT_EXPORT_KIT_BINDING): %s' % (u.get('via'), u.get('host'), u.get('signoff'), u.get('err'))
    if u.get('via') == 'spool':
        return 'spool %s:%s skipped: %s' % (u.get('host'), u.get('signoff'), u.get('err'))
    return None


def ff_text(u):
    """FF hold figure of a unit for INDEX / post lines; a negative figure that is port-start only says so (FF is the hold slack, input-port starts included)"""
    ff = u.get('ff')
    return '%s (hold, input-port starts only; internal >= 0)' % ff if isinstance(ff, (int, float)) and ff < 0 else ff


def r_minimal_pass(rec):
    return rec.get('profile') == 'minimal' and rec.get('verdict') == 'SIGNED' and not r_minimal_measured(rec)


def enqueue(signoff, rec=None, die=None, element=None, kind=None, spool=None, supersede_die=None, regate_supersede=False):
    """spool one R-MINIMAL SIGNED record; -> spool path or None (not R-MINIMAL PASS / disabled)."""
    if os.environ.get('OT_AUTO_EXPORT', '1') == '0':
        return None
    die = canon_die(die or os.environ.get('OT_EXPORT_DIE') or None)      # an unknown die raises UnknownDie HERE (the enqueue CLI exits 2), never a silent refusal in the drain
    signoff = os.path.realpath(signoff)
    raw = open(signoff, 'rb').read()
    rec = rec if rec is not None else json.loads(raw)
    if marker_defect(signoff, rec=rec):        # the lift is judged on the same record that is spooled
        return None
    if plan_errors_defect(signoff):
        return None
    if not (r_minimal_pass(rec) or metadata_only_pass(rec) or routed_tier_pass(rec, receipt_ok=True)):
        return None
    if not (r_minimal_pass(rec) or metadata_only_pass(rec) or routed_tier_pass(rec)) and re.search(r"/(i[0-9]+_(clock|pads|setup|hold)|so_out|eco)/", signoff):
        return None      # receipt-only tier record on a timing-ECO iteration path: not spooled (named handovers are exported by the drain's host scan)
    sha = hashlib.sha256(raw).hexdigest()
    spool = spool or os.environ.get('OT_AUTO_EXPORT_SPOOL') or os.path.join(HOME, SPOOL_REL)
    os.makedirs(spool, exist_ok=True)
    row = dict(schema='opentallas.auto_export.spool.v1', signoff=signoff, record=sha, host=socket.gethostname(),
               name=rec.get('name'), generated=rec.get('generated'), queued=time.strftime('%Y-%m-%dT%H:%M:%S%z'),
               die=die,
               element=element or os.environ.get('OT_EXPORT_ELEMENT') or None,
               kind=kind or os.environ.get('OT_EXPORT_KIND') or None)
    if supersede_die:                         # WRONG-DIE-SUPERSEDE 12-14: only the explicit flag adds the field (spool schema unchanged otherwise)
        row['supersede_die'] = supersede_die
    if regate_supersede:                      # REGATE-SUPERSEDE 12-18: same field rule; the drain decides on the hashed bytes and the INDEX
        row['regate_supersede'] = True
    hit = codex_lift_hit(os.path.dirname(signoff), rec, codex_lift_rows())
    if hit:                                   # EXPORT-NOW 12-15: audit only; the drain re-checks the lift on the hashed database
        row['codex_lift'] = codex_lift_info(hit)
    p = os.path.join(spool, sha[:16] + '.json')
    # Serialize explicit read/merge/replace with the standalone signoff hook.
    # A pending filename is only a prefix. Never borrow hints across records.
    fd = os.open(spool, os.O_RDONLY | os.O_DIRECTORY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        try:
            with open(p) as f:
                pending = json.load(f)
        except FileNotFoundError:
            pending = None
        if pending is not None:
            if pending.get('record') != sha:
                raise ValueError('pending spool record differs at ' + p)
            for field in ('die', 'element', 'kind'):
                if not row[field]:
                    row[field] = pending.get(field)
            # Do not combine two different supersede operations. A plain
            # refresh must not silently cancel a pending correction.
            if not supersede_die and not regate_supersede:
                for field in ('supersede_die', 'regate_supersede'):
                    if pending.get(field):
                        row[field] = pending[field]
            if pending.get('queued'):
                row['queued'] = pending['queued']
        tmp = p + '.tmp%d' % os.getpid()
        with open(tmp, 'w') as f:
            json.dump(row, f)
        os.replace(tmp, p)
    finally:
        os.close(fd)
    return p


# ---- host probe (runs on a build host over ssh, script on stdin) ------------------------------------------------------
PROBE = r'''
import glob, hashlib, json, os, re, socket, sys, time
# Keep this in sync with the local enqueue predicate. This probe runs on the remote build host.
#METADATA_ONLY_PASS#
mode, arg = sys.argv[1], json.loads(sys.argv[2])
HOME = os.path.expanduser("~"); SPOOL = os.path.join(HOME, %(spool)r)
CACHE = os.path.join(HOME, ".local/state/ot-auto-export/sha_cache.json")
DB = ("6_final.odb", "6_final.def", "6_final.spef", "6_final.v", "6_final.sdc")
TESTY = re.compile(r"/(test_[^/]*|[^/]*pyt-[^/]*|[^/]*pytest[^/]*|fixtures?)/")
HN = socket.gethostname()
def top_of(rec, so):
    for d in (rec.get("inputs", {}).get("kit"), rec.get("inputs", {}).get("orfs")):
        if d and os.path.isfile(os.path.join(d, "config.mk")):
            try:
                m = re.search(r"^\s*export\s+DESIGN_NAME\s*\??=\s*(\S+)", open(os.path.join(d, "config.mk")).read(), re.M)
                if m: return m.group(1)
            except OSError: pass
    return None
def r_minimal_measured(rec):
    masked = timing_masked(rec)
    if masked: return masked.replace("%%", "pct")
    ch = rec.get("checks") or {}
    def num(x):
        try: x = float(x)
        except (TypeError, ValueError): return None
        return x if abs(x) < 1e6 else None
    st, hf = ch.get("setup_tt") or {}, ch.get("hold_ff") or {}
    tt, ff = num(st.get("wns_ps")), num(hf.get("wns_ps"))
    drc = (ch.get("drc") or {}).get("count") if isinstance(ch.get("drc"), dict) else (rec.get("route") or {}).get("drc")
    if drc is not None and num(drc) not in (None, 0.0): return "DRC %%s != 0" %% drc
    if tt is not None and tt < -42.0: return "TT setup %%s < -42 ps" %% tt
    if ff is not None and ff < 0.0 and not (hf.get("verdict") == "PASS" and hf.get("port_only_needs_parent") is True): return "FF hold %%s < 0 (internal)" %% ff
    return ""
def foreign_local_odb(rec, so):
    """True when a foreign-host record's inputs.odb is a local, unmodified-since-the-record 6_final.odb inside the record's own tree (guard rule, see unit())"""
    try:
        inp = rec.get("inputs")
        odb = inp.get("odb") if isinstance(inp, dict) else None
        if (not isinstance(odb, str) or not os.path.isabs(odb) or os.path.basename(odb) != "6_final.odb"
                or os.path.islink(odb) or not os.path.isfile(odb)):
            return False
        ro = os.path.realpath(odb)
        kit = inp.get("kit") if isinstance(inp.get("kit"), str) and os.path.isdir(inp["kit"]) else os.path.dirname(os.path.dirname(os.path.realpath(so)))
        rk = os.path.realpath(kit)
        if rk == "/" or os.path.commonpath((rk, ro)) != rk:
            return False
        if os.path.getmtime(odb) > os.path.getmtime(so) + 2:
            return False
        carried = rec.get("odb_sha256") or inp.get("odb_sha256")
        if carried:
            h = hashlib.sha256()
            with open(odb, "rb") as f:
                for b in iter(lambda: f.read(1 << 22), b""): h.update(b)
            if h.hexdigest() != carried: return False
        return True
    except (OSError, ValueError, AttributeError, TypeError):
        return False
def known_defect(rec, sod, kit, dbd, sha_of):
    """OWNER 11-29: signed off = routed, viewable, passing timing, NO KNOWN DEFECT.  The defect field of an export, from checks that already ran
    (nothing is run here, nothing is blocked): a routed LEC of THIS netlist with proven differences
    (NOT EQUIVALENT with differing points) or with kept registers missing (KEEP FAIL).  UNPROVEN / incomplete / absent LEC is not a defect, and an
    EQUIVALENT proof of the same netlist clears an older failure.  -> (class or '', evidence)"""
    gate = os.path.join(dbd, "6_final.v")
    if not os.path.isfile(gate):
        return "", ""
    gm, gs, found = os.path.getmtime(gate), None, []
    roots = [r for r in (sod, os.path.dirname(sod), kit, os.path.dirname(dbd)) if r and os.path.isdir(r)]
    for q in sorted({p for r in roots for pat in ("lec.json", os.path.join("lec_routed*", "lec.json"), os.path.join("lec", "lec.json"))
                     for p in glob.glob(os.path.join(r, pat))}):
        try:
            j = json.load(open(q))
            ns = j.get("netlist_sha256")
            if ns:                        # the proof names its netlist by sha ...
                gs = gs or sha_of(gate)
                if ns != gs:
                    continue
            else:                         # ... or (older LEC) by path, not older than the netlist; anything else is no evidence against this record
                nl = str(j.get("netlist") or "")
                cand = [nl] if not nl.startswith("/work/") else [os.path.join(k, nl[6:]) for k in (os.path.dirname(os.path.dirname(q)), kit) if k]
                if not (nl and os.path.getmtime(q) >= gm and os.path.realpath(gate) in [os.path.realpath(c) for c in cand]):
                    continue              # /work is the kit directory inside the LEC container
            if not j.get("partition"):
                found.append((os.path.getmtime(q), j, q))
        except (OSError, ValueError, AttributeError):
            continue
    if not found or any(j.get("verdict") == "EQUIVALENT" for _t, j, _q in found):
        return "", ""
    _t, j, q = max(found, key=lambda x: x[0])      # the newest proof of this netlist decides: a later UNPROVEN supersedes an older difference
    c = j.get("counts") or {}
    v = j.get("verdict")
    if v == "NOT EQUIVALENT" and isinstance(c.get("differs"), int) and c["differs"] > 0:
        return "C-LEC-PROVEN-DIFF", "%%s: %%d of %%s compare points proven different" %% (q, c["differs"], c.get("compare_points"))
    if v == "KEEP FAIL":
        return "C-KEPT-REGISTER-MISSING", "%%s: KEEP FAIL (kept registers missing from the netlist)" %% q
    return "", ""
def unit(so, hint=None, counted=False, scan_hold=False):
    # counted=True: the release counter already credits this record (its pending-archive list, or a released hold), so the export judges only the
    # record's own numbers (OWNER 11-29: routed + viewable + passing timing; verdict string / probe-through / port hold / LEC are metadata).
    # scan_hold=True: the caller is a host scan that found the record by itself (mode scan, mode stage1), so a lane's OT_AUTO_EXPORT=0 marker holds it.
    # Opt-in: the spool (the lane enqueued it), the counted list (the counter credits it) and the evidence backfill (already exported) never pass it.
    if plan_errors_defect(so):          # PLAN-SCOPE 12-24: also for a counted record
        return dict(signoff=so, err="plan errors were set aside for this kit (DO_NOT_COUNT_PLAN_ERRORS): " + plan_errors_defect(so))
    if not counted and marker_defect(so):
        return dict(signoff=so, err="marker names a defect / canary: " + marker_defect(so))
    try:
        raw = open(so, "rb").read(); rec = json.loads(raw)
    except Exception as e:
        return dict(signoff=so, err="unreadable: %%s" %% str(e)[:120])
    o = dict(signoff=so, record=hashlib.sha256(raw).hexdigest(), name=rec.get("name"), generated=rec.get("generated"),
             rec_host=rec.get("host"), profile=rec.get("profile"), verdict=rec.get("verdict"), hint=hint or {})
    # SCAN-HOLD 12-18: a stage-1 record written with OT_AUTO_EXPORT=0 (signoff.py auto_export_scan_mark: auto_export.scan false) is not exported by
    # the periodic host scan (mode scan) or the ROUTED-kit pass (mode stage1, which looks only at a kit's NEWEST stage-1 record: a marked newest record
    # holds the kit, an older unmarked record of that kit is not taken instead).  It is exported once its lane enqueues it (spool), or when the release
    # counter credits it (mode counted).  kv3_pv_v3ne 12-18: the scan exported a gated record.  Only an explicit scan false holds (a missing key or any
    # other value does not).  Hashed first, so the drain log names the exact record.
    _ae = rec.get("auto_export") if isinstance(rec, dict) else None
    if scan_hold and isinstance(_ae, dict) and _ae.get("scan") is False:
        o["lane_hold"] = str(_ae.get("reason") or "auto_export.scan false")
        o["err"] = "not enqueued by its lane (" + o["lane_hold"] + "): the host scan does not export it; the lane's own enqueue does"
        return o
    if not counted:       # EXPORT-NOW 12-15: passed the marker check on the Codex lift; the hub checks the hashed database against it (codex_lift_export_err)
        _hit = codex_lift_hit(os.path.dirname(os.path.realpath(so)), rec, codex_lift_rows())
        if _hit:
            o["codex_lift"] = dict(db_sha=_hit["db_sha"], line=_hit.get("line"), markers=_hit["markers"])
    by_rule = metadata_only_pass(rec)     # OWNER 11-29: passes the counting rule, verdict string is metadata
    tier = (not by_rule) and routed_tier_pass(rec, receipt_ok=True)     # OWNER 12-12: a BOUND-RECEIPT DRC count counts for the tier too; TIER-ROUTED 12-06: DRC-open but routed: exported as tier ROUTED, never as signed off
    if not counted and not by_rule and not tier and not (rec.get("profile") == "minimal" and rec.get("verdict") == "SIGNED"):
        o["err"] = "not R-MINIMAL SIGNED"; return o
    _why = "" if (by_rule or tier) else r_minimal_measured(rec)
    if _why:
        o["err"] = "R-MINIMAL measured: " + _why; return o     # SHARED-GATES 11-29 (2.25): never exported as signed
    if rec.get("host") and rec.get("host") != HN:
        # FLOW-FLEET-R1 11-22: the autopilot RELOCATES a signed kit to <host>:.../autopilot/closed/<die>/<item>__<sha>/ (record written on the build host it
        # ran on, often the hub); the original is then gone, and skipping every copy left those sign-offs unexported (pending_archive for 14-19 h).
        # A closed relocation is authoritative: export it; duplicates are still dropped by the ODB sha256 (INDEX / ledger).
        # FLEET-OPS-R5 11-29 (COORD, job 38ac7c6f1e1c): a foreign-host record whose producer kit is gone but whose exact final DB sits on THIS host is
        # the only copy of a signed result (epyc10 kit of slice_station__t42__clcf44e680, producer key-cardinal/intel1 deleted); skipping it left it
        # unexported and the delete guard held the kit.  Accepted by the same rule the delete guard's sealed-return branch uses
        # (ot_delete_guard.own_signed_records: inputs.odb absolute, basename 6_final.odb, not a symlink, a local file, inside the record's own tree), plus
        # (1) the DB is not newer than the record (written before it), (2) a sha256 the record carries for its DB (odb_sha256) must equal the local file's.
        # A record whose DB is not local, is outside its kit, or whose sha does not match is still skipped as a copy.
        if "/autopilot/closed/" not in so and not foreign_local_odb(rec, so):
            o["err"] = "record of host %%s (copy)" %% rec.get("host"); return o
        o["copy_of"] = rec.get("host")
    inp = rec.get("inputs") or {}
    o["bound_dbs"] = [x for x in (rec.get("odb_sha256"), inp.get("odb_sha256"), ((rec.get("checks") or {}).get("short_scan") or rec.get("short_scan") or {}).get("odb_sha256")) if isinstance(x, str)]
    odb = inp.get("odb") or (inp.get("base") and os.path.join(inp["base"], "6_final.odb"))
    if not odb or not os.path.isfile(odb):          # autopilot relocated copy: <dest>/kit/<signoff dir>/ next to <dest>/base/
        d = os.path.dirname(so)
        for _ in range(3):
            d = os.path.dirname(d)
            if os.path.isfile(os.path.join(d, "base", "6_final.odb")):
                odb = os.path.join(d, "base", "6_final.odb"); break
    if (not odb or not os.path.isfile(odb)) and inp.get("design"):
        # a sealed job: the record names paths inside its sandbox; the DB lies beside the sign-off directory, <work>/run/results/<platform>/<design>/base,
        # and was written before the record
        found = [q for q in glob.glob(os.path.join(os.path.dirname(os.path.dirname(so)), "run", "results", "*", glob.escape(str(inp["design"])), "base", "6_final.odb"))
                 if os.path.getmtime(q) <= os.path.getmtime(so) + 2]
        if len(found) == 1:
            odb = found[0]
    if not odb or not os.path.isfile(odb) or os.path.getsize(odb) < 1 << 20:
        o["err"] = "no routed DB %%s" %% odb; return o
    dbd, sod = os.path.dirname(os.path.realpath(odb)), os.path.dirname(so)
    if tier:
        if sha(odb, {})[0] != ((rec.get("checks") or {}).get("short_scan") or rec.get("short_scan") or {}).get("odb_sha256"):
            o["err"] = "tier ROUTED: the short scan is of another database than the exported 6_final.odb"; return o
        o["tier"] = "ROUTED"; o["drc_router"] = (rec.get("checks") or {}).get("drc", {}).get("count")
        o["tier_receipt"] = not routed_tier_pass(rec)      # OWNER 12-12 receipt rule: the DRC count of this tier record comes from a bound receipt
        o["eco_path"] = bool(re.search(r"/(i[0-9]+_(clock|pads|setup|hold)|so_out|eco)/", so))     # a timing-ECO iteration directory
    VLIB = re.compile(r"_(tt|ff)\.lib$")
    if os.path.basename(os.path.realpath(odb)) == "6_final.odb":
        files = [(dbd, f) for f in DB if os.path.isfile(os.path.join(dbd, f))]
    elif os.path.basename(odb) == "6_final.odb":
        # A sealed ECO can give its exact database a canonical symlink in a
        # private base. Keep that member name and archive its bytes. The other
        # conventional base members can be links to the pre-ECO database.
        files = [(os.path.dirname(os.path.abspath(odb)), "6_final.odb")]
        o["odb_expected_sha"] = inp.get("odb_sha256")
    else:
        o["err"] = "routed database has no canonical 6_final.odb member: " + odb
        return o
    # VIEWS-DRC 11-30: the SDC and SPEF the record was timed with travel with it (signed units timed with the kit's constraint.sdc carried no SDC, so
    # their views could not be requalified once the kit was pruned: ot_s81_mu72_lnland_nst, 164 exports)
    for k in ("sdc", "spef"):
        q = inp.get(k)
        if isinstance(q, str) and os.path.isabs(q) and os.path.isfile(q) and os.path.basename(q) not in [x[1] for x in files]:
            files.append((os.path.dirname(q), os.path.basename(q)))
    for f in sorted(os.listdir(sod)):
        p = os.path.join(sod, f)
        if f.endswith(".json") and os.path.isfile(p) and os.path.getsize(p) < 20 << 20 and f not in [x[1] for x in files]:
            files.append((sod, f))
        # VIEW-FF-1125 (Fable 03:35 item 47): the sign-off's own timing models <design>_tt.lib / _ff.lib (signoff.py ETM) travel with the record
        elif VLIB.search(f) and os.path.isfile(p) and f not in [x[1] for x in files]:
            files.append((sod, f))
        # AUTO-CLOSE 12-06: the stage-2 kit capsule (signoff.py stage2_kit_capsule: config.mk, SDC, hooks, macro views) travels with the record as bulk,
        # so stage 2 (timing closure on the routed database) can resume from the archive after the kit dir is gone
        elif f == "stage2_kit.tar.gz" and os.path.isfile(p) and f not in [x[1] for x in files]:
            files.append((sod, f))
    # EVIDENCE-EXPORT-1119 (QC-RING-REBUILD: exports held only 6_final.* + signoff.json, so a signed child's views could not be regenerated once its kit was cleaned): the landing evidence
    # (land_slots.json, face_guard.json, 1_synth.v) and the view pack (export_view output: a view/ or views/ dir next to the record, the DB or the kit) travel with the record, 2 GB cap.
    have_f = set(x[1] for x in files)
    for r in [x for x in (inp.get("kit"), inp.get("base"), dbd) if x and os.path.isdir(x)]:
        for f in ("land_slots.json", "face_guard.json", "1_synth.v"):
            if f not in have_f and os.path.isfile(os.path.join(r, f)):
                files.append((r, f)); have_f.add(f)
        if "1_synth.v" not in have_f:
            for dp, dn, fn in os.walk(r):
                dn[:] = [d for d in dn if d not in ("objects", ".git", "__pycache__")] if dp.count("/") - r.count("/") < 4 else []
                if "1_synth.v" in fn:
                    files.append((dp, "1_synth.v")); have_f.add("1_synth.v"); break
    # TOOLFIX-E 12-21 (R94 item 25): a signed record must carry what the frozen ECO recipe needs once the kit directory is cleaned: constraint.sdc, sdc_lint.json, the kit's
    # config.mk and the plan binding (kit_env_provenance.json, kit_plan.json).  The four small ones (under 20 MB) go to the AGIdock record dir with the signoff json.  kit_plan.json
    # is a copy of the whole die plan (9-300 MB): it is listed as rtx-only bulk (any size) and its path and size are in o["kit_plan"] (sha256 comes with the hash step; the AGIdock
    # MANIFEST.json records all three).  A small file over the cap is "over cap", never "missing".  Missing files are LISTED (kit_binding_missing; the drain logs one KIT-BINDING line)
    # and never block the export (OWNER: export never blocks waves).  Strict (KIT_BINDING_STRICT, the hub's OT_EXPORT_KIT_BINDING substituted by probe_script()): a signed export whose kit
    # directory is still there but lacks a file FAILS (err, printed by a scan).
    kb_missing, kb_over, kb_added = [], [], []
    for f in ("constraint.sdc", "sdc_lint.json", "config.mk", "kit_plan.json", "kit_env_provenance.json"):
        if f in have_f:
            if f == "kit_plan.json":
                d0 = next(x[0] for x in files if x[1] == f); o["kit_plan"] = dict(path=os.path.join(d0, f), size=os.path.getsize(os.path.join(d0, f)))
            continue
        for r in [x for x in (inp.get("kit"), sod, inp.get("base"), dbd) if x and os.path.isdir(x)]:
            q = os.path.join(r, f)
            if not os.path.isfile(q):
                continue
            if f == "kit_plan.json":
                files.append((r, f)); have_f.add(f); kb_added.append(f); o["kit_plan"] = dict(path=q, size=os.path.getsize(q)); break
            if os.path.getsize(q) < 20 << 20:
                files.append((r, f)); have_f.add(f); kb_added.append(f); break
            kb_over.append(f); break
        else:
            kb_missing.append(f)
    o["kit_binding_missing"] = kb_missing
    o["kit_binding_over_cap"] = kb_over
    o["kit_binding_files"] = kb_added          # only these are best effort in the pull and on AGIdock: files already in the record on main stay verified
    if inp.get("kit") and not os.path.isdir(inp["kit"]):
        o["kit_gone"] = str(inp["kit"])
    if kb_missing and not tier and inp.get("kit") and os.path.isdir(inp["kit"]) and KIT_BINDING_STRICT:
        o["kit_binding_fail"] = True      # a scan prints an errored unit only when it is lane-held or this: the drain then logs the skip with its reason
        o["err"] = "kit binding files missing (the frozen ECO recipe cannot repair this unit once the kit is cleaned): " + ", ".join(kb_missing); return o
    # LEC-R2 11-26 (P-LEC-PROOF-GAP sub-cause routed-LEC-not-exported; sle_hc0 cl38badc56 1a425d2f175f: its routed EQUIVALENT lec.json sat in the kit as
    # lec_routed_relec1122/lec.json, was never copied, and the count audit read MISSING / AT-RISK): the newest EQUIVALENT routed lec.json of the kit travels with the
    # record as lec.json (the name export_restore reads), unless the sign-off directory already carries one.  Same acceptance as kit_wave pp: verdict EQUIVALENT, not older
    # than 6_final.v; identity: the kit's own routed 6_final.v has the size of the exported one (else "mtime").  Its sha is added to INDEX-LEC.tsv by the rtx-pro drain.
    lec_info = None
    if "lec.json" not in have_f:
        cands = []
        for r in [x for x in (inp.get("kit"), os.path.dirname(sod), sod, os.path.dirname(dbd)) if x and os.path.isdir(x)]:
            for pat in ("lec_routed*", "lec"):
                for q in glob.glob(os.path.join(r, pat, "lec.json")):
                    try:
                        j = json.load(open(q))
                    except (OSError, ValueError):
                        continue
                    if j.get("netlist_sha256") and os.path.isfile(os.path.join(dbd, "6_final.v")) and j["netlist_sha256"] != sha(os.path.join(dbd, "6_final.v"), {})[0]:
                        continue                       # a proof of another netlist is no proof of this record
                    if j.get("verdict") == "EQUIVALENT" and os.path.getsize(q) < 20 << 20 and os.path.isfile(os.path.join(dbd, "6_final.v")) \
                            and os.path.getmtime(q) >= os.path.getmtime(os.path.join(dbd, "6_final.v")):
                        cands.append((os.path.getmtime(q), q, j, r))
        if cands:
            _, q, j, r = max(cands, key=lambda c: c[0])
            nl = glob.glob(os.path.join(r, "run", "results", "*", "*", "base", "6_final.v"))
            same = bool(nl) and any(os.path.getsize(x) == os.path.getsize(os.path.join(dbd, "6_final.v")) for x in nl)
            files.append((os.path.dirname(q), "lec.json")); have_f.add("lec.json")
            lec_info = dict(src=q, verdict="EQUIVALENT", counts=j.get("counts"), identity="size" if same else "mtime")
    # OWNER 11-29 ~22:20 (supersedes the COORD 11-29 EQUIVALENT-only export gate): the LEC status is metadata of the record, never an exclusion and
    # never overwritten.  lec_status = the proof beside the record, else the newest routed lec.json of the kit, else NONE.
    lec_status = "EQUIVALENT" if lec_info else None
    if lec_status is None:
        own = [os.path.join(sod, "lec.json")] + [q for r in (inp.get("kit"), os.path.dirname(sod)) if r and os.path.isdir(r)
               for pat in ("lec_routed*", "lec") for q in glob.glob(os.path.join(r, pat, "lec.json"))]
        own = [q for q in own if os.path.isfile(q)]
        if own:
            q = own[0] if own[0] == os.path.join(sod, "lec.json") else max(own, key=os.path.getmtime)
            try:
                lec_status = str(json.load(open(q)).get("verdict") or "NO-VERDICT")
            except (OSError, ValueError, AttributeError):
                lec_status = "UNREADABLE"
        else:
            lec_status = "NONE"
    vt = 0
    for vr in [x for x in (os.path.join(sod, "view"), os.path.join(sod, "views"), os.path.join(os.path.dirname(sod), "view"), os.path.join(os.path.dirname(sod), "views"),
                           os.path.join(dbd, "view"), os.path.join(dbd, "views"), os.path.join(inp.get("kit") or "/nonexistent", "views")) if os.path.isdir(x)]:
        for dp, dn, fn in os.walk(vr):
            for f in fn:
                q = os.path.join(dp, f)
                if os.path.isfile(q) and vt + os.path.getsize(q) < 2 << 30:
                    rel = os.path.basename(vr) + "/" + os.path.relpath(q, vr)
                    if rel not in have_f:
                        files.append((os.path.dirname(vr), rel)); have_f.add(rel); vt += os.path.getsize(q)
    disp, taken, tot, vtot = [], set(), 0, 0
    DISP = re.compile(r"\.(png|svg|webp|jpe?g|lef|lib|lib\.gz)$|(^|_)(pins|abstract|layout_dump|bb)\.(json|v)$|_bb\.v$")
    roots = [sod, os.path.dirname(sod), dbd, inp.get("kit"), os.path.join(os.path.dirname(sod), "view"), os.path.join(os.path.dirname(sod), "views"),
             os.path.join(os.path.dirname(dbd), "view")]
    for r in [r for i, r in enumerate(roots) if r and os.path.isdir(r) and r not in roots[:i]]:
        for dp, dn, fn in os.walk(r):
            dn[:] = [d for d in dn if d not in ("objects", "logs", "results", "work", "tmp", ".git", "__pycache__")] if dp.count("/") - r.count("/") < 2 else []
            for f in fn:
                q = os.path.join(dp, f); rel = os.path.relpath(q, r)
                rq = os.path.realpath(q)
                if not DISP.search(f) or rel in taken or rq in taken or not os.path.isfile(q): continue
                z = os.path.getsize(q)
                if VLIB.search(f) and r in (sod, os.path.join(os.path.dirname(sod), "view"), os.path.join(os.path.dirname(dbd), "view")):
                    # VIEW-FF-1125: the view's own TT/FF Liberty is the view pack, not a render: its own 1 GB budget, no 50 MB file cap
                    if vtot + z > 1 << 30: continue
                    taken.update((rel, rq)); vtot += z; disp.append((r, rel)); continue
                if z > 50 << 20 or tot + z > 300 << 20: continue
                taken.update((rel, rq)); tot += z; disp.append((r, rel))
    tt = ((rec.get("checks") or {}).get("setup_tt") or {}).get("wns_ps")
    ff = ((rec.get("checks") or {}).get("hold_ff") or {}).get("wns_ps")
    o.update(probe=bool(rec.get("probe")))
    # EXPORT-GATE 12-11 (R46-06): every drc_truth result the record or its directories carry, for the hub-side signed gate (judged there by database sha)
    cands = [(rec.get("checks") or {}).get("drc_truth")]
    for dd in sorted(set((sod, dbd))):
        for q in sorted(glob.glob(os.path.join(dd, "drc_truth*.json")))[:8]:
            try: j = json.load(open(q))
            except (OSError, ValueError): continue
            cands.append(j.get("drc_truth") if isinstance(j, dict) and isinstance(j.get("drc_truth"), dict) else j)
    # LOAD-BOX 12-22: a record made with the load-box rule (drc_truth OT_DRC_TRUTH_LOAD_BOX=1) says so; export_gate does not take it as measured
    o["drc_truth"] = [dict(odb_sha256=t.get("odb_sha256"), real_candidates=t.get("real_candidates"), error=t.get("error"),
                           **({"load_box": True} if ("load_box" in t or "class_l" in t) else {})) for t in cands if isinstance(t, dict)]
    nl_sha, nl_cnt = [], []
    for q in sorted(set(glob.glob(os.path.join(sod, "lec.json")) + [x for kk in (inp.get("kit"),) if kk for pat in ("lec_routed*", "lec") for x in glob.glob(os.path.join(kk, pat, "lec.json"))]))[:8]:
        try: j = json.load(open(q))
        except (OSError, ValueError): continue
        if isinstance(j, dict) and j.get("netlist_sha256"): nl_sha.append(j["netlist_sha256"])
    for q in sorted(glob.glob(os.path.join(inp.get("kit") or "/nonexistent", "kit_min_selfcheck*.json")) + glob.glob(os.path.join(sod, "kit_min_selfcheck*.json")))[:4]:
        try: j = (json.load(open(q)) or {}).get("netlist") or {}
        except (OSError, ValueError, AttributeError): continue
        if isinstance(j, dict): nl_cnt.append(dict(instances_in_odb=j.get("instances_in_odb"), recorded_cells=j.get("recorded_cells")))
    o["netlist"] = dict(lec_shas=nl_sha, counts=nl_cnt)
    # Only carry a check for this routed database's own ORFS design.
    try:
        _why = []
        layer = checked_grt_layer(inp, odb, _why)
        if layer:
            o["grt_layer"] = layer
        else:
            o["grt_layer_not_checked"] = _why[0] if _why else "not checked"
    except (OSError, ValueError, TypeError, AttributeError) as _e:
        o["grt_layer_not_checked"] = "the check record could not be read: " + type(_e).__name__   # Missing or unreadable evidence never blocks export.
    o["short_sha"] = ((rec.get("checks") or {}).get("short_scan") or rec.get("short_scan") or {}).get("odb_sha256")
    o["routed_ok"] = bool(routed_tier_pass(rec, receipt_ok=True))
    o["drc_count"] = (rec.get("checks") or {}).get("drc", {}).get("count") if isinstance((rec.get("checks") or {}).get("drc"), dict) else None
    drv = (rec.get("checks") or {}).get("drv")
    if isinstance(drv, dict) and drv.get("verdict") == "FAIL":
        o["drv_info"] = json.dumps(drv.get("failing") or drv.get("by_corner") or "FAIL", sort_keys=True, separators=(",", ":"))[:200]
    cls, why = known_defect(rec, sod, inp.get("kit"), dbd, lambda p: sha(p, {})[0])
    if cls and by_rule and not counted and rec.get("verdict") != "SIGNED":
        o["err"] = "known defect {}: {}".format(cls, why[:200]); return o     # never exported on the counting rule with a measured defect
    if cls:
        o.update(known_defect=cls, defect_evidence=why[:400])
    o.update(odb=os.path.realpath(odb), odb_size=os.path.getsize(odb), odb_mtime=os.path.getmtime(odb), files=files,
             display=disp, top=top_of(rec, so), tt=tt, ff=ff, drc=((rec.get("route") or {}).get("drc")), lec=lec_info, lec_status=lec_status)
    return o
def checked_grt_layer(inp, odb, why=None):
    why = why if why is not None else []
    def no(r):
        why.append(r)
        return None
    kit, db_sha = inp.get("kit"), inp.get("odb_sha256")
    if not kit or not db_sha:
        return no('no kit or no odb sha256 in the record')
    check = os.path.join(kit, "GRT_LAYER_CHECKED.json")
    if os.path.islink(check):
        return no('GRT_LAYER_CHECKED.json is a symlink (not read)')
    if not os.path.isfile(check):
        return no('the kit has no GRT_LAYER_CHECKED.json (the check did not run or did not finish, or the kit predates the check)')
    parts = os.path.relpath(odb, kit).split(os.sep)
    if (len(parts) != 6 or parts[:3] != ["run", "results", "asap7"] or parts[4] != "base"
            or parts[5] != "6_final.odb" or (inp.get("design") and inp["design"] != parts[3])):
        return no('the exported database is not run/results/asap7/<design>/base/6_final.odb of the kit')
    rel = os.path.join("run", "logs", "asap7", parts[3], "base", "5_1_grt.log")
    log = os.path.join(kit, rel)
    if glob.glob(os.path.join(glob.escape(kit), "run", "logs", "asap7", "*", "base", "5_1_grt.log")) != [log]:
        return no('the kit does not have exactly one 5_1_grt.log for this design')
    if os.path.realpath(log) != os.path.join(os.path.realpath(kit), os.path.relpath(log, kit)):
        return no('the GRT log is reached through a symlink')
    if os.path.realpath(odb) != os.path.join(os.path.realpath(kit), os.path.relpath(odb, kit)):
        return no('the exported database is reached through a symlink')
    with open(check) as fh:
        g = json.load(fh)
    if g.get("schema") == "opentallas.grt_layer_checked.v1" and not g.get("final_odb_sha256"):
        return no('the check recorded no database hash: ' + str(g.get('final_odb_why') or 'no reason recorded (a check older than the reason field)'))
    if (g.get("schema") != "opentallas.grt_layer_checked.v1" or g.get("checked") != "yes"
            or g.get("final_odb_sha256") != db_sha
            or g.get("log_rel") != rel or g.get("log_mtime_ns") != os.stat(log).st_mtime_ns
            or g["log_mtime_ns"] > os.stat(odb).st_mtime_ns or sha(log, {})[0] != g.get("log_sha256")):
        return no('the record does not match the exported database or the log (6_final.odb replaced after the check, a later GRT run, or mtimes not preserved by a copy)')
    configs = {name: sha(os.path.join(kit, name), {})[0] for name in ("config.mk", "run_kit.sh")
               if os.path.isfile(os.path.join(kit, name))}
    if (not configs or configs != g.get("config_shas")
            or any(os.stat(os.path.join(kit, name)).st_mtime_ns > g["log_mtime_ns"] for name in configs)):
        return no('config.mk / run_kit.sh differ from the compared run or are newer than its log')
    return dict(finding=g.get("finding"), effective=g.get("effective"), grt_0021=g.get("grt_0021"),
                kit=kit, log_sha256=g["log_sha256"], odb_sha256=db_sha)
NR_RX = re.compile(rb"OT_NOTREAL_[A-Za-z0-9_]*")
# NOTREAL-TARBALL 12-24: inline copy of export_gate.NOTREAL_SOURCE_SUFFIXES / notreal_member_is_source / notreal_reduce (this script runs standalone on the hosts);
# test_auto_export_notreal_1222.py pins this copy to export_gate.  NOTREAL-SOURCE-SCAN 12-24: a tarball member that is tool source is scanned too, but
# there the bare prefix OT_NOTREAL_ alone is ignored (the kit's own signoff.py holds the regex text OT_NOTREAL_[A-Za-z0-9_]*); a real name refuses.
NR_SRC = (".py", ".pyc", ".sh", ".bash", ".tcl", ".md", ".rst", ".txt", ".html", ".htm", ".mk")
def nr_is_source(name):
    base = str(name).rsplit("/", 1)[-1]
    return base.endswith(NR_SRC) or base in ("Makefile", "makefile")
def nr_reduce(found):
    found = set(found)
    return sorted(n for n in found if not any(m != n and m.startswith(n) for m in found))
def comp_magic(h):
    # gzip / zstd / xz / zip, and bzip2 only with its full block header (a plain file starting with BZh is not bzip2)
    return (h[:3] == b"\x1f\x8b\x08" or h[:4] == b"\x28\xb5\x2f\xfd" or h[:6] == b"\xfd7zXZ\x00" or h[:4] == b"PK\x03\x04"
            or (h[:3] == b"BZh" and len(h) >= 10 and h[3:4] in b"123456789" and h[4:10] == b"1AY&SY"))
def sha(p, cache):
    # one read pass: the sha256 AND the OT_NOTREAL_* master names in the file's own bytes (export_gate.notreal_scan_file, same rule; third value).
    # COORD 12-23: a .tar.gz / .tgz (stage2_kit.tar.gz travels with every kit export) is read as a STREAM: member names and the bytes of every member are scanned;
    # an unreadable tarball is the pseudo-name UNSCANNED:tar-unreadable; any other compressed file is UNSCANNED:compressed (the drain refuses it only as the database)
    st = os.stat(p); k = "%%s|%%d|%%d" %% (p, st.st_size, int(st.st_mtime)); kn = k + "|NR4"
    if k not in cache or kn not in cache:
        h = hashlib.sha256(); found = set(); tail = b""; first = b""
        with open(p, "rb") as f:
            for b in iter(lambda: f.read(1 << 22), b""):
                if not first: first = b[:16]
                h.update(b); w = tail + b; found.update(m.group(0).decode() for m in NR_RX.finditer(w)); tail = w[-160:]
        if p.endswith((".tar.gz", ".tgz")):
            import tarfile
            try:
                with tarfile.open(p, "r|gz") as tf:
                    for m in tf:
                        found.update(x.group(0).decode() for x in NR_RX.finditer(m.name.encode()))
                        ef = tf.extractfile(m) if m.isfile() else None
                        t2 = b""; src = nr_is_source(m.name)
                        while ef is not None:
                            b = ef.read(1 << 22)
                            if not b: break
                            w = t2 + b; found.update(x.group(0).decode() for x in NR_RX.finditer(w) if not (src and x.group(0) == b"OT_NOTREAL_")); t2 = w[-160:]
            except Exception:
                found.add("UNSCANNED:tar-unreadable")
        elif comp_magic(first):
            found.add("UNSCANNED:compressed")
        cache[k] = h.hexdigest(); cache[kn] = nr_reduce(found)
    return cache[k], st.st_size, cache[kn]
if mode == "spool" and CODEX_LIFT_HUB:
    write_host_lift(CODEX_LIFT)      # EXPORT-NOW 12-15: the hook on this host sees the hub's Codex lift (refreshed with every spool read)
if mode == "spool":
    for f in sorted(os.listdir(SPOOL)) if os.path.isdir(SPOOL) else ():
        if not f.endswith(".json"): continue
        try:
            with open(os.path.join(SPOOL, f), "rb") as pending:
                raw = pending.read()
                mtime = os.fstat(pending.fileno()).st_mtime
            s = json.loads(raw)
        except Exception: continue
        u = unit(s["signoff"], {k: s.get(k) for k in ("die", "element", "kind", "supersede_die", "regate_supersede") if s.get(k) is not None or k not in ("supersede_die", "regate_supersede")}) if os.path.isfile(s.get("signoff", "")) else dict(signoff=s.get("signoff"), err="signoff.json gone")
        u["spool"] = f
        u["spool_sha"] = hashlib.sha256(raw).hexdigest()
        u["spool_age_s"] = round(time.time() - mtime, 1)
        print(json.dumps(u), flush=True)
elif mode == "counted":
    for so in arg["paths"]:
        u = unit(so, counted=True) if os.path.isfile(so) else dict(signoff=so, err="signoff.json gone")
        print(json.dumps(u), flush=True)
elif mode == "scan":
    cut = time.time() - arg["hours"] * 3600
    import subprocess
    roots = [r for r in arg["roots"] if os.path.isdir(r)]
    cmd = ["nice", "-n", "15", "ionice", "-c3", "find"] + roots + ["(", "-name", ".git", "-o", "-name", "objects", "-o", "-name", "__pycache__", "-o", "-name", "node_modules", ")", "-prune", "-o", "-type", "f", "-name", "signoff.json", "-mmin", "-%%d" %% int(arg["hours"] * 60 + 1), "-print"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    for line in p.stdout:
        so = line.strip()
        rel = next(("/" + so[len(r):] for r in roots if so.startswith(r.rstrip("/") + "/")), so)
        if not so or TESTY.search(rel): continue
        try:
            with open(so, "rb") as f: head = f.read()
            if b'"minimal"' not in head and b'"stage1"' not in head: continue      # STAGE1-PROFILE: stage-1 records (profile stage1, tier ROUTED) are export candidates too
        except OSError: continue
        u = unit(so, scan_hold=True)
        if "err" not in u or u.get("lane_hold") or u.get("kit_binding_fail"): print(json.dumps(u), flush=True)     # SCAN-HOLD: a lane-held record is reported (the drain logs why), never exported
elif mode == "stage1":
    # STAGE1-PROFILE 12-06 (COORD: a ROUTED kit must always become an exported record without any lane action): for each ROUTED kit path of the
    # wave, the newest stage-1 record as a unit; a routed database with no stage-1 record (the sealed runner could not write / spool it) is
    # reported so the hub launches the record tool (stage1_backfill.py) on this host
    import glob as _g
    for K in arg["paths"]:
        recs = [q for pat in ("stage1*/signoff.json", "*/stage1*/signoff.json", "gen/*/stage1*/signoff.json") for q in _g.glob(os.path.join(_g.escape(K), pat))]
        if recs:
            u = unit(max(recs, key=os.path.getmtime), scan_hold=True); u["kit"] = K
            print(json.dumps(u), flush=True)
            continue
        dbs = [q for pat in ("run/results/*/*/base/6_final.odb", "*/run/results/*/*/base/6_final.odb", "gen/*/run/results/*/*/base/6_final.odb") for q in _g.glob(os.path.join(_g.escape(K), pat))]
        if len(dbs) == 1:
            ni = 0
            try:
                with open(dbs[0][:-4] + ".def", "rb") as fh:
                    for line in fh:
                        if line.startswith(b"COMPONENTS "):
                            ni = int(line.split()[1]); break
            except (OSError, ValueError, IndexError):
                pass
            print(json.dumps(dict(kit=dbs[0].split("/run/results/")[0], needs_stage1=True, odb_gb=round(os.path.getsize(dbs[0]) / 2.0 ** 30, 3), minst=ni / 1e6)), flush=True)
elif mode == "hash":
    try: cache = json.load(open(CACHE))
    except Exception: cache = {}
    out = {}
    for p in arg["paths"]:
        try: out[p] = sha(p, cache)
        except OSError as e: out[p] = [None, str(e)[:120]]
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    tmp = CACHE + ".tmp"; json.dump(cache, open(tmp, "w")); os.replace(tmp, CACHE)
    print(json.dumps(out))
elif mode == "late-lec":
    def verified_late_lec(row):
        si = row["signoff"]
        with open(si, "rb") as fh:
            raw = fh.read()
        if hashlib.sha256(raw).hexdigest() != row["record"]:
            return
        rec = json.loads(raw)
        if rec.get("profile") != "minimal" or rec.get("verdict") != "SIGNED":
            return
        kit = rec.get("inputs", {}).get("kit")
        odb = row["odb"]
        gate = os.path.join(os.path.dirname(odb), "6_final.v")
        if not kit or not os.path.isfile(gate):
            return
        gate_mtime = os.path.getmtime(gate)
        candidates = sorted(glob.glob(os.path.join(kit, "lec_routed*", "lec.json")) +
                            glob.glob(os.path.join(kit, "lec", "lec.json")), reverse=True)
        for q in candidates:
            try:
                stat = os.stat(q)
                if stat.st_size >= 20 << 20 or stat.st_mtime < gate_mtime:
                    continue
                with open(q, "rb") as fh:
                    evidence = fh.read()
                j = json.loads(evidence)
                n = j.get("netlist")
                counts = j.get("counts") or {}
                if (j.get("verdict") != "EQUIVALENT" or j.get("partition") or not isinstance(n, str)
                    or not isinstance(counts.get("compare_points"), int) or counts["compare_points"] <= 0
                    or counts.get("proved") != counts["compare_points"] or counts.get("differs") != 0
                    or counts.get("undecided") != 0):
                    continue
                # Resolve the proof's declared routed input, including the kit's normal container mount.
                n = os.path.join(kit, n.removeprefix("/work/")) if n.startswith("/work/") else n
                if os.path.realpath(n) != os.path.realpath(gate):
                    continue
                gate_sha = sha(gate, {})[0]
                # identity="sha256" is true only when the proof itself recorded the sha256 of the netlist it read.
                if j.get("netlist_sha256") != gate_sha:
                    continue
                if gate_sha != row["gate_sha"] or sha(odb, {})[0] != row["odb_sha"]:
                    return
                return dict(key=row["key"], size=len(evidence), sha=hashlib.sha256(evidence).hexdigest(),
                            lec=dict(src=q, verdict="EQUIVALENT", counts=counts, identity="sha256"))
            except (OSError, ValueError, TypeError):
                continue
    for row in arg["rows"]:
        try:
            evidence = verified_late_lec(row)
        except (OSError, ValueError, TypeError):
            continue
        if evidence:
            print(json.dumps(evidence), flush=True)
elif mode == "signoff-source":
    # OWNER 12-03: a missing or diagnostic-only source does not block; only a real defect or a different record does
    so = arg["signoff"]
    released = bool(arg.get("counted"))     # the counter credits it: no marker holds the copy back
    preserved = os.path.join(os.path.dirname(so), "diagnostic_signoff.json")
    def digest(p):
        try:
            with open(p, "rb") as fh:
                return hashlib.sha256(fh.read()).hexdigest()
        except OSError:
            return None
    here, kept = digest(so), digest(preserved)
    source = so if here == arg["record"] else preserved if kept == arg["record"] else None
    why = "" if released else marker_defect(so, rec=record_of(source or so))   # the Codex lift is judged on the exported record's database
    if why:
        print(json.dumps(dict(state="defect", why=why[:200])))
    elif source == so:
        print(json.dumps(dict(state="ready")))
    elif source:
        print(json.dumps(dict(state="diagnostic", source=source)))
    else:
        state = "missing" if here is None else "changed"
        if state == "changed":
            try:
                with open(so, "rb") as fh:
                    raw = fh.read()
                current = json.loads(raw)
                if (hashlib.sha256(raw).hexdigest() == here
                        and (current.get("inputs") or {}).get("odb_sha256") == arg["odb_sha256"]):
                    state = "same-odb-record"
            except (OSError, ValueError, AttributeError):
                pass
        print(json.dumps(dict(state=state)))
elif mode == "evidence":
    u = unit(arg["signoff"])
    print(json.dumps(dict(files=[x for x in u.get("files", []) if x[1] in ("land_slots.json", "face_guard.json", "1_synth.v") or "/" in x[1]], err=u.get("err"))))
elif mode in ("asidespool", "rmspool"):
    # Compare the exact row read by the drain under both writers' directory
    # lock. A correction can keep the signoff record and filename unchanged.
    import fcntl
    aside = mode == "asidespool"
    items = arg["items"] if aside else [(f, None) for f in arg["files"]]
    changed = []
    if os.path.isdir(SPOOL):
        lock = os.open(SPOOL, os.O_RDONLY | os.O_DIRECTORY)
        try:
            fcntl.flock(lock, fcntl.LOCK_EX)
            for f, why in items:
                expected = arg.get("expected", {}).get(f)
                if not expected or not re.fullmatch(r"[0-9a-f]{16}\.json", f): continue
                path = os.path.join(SPOOL, f)
                if not os.path.isfile(path): continue
                try:
                    with open(path, "rb") as pending:
                        if hashlib.sha256(pending.read()).hexdigest() != expected: continue
                except FileNotFoundError:
                    continue
                if aside:
                    failed = os.path.join(SPOOL, "failed")
                    os.makedirs(failed, exist_ok=True)
                    os.replace(path, os.path.join(failed, f))
                    with open(os.path.join(failed, f + ".reason"), "w") as reason:
                        reason.write(json.dumps(dict(reason=why, at=time.strftime("%%Y-%%m-%%dT%%H:%%M:%%S%%z"))) + "\n")
                else:
                    os.unlink(path)
                changed.append(f)
        finally:
            os.close(lock)
    print(json.dumps(dict(changed=changed)))
elif mode == "refusal":
    so = arg["signoff"]
    if os.path.basename(so) == "signoff.json" and os.path.isfile(so):
        tmp = os.path.join(os.path.dirname(so), ".REFUSED-COUNTED-NAME.tmp")
        open(tmp, "w").write(str(arg["text"])[:4000] + "\n")
        os.replace(tmp, os.path.join(os.path.dirname(so), "REFUSED-COUNTED-NAME.txt"))
    print("{}")
''' % dict(spool=SPOOL_REL)
PROBE_STRICT_LINE = 'KIT_BINDING_STRICT = False   # TOOLFIX-E: replaced by the hub OT_EXPORT_KIT_BINDING in probe_script()\n'
PROBE_LIFT_LINE = 'CODEX_LIFT = {}   # EXPORT-NOW 12-15: replaced by the hub lift rows in probe_script()\nCODEX_LIFT_HUB = False\n'
PROBE = PROBE.replace('#METADATA_ONLY_PASS#', inspect.getsource(timing_masked) + inspect.getsource(metadata_only_pass) + inspect.getsource(routed_tier_check) + inspect.getsource(routed_tier_pass)
                      + inspect.getsource(CL) + PROBE_LIFT_LINE + PROBE_STRICT_LINE + inspect.getsource(write_host_lift) + inspect.getsource(codex_lift_rows) + inspect.getsource(record_of)
                      + inspect.getsource(marker_defect) + inspect.getsource(plan_errors_defect), 1)


_PROBE_SCRIPT = [0.0, None]


def probe_script_cached(ttl=60.0):
    if _PROBE_SCRIPT[1] is None or time.time() - _PROBE_SCRIPT[0] > ttl:
        _PROBE_SCRIPT[:] = [time.time(), probe_script()]
    return _PROBE_SCRIPT[1]


def probe_script(lift=None, strict=None):
    """PROBE with the hub's lanes/CODEX-DNC-LIFT.tsv rows (sha, unit, line) in it: the build hosts have no copy of the lift file, so the hub sends
    it with the script (stdin; too large for an argument).  No readable lift file -> no rows -> a Codex marker blocks as before."""
    found = lift is not None
    if lift is None:                 # the hub file only; unreadable -> no rows and the host copies are left as they are
        lift = CL.read_lift_file(CL.hub_lift_path())
        found = lift is not None
        lift = lift or {}
    rows = {k: dict(sha=k, unit=v.get('unit', ''), line=v.get('line')) for k, v in lift.items()}
    script = PROBE.replace(PROBE_LIFT_LINE, 'CODEX_LIFT = json.loads(%r)\nCODEX_LIFT_HUB = %r\n' % (json.dumps(rows, separators=(',', ':')), bool(found)), 1)
    return script.replace(PROBE_STRICT_LINE, 'KIT_BINDING_STRICT = %r\n' % bool(kit_binding_strict() if strict is None else strict), 1)
ROOTS = ['/srv/opentallas-scratch/claude', '/srv/opentallas-scratch2/claude', '/srv/opentallas-scratch3/claude']


def probe(host, mode, arg, timeout=1800):
    # the remote side carries its own limit: a killed or timed-out drain left a find running on the host for hours
    r = subprocess.run(SSH + [host, 'timeout %d python3 -I - %s %s' % (max(1, int(timeout)), mode, shlex.quote(json.dumps(arg)))], input=probe_script_cached(),
                       capture_output=True, text=True, timeout=timeout)
    if r.returncode:
        raise RuntimeError('%s probe %s rc %d: %s' % (host, mode, r.returncode, r.stderr.strip()[-300:]))
    return [json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')]


# ---- INDEX ------------------------------------------------------------------------------------------------------------
def garbled_shas(text):
    """ODB sha256 values that appear only inside a malformed INDEX line (an interrupted append joined with the next one)"""
    lines = text.splitlines()
    if not lines:
        return set()
    n = len(lines[0].split('\t'))
    good, bad = set(), set()
    for line in lines[1:]:
        c = line.split('\t')
        if len(c) == n:
            good.add(c[7])
        elif len(c) > n:
            bad.update(x for x in c if re.fullmatch('[a-f0-9]{64}', x))
    return bad - good


def requeue_garbled(L, bad):
    """a 'done' split unit whose INDEX row was garbled goes back to 'meta': rtx confirms it holds it, then the row is appended again"""
    n = 0
    for u in L['units'].values():
        if u.get('state') == 'done' and u.get('how_stored') == SPLIT_STATUS and u.get('odb_sha') in bad:
            u['state'] = 'meta'
            n += 1
    return n


def parse_index(text):
    rows = []
    for line in text.splitlines()[1:]:
        c = line.split('\t')
        if len(c) >= 8:
            rows.append(c)
    return rows


# SUPERSEDE-RECORD 12-05 (WING-NM, COORD decision): the export is idempotent by ODB sha, so a later record of an ODB that is already an INDEX row was
# skipped and its spool file dropped.  S81 wing ot_s81_bfwing__t1: the kit flow exported record 2c87809913eb (verdict NOT SIGNED, merged DRC not run) and
# the complete SIGNED record 7458e2d025a5 of the same 6_final.odb (sha ee06d5df92cb) never reached the archive.  Rule: a record whose verdict is SIGNED,
# whose ODB sha is indexed only by rows that say their record is NOT signed ('(record verdict X)' in the src column, X != SIGNED), and whose record id
# is in no row of that ODB, is exported as a NEW unit <element>__ax_<odb10>__r<record10> with its own INDEX row (same ODB sha, its own record id).  The
# old unit, its files and its row stay as they are; nothing is overwritten.  Rows of both stores are then deduplicated by ODB sha AND record id for
# such a unit.  NOT superseding: an archived row that is SIGNED or carries no verdict text (legacy), a record that is not SIGNED, a record already
# listed as an equivalent copy.
_ROW_VERDICT = re.compile(r'\(record verdict ([^)]*)\)')


def row_not_signed(row):
    """the INDEX row states that its record is not SIGNED (exported under the counting rule / as a counted name)"""
    m = _ROW_VERDICT.search(row[11] if len(row) > 11 else '')
    return bool(m) and m.group(1).strip() != 'SIGNED'


def superseded_records(L, u, osha, rows):
    """-> the archived record ids of ODB `osha` that the SIGNED record of candidate `u` supersedes, else None"""
    rec = u.get('record')
    if not osha or not isinstance(rec, str) or not re.fullmatch(r'[0-9a-f]{64}', rec):
        return None
    if u.get('verdict') != 'SIGNED':
        return stronger_evidence_supersedes(L, u, osha, rows)
    mine = [r for r in rows or () if r[7] == osha]
    if not mine or any(r[3] == rec for r in mine):
        return None
    if not all(row_not_signed(r) for r in mine) and not new_measured_result(u, mine):
        return None            # SIGNED / legacy rows of this database exist: only a record with its OWN measured result (below) is a new export
    for x in L['units'].values():
        if isinstance(x, dict) and x.get('odb_sha') == osha and (
                rec in (x.get('equiv_records') or ()) or (x.get('record') == rec and x.get('state') in ('agi', 'meta', 'done'))):
            return None
    return sorted({r[3] for r in mine if r[3]}) or ['-']


def new_measured_result(u, rows):
    """COORD 12-22 (COUNT-AUDIT, S81 ba0: db 97866b7d4f8e indexed since 11-17, new record b80f6e817266 consumed with no INDEX row): the export key is RECORD sha + DATABASE sha.  A SIGNED
    record whose record id is in no row of an indexed database is a new export, unless an indexed row of that database carries the SAME measured TT and FF (the equivalent-copy path,
    claim_equivalent_record, still applies).  A candidate without figures, or rows without figures (legacy), cannot prove equivalence: then the record is exported."""
    tt, ff = _num(u.get('tt')), _num(u.get('ff'))
    if tt is None or ff is None:
        return False
    if any('TIER-ROUTED' in (r[11] if len(r) > 11 else '') for r in rows):
        return False           # a ROUTED (not signed off) archive row is replaced only by the regate rule with its drc_truth receipts, never by this one
    for r in rows:
        itt, iff = indexed_tt_ff(r)
        if None not in (itt, iff) and abs(itt - tt) <= 1e-6 and abs(iff - ff) <= 1e-6:
            return False
    return True


def stronger_evidence_supersedes(L, u, osha, rows):
    """EXPORT-GATE 12-11 (COORD, S81 dsdv_svc_sx_hrow 1d90495c546d): two records of ONE database sha, the archived one a SIGNED minimal record WITHOUT a short
    scan (b78f8e87a3c2: no short scan, no drc_truth, no route-layer check), the candidate a ROUTED record WITH one (stage-1 e74b36e142026b71: router DRC
    recorded, short scan PASS 0 shorts bound to this very database, powered; routed_ok).  The stronger evidence is exported as the unit's own ROUTED record
    (new unit __r<record10>, own INDEX row), the weaker record stays as it is and is named as superseded.  Conservative: every ledger unit of that sha must
    have been probed (carries a short_sha field) and show no short scan of this database; unknown (older entries without the field) never supersedes."""
    rec = u.get('record')
    if u.get('tier') != 'ROUTED' or not u.get('routed_ok') or u.get('short_sha') != osha:
        return None
    mine = [r for r in rows or () if r[7] == osha]
    if not mine or any(r[3] == rec for r in mine):
        return None
    units = [x for x in L['units'].values() if isinstance(x, dict) and x.get('odb_sha') == osha]
    if not units:
        return None
    for x in units:
        if rec in (x.get('equiv_records') or ()) or (x.get('record') == rec and x.get('state') in ('agi', 'meta', 'done')):
            return None
        if 'short_sha' not in x or x.get('short_sha') == osha:
            return None
    return sorted({r[3] for r in mine if r[3]}) or ['-']


def supersede_key(key, rec):
    """ledger key of a superseding unit: the host:odb key of the DB plus the record id (the DB key itself stays the first export's)"""
    return '%s#record=%s' % (key, rec[:16])


# WRONG-DIE-SUPERSEDE 12-14 (COORD, OPS-LANE): a SIGNED record exported under a die name that is no plan die (hint die 'QC' instead of 'qwen_compute') is
# inert for the counter, and the export is idempotent by host:odb#record, so a plain re-enqueue under the right die is dropped.  An explicit
# `enqueue --die <right> --supersede-die <wrong>` files the record of the SAME database as a NEW unit under the right die; the wrong-die unit, its files
# and its INDEX row stay (both rows are kept, the old die is logged in the src column).  Refused when a row of the right die for that database and record
# already exists, when the ledger already holds the new unit, when a wrong-die row is neither SIGNED nor TIER-ROUTED, or when the dies are not plan dies.
def wrongdie_key(key, rec, die):
    """ledger key of a wrong-die superseding unit"""
    return '%s#die=%s#record=%s' % (key, die, rec[:16])


def wd_die(u, rows):
    """the die of a wrong-die superseding unit: the enqueue hint, else what infer() says (COORD 12-14: --die may be omitted; the tool's own inference is the right die)"""
    d = (u.get('hint') or {}).get('die')
    if d:
        return d
    try:
        return infer(u, rows or [])[0]
    except Exception:      # noqa: BLE001
        return None


def row_is_routed(row):
    return 'TIER-ROUTED[' in (row[11] if len(row) > 11 else '')


def wrongdie_supersedes(L, u, osha, rows):
    """-> (archived record ids of the wrong-die rows the candidate supersedes, None) or (None, reason).  u['hint'] carries supersede_die and, when --die was typed, die."""
    hint = u.get('hint') or {}
    old, die, rec = hint.get('supersede_die'), wd_die(u, rows), u.get('record')
    if not old:
        return None, 'no supersede_die'
    if die not in DIES:
        return None, 'die %r is not a plan die' % (die,)
    if old == die:
        return None, 'supersede_die equals die'
    if not (isinstance(osha, str) and re.fullmatch(r'[0-9a-f]{64}', osha)) or not (isinstance(rec, str) and re.fullmatch(r'[0-9a-f]{64}', rec)):
        return None, 'ODB sha or record id missing'
    if u.get('verdict') != 'SIGNED':
        return None, 'record is not SIGNED'
    wrong = [r for r in rows or () if r[7] == osha and r[0] == old]
    if not wrong or any(row_not_signed(r) and not row_is_routed(r) for r in wrong):
        return None, 'missing SIGNED or TIER-ROUTED evidence for this database under die %r' % old
    if any(r[7] == osha and r[0] == die and r[3] == rec for r in rows or ()):
        return None, 'a row of die %r for this database and record already exists' % die
    key = '%s:%s' % (u.get('host'), u.get('odb'))
    if wrongdie_key(key, rec, die) in L['units']:
        return None, 'the ledger already holds this unit'
    return sorted({r[3] for r in wrong if r[3]}) or ['-'], None


# REGATE-SUPERSEDE 12-18 (COORD, qfd_dv_s5_ctl_repair4_leaf / qwen_compute): a database first exported as TIER-ROUTED because its export gate said DRC-NOT-RUN,
# then the evidence was fixed (drc_truth bound to the database sha, real 0) and sign-off re-run: a SIGNED record of the SAME database bytes.  The export is
# idempotent by database sha, so the stock path dropped it.  The explicit `enqueue --regate-supersede` files it as a NEW unit (__r<record10>) of the SAME die
# with its own INDEX row; the ROUTED row, unit and files stay (append-only; the new row's src names the record it supersedes).  Refused unless (a) an INDEX row
# of this database on this die is TIER-ROUTED (and none of this record exists), (b) the export gate passes now (EG.gate through signed_drc_gate), (c) the
# hashed database equals the INDEX sha, (d) the candidate is a SIGNED, non-ROUTED R-MINIMAL record whose own bound database sha is this one.
def regate_supersedes(L, u, osha, die, rows, final_v_sha=None):
    """-> (archived record ids of the ROUTED rows the candidate supersedes, None) or (None, reason)"""
    rec = u.get('record')
    if not (u.get('hint') or {}).get('regate_supersede'):
        return None, 'no regate_supersede'
    if die not in DIES:
        return None, 'die %r is not a plan die' % (die,)
    if not (isinstance(osha, str) and re.fullmatch(r'[0-9a-f]{64}', osha)) or not (isinstance(rec, str) and re.fullmatch(r'[0-9a-f]{64}', rec)):
        return None, 'ODB sha or record id missing'
    mine = [r for r in rows or () if r[7] == osha]
    same = [r for r in mine if r[0] == die]
    old = [r for r in same if row_is_routed(r)]
    if not old:                                                       # (a)
        return None, 'no TIER-ROUTED INDEX row of this database under die %r' % die
    if any(r[3] == rec for r in mine):
        return None, 'a row of this database and record already exists'
    if any(not row_is_routed(r) and not row_not_signed(r) for r in same):
        return None, 'die %r already has a signed-tier row of this database' % die
    if u.get('verdict') != 'SIGNED' or u.get('tier') == 'ROUTED' or u.get('profile') != 'minimal' or u.get('err'):     # (d)
        return None, 'record is not a SIGNED non-ROUTED R-MINIMAL record'
    bound = u.get('bound_dbs') or []
    if not bound or any(b != osha for b in bound):
        return None, 'the sign-off record is not bound to this database sha'
    if signed_drc_gate(u, osha, die, final_v_sha):                      # (b)
        return None, 'the export gate does not pass: %s' % signed_drc_gate(u, osha, die, final_v_sha)
    key = '%s:%s' % (u.get('host'), u.get('odb'))
    if supersede_key(key, rec) in L['units']:
        return None, 'the ledger already holds this unit'
    return sorted({r[3] for r in old if r[3]}) or ['-'], None


def index_has(rows, u):
    """INDEX dedup on both stores: the ODB sha; for a superseding unit the ODB sha AND its record id"""
    wd = (u.get('superseded_die') or (u.get('hint') or {}).get('supersede_die')) and u.get('supersedes')      # WRONG-DIE-SUPERSEDE: a row of the same database and record under the OLD die is not this unit's row (the rtx-pull reads pending_rtx.json, which carries superseded_die, not the hint)
    return any(c[7] == u['odb_sha'] and (not u.get('supersedes') or c[3] == u.get('record')) and (not wd or c[0] == u.get('die')) for c in rows)


def agi(cmd, input=None, timeout=600):
    return subprocess.run(AGI + [cmd], input=input, capture_output=True, text=True, timeout=timeout)


def agi_index():
    r = agi('cat %s/INDEX.tsv' % AGI_ROOT)
    if r.returncode:
        raise RuntimeError('AGIdock INDEX unreadable: ' + r.stderr[-200:])
    agi_index.garbled = garbled_shas(r.stdout)
    return parse_index(r.stdout)


# ---- die / element / kind inference -----------------------------------------------------------------------------------
TOKEN_DIE = (({'head', 'hd', 's81hd', 's81_head'}, 's81_head'), ({'hbm', 'hfd', 'hnx', 'hgi'}, 'hbm'),
             ({'kv', 'kvsys', 'qkd', 'kv3', 'kv4', 'qwen_kvsys'}, 'qwen_kvsys'),
             ({'qc', 'qfd', 'qcr3', 'qwen_compute', 'sle', 'slw'}, 'qwen_compute'), ({'s81', 'dsdv', 'dsfd', 's81svc'}, 's81'))


def die_of_tokens(text):
    t = set(re.split(r'[/_.-]+', text.lower()))
    for keys, d in TOKEN_DIE:
        if t & keys:
            return d
    return None


def plan_names(path=None, _memo={}):
    """-> {type, module or hard-core design name: set of dies} of the plans the counter currently counts ({} when its cache is unreadable)"""
    path = path or COUNT_CACHE
    try:
        key = (path, os.path.getmtime(path))
    except OSError:
        return {}
    if _memo.get('key') != key:
        names = {}
        try:
            with open(path) as f:
                plans = (json.load(f).get('plans') or {}).values()
            for p in plans:
                own = list(p.get('plan_types') or {}) + list((p.get('plan_types') or {}).values()) + list(p.get('hard_cores') or [])
                for n in own:
                    names.setdefault(n, set()).add(p.get('die'))
        except (OSError, ValueError, AttributeError):
            return {}
        _memo.update(key=key, names=names)
    return _memo['names']


def plan_die(*names):
    """the one die whose current plan holds the first of these names it knows, else None (a name two dies share decides nothing)"""
    table = plan_names()
    for n in names:
        d = table.get(n) or set()
        if len(d) == 1 and next(iter(d)) in DIES:
            return next(iter(d))
    return None


def infer(u, rows):
    """-> (die, element, kind, how)."""
    hint = u.get('hint') or {}
    # the wave's item name is the element the count and the lanes use (hd_st_str, not its module ot_s81hd_st_str)
    # FLOW-FLEET-R1 11-22: a private kit (kit_wave private-spec work dir <event>/private/<lane>/<item>_<MMDDhhmmss>/) is the same element as its wave item
    w = (re.search(r'/kit-wave/([a-z0-9_]+)/[^/]+/items/([^/]+)/', u['signoff'])
         or re.search(r'/kit-wave/([a-z0-9_]+)/[^/]+/private/[^/]+/(.+?)_\d{10}/', u['signoff'])
         or re.search(r'/autopilot/closed/([a-z0-9_]+)/(.+?)__[0-9a-f]{10}/', u['signoff']))
    # a partition sign-off is named dp_<plan type>; its netlist top may be the plan module (hd_lep0N_w_part for type hd_lep0N_w, 12-01)
    part = str(u.get('name') or '')
    part = part[3:] if part.startswith('dp_') else ''
    el = hint.get('element') or (w and w.group(2)) or part or u.get('top') or u.get('name') or 'unknown'
    # COUNT-INTEG 12-05 (COORD): a child landing macro signed inside a parent kit (<kit>/macros/landing/<macro>/...) is that macro, not
    # the parent item: bc6130f064dd (kq_sle_cland_w517_n_s10) was exported, and counted, as sle_ctl__cla4f6f12f ("die by wave path")
    child = re.search(r'/macros/landing/([^/]+)/(?:[^/]+/)*[^/]+\.json$', u['signoff'])
    if child and (not hint.get('element') or (w and hint['element'] == w.group(2))):
        el, hint = child.group(1), dict(hint, kind='c')
    el = re.sub(r'[^A-Za-z0-9_.-]', '_', el)
    by_el = collections.Counter((r[0], r[2]) for r in rows if r[1] == el and r[0] in DIES)
    kind = hint.get('kind') or (by_el.most_common(1)[0][0][1] if by_el else ('c' if re.search(r'core', u['signoff']) else 't'))
    if hint.get('die'):
        return hint['die'], el, kind, 'hint'
    if w and w.group(1) in DIES:
        return w.group(1), el, kind, 'wave path'
    m = re.search(r'/runs/([a-z0-9_]+)/kit-wave/|/kit-wave/([a-z0-9_]+)/', u['signoff'])
    if m and (m.group(1) or m.group(2)) in DIES:
        return m.group(1) or m.group(2), el, kind, 'wave path'
    d = plan_die(el, u.get('top'))      # a hand-launched kit (no hint, no wave path): the plan that holds the type names its die (native59, 12-01)
    if d:
        return d, el, kind, 'plan type'
    if by_el:
        return by_el.most_common(1)[0][0][0], el, kind, 'INDEX element'
    m = re.search(r'/claude/([^/]+)/', u['signoff'])
    for text, how in ((m.group(1) if m else '', 'lane dir'), (el, 'element prefix'), (u['signoff'], 'path keyword')):
        d = die_of_tokens(text)
        if d:
            return d, el, kind, how
    pre = '_'.join(el.split('_')[:2])
    by_pre = collections.Counter(r[0] for r in rows if '_'.join(r[1].split('_')[:2]) == pre and r[0] in DIES)
    if by_pre:
        return by_pre.most_common(1)[0][0], el, kind, 'INDEX prefix'
    return '_', el, kind, 'unassigned'


# ---- 2. drain (hub) ---------------------------------------------------------------------------------------------------
def load_ledger():
    p = os.path.join(STATE, 'ledger.json')
    try:
        return json.load(open(p))
    except (OSError, ValueError):
        return dict(units={}, last_scan=0)


ARCHIVE_FULL = ('No space left', 'Wrote only ')


def archive_full(u):
    """the export failed only because the archive volume is full: the record waits (retried, never set aside) and its full copy still goes to rtx-pro.
    tar reports a full volume either as 'No space left' or as a short write ('Wrote only N of M bytes')."""
    return u.get('state') == 'err' and any(x in str(u.get('err') or '') for x in ARCHIVE_FULL)


def save_ledger(L):
    p = os.path.join(STATE, 'ledger.json')
    tmp = p + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(L, f, indent=1)
    os.replace(tmp, p)
    pend = [dict(key=k, mode='host' if u['state'] != 'agi' else 'agidock', **({'stage_only': True} if u['state'] == 'err' else {}),
                 **{x: u[x] for x in ('die', 'unit', 'element', 'kind', 'record', 'odb_sha', 'odb_size', 'shas', 'src', 'bytes',
                                      'host', 'files', 'display', 'lec', 'counted', 'supersedes', 'superseded_die', 'codex_lift', 'kit_binding_files', 'bulk_pending') if x in u})
            for k, u in L['units'].items() if u.get('state') in ('agi', 'meta') or u.get('bulk_pending') or (archive_full(u) and u.get('shas') and u.get('unit'))]
    tmp = os.path.join(STATE, 'pending_rtx.json.tmp')
    with open(tmp, 'w') as f:
        json.dump(pend, f, indent=1)
    os.replace(tmp, os.path.join(STATE, 'pending_rtx.json'))


STREAM_STATUS = 'ARCHIVED-STREAM'   # full copy streamed to AGIdock, NO local copy: rtx_db empty (COORD PR-REVIEW-2 12-22)
SPLIT_STATUS = 'RTX-FULL-AGI-META'   # full record on rtx-pro, metadata + display on AGIdock (OWNER export split 11-18)


def index_row(u):
    """one INDEX row, the same on both stores.  Split units: db (the AGIdock DB column) is empty, pack = display dir."""
    k = '%s/%s' % (u['die'], u['unit'])
    meta = '%s/%s/signoff.json' % (AGI_ROOT, k)
    split = (u.get('state') == 'meta' or u.get('mode') == 'host') and not u.get('archive_stream')     # a streamed unit has its FULL copy on AGIdock: the old 'agi' row
    db = '' if split else '%s/%s/6_final.odb' % (AGI_ROOT, k)
    pack = '%s/display' % k if split and u.get('display') else ''
    streamed = bool(u.get('archive_stream'))
    return '\t'.join([u['die'], u['element'], u['kind'], u['record'], db, '' if streamed else '%s/%s/6_final.odb' % (RTX_ROOT, k),
                      str(u['odb_size']), u['odb_sha'], pack, meta, STREAM_STATUS if streamed else SPLIT_STATUS if split else 'ARCHIVED-BOTH', u['src']]) + '\n'


def lec_index_row(u):
    """INDEX-LEC.tsv row (append-only sidecar of INDEX.tsv, LEC-R2 11-26): the routed lec.json that travelled with a unit.
    record, odb sha256, lec.json sha256, verdict, compare points, identity (size | mtime), the host path it came from.  '' when the unit carried none."""
    l = u.get('lec')
    sha = (u.get('shas') or {}).get('lec.json')
    if not l or not sha:
        return ''
    cp = (l.get('counts') or {}).get('compare_points', '')
    return '\t'.join([u['record'], u['odb_sha'], sha, l.get('verdict', ''), str(cp), l.get('identity', ''), l.get('src', '')]) + '\n'


def log_binding_note(L, u, die, el):
    """the drain's KIT-BINDING line (once per record): the unit's missing / over-cap / refused kit binding files, or nothing"""
    note = binding_note(L, u, die, el)
    if note:
        say(note)
    return note


def binding_manifest(u):
    """the plan binding in the AGIdock MANIFEST.json: path, size and sha256 of kit_plan.json (rtx-only bulk), the files not archived and those over the small-file cap"""
    kp = u.get('kit_plan') or {}
    sha = (u.get('shas') or {}).get('kit_plan.json')
    return dict(kit_plan=dict(path=kp.get('path'), size=(u.get('sizes') or {}).get('kit_plan.json', kp.get('size')), sha256=sha) if kp else None,
                missing=u.get('kit_binding_missing') or [], over_cap=u.get('kit_binding_over_cap') or [], kit_gone=u.get('kit_gone'))


def meta_files(u):
    """the AGIdock share of a unit: the sign-off json (not the 6_final.* DB files)."""
    return [(d, f) for d, f in u['files'] if not f.startswith('6_final.') and f != '1_synth.v' and f != 'kit_plan.json' and not f.endswith('.spef') and '/' not in f]   # the big evidence (1_synth.v, view packs) stays rtx-pro only


def export_agi_meta(u):
    """AGIdock gets metadata + display only: stream them host -> <unit>.meta-partial-<ts>, add MANIFEST.json, verify every
    sha256, rename to <unit>.  Never deletes or overwrites on AGIdock.  -> None or error text."""
    k = '%s/%s' % (u['die'], u['unit'])
    dest, part = '%s/%s' % (AGI_ROOT, k), '%s/%s.meta-partial-%d' % (AGI_ROOT, k, int(time.time()))
    chk = agi('test -e %s && echo EXISTS; true' % shlex.quote(dest))
    if 'EXISTS' in chk.stdout:
        return 'AGIdock %s already exists (never overwritten)' % dest
    mk = agi('mkdir -p %s/display' % shlex.quote(part))
    if mk.returncode:
        return 'mkdir failed: %s' % mk.stderr[-200:]
    soft_names = deferred_binding(u)
    core = [(d, f) for d, f in meta_files(u) if f not in soft_names]
    binding = [(d, f) for d, f in meta_files(u) if f in soft_names]
    for files, sub, soft in ((core, '', False), ([tuple(x) for x in u.get('display') or ()], '/display', False), (binding, '', True)):
        groups = collections.OrderedDict()
        for d, f in files:
            groups.setdefault(d, []).append(f)
        for d, fs in groups.items():
            src = subprocess.Popen(SSH + [u['host'], host_tar(d, fs)],
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            dst = subprocess.run(AGI + ['tar xf - --skip-old-files -C %s%s' % (shlex.quote(part), sub)], stdin=src.stdout,
                                 capture_output=True, timeout=3600)
            src.stdout.close()
            src.wait()
            if src.returncode or dst.returncode:
                if soft:      # the kit binding files are live kit files: a vanished or unreadable one is a warning, the record still lands
                    say('KIT-BINDING %s/%s: binding files not streamed to AGIdock (%s): %s' % (u['die'], u['unit'], d, ', '.join(fs)))
                    continue
                return 'stream failed host rc %s agi rc %s %s' % (src.returncode, dst.returncode, (dst.stderr or b'')[-200:])
    manifest = dict(schema='opentallas.auto_export.manifest.v1', split='full record on rtx-pro only (OWNER 11-18)', die=u['die'],
                    element=u['element'], unit=u['unit'], record=u['record'], host=u['host'], signoff=u['signoff'],
                    rtx_dir='%s/%s' % (RTX_ROOT, k), odb_sha256=u['odb_sha'], odb_size=u['odb_size'], files=u['shas'],
                    sizes=u.get('sizes'), display=u.get('display_shas'), kit_binding=binding_manifest(u))
    w = agi('cat > %s/MANIFEST.json' % shlex.quote(part), input=json.dumps(manifest, indent=1) + '\n')
    if w.returncode:
        return 'MANIFEST write failed: %s' % w.stderr[-200:]
    want = {f: u['shas'][f] for _, f in core}
    want.update({'display/' + f: s_ for f, s_ in (u.get('display_shas') or {}).items()})
    if want:
        v = agi('cd %s && sha256sum %s' % (shlex.quote(part), ' '.join(shlex.quote(f) for f in want)), timeout=3600)
        got = dict((l.split(None, 1)[1].strip(), l.split()[0]) for l in v.stdout.splitlines() if len(l.split()) >= 2)
        bad = [f for f, s_ in want.items() if got.get(f) != s_]
        if bad:
            return 'sha mismatch on AGIdock: %s' % bad[:5]
    agi_zst_libs(part, dest, u['shas'], [f for _, f in core])      # TOOLFIX 12-24: the metadata copy stores a view .lib as .lib.zst like the rtx stream path (plain sha re-checked; readers: agi_sha_check, archive_gate VIEW_EXT, stage2_restore fetch)
    soft_bad = []                      # best effort: an edited binding file (changed since the hub hashed it) is listed, never refused
    for _, f in binding:
        r_ = agi('cd %s && sha256sum %s' % (shlex.quote(part), shlex.quote(f)), timeout=600)
        if (r_.stdout.split() or [''])[0] != (u.get('shas') or {}).get(f):
            soft_bad.append(f)
    if soft_bad:
        say('KIT-BINDING %s/%s: binding files differ from the hashed ones or are missing on AGIdock (record kept): %s' % (u['die'], u['unit'], ', '.join(soft_bad)))
    mv = agi('test -e %s || mv -T %s %s && test -d %s' % ((shlex.quote(dest),) + (shlex.quote(part), shlex.quote(dest), shlex.quote(dest))))
    return None if mv.returncode == 0 else 'rename failed: %s' % mv.stderr[-200:]


# the INDEX append, run on the archive host.  11-29: a full volume left half a row behind and the next append joined it into one garbled
# line, hiding both records.  A row is written whole or not at all (our own partial bytes are taken back), always starts on a new line,
# and only a well-formed line counts as HAVE.
INDEX_APPEND = (
    'import sys,fcntl,os\n'
    'root=sys.argv[1];sha=sys.argv[2];row=sys.stdin.buffer.read()\n'
    'rec=sys.argv[3].encode() if len(sys.argv)>3 and sys.argv[3] else None\n'
    'die=sys.argv[4].encode() if len(sys.argv)>4 and sys.argv[4] else None\n'
    'l=open(root+"/INDEX.tsv.lock","a");fcntl.flock(l,fcntl.LOCK_EX)\n'
    'p=root+"/INDEX.tsv";data=open(p,"rb").read();lines=data.split(b"\\n");n=len(lines[0].split(b"\\t"))\n'
    'if any(len(c)==n and c[7:8]==[sha.encode()] and (rec is None or c[3:4]==[rec]) and (die is None or c[0:1]==[die]) for c in (x.split(b"\\t") for x in lines)):\n'
    '    print("HAVE");sys.exit()\n'
    'cols=row.split(b"\\t");miss=[c.decode() for c in (cols[4:5]+cols[9:10]) if c.startswith(root.encode()+b"/") and not (os.path.isfile(c) and os.path.getsize(c)>0)]\n'
    'if miss:\n'
    '    sys.stderr.write("INCOMPLETE folder, row not appended: "+" ".join(miss));sys.exit(3)\n'
    'ctl=len(cols)>11 and (b"TIER-ROUTED[" in cols[11] or b"DRC-NOT-RUN" in cols[11])\n'
    'if ctl and any(len(c)==n and c[0:2]==cols[0:2] and c[3:4]!=cols[3:4] and c[10:11] and c[10].startswith((b"ARCHIVED-BOTH",b"ARCHIVED-STREAM",b"RTX-FULL-AGI-META")) for c in (x.split(b"\\t") for x in lines)):\n'
    '    cols[1]=cols[1]+b".ctl_"+cols[3][:10];row=b"\\t".join(cols)\n'
    'out=(b"" if not data or data.endswith(b"\\n") else b"\\n")+row\n'
    'fd=os.open(p,os.O_WRONLY|os.O_APPEND)\n'
    'try:\n'
    '    if os.write(fd,out)!=len(out): raise OSError("short INDEX write (volume full?)")\n'
    '    os.fsync(fd)\n'
    'except OSError:\n'
    '    os.ftruncate(fd,len(data));raise\n'
    'print("APPENDED")\n')


def append_agi_index(row, sha, record=None, die=None):
    """append under the INDEX lock unless the ODB sha (with `record`: the ODB sha AND that record id, SUPERSEDE-RECORD) is already a well-formed
    row; -> True when this call appended."""
    script = INDEX_APPEND
    r = subprocess.run(AGI + ['python3 -I -c %s %s %s %s %s' % (shlex.quote(script), shlex.quote(AGI_ROOT), shlex.quote(sha), shlex.quote(record or ''), shlex.quote(die or ''))], input=row,
                       capture_output=True, text=True, timeout=120)
    if r.returncode:
        raise RuntimeError('AGIdock INDEX append: ' + r.stderr[-200:])
    return 'APPENDED' in r.stdout


def post(text):
    if os.environ.get('OT_AUTO_EXPORT_NOPOST'):
        say('POST (suppressed):', text)
        return
    subprocess.run(['bash', os.path.join(HOME, 'coord/bin/post.sh'), LANE, text], timeout=300)


SCAN_PROBE_S = [3 * 3600]     # a timer drain lowers it to its wall limit
# 12-08: collect() returns only when every host answered, so one saturated host held every other host's fresh records for the whole
# 1800 s probe limit on each drain.  The spool read gets its own short limit; a host that misses it is read again on the next tick.
SPOOL_PROBE_S = int(os.environ.get('OT_SPOOL_PROBE_S', '420'))


def alias_spool_die(u):
    """a record spooled before enqueue resolved aliases (hint die 'QC'): resolved here; an unknown die becomes a LOGGED err (pick() names it on every tick), the record stays spooled"""
    h = u.get('hint') or {}
    if h.get('die'):
        try:
            u['hint'] = dict(h, die=canon_die(h['die']))
        except UnknownDie as e:
            u['err'] = str(e)
    return u


def collect(hosts, scan, spool=True):
    """-> candidate units (dicts) from spools (+ scans), all hosts in parallel."""
    import concurrent.futures as cf

    def one(h):
        out = []
        try:
            for u in (probe(h, 'spool', {}, timeout=SPOOL_PROBE_S) if spool else ()):
                out.append(alias_spool_die(dict(u, host=h, via='spool')))
            if scan:
                for u in probe(h, 'scan', dict(hours=WINDOW_H, roots=ROOTS), timeout=SCAN_PROBE_S[0]):
                    out.append(dict(u, host=h, via='scan'))
        except Exception as e:
            say('host %s: %s' % (h, e))
        return out
    with cf.ThreadPoolExecutor(len(hosts)) as ex:
        return [u for part in ex.map(one, hosts) for u in part]


COUNT_CACHE = os.environ.get('OT_COUNT_CACHE', os.path.join(HOME, '.local/state/fleet-viz/release_tree_plan_cache.json'))
DNC_TSV = os.environ.get('OT_COUNT_DNC', os.path.join(HOME, 'coord/lanes/COUNT-DO-NOT-COUNT.tsv'))
COUNTED_REF = re.compile(r'^([A-Za-z0-9_.-]+):(/\S+/signoff\.json)(?:\s|$)')


def counted_refs(path=None):
    """-> {(die, element, kind): [(host, signoff), ...]} of the names the release counter credits as signed but no archive holds yet
    (its pending_archive_types / pending_archive_cores, in the counter's order).  Missing / unreadable cache -> {}."""
    try:
        with open(path or COUNT_CACHE) as fh:
            plans = json.load(fh).get('plans') or {}
    except (OSError, ValueError, AttributeError):
        return {}
    out = {}
    for e in plans.values():
        for key, kind in (('pending_archive_types', 't'), ('pending_archive_cores', 'c')):
            for name, refs in (e.get(key) or {}).items():
                got = out.setdefault((e.get('die'), name, kind), [])
                for ref in refs or ():
                    m = COUNTED_REF.match(ref)
                    if m and (m[1], m[2]) not in got and not NOT_RECORD.search(m[2]):
                        got.append((m[1], m[2]))
    return out


AP_STATE = os.environ.get('OT_AP_STATE', os.path.join(HOME, 'coord/autopilot/state.json'))
STAGE1_RETRY_S = 6 * 3600


def routed_refs(path=None):
    """-> [(host, kit path)] of the autopilot jobs whose status is ROUTED (stage 1 done: exported detailed routing).  Unreadable state -> []."""
    try:
        with open(path or AP_STATE) as fh:
            jobs = json.load(fh).get('jobs') or {}
    except (OSError, ValueError, AttributeError):
        return []
    out = []
    for j in jobs.values() if isinstance(jobs, dict) else ():
        if not isinstance(j, dict) or j.get('status') != 'ROUTED':
            continue
        h, sep, k = str(j.get('kit') or '').partition(':')
        if not sep:
            h, k = '', str(j.get('kit') or '')
        h = j.get('probe') or h or j.get('host')
        if h and k.startswith('/') and (h, k) not in out:
            out.append((h, k))
    return out


def record_refs(path=None, skip=(), now=None, max_age_h=72.0):
    """SPOOL-RO 12-07: [(host, kit path)] of every other recent route job.  A sealed route job cannot write the spool ("Read-only file system") and
    a routed copy ends DONE-STRUCTURAL (routed-not-signed) or is still writing its abstract, never ROUTED: its stage-1 record must be looked for."""
    try:
        with open(path or AP_STATE) as fh:
            jobs = json.load(fh).get('jobs') or {}
    except (OSError, ValueError, AttributeError):
        return []
    now, out, have = now or time.time(), [], set(skip)
    for j in jobs.values() if isinstance(jobs, dict) else ():
        if not isinstance(j, dict) or j.get('goal') != 'route' or j.get('status') in ('ROUTED', 'CANCELLED'):
            continue
        if now - float(j.get('finished') or j.get('started') or 0) > max_age_h * 3600:
            continue
        h, k = j.get('ran_on') or j.get('probe') or j.get('host'), str(j.get('path') or '')
        if h and k.startswith('/') and (h, k) not in have:
            have.add((h, k))
            out.append((h, k))
    return out


def launch_stage1_backfill(host, kit, odb_gb, minst=0.0):
    """the record tool on the kit host through ot-run (short scan + PG connectivity + stage-1 record + spool), detached; memory 10 x the database"""
    here = os.path.dirname(os.path.abspath(__file__))
    cmd = ['python3', '-I', os.path.join(here, '..', 'fleet', 'ot-run'), '--mem', str(max(8, int(10 * float(odb_gb or 0) + 0.999), int(10 * float(minst or 0) + 8.999))), '--threads', '4',
           '--hosts', host, '--dir', kit, '--', 'env', 'SIGNOFF_DOCKER=docker', 'python3', '-I',
           '/srv/opentallas-scratch2/claude/rt/current/tools/autopilot/stage1_backfill.py', 'run', kit, '--local']
    return _detach_popen(cmd)


def collect_routed(L, hosts, refs=None, probe_fn=None, launch=None, records=None):
    """STAGE1-PROFILE 12-06: one candidate unit per ROUTED wave kit, with no lane action and whether or not the runner could spool it (the
    sealed runner has a read-only HOME).  A ROUTED kit with a routed database and no stage-1 record gets the record tool launched on its host,
    once per STAGE1_RETRY_S; the unit appears on a later tick."""
    if records is None:
        records = record_refs(skip=routed_refs()) if refs is None else []
    refs = routed_refs() if refs is None else refs
    probe_fn = probe_fn or probe
    by, out, only_records = {}, [], {('intel2' if h == 'localhost' else h, k) for h, k in records}
    for h, k in list(refs) + list(records):
        h = 'intel2' if h == 'localhost' else h
        if h in hosts:
            by.setdefault(h, []).append(k)
    tried = L.setdefault('stage1_backfill', {})
    for h, kits in by.items():
        try:
            res = list(probe_fn(h, 'stage1', dict(paths=kits)))
        except Exception as e:      # noqa: BLE001 - one host never stops the others
            say('host %s stage1: %s' % (h, e))
            continue
        for u in res:
            if u.get('needs_stage1'):
                if (h, u.get('kit')) in only_records or any(r == h and str(u.get('kit') or '').startswith(k) for r, k in only_records):
                    continue                # not a finished routed job: its own runner writes the record
                key = '%s:%s' % (h, u.get('kit'))
                if time.time() - tried.get(key, 0) > STAGE1_RETRY_S:
                    tried[key] = time.time()
                    try:
                        (launch or launch_stage1_backfill)(h, u['kit'], u.get('odb_gb') or 0, *([u['minst']] if u.get('minst') else []))
                        say('ROUTED kit %s has a routed database and no stage-1 record: record tool launched (stage1_backfill.py)' % key)
                    except Exception as e:      # noqa: BLE001
                        say('ROUTED kit %s: record tool not launched: %r' % (key, e))
                continue
            out.append(dict(u, host=h, via='stage1'))
    return out


def collect_counted(L, hosts, refs=None, probe_fn=None):
    """one candidate unit per counted-but-unarchived name: the first of the counter's records whose routed DB still exists.  A name with a
    ledger unit already queued (meta / agi) is left alone."""
    refs = counted_refs() if refs is None else refs
    probe_fn = probe_fn or probe
    queued = {(u.get('die'), u.get('element')) for u in L['units'].values() if u.get('state') in ('agi', 'meta')}
    refs = {k: v for k, v in refs.items() if (k[0], k[1]) not in queued}
    by_host = {}
    for v in refs.values():
        for h, so in v:
            if h in hosts:
                by_host.setdefault(h, []).append(so)
    got = {}
    for h, paths in by_host.items():
        try:
            for u in probe_fn(h, 'counted', dict(paths=paths)):
                got[(h, u.get('signoff'))] = dict(u, host=h, via='count', counted=True)
        except Exception as e:      # noqa: BLE001 -- an unreachable host is retried next tick
            say('host %s: %s' % (h, e))
    out = []
    for (die, name, kind), v in sorted(refs.items()):
        for ref in v:
            u = got.get(ref)
            if u and 'err' not in u:
                out.append(dict(u, hint=dict(die=die, element=name, kind=kind)))
                break
    return out


def release_held(L, tsv=None):
    """a queued unit that a DO_NOT_COUNT marker holds back is released once the central hold list says so: a CLEARED row for its sign-off
    directory and no HOLD row for it (the count owner's list is the one rule).  -> number of units newly released"""
    state = collections.defaultdict(set)
    try:
        with open(tsv or DNC_TSV) as fh:
            for ln in fh:
                f = ln.split('\t')
                if not ln.startswith('#') and len(f) >= 2 and ':' in f[0]:
                    state[f[0].strip().rstrip('/')].add(f[1].strip())
    except OSError:
        return 0
    n = 0
    for u in L['units'].values():
        if u.get('state') not in ('agi', 'meta') or u.get('counted') or not u.get('signoff') or not u.get('host'):
            continue
        d = os.path.dirname(u['signoff'])
        seen = set()
        for x in (d, os.path.dirname(d)):
            seen |= state.get('%s:%s' % (u['host'], x), set())
        if 'CLEARED' in seen and 'HOLD' not in seen:
            u['counted'] = True
            n += 1
    return n


def spool_triage(L, cands, now=None, rows=None):
    """F9 (FLOW-FLEET-R1 11-22): -> (keep, aside {host: [(file, reason)]}, drop {host: [file]}).  Per spool unit:
      canary / test run                     -> set aside now (never a sign-off of record)
      ledger state done / skip              -> spool file dropped (already exported / ODB already in INDEX)
      older than SPOOL_RETRY_AGE_S, first   -> retried once (an export that failed 3 times gets one more try), stays
      older, retried >= SPOOL_ASIDE_AFTER_S ago and still here -> set aside with its reason (signoff gone, last export error,
                                               rtx-pro not verified, ...) in the host's spool/failed/<file> + .reason"""
    now = time.time() if now is None else now
    sr = L.setdefault('spool_retry', {})
    keep, aside, drop = [], {}, {}
    held_list = export_hold()
    for u in cands:
        if u.get('via') != 'spool' or not u.get('spool'):
            keep.append(u)
            continue
        h, f, so = u['host'], u['spool'], u.get('signoff') or ''
        k = '%s:%s' % (h, f)
        _hold = export_hold_err(u, held_list)
        if _hold:                                   # EXPORT-HOLD: set aside with its reason, never retried while the hold stands
            aside.setdefault(h, []).append((f, _hold))
            continue
        if NOT_RECORD.search(so):
            aside.setdefault(h, []).append((f, 'canary / test run, not a sign-off of record: %s' % so))
            continue
        okey = '%s:%s' % (h, u['odb']) if u.get('odb') else None
        prev = L['units'].get(okey) or {} if okey else {}
        k2 = supersede_key(okey, u['record']) if okey and isinstance(u.get('record'), str) else None
        # WRONG-DIE-SUPERSEDE-ORDER (12-15): checked BEFORE the plain k2 lookup.  A wrong-die record's own first export can land at the
        # exact k2 slot (same host:odb#record key, no die) when the plain host:odb slot was already taken by an earlier record of the
        # same ODB -- re-filing that SAME record under the right die then found its own "done" unit at k2 and was dropped as a duplicate,
        # never reaching this branch.  The explicit --supersede-die flag is the caller's own assertion that this record should move to a
        # new, die-qualified unit; it must not be masked by an incidental collision with the (die-blind) SUPERSEDE-RECORD key.
        if (u.get('hint') or {}).get('supersede_die') and isinstance(u.get('record'), str) and okey:
            k3 = wrongdie_key(okey, u['record'], wd_die(u, rows))     # WRONG-DIE-SUPERSEDE: the spool follows the wrong-die unit's own ledger unit
            prev = L['units'].get(k3) or {}
        elif (u.get('hint') or {}).get('regate_supersede') and k2:      # REGATE-SUPERSEDE 12-18: never judged by the database's first unit; follows its own unit
            prev = L['units'].get(k2) or {}
        elif k2 in L['units']:                          # SUPERSEDE-RECORD: this record has its own unit; the spool follows that unit's state
            prev = L['units'][k2] or {}
        elif prev.get('state') in ('done', 'skip', 'agi', 'meta') and superseded_records(L, u, prev.get('odb_sha'), rows):
            prev = {}                                  # a SIGNED record of an ODB archived with a not-SIGNED record: kept for the export
        if prev.get('state') in ('done', 'skip'):
            # TOOLFIX 12-24 (COORD): "the database is already exported" is not "this record is stored".  A SIGNED record the INDEX does not name (no row has it in
            # the record column) is never deleted silently: it is set aside with the reason (spool/failed/<file>.reason) so the lane / the ingest can still act on it.
            rec = u.get('record')
            if rows is not None and isinstance(rec, str) and not any(r[3] == rec for r in rows) and not any(
                    isinstance(x, dict) and x.get('record') == rec and x.get('state') in ('done', 'meta', 'agi') for x in L['units'].values()):
                aside.setdefault(h, []).append((f, 'record %s is not in the INDEX although its database is (ledger %s); not dropped as "already exported": %s' % (
                    rec[:16], prev.get('state'), so)))
                continue
            drop.setdefault(h, []).append(f)
            continue
        if u.get('spool_age_s', 0) < SPOOL_RETRY_AGE_S:
            keep.append(u)
            continue
        e = sr.get(k)
        if e is None:
            sr[k] = dict(at=now, signoff=so)
            if prev.get('tries', 0) >= 3:
                prev['tries'] = 2                  # one more export try
            keep.append(u)
            continue
        if now - e['at'] < SPOOL_ASIDE_AFTER_S:
            keep.append(u)
            continue
        if archive_full(prev):      # not the record's fault: keep the spool until the archive takes it
            keep.append(u)
            continue
        if prev.get('state') in ('agi', 'meta'):    # R37-1210 (COORD): an AGIdock copy exists, only rtx-pro has not verified it yet: never set aside, keep exporting
            keep.append(u)
            continue
        why = (u.get('err') or prev.get('err') or prev.get('rtx_err')
               or ('exported, rtx-pro has not verified it' if prev.get('state') in ('agi', 'meta') else '')
               or 'not exported after one retry')
        aside.setdefault(h, []).append((f, '%s (spool age %.1f h): %s' % (why, u.get('spool_age_s', 0) / 3600, so)))
        sr.pop(k, None)
    return keep, aside, drop


def cleanup_spool(host, units, *, files=None, items=None):
    """Remove or set aside only the observed versions. Old ledger rows without
    a digest wait for a fresh spool probe on the next drain."""
    names = set(files) if files is not None else {f for f, _ in items}
    expected = {}
    for u in units:
        if u.get('host') == host and u.get('spool') in names:
            f, digest = u['spool'], u.get('spool_sha')
            if expected.setdefault(f, digest) != digest:
                expected[f] = None  # conflicting snapshots in the batch
    # probe sends one shell-quoted ssh argument. Leave headroom below the
    # Linux 128 KiB argument cap, including when reasons contain quotes.
    # Resolve conflicting snapshots above across the entire host batch.
    changed = set()

    def send(batch):
        keys = batch if files is not None else [f for f, _ in batch]
        args = dict(files=batch) if files is not None else dict(items=batch)
        args['expected'] = {f: expected.get(f) for f in keys}
        if len(shlex.quote(json.dumps(args)).encode()) > 96 * 1024:
            mid = len(batch) // 2
            if not mid:
                say('spool %s: oversized cleanup request, leaving %s pending' % (host, keys[0]))
                return
            send(batch[:mid])
            send(batch[mid:])
            return
        for row in probe(host, 'rmspool' if files is not None else 'asidespool', args):
            changed.update(row.get('changed', []))

    entries = files if files is not None else items
    for start in range(0, len(entries), 512):
        send(entries[start:start + 512])
    return changed


def apply_spool_triage(L, cands, rows=None):
    """spool_triage + the host probes; -> the units to export"""
    keep, aside, drop = spool_triage(L, cands, rows=rows)
    n_aside = n_drop = 0
    for h, items in aside.items():
        try:
            changed = cleanup_spool(h, cands, items=items)
            n_aside += len(changed)
            for f, why in items:
                if f not in changed:
                    continue
                say('spool %s:%s SET ASIDE: %s' % (h, f, why[:300]))
        except Exception as e:
            say('asidespool %s: %s' % (h, e))
    for h, files in drop.items():
        try:
            changed = cleanup_spool(h, cands, files=files)
            n_drop += len(changed)
            say('spool %s: %d file(s) dropped (already exported / in INDEX)' % (h, len(changed)))
        except Exception as e:
            say('rmspool %s: %s' % (h, e))
    sp = [u for u in cands if u.get('via') == 'spool']
    if sp:
        say('SPOOL %d file(s), oldest %.1f h; %d set aside, %d dropped' % (
            len(sp), max(u.get('spool_age_s', 0) for u in sp) / 3600, n_aside, n_drop))
    return keep


def _names(v):
    """-> list of file names, or None when V is not one (a malformed receipt changes nothing instead of raising in finish() for ever)"""
    return list(v) if isinstance(v, list) and all(isinstance(x, str) for x in v) else None


def apply_bulk_receipt(u, d, count=True):
    """TOOLFIX-K: the bulk state a receipt carries -> the unit: bulk_left keeps the unit in pending_rtx.json (bulk_pending); a pass WITHOUT progress counts in bulk_tries (a pass that
    finished a file or received bytes resets it), RTX_BULK_TRIES such passes give the bulk up as lost; a pass that DROPPED a part (changed source: bad sha) counts in bulk_drops, which no
    growth resets, and RTX_BULK_TRIES of them give it up too; a receipt is applied once (its `pass` id is remembered: finish() replays a batch whenever an AGIdock INDEX append of it
    failed, and a replay changes nothing, not even bulk_pending); bulk_done / bulk_lost clear it.  A receipt without a bulk key (an older pull) or with malformed names changes nothing."""
    pid = d.get('pass')
    replay = False
    if pid:                                                     # remembered before anything else changes: finish() replays a stuck batch, whatever receipt it holds
        seen = u.setdefault('bulk_seen', [])
        replay = pid in seen
        if not replay:
            seen.append(pid)
            del seen[:-RTX_BULK_SEEN]
    if d.get('bulk_done'):
        u.pop('bulk_pending', None)
        u.pop('bulk_tries', None)
        u.pop('bulk_drops', None)
    elif d.get('bulk_lost'):
        lost = _names(d['bulk_lost'])
        if lost is not None:
            u.pop('bulk_pending', None)
            u['bulk_lost'] = lost
    elif d.get('bulk_left'):
        left = _names(d['bulk_left'])
        if left is None or replay:
            return                                              # malformed, or the same receipt again (it must not undo a give-up by setting bulk_pending again)
        u['bulk_pending'] = left
        if d.get('progress'):
            u['bulk_tries'] = 0
        elif count:
            u['bulk_tries'] = u.get('bulk_tries', 0) + 1
        if d.get('dropped'):
            u['bulk_drops'] = u.get('bulk_drops', 0) + 1
        if u.get('bulk_tries', 0) >= RTX_BULK_TRIES or u.get('bulk_drops', 0) >= RTX_BULK_TRIES:
            say('rtx bulk %s/%s given up after %d passes without progress / %d dropped parts (%s)' % (u.get('die'), u.get('unit'), u.get('bulk_tries', 0), u.get('bulk_drops', 0),
                                                                                                      ', '.join(u['bulk_pending'][:4])))
            u['bulk_lost'] = u.pop('bulk_pending')


def finish(L, have):
    """4. units rtx-pro has verified: append the AGIdock INDEX row, drop the host spool file, post AUTO-EXPORT.
    Runs at the start of every drain and after every export, so a long backfill still indexes as it goes."""
    t0 = time.time()
    done = []
    rp = os.path.join(STATE, 'rtx_done.jsonl')
    batch = rp + '.inflight'
    with open(rp + '.lock', 'a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if not os.path.isfile(batch) and os.path.isfile(rp):
            os.rename(rp, batch)
    failed = False
    if os.path.isfile(batch):
        for line in open(batch):
            try:
                d = json.loads(line)
            except ValueError:
                continue
            u = L['units'].get(d.get('key'))
            if u and u.get('state') in ('agi', 'meta') and d.get('ok') and u.get('supersedes') and not d.get('record_row'):
                # SUPERSEDE-RECORD: a receipt from an rtx-pull that predates the rule ('already in rtx INDEX' by ODB sha alone, nothing copied): not a
                # verification of THIS record; the unit stays pending and the updated pull copies it
                say('receipt for superseding unit %s/%s ignored: the rtx-pro pull does not know the record rule yet' % (u['die'], u['unit']))
            elif u and u.get('state') == 'done' and d.get('ok') and ('bulk_done' in d or 'bulk_left' in d or 'bulk_lost' in d):
                apply_bulk_receipt(u, d)                          # TOOLFIX-K: the bulk of an already indexed unit finished / continues / is lost
            elif u and u.get('state') in ('agi', 'meta') and d.get('ok') and d.get('archive_stream') and not archive_stream_receipt_ok(u, d):
                u['rtx_err'] = 'archive_stream receipt not confirmed on AGIdock (sha/size/path)'
                say('archive_stream receipt NOT confirmed', u['die'], u['unit'])
            elif u and u.get('state') in ('agi', 'meta') and d.get('ok'):
                if d.get('archive_stream'):
                    u['archive_stream'] = True
                try:
                    if (append_agi_index(index_row(u), u['odb_sha'], u['record'], die=u['die']) if u.get('superseded_die')
                            else append_agi_index(index_row(u), u['odb_sha'], u['record'] if u.get('supersedes') else None)):
                        have.add(u['odb_sha'])
                except (RuntimeError, OSError, subprocess.SubprocessError) as e:    # volume full / unreachable: keep for the next tick
                    say('INDEX append deferred', u['die'], u['unit'], str(e)[-200:])
                    failed = True
                    continue
                u['how_stored'] = STREAM_STATUS if u.get('archive_stream') else SPLIT_STATUS if u['state'] == 'meta' else 'ARCHIVED-BOTH'
                u['state'], u['done'] = 'done', time.strftime('%Y-%m-%dT%H:%M:%S%z')
                apply_bulk_receipt(u, d, count=False)               # the receipt that made the row: the first pass starts, it is not a failed pass
                done.append(u)
            elif u and u.get('state') in ('agi', 'meta') and not d.get('ok'):
                u['rtx_err'] = d.get('err')
        for old in os.listdir(STATE):          # F9: rotated rtx_done files are already merged into the ledger above; keep 3 days
            if old.startswith('rtx_done.jsonl.') and old.rsplit('.', 1)[-1].isdigit() and t0 - int(old.rsplit('.', 1)[-1]) > 3 * 86400:
                try:
                    os.unlink(os.path.join(STATE, old))
                except OSError:
                    pass
    save_ledger(L)
    if os.path.isfile(batch) and not failed:
        stamp = int(t0)
        while os.path.exists(rp + '.%d' % stamp):
            stamp += 1
        os.rename(batch, rp + '.%d' % stamp)
    if done:
        for h in {u['host'] for u in done if u.get('spool')}:
            try:
                cleanup_spool(h, done, files=[u['spool'] for u in done if u['host'] == h and u.get('spool')])
            except Exception as e:
                say('rmspool %s: %s' % (h, e))
        lines = ['AUTO-EXPORT %s/%s (%s %s:%s) %s %s/%s (%s), ODB sha %s, record %s, TT %s FF %s, INDEX rows on both'
                 % (u['die'], u['element'], u['via'], u['host'], u['signoff'], u['how_stored'], u['die'], u['unit'],
                    'full record rtx-pro, metadata+display AGIdock' if u['how_stored'] == SPLIT_STATUS else 'full record both stores',
                    u['odb_sha'][:12], u['record'][:12], u.get('tt'), ff_text(u)) for u in done]
        post('\n'.join(lines))
        if queue_view_packs([u for u in done if not u.get('supersedes')]):   # SUPERSEDE-RECORD: same routed layout, the first export's pack stands.  5. the routed-layout pack of every new sign-off (EXPLORER-STORE-R1)
            start_view_packs()


# ---- 5. view pack (hub -> build host -> explorer store) ------------------------------------------------------------------
# EXPLORER-STORE-R1 (OWNER 11-22: every signed-off record shows its routed layout on the explorer, with no lane step).
VP_ROOT = os.environ.get('OT_VIEWPACK_ROOT', '/srv/opentallas-scratch2/claude/explorer-store-r1')   # per build host: venv/ (brotli + numpy), bin/node, tmp/
VP_CODE = os.environ.get('OT_VIEWPACK_CODE', '/srv/opentallas-scratch2/claude/rt/current/tools/fleet_viz')   # main checkout on every host
VP_STORE_HOST = os.environ.get('OT_VIEWPACK_STORE_HOST', 'epyc8')
VP_STORE_ENV = os.environ.get('OT_VIEWPACK_STORE_ENV', '/srv/opentallas-scratch2/claude/explorer-2-work/explorer2.env')   # LV_STORE, DESIGN_INDEX
VP_STORE_PY = os.environ.get('OT_VIEWPACK_STORE_PY', '/srv/opentallas-scratch2/claude/explorer-2-work/rt/venv/bin/python3')
VIEWPACK_PER_HOST = 2
# the hub timer runs with the systemd user PATH (no ~/.local/bin): name ot-run by its path (11-23: every cut failed 'No such file: ot-run')
OT_RUN = os.environ.get('OT_VIEWPACK_OT_RUN') or shutil.which('ot-run') or os.path.join(HOME, '.local/bin/ot-run')
# environment failures, not the job's: never counted as a try.  11-29: the per-host cut runtime had been cleaned off every build host but the store
# host, so every cut there ended "exit 127" and two such failures dropped the record from the queue for good.
VP_ENV_FAIL = ("No such file or directory: 'ot-run'", 'exit 127', 'NOT RUN: SETUP: --dir', 'load cap:')
VP_VARIANT = re.compile(r"__(a\d+_\d{4}|legalrows_\d+)$")
# One detached pack worker per hub. Serialize its archive imports so
# the archive also has sessions available for the count and normal exports.
VP_ARCHIVE = threading.Lock()


def view_pack_node(u):
    """explorer node id of a unit: <die>.<t|c>.<element without the re-sign suffix> (= design_index tid/cid, any_plan_records.record_id)"""
    return '%s.%s.%s' % (u['die'], 'c' if u.get('kind') == 'c' else 't', VP_VARIANT.sub('', u['element']))


def queue_view_packs(units, state=None):
    """append one view-pack job per unit to <state>/viewpack_queue.jsonl; -> number queued"""
    state = state or STATE
    jobs = [dict(node=view_pack_node(u), host=u['host'], odb=u['odb'], size=u.get('odb_size') or 0, sha=u.get('odb_sha'),
                 label='%s:%s' % (u['host'], u['odb']), queued=time.strftime('%Y-%m-%dT%H:%M:%S%z')) for u in units if u.get('odb') and u.get('die') and u.get('element')]
    if jobs:
        with open(os.path.join(state, 'viewpack_queue.jsonl'), 'a') as f:
            for j in jobs:
                f.write(json.dumps(j) + '\n')
    return len(jobs)


TERMINATED_HOSTS = ("epyc1", "epyc2", "epyc3", "epyc4", "epyc5", "epyc6", "epyc11", "epyc12", "intel1")     # removed by the provider (tools/fleet/host_caps.TERMINATED_HOSTS): their odb copies are gone


def view_pack_source_swept(message):
    return '.odb exists on none of the candidate hosts' in message


def view_pack_pending(state=None):
    """queued jobs not yet published (newest record per node wins; a job that failed twice is left out)"""
    state = state or STATE
    done, tries = set(), collections.Counter()
    dp = os.path.join(state, 'viewpack_done.jsonl')
    if os.path.isfile(dp):
        for line in open(dp):
            try:
                d = json.loads(line)
            except ValueError:
                continue
            k = (d.get('node'), d.get('sha') or d.get('label'))
            if d.get('ok'):
                done.add(k)
            else:
                msg = str(d.get('msg') or '')
                # Historical failures of a swept live source can use the archive now.
                if not view_pack_source_swept(msg) and not any(x in msg for x in VP_ENV_FAIL):
                    tries[k] += 1
    newest, qp = {}, os.path.join(state, 'viewpack_queue.jsonl')
    if os.path.isfile(qp):
        for line in open(qp):
            try:
                j = json.loads(line)
            except ValueError:
                continue
            newest[j.get('node')] = j
    q = []
    for j in newest.values():     # only the newest record of a node: an older one must never be published over it
        k = (j.get('node'), j.get('sha') or j.get('label'))
        if k in done or tries[k] >= 2:
            continue
        if j.get('host') in TERMINATED_HOSTS:     # P-TERMINATED-HOST-STILL-PROBED (5f84f94549, dropped by 2843dc363c): ot-run would block on the dead probe
            continue
        q.append(j)
    return q


def view_pack_cmds(j):
    """-> (ot-run argv for the cut on the build host, publish command for the store host, pack dir on the build host)"""
    group = 'archive/' + j['sha'] if j.get('archive_odb') else 'auto'
    w = '%s/tmp/%s/%s' % (VP_ROOT, group, j['node'])
    mem = int((j.get('size') or 0) * 16 / 1e9 + 16)   # the tile step peaks above the extraction (explorer cut_one.sh)
    cut = ('mkdir -p {w} && {L}/venv/bin/python3 -I {code}/design_export.py cut --node {n} --db {db} --work {w} --py {L}/venv/bin/python3 '
           '--node-bin {L}/bin/node --db-label {lab} --no-timing --drop-raw > {w}.log 2>&1; r=$?; tail -2 {w}.log; exit $r').format(
        w=shlex.quote(w), L=VP_ROOT, code=VP_CODE, n=shlex.quote(j['node']), db=shlex.quote(j['odb']), lab=shlex.quote(j['label']))
    inc = '%s/incoming/%s' % (VP_ROOT, j['node'])
    if j.get('archive_odb'):
        inc = '%s/incoming/%s/%s' % (VP_ROOT, group, j['node'])
    pub = ('set -a; . {env}; set +a; cd {code} && nice -n 10 {py} -I design_export.py publish --node {n} --pack {inc}/{n}.lvp --index "$DESIGN_INDEX" '
           '--store "$LV_STORE"{keep} 2>&1 | tail -1; for f in {inc}/{n}.lvp {inc}/verify.json {inc}/cut.json; do rm -f "$f"; done').format(
        env=VP_STORE_ENV, code=VP_CODE, py=VP_STORE_PY, n=shlex.quote(j['node']), inc=shlex.quote(inc),
        keep=' --preserve-existing' if j.get('archive_odb') else '')
    run = [OT_RUN, '--hosts', j['host'], '--dir', VP_ROOT, '--no-spill',
           '--stage', VP_CODE, '--stage', j['odb'], '--mem', str(mem), '--threads', '4',
           '--', 'bash', '-c', cut]
    return run, pub, w, inc


def ensure_vp_runtime(host):
    """the cut runtime (VP_ROOT/venv + bin/node) of a build host; restored from the store host when it is missing (cleaned scratch, new host).
    -> None or error text"""
    test = 'test -x %s/venv/bin/python3 && test -x %s/bin/node' % (shlex.quote(VP_ROOT), shlex.quote(VP_ROOT))
    if subprocess.run(SSH + [host, test], capture_output=True, timeout=120, stdin=subprocess.DEVNULL).returncode == 0:
        return None
    src = subprocess.Popen(SSH + [VP_STORE_HOST, 'tar -C %s -cz venv bin' % shlex.quote(VP_ROOT)], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL)
    dst = subprocess.run(SSH + [host, 'mkdir -p %s && tar -C %s -xz --skip-old-files && %s' % (shlex.quote(VP_ROOT), shlex.quote(VP_ROOT), test)],
                         stdin=src.stdout, capture_output=True, timeout=1800)
    src.stdout.close()
    src.wait()
    if src.returncode or dst.returncode:
        return 'cut runtime restore on %s failed: rc %s/%s (exit 127)' % (host, src.returncode, dst.returncode)
    return None


def newer_pack(index_text, queued):
    """True when the store's pack index of a node was updated after the job was queued: that pack is of this record or a later one"""
    try:
        fmt = '%Y-%m-%dT%H:%M:%S%z'
        return datetime.datetime.strptime(json.loads(index_text)['updated'], fmt) > datetime.datetime.strptime(queued, fmt)
    except (ValueError, KeyError, TypeError):
        return False


def store_has_newer_pack(j):
    cmd = 'set -a; . %s; set +a; cat "$LV_STORE"/elements/%s/index.json 2>/dev/null' % (VP_STORE_ENV, shlex.quote(j['node']))
    r = subprocess.run(SSH + [VP_STORE_HOST, cmd], capture_output=True, text=True, timeout=120, stdin=subprocess.DEVNULL)
    return newer_pack(r.stdout, j.get('queued'))


def view_pack_archive_candidates(j, rows):
    """Exact INDEX-backed ODB paths for a swept live source, newest row first."""
    sha = j.get('sha') or ''
    identity = j['node'].split('.', 2)
    if len(identity) != 3 or not re.fullmatch('[a-f0-9]{64}', sha) or not j.get('size'):
        return []
    die, kind, element = identity
    if die not in DIES or kind not in ('t', 'c'):
        return []
    root = '%s/%s/' % (AGI_ROOT, die)
    paths = []
    for row in reversed(rows):
        if (len(row) < 10 or row[0] != die or row[2] != kind or row[7] != sha
                or row[6] != str(j['size']) or VP_VARIANT.sub('', row[1]) != element):
            continue
        # Split export can leave the database column empty; its metadata
        # path still gives the exact archived unit when the full ODB exists.
        db = row[4]
        if not db and row[9].endswith('/signoff.json'):
            db = row[9].removesuffix('signoff.json') + '6_final.odb'
        relative = db.removeprefix(root)
        if (db.startswith(root) and re.fullmatch(r'[A-Za-z0-9_.-]+/6_final[.]odb', relative)
                and relative.split('/', 1)[0] not in ('.', '..') and db not in paths):
            paths.append(db)
    return paths


def stage_view_pack_archive(j):
    """Copy an exact archived ODB to its original build host's scratch; no signoff state is changed."""
    with VP_ARCHIVE:
        candidates = view_pack_archive_candidates(j, agi_index())
        if not candidates:
            raise RuntimeError('no exact ODB in AGIdock INDEX')
        wanted = int(j['size'])
        find = ('for p in %s; do if [ -f "$p" ] && [ "$(stat -c %%s -- "$p")" = %d ]; then '
                'printf "%%s\\n" "$p"; break; fi; done') % (' '.join(map(shlex.quote, candidates)), wanted)
        found = agi(find, timeout=120)
        db = found.stdout.strip()
        if found.returncode or db not in candidates:
            raise RuntimeError('exact AGIdock ODB unavailable')
        root = '%s/tmp/archive/%s' % (VP_ROOT, j['sha'])
        dest = '%s/6_final.odb' % root
        quote = shlex.quote
        # Check the bytes received, then publish the complete input atomically. A
        # retry may reuse only a file with the same full SHA and byte count.
        stage = (
            'set -eu; d={root}; out={dest}; '
            'mkdir -p "$d"; printf "%s\\n" "$(( $(date +%s) + 86400 ))" > "$d/.ot-keep-until"; '
            'p=$(mktemp "$d/.odb.XXXXXX"); trap \'rm -f -- "$p"\' EXIT; '
            'cat > "$p"; test "$(stat -c %s -- "$p")" = {size}; '
            'printf "%s  %s\\n" {sha} "$p" | sha256sum -c -; '
            'mv -nT "$p" "$out"; test "$(stat -c %s -- "$out")" = {size}; '
            'printf "%s  %s\\n" {sha} "$out" | sha256sum -c -'
        ).format(root=quote(root), dest=quote(dest), size=wanted, sha=quote(j['sha']))
        with subprocess.Popen(AGI + ['cat -- %s' % quote(db)], stdin=subprocess.DEVNULL,
                              stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) as source:
            try:
                received = subprocess.run(SSH + [j['host'], stage], stdin=source.stdout,
                                          capture_output=True, text=True, timeout=6 * 3600)
            finally:
                source.stdout.close()
            if source.wait() or received.returncode:
                raise RuntimeError('AGIdock ODB staging/hash check failed: ' + received.stderr[-170:])
        return dict(j, odb=dest, label='AGIdock:' + db, archive_odb=db)


def view_pack_one(j, state=None):
    """cut one pack on its build host, copy it to the store host, publish; -> (ok, message)"""
    if store_has_newer_pack(j):     # never cut an old backlog entry over a pack published since
        return True, 'superseded: the store pack of this node is newer than the queued job'
    err = ensure_vp_runtime(j['host'])
    if err:
        return False, err
    run, pub, w, inc = view_pack_cmds(j)
    r = subprocess.run(run, capture_output=True, text=True, timeout=12 * 3600, stdin=subprocess.DEVNULL)
    if r.returncode == 78 and view_pack_source_swept(r.stdout + r.stderr):
        try:
            j = stage_view_pack_archive(j)
        except (OSError, subprocess.SubprocessError, RuntimeError) as exc:
            return False, 'archive fallback for swept source: %s' % exc
        run, pub, w, inc = view_pack_cmds(j)
        r = subprocess.run(run, capture_output=True, text=True, timeout=12 * 3600, stdin=subprocess.DEVNULL)
    if r.returncode:
        return False, 'cut rc %d: %s' % (r.returncode, (r.stdout + r.stderr)[-300:])
    if j.get('archive_odb') and store_has_newer_pack(j):
        return True, 'superseded: a newer store pack appeared before archived input publication'
    subprocess.run(SSH + [VP_STORE_HOST, 'mkdir -p %s' % shlex.quote(inc)], capture_output=True, timeout=120, stdin=subprocess.DEVNULL)
    for f in (j['node'] + '.lvp', 'verify.json', 'cut.json'):
        r = subprocess.run(['scp', '-3', '-q', '-o', 'ControlPath=none', '-o', 'BatchMode=yes', '%s:%s/%s' % (j['host'], w, f), '%s:%s/' % (VP_STORE_HOST, inc)],
                           capture_output=True, text=True, timeout=3600)
        if r.returncode:
            return False, 'copy %s: %s' % (f, r.stderr[-200:])
    r = subprocess.run(SSH + [VP_STORE_HOST, pub], capture_output=True, text=True, timeout=1800, stdin=subprocess.DEVNULL)
    if 'published' not in r.stdout:
        return False, 'publish: %s %s' % (r.stdout[-200:], r.stderr[-200:])
    subprocess.run(SSH + [j['host'], 'rm -f %s/%s.lvp' % (shlex.quote(w), shlex.quote(j['node']))], capture_output=True, timeout=120, stdin=subprocess.DEVNULL)
    return True, r.stdout.strip()[-200:]


def view_packs(a=None, state=None, one=view_pack_one):
    """worker: every pending job, at most VIEWPACK_PER_HOST at a time per build host; results to viewpack_done.jsonl"""
    import threading
    state = state or STATE
    lk = open(os.path.join(state, 'viewpack.lock'), 'w')
    try:
        fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return 0
    jobs = view_pack_pending(state)
    sem = collections.defaultdict(lambda: threading.Semaphore(VIEWPACK_PER_HOST))
    wl = threading.Lock()

    def run(j):
        with sem[j['host']]:
            try:
                ok, msg = one(j)
            except Exception as e:
                ok, msg = False, '%s: %s' % (type(e).__name__, e)
        with wl, open(os.path.join(state, 'viewpack_done.jsonl'), 'a') as f:
            f.write(json.dumps(dict(node=j['node'], sha=j.get('sha'), label=j['label'], ok=ok, msg=msg[-300:], at=time.strftime('%Y-%m-%dT%H:%M:%S%z'))) + '\n')
        say('VIEWPACK %s %s %s' % (j['node'], 'published' if ok else 'FAILED', msg[-160:]))
    ts = [threading.Thread(target=run, args=(j,)) for j in jobs]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    return 0


def _detach_popen(argv, **kw):
    """detach.Popen: its own systemd unit when this process is a service (whose cgroup is killed when it ends); a copied-out file uses Popen"""
    import subprocess
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.append(here)
    try:
        import detach
    except ImportError:
        return subprocess.Popen(argv, **kw)
    return detach.Popen(argv, **kw)


def start_view_packs():
    """detached worker (the drain never waits for a cut); off with OT_VIEWPACK=0 and under pytest"""
    if os.environ.get('OT_VIEWPACK', '1') == '0' or 'PYTEST_CURRENT_TEST' in os.environ:
        return None
    return _detach_popen([sys.executable, '-I', os.path.abspath(__file__), 'view-packs'], start_new_session=True, stdin=subprocess.DEVNULL,
                            stdout=open(os.path.join(STATE, 'viewpack.log'), 'a'), stderr=subprocess.STDOUT)


def kick_view_packs(state=None):
    """every drain: start the worker when jobs are pending and none runs (a worker that died leaves its queue for the next new export otherwise)"""
    state = state or STATE
    if not view_pack_pending(state):
        return None
    with open(os.path.join(state, 'viewpack.lock'), 'a') as lk:
        try:
            fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            return None
    return start_view_packs()


def evidence_backfill(L, budget_s=1500):
    """EVIDENCE-EXPORT-1119: for every exported ('done') unit whose kit still exists on its host, list its landing evidence + view pack, hash it and queue it for rtx-pro (evidence_rtx.json).
    Units whose kit is gone stay without (nothing to copy).  A unit is tried once per drain; evidence_done.jsonl from rtx-pro marks it ev_done."""
    t0, queue = time.time(), []
    dp = os.path.join(STATE, 'evidence_done.jsonl')
    if os.path.isfile(dp):
        for line in open(dp):
            try:
                d = json.loads(line)
            except ValueError:
                continue
            u = L['units'].get(d.get('key'))
            if u and d.get('ok'):
                u['ev_done'] = time.strftime('%Y-%m-%dT%H:%M:%S%z')
        os.replace(dp, dp + '.%d' % int(t0))
    for k, u in L['units'].items():
        if u.get('state') != 'done' or u.get('ev_done') or u.get('ev_none') or not u.get('host') or not u.get('signoff'):
            continue
        if time.time() - t0 > budget_s:
            break
        try:
            ev = probe(u['host'], 'evidence', dict(signoff=u['signoff']), timeout=600)[0]
        except Exception as e:
            say('evidence %s: %s' % (k, e))
            continue
        fl = [tuple(x) for x in ev.get('files') or ()]
        if not fl and ev.get('kit_binding_fail'):
            say('evidence %s: strict kit binding refusal (%s); retried next run' % (k, ev.get('err')))
            continue
        if not fl:
            u['ev_none'] = ev.get('err') or 'no kit evidence on host'
            continue
        hs = probe(u['host'], 'hash', dict(paths=[os.path.join(d, f) for d, f in fl]), timeout=3600)[0]
        u['ev_files'] = [[d, f] for d, f in fl if hs[os.path.join(d, f)][0]]
        u['ev_shas'] = {f: hs[os.path.join(d, f)][0] for d, f in fl if hs[os.path.join(d, f)][0]}
    queue = [dict(key=k, die=u['die'], unit=u['unit'], host=u['host'], files=u['ev_files'], shas=u['ev_shas'])
             for k, u in L['units'].items() if u.get('ev_files') and not u.get('ev_done')]
    tmp = os.path.join(STATE, 'evidence_rtx.json.tmp')
    with open(tmp, 'w') as f:
        json.dump(queue, f, indent=1)
    os.replace(tmp, os.path.join(STATE, 'evidence_rtx.json'))
    save_ledger(L)
    say('evidence backfill: %d unit(s) queued for rtx-pro' % len(queue))


MAIN_GIT = os.environ.get('OT_MAIN_GIT', '/srv/opentallas-scratch2/git/OpenTallas.git')
SIGNOFF_NAME = re.compile(r'(^|/)([^/]*\.)?signoff\.json$')


def main_record_shas(git_dir=None, ref='main'):
    """CLEAN-AGGR-R3 11-22 (intel2 at 150 GB): a sign-off record committed to main IS exported (git is the store of record); every source tree copy carries the
    221 tracked records (physical/ref_tile views, results/...) and the guard refused those trees as 'signed record not exported'.  -> sha256 set ({} on error)"""
    g = ['git', '--git-dir', git_dir or MAIN_GIT]
    try:
        ls = subprocess.run(g + ['ls-tree', '-r', ref], capture_output=True, text=True, timeout=300).stdout
        objs = [ln.split()[2] for ln in ls.splitlines() if ln.split('\t')[0].split()[1:2] == ['blob'] and SIGNOFF_NAME.search(ln.split('\t', 1)[1])]
        if not objs:
            return set()
        out = subprocess.run(g + ['cat-file', '--batch'], input=('\n'.join(objs) + '\n').encode(), capture_output=True, timeout=300).stdout
    except (OSError, subprocess.SubprocessError, IndexError):
        return set()
    shas, i = set(), 0
    while i < len(out):
        j = out.index(b'\n', i)
        hdr = out[i:j].split()
        if len(hdr) < 3 or hdr[1] != b'blob':
            break
        n = int(hdr[2])
        shas.add(hashlib.sha256(out[j + 1:j + 1 + n]).hexdigest())
        i = j + 1 + n + 1
    return shas


def legacy_record_shas(root=None, cache_path=None):
    """FLEET-OPS 11-25 (fable-fix-qc-n refused for sta_cland_w1574_e_s26): legacy INDEX rows carry an empty 'record' column, so a byte-identical copy of an
    exported signoff.json was never in exported_records.txt.  On rtx-pro: sha256 of the signoff.json stored next to each such row's DB (cached by
    path/size/mtime).  -> sorted shas"""
    root = root or RTX_ROOT
    cache_path = cache_path or os.path.join(STATE, 'legacy_record_cache.json')
    try:
        cache = json.load(open(cache_path))
    except (OSError, ValueError):
        cache = {}
    out = set()
    try:
        lines = open(os.path.join(root, 'INDEX.tsv')).read().splitlines()
    except OSError:
        return []
    for l in lines:
        c = l.split('\t')
        if len(c) < 8 or re.fullmatch(r'[0-9a-f]{64}', c[3] or ''):
            continue
        for db in (c[5], c[4]):
            so = os.path.join(os.path.dirname(db), 'signoff.json') if db.startswith(root.rstrip('/') + '/') else ''
            if not so or not os.path.isfile(so):
                continue
            st = os.stat(so)
            k = '%s|%d|%d' % (so, st.st_size, int(st.st_mtime))
            if k not in cache:
                cache[k] = hashlib.sha256(open(so, 'rb').read()).hexdigest()
            out.add(cache[k])
    try:
        os.makedirs(os.path.dirname(cache_path), exist_ok=True)
        json.dump(cache, open(cache_path + '.tmp', 'w')); os.replace(cache_path + '.tmp', cache_path)
    except OSError:
        pass
    return sorted(out)


def _num(x):
    try:
        return float(str(x).split()[0])
    except (ValueError, IndexError, TypeError):
        return None


def indexed_tt_ff(row):
    """(TT, FF) the INDEX row's src column recorded ('... R-MINIMAL SIGNED TT <n> FF <n> ...'); (None, None) for a legacy row without them"""
    m = re.search(r'\bTT (\S+) FF (\S+)', row[11] if len(row) > 11 else '')
    return (_num(m.group(1)), _num(m.group(2))) if m else (None, None)


def claim_equivalent_record(L, key, u, osha, rows):
    """FLEET-OPS-R5 11-29 (COORD, GUARD/EXPORTER MISMATCH): a record whose ODB sha is already a genuine INDEX row is skipped (no second export), but the
    delete guard looks up the RECORD sha (signoff.json sha256) in exported_records.txt, so the kit that holds it stayed refused for ever (5 epyc10 kits,
    jobs 012eb2cdb6d4 2282f46a1c17 4d7031b5d791 9d19e99235cb b5c1eec28c1f).  The record is an equivalent copy of the indexed export when (1) the ODB sha256
    is an INDEX row the exporter read this drain (the rtx-pro/AGIdock INDEX; a ledger-only sighting does not count) and (2) the record's TT and FF equal
    the figures the indexed row carries (same routed DB, same measured result; a row without figures or a differing figure is not equivalent).  The
    sha goes into the ledger unit (equiv_records) and write_guard_exported lists it, so the list stays right after every rebuild.  -> True when listed."""
    rec = u.get('record')
    if not rec or not re.fullmatch(r'[0-9a-f]{64}', rec):
        return False
    row = next((r for r in rows if r[7] == osha), None)
    if row is None:
        return False
    itt, iff = indexed_tt_ff(row)
    tt, ff = _num(u.get('tt')), _num(u.get('ff'))
    if None in (itt, iff, tt, ff) or abs(itt - tt) > 1e-6 or abs(iff - ff) > 1e-6:
        return False
    cur = L['units'].get(key, {})
    if rec in cur.get('equiv_records', ()):
        return False
    L['units'][key] = dict(cur, state='skip', odb_sha=osha, why='ODB sha already in INDEX / ledger', signoff=cur.get('signoff') or u.get('signoff'),
                           equiv_records=sorted(set(cur.get('equiv_records', ())) | {rec}), equiv_index_row=row[0] + '/' + row[1])
    return True


def backfill_equivalent(L, cands, rows):
    """units skipped before the claim existed (state skip, no equiv_records): re-evaluate every candidate record that maps to one; -> number newly listed"""
    have = {r[7] for r in rows}
    n = 0
    for u in cands:
        if 'err' in u or not u.get('odb') or not u.get('record'):
            continue
        key = '%s:%s' % (u['host'], u['odb'])
        prev = L['units'].get(key) or {}
        if prev.get('state') == 'skip' and prev.get('odb_sha') in have and claim_equivalent_record(L, key, u, prev['odb_sha'], rows):
            n += 1
            say('equivalent record %s of %s listed for the delete guard (ODB sha %s in INDEX, TT/FF equal)' % (u['record'][:12], key, prev['odb_sha'][:12]))
    return n


def write_guard_exported(L, rows, hosts, push=True, git_dir=None):
    """CLEAN-AGGR-R2 (COORD / FABLE-FLOW-2000 item 5): the delete guard keeps a signed result until it is exported.  Write every exported sign-off record
    sha (INDEX 'record' column + ledger units in state done) and every exported ODB sha to ~/.local/state/ot-delete-guard/exported_records.txt and push it
    to the build hosts.  -> number of shas"""
    shas = set()
    for r in rows:
        for c in (r[3], r[7]):
            if re.fullmatch(r'[0-9a-f]{64}', c or ''):
                shas.add(c)
    for u in L.get('units', {}).values():
        if isinstance(u, dict) and u.get('state') == 'done':
            for c in (u.get('record'), u.get('odb_sha')):
                if isinstance(c, str) and re.fullmatch(r'[0-9a-f]{64}', c):
                    shas.add(c)
    for u in L.get('units', {}).values():     # equivalent copies of an indexed export (claim_equivalent_record)
        if isinstance(u, dict) and u.get('state') == 'skip':
            shas |= {c for c in u.get('equiv_records') or () if isinstance(c, str) and re.fullmatch(r'[0-9a-f]{64}', c)}
    shas |= main_record_shas(git_dir)
    try:      # legacy INDEX rows (empty record column): their stored signoff.json shas, reported by the rtx-pro cron (legacy_record_shas)
        shas |= {x.strip() for x in open(os.path.join(STATE, 'rtx_record_shas.txt')) if re.fullmatch(r'[0-9a-f]{64}', x.strip())}
    except OSError:
        pass
    d = os.path.join(HOME, '.local/state/ot-delete-guard')
    os.makedirs(d, exist_ok=True)
    out = os.path.join(d, 'exported_records.txt')
    with open(out + '.tmp', 'w') as f:
        f.write('# built %d (auto_export drain: INDEX record + ODB shas, ledger done, main records)\n' % time.time())
        f.writelines(x + '\n' for x in sorted(shas))
    os.replace(out + '.tmp', out)
    if push:
        for h in hosts:
            try:
                subprocess.run(['scp', '-q', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=20', '-o', 'ControlPath=none', out,
                                '%s:.local/state/ot-delete-guard/exported_records.txt.new' % h], timeout=120, capture_output=True)
                subprocess.run(SSH + [h, 'mv -f ~/.local/state/ot-delete-guard/exported_records.txt.new ~/.local/state/ot-delete-guard/exported_records.txt'],
                               timeout=120, capture_output=True)
            except Exception as e:
                say('guard exported list push %s: %s' % (h, e))
    return len(shas)


def grt_layer_row(die, element, osha, u):
    """GRT-LAYER 12-17: append the checked kit's row to lanes/evidence/GRT-LAYER-FINDINGS.tsv (grt_layer_table): die, element, the exported database sha, the finding.  Never blocks an
    export: any failure is a printed line.  A unit whose kit carried no check has no row"""
    g = u.get('grt_layer')
    if not g:
        say('GRT-LAYER NOT-CHECKED {}/{}: no row (a missing row means not checked, never clean): {}'.format(
            die, element, u.get('grt_layer_not_checked') or 'no reason carried (a record from a probe older than the reason field)'))
        return False
    try:
        row = GLT.row_of(die, element, osha, g, g.get('kit'))
        if row is None or g.get('odb_sha256') != osha:
            say('GRT-LAYER row not written for %s/%s: malformed check record %r' % (die, element, str(g)[:120]))
            return False
        return GLT.append_row(row)
    except (OSError, ValueError, KeyError) as e:
        say('GRT-LAYER row not written for %s/%s: %s' % (die, element, e))
        return False


# ARCHIVED-BYTES 12-16 (COORD ruling): the delete guard released a counted database when its sha was in exported_records.txt, i.e. when it was an INDEX
# row.  674 of the 905 counted shas (12-16) were rows of status RTX-FULL-AGI-META only: AGIdock holds the meta, the DB was to be at rtx-pro (rtx_db column)
# and none of those 674 files exists any more.  The guard now reads archived_dbs.txt instead: a sha is listed only when an archive copy of its BYTES was
# seen: a file of the INDEX size whose sha256 is the INDEX sha256.
#   AGIdock: archive_lookup (ONE content lookup, also `auto_export.py archive-lookup --shas FILE` for the census) finds every regular file of the exact INDEX
#     size anywhere under the archive root (<die>/<unit>__ax_<sha10>/, the plain <die>/<unit>/, any other path: no layout is assumed) and hashes them,
#     INDEX db path and <sha10> dirs first, until one matches.  Run on AGIdock over the AGIdock key, source shipped by agidock_lookup.
#   rtx-pro: the hub has no route to it; rtx-pull hashes its INDEX rtx_db files and sends rtx_verified_dbs.txt to the hub, each row with its own check time.
# Hashes are cached per (path, inode, ctime_ns, size, mtime_ns) and re-hashed after a per-entry window in [0.5, 1] x ARCHIVE_REVERIFY_H (staggered, so a
# warm-up does not expire all at once); a file not hashed within the run's budget is not listed.  Every row carries the epoch its file was last seen
# (present, right size, sha verified within the window); the builder and the guard drop a row older than ARCHIVED_ROW_MAX_AGE_H, whatever the header.
# When either source cannot be read (AGIdock lookup fails, rtx-pro report missing, malformed, future-dated or older than RTX_REPORT_MAX_AGE_H) the list
# is written '# archived-bytes-UNVERIFIED' with no rows, and the guard releases nothing.  exported_records.txt (signed-record export) is unchanged.
INDEX_COLS = 12               # die element kind record db rtx_db size sha256 pack meta status src
ARCHIVE_REVERIFY_S = float(os.environ.get('OT_ARCHIVE_REVERIFY_H', 168)) * 3600
ARCHIVE_VERIFY_BUDGET_S = float(os.environ.get('OT_ARCHIVE_VERIFY_BUDGET_S', 120))     # AGIdock hashing per drain (the cache carries it over)
RTX_VERIFY_BUDGET_S = float(os.environ.get('OT_RTX_VERIFY_BUDGET_S', 600))             # rtx-pro hashing per rtx-pull
RTX_REPORT_MAX_AGE_H = float(os.environ.get('OT_RTX_REPORT_MAX_AGE_H', 12))
ARCHIVED_KEEP_MAX_H = float(os.environ.get('OT_ARCHIVE_KEEP_MAX_H', 2))  # TOOLFIX 12-23 (COORD, PR-REVIEW-2 #853): a failed rebuild keeps the last VERIFIED list at most this long (a database that left the archive stays 'archived' for no longer)
ARCHIVED_ROW_MAX_AGE_H = 12.0  # = ot_delete_guard.ARCHIVED_MAX_AGE_H default: a row whose file was last seen longer ago is not listed
AGI_VERIFY_CACHE = '~/.local/state/ot-archive-verify/sha_cache.json'
ARCHIVED_HEADER = '# archived-bytes-verified'
ARCHIVED_UNVERIFIED = '# archived-bytes-UNVERIFIED'
RTX_REPORT_HEADER = '# rtx-bytes-verified'
SHA64 = re.compile(r'[0-9a-f]{64}')
SCP = ['scp', '-q', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=20', '-o', 'ControlPath=none']


def bytes_cache_load(cache_path):
    """the sha cache {key: [sha256, hashed_epoch]} ({} when missing or malformed).  Self-contained: shipped to AGIdock."""
    import json
    try:
        c = json.load(open(cache_path))
    except (OSError, ValueError):
        return {}
    return c if isinstance(c, dict) else {}


def bytes_cache_save(cache_path, cache, now, reverify_s):
    """write the cache, dropping entries hashed more than 2 x reverify_s ago or in the future.  Self-contained: shipped to AGIdock."""
    import json, os
    keep = {k: v for k, v in cache.items() if isinstance(v, list) and len(v) == 2 and isinstance(v[1], (int, float)) and 0 <= now - v[1] <= 2 * reverify_s}
    try:
        os.makedirs(os.path.dirname(cache_path), exist_ok=True)
        tmp = '%s.tmp%d' % (cache_path, os.getpid())
        with open(tmp, 'w') as f:
            json.dump(keep, f)
        os.replace(tmp, cache_path)
    except OSError:
        pass


def bytes_check(path, size, want, cache, now, reverify_s, deadline):
    """-> [status, seen_epoch]: ok (regular file, size and sha256 equal; seen_epoch = now), missing (absent, not a regular file, unreadable), size, sha
    (size equal, content differs) or pending (would need a hash after `deadline`).  The sha is cached per (path, inode, ctime_ns, size, mtime_ns): a
    file replaced in place or by rename, even with its size and mtime kept (cp -p, rsync -a), is hashed again.  An entry is reused for a window in
    [0.5, 1] x reverify_s fixed per key (staggered expiry); one hashed in the future is never reused.  Self-contained: shipped to AGIdock."""
    import hashlib, os, stat, subprocess, time
    try:
        st = os.lstat(path)
    except OSError:
        return ['missing', None]
    if not stat.S_ISREG(st.st_mode):
        return ['missing', None]
    zst = path.endswith('.zst')       # DB-ZST: a stored <name>.zst counts for <name>: its DECOMPRESSED size and sha256 are compared (never the compressed bytes)
    if not zst and st.st_size != int(size):
        return ['size', None]
    key = '%s|%d|%d|%d|%d' % (path, st.st_ino, st.st_ctime_ns, st.st_size, st.st_mtime_ns)
    win = reverify_s * (0.5 + 0.5 * int(hashlib.sha256(key.encode()).hexdigest()[:8], 16) / 0xffffffff)
    c = cache.get(key)
    if not (isinstance(c, list) and len(c) == 2 and isinstance(c[0], str) and isinstance(c[1], (int, float)) and 0 <= now - c[1] <= win):
        if time.time() > deadline:
            return ['pending', None]
        h = hashlib.sha256()
        n = 0
        try:
            if zst:
                pr = subprocess.Popen(['zstd', '-dc', '--', path], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
                for b in iter(lambda: pr.stdout.read(8 << 20), b''):
                    h.update(b)
                    n += len(b)
                if pr.wait() != 0 or n != int(size):
                    return ['sha', None]            # a broken or truncated .zst is a mismatch, never 'missing' and never ok
            else:
                with open(path, 'rb') as f:
                    for b in iter(lambda: f.read(8 << 20), b''):
                        h.update(b)
        except OSError:
            return ['missing', None]
        c = cache[key] = [h.hexdigest(), now]
    return ['ok' if c[0] == want else 'sha', now]


def verify_bytes(items, cache_path, budget_s, reverify_s, now=None):
    """items [[path, size, sha256], ...] -> [[status, seen_epoch], ...] in the same order (bytes_check).  Self-contained: shipped to AGIdock."""
    import time
    now = time.time() if now is None else now
    deadline = time.time() + budget_s
    cache = bytes_cache_load(cache_path)
    out = [bytes_check(p, s, w, cache, now, reverify_s, deadline) for p, s, w in items]
    bytes_cache_save(cache_path, cache, now, reverify_s)
    return out


def archive_lookup(searches, root, cache_path, budget_s, reverify_s, now=None):
    """THE content lookup (ARCHIVED-BYTES 12-16).  searches [[sha256, size, [hint paths]], ...] -> [[sha256, status, path, seen_epoch], ...] in the same
    order.  Every regular file (symlinks not followed) under root whose size is exactly `size` is a candidate, whatever its path or name; the hints (the
    INDEX db path) and paths holding sha[:10] are hashed first, the rest in path order; the first whose sha256 equals the sha is the answer (status ok).
    Otherwise status none (no candidate of that size), sha (candidates, none matches) or pending (budget spent before every candidate was hashed).
    Self-contained: shipped to AGIdock with bytes_check / bytes_cache_load / bytes_cache_save."""
    import os, stat, time
    now = time.time() if now is None else now
    deadline = time.time() + budget_s
    sizes = {int(s[1]) for s in searches}
    by_size = {}
    for d, ds, fs in os.walk(root, followlinks=False):      # a symlinked dir is never entered (bytes outside the root are not archive bytes)
        for f in fs:
            p = os.path.join(d, f)
            try:
                st = os.lstat(p)
            except OSError:
                continue
            if stat.S_ISREG(st.st_mode) and st.st_size in sizes:
                by_size.setdefault(st.st_size, []).append(p)
    cache = bytes_cache_load(cache_path)
    out = []
    for sha, size, hints in searches:
        cands = list(by_size.get(int(size), []))
        hs = set(hints or ())
        for h_ in sorted(hs):                  # DB-ZST: the INDEX db path, stored as <path>.zst (its size is the compressed one, so the size walk cannot find it)
            if h_.endswith('.zst') or h_ + '.zst' in cands:
                continue
            try:
                if stat.S_ISREG(os.lstat(h_ + '.zst').st_mode):
                    cands.append(h_ + '.zst'); hs.add(h_ + '.zst')
            except OSError:
                pass
        cands = sorted(cands, key=lambda p: (p not in hs, sha[:10] not in p, p))
        res = [sha, 'none' if not cands else 'sha', None, None]
        for p in cands:
            r = bytes_check(p, size, sha, cache, now, reverify_s, deadline)
            if r[0] == 'ok':
                res = [sha, 'ok', p, r[1]]
                break
            if r[0] == 'pending':
                res = [sha, 'pending', None, None]
        out.append(res)
    bytes_cache_save(cache_path, cache, now, reverify_s)
    return out


AGI_RETRY_S = float(os.environ.get('OT_AGI_LOOKUP_RETRY_S', 20))
AGI_RECHECK_TIMEOUT_S = float(os.environ.get('OT_AGI_RECHECK_TIMEOUT_S', 300))
AGI_EXTRA_S = float(os.environ.get('OT_AGI_LOOKUP_EXTRA_S', 1800))            # TOOLFIX 12-22: the walk of the archive root may take this long on top of the hash budget (was 900)
AGI_MIN_RETRY_S = float(os.environ.get('OT_AGI_LOOKUP_MIN_RETRY_S', 60))      # a retry needs at least this much of the shared deadline left


AGI_LOOKUP_DRIVER = '''
import json, os, sys
d = json.load(sys.stdin)
json.dump(archive_lookup(d["searches"], d["root"], os.path.expanduser(d["cache"]), d["budget"], d["reverify"]), sys.stdout)
'''


def agidock_lookup(searches, budget_s=None, runner=None):
    """archive_lookup on AGIdock over the AGIdock key; raises when AGIdock cannot be reached or the answer is not one well-formed result per search"""
    budget_s = ARCHIVE_VERIFY_BUDGET_S if budget_s is None else budget_s
    script = ''.join(inspect.getsource(f) + '\n\n' for f in (bytes_cache_load, bytes_cache_save, bytes_check, archive_lookup)) + AGI_LOOKUP_DRIVER
    payload = json.dumps(dict(searches=searches, root=AGI_ROOT, cache=AGI_VERIFY_CACHE, budget=budget_s, reverify=ARCHIVE_REVERIFY_S))
    # FLEET-FIX 12-18: one failed run (rc 1 at 20:15Z, 12-18) turned the whole list UNVERIFIED and refused every counted-database delete on epyc8/epyc10 until
    # the next drain; its reason was cut to 'File "<string>", line' so the cause was lost.  A transient failure (ssh drop, AGIdock busy) is retried once after
    # AGI_RETRY_S; the error now leads with the LAST stderr line (the exception) before anything else.
    run = runner or agi
    r = None
    # #309 review F1: the two attempts share ONE deadline, so the worst case stays at the old single-timeout bound (budget_s + 900) plus the retry sleep,
    # not 2 x (budget_s + 900) + AGI_RETRY_S (2060 s at the 120 s default, longer than the 900 s drain WALL_S).  The retry is for fast failures (rc 1, ssh drop);
    # a first attempt that used the whole timeout is not retried.
    t_start = time.time()
    deadline = t_start + budget_s + AGI_EXTRA_S + AGI_RETRY_S
    for attempt in (1, 2):
        left = deadline - time.time() if attempt == 2 else budget_s + AGI_EXTRA_S
        if attempt == 2 and left < AGI_MIN_RETRY_S:
            break
        try:
            r = run('python3 -I -c %s' % shlex.quote(script), input=payload, timeout=left)
            res = json.loads(r.stdout) if not r.returncode else None
        except (subprocess.TimeoutExpired, OSError, ValueError) as e:
            r, res = None, None
            last = '%s: %s' % (type(e).__name__, str(e)[:150])
        if res is not None:
            break
        if r is not None:
            lines = [l for l in (r.stderr or '').strip().splitlines() if l.strip()]
            last = lines[-1][:200] if lines else 'no stderr'
        if attempt == 1:
            time.sleep(AGI_RETRY_S)
    if res is None:
        raise RuntimeError('AGIdock archive lookup failed twice (rc %s): %s' % (r.returncode if r is not None else 'none', last))
    if not isinstance(res, list) or len(res) != len(searches) or not all(isinstance(x, list) and len(x) == 4 and x[0] == s[0] for x, s in zip(res, searches)):
        raise RuntimeError('AGIdock archive lookup: malformed answer')
    return res


AGI_RECHECK_DRIVER = '''
import json, os, sys
d = json.load(sys.stdin)
json.dump(verify_bytes(d["items"], os.path.expanduser(d["cache"]), 0, d["reverify"]), sys.stdout)
'''


def agidock_recheck(searches, prev, runner=None):
    """TOOLFIX 12-22, the fallback when the full lookup (agidock_lookup) failed: no walk of the archive root and no new hash.  prev {sha: [(path, size)]} are the
    rows of the last VERIFIED list; each is looked at on AGIdock with the SAME bytes_check as the full lookup, budget 0: ok only when the file is still there,
    its size equal and its sha cache entry (keyed by path, inode, ctime_ns, size, mtime_ns, inside the re-verify window) says the wanted sha, i.e. the file is
    unchanged since a hash.  A file that changed, moved or whose cache entry expired is 'pending' (not listed).  -> the agidock_lookup answer shape.
    Raises when AGIdock cannot be reached or the answer is malformed."""
    items = [[p, sz, s[0]] for s in searches for p, sz in prev.get(s[0], ()) if sz == s[1]]
    if not items:
        return [[s[0], 'pending', None, None] for s in searches]
    script = ''.join(inspect.getsource(f) + '\n\n' for f in (bytes_cache_load, bytes_cache_save, bytes_check, verify_bytes)) + AGI_RECHECK_DRIVER
    payload = json.dumps(dict(items=items, cache=AGI_VERIFY_CACHE, reverify=ARCHIVE_REVERIFY_S))
    r = (runner or agi)('python3 -I -c %s' % shlex.quote(script), input=payload, timeout=AGI_RECHECK_TIMEOUT_S)
    if r.returncode:
        lines = [l for l in (r.stderr or '').strip().splitlines() if l.strip()]
        raise RuntimeError('AGIdock recheck rc %s: %s' % (r.returncode, lines[-1][:200] if lines else 'no stderr'))
    res = json.loads(r.stdout)
    if not isinstance(res, list) or len(res) != len(items) or not all(isinstance(x, list) and len(x) == 2 for x in res):
        raise RuntimeError('AGIdock recheck: malformed answer')
    got = {}
    for (p, sz, sha), (st, seen) in zip(items, res):
        if st == 'ok' and sha not in got:
            got[sha] = [sha, 'ok', p, seen]
    return [got.get(s[0]) or [s[0], 'pending', None, None] for s in searches]


def read_verified_rows(path, now=None):
    """the rows of a previous VERIFIED archived_dbs list -> {sha: [(path, size)]} (agidock rows only; {} when missing, unparseable or not a VERIFIED list)"""
    out = {}
    try:
        with open(path) as f:
            if not f.readline().startswith(ARCHIVED_HEADER + ' '):
                return {}
            for ln in f:
                a = ln.rstrip('\n').split('\t')
                if len(a) == 5 and a[1] == 'agidock' and SHA64.fullmatch(a[0]) and a[3].isdigit():
                    out.setdefault(a[0], []).append((a[2], int(a[3])))
    except OSError:
        return {}
    return out


def index_searches(rows, shas):
    """-> [[sha256, size, [INDEX db paths]]] for every sha of `shas` with a well-formed INDEX row (one search per (sha, size)); shas without a row: none"""
    want, out = {}, []
    for c in rows:
        if len(c) == INDEX_COLS and c[7] in shas and SHA64.fullmatch(c[7]) and c[6].isdigit():
            want.setdefault((c[7], int(c[6])), set()).update([c[4]] if c[4].startswith('/') else [])
    for (sha, size), hints in sorted(want.items()):
        out.append([sha, size, sorted(hints)])
    return out


def agi_archive_path(p, sha):
    """is `p` a place on AGIdock where the bytes of database `sha` count as archived?  AGI_ROOT, or (FLEET 12-25) the content-addressed folder AGI_BYSHA with
    exactly the name <first two digits>/<sha>.odb or .odb.zst; every other file beside or below that folder's parent does not count.  The bytes themselves
    (unpacked) are hashed by archive_lookup / bytes_check before a path gets here."""
    return under_root(p, AGI_ROOT) or p in ['%s/%s/%s.odb%s' % (AGI_BYSHA, sha[:2], sha, z) for z in ('', '.zst')]


def index_db_items(rows, column, root):
    """-> [(path, size, sha256)] of well-formed INDEX rows whose `column` (4 db, 5 rtx_db) is a *.odb under root (garbled rows, other paths, the NO-DB
    rows whose rtx_db is their signoff.json: none)"""
    out = []
    for c in rows:
        if len(c) != INDEX_COLS or not SHA64.fullmatch(c[7]) or not c[6].isdigit():
            continue
        p = c[column]
        if p.startswith(root.rstrip('/') + '/') and p.endswith('.odb') and '/../' not in p and '/./' not in p:
            out.append((p, int(c[6]), c[7]))
    return out


def rtx_verified_report(root=None, cache_path=None, budget_s=None, now=None):
    """rtx-pro side: hash every rtx_db file of the local INDEX -> report text for the hub ('# rtx-bytes-verified <epoch> ...', then <sha256>\\t<path>\\t
    <size>\\t<seen epoch> per verified file), or None when the local INDEX is unreadable (the hub copy then goes stale: the guard releases nothing)"""
    root = root or RTX_ROOT
    now = time.time() if now is None else now
    try:
        lines = open(os.path.join(root, 'INDEX.tsv')).read().splitlines()
    except OSError:
        return None
    items = sorted(set(index_db_items([l.split('\t') for l in lines[1:]], 5, root)))
    res = verify_bytes([list(x) for x in items], cache_path or os.path.join(STATE, 'rtx_verify_cache.json'),
                       RTX_VERIFY_BUDGET_S if budget_s is None else budget_s, ARCHIVE_REVERIFY_S, now=now)
    ok = [(it, r) for it, r in zip(items, res) if r[0] == 'ok']
    head = '%s %d root=%s files=%d %s\n' % (RTX_REPORT_HEADER, now, root, len(items),
                                            ' '.join('%s=%d' % kv for kv in sorted(collections.Counter(r[0] for r in res).items())))
    return head + ''.join('%s\t%s\t%d\t%d\n' % (it[2], it[0], it[1], r[1]) for it, r in ok)


def read_rtx_report(path, now=None):
    """-> ({(sha, path, size): seen_epoch}, None) or (None, reason) when the rtx-pro report is missing, malformed, future-dated or older than
    RTX_REPORT_MAX_AGE_H"""
    now = time.time() if now is None else now
    try:
        with open(path) as f:
            m = re.match(re.escape(RTX_REPORT_HEADER) + r' (\d+) ', f.readline())
            if not m:
                return None, 'rtx-pro byte report has no %r header' % RTX_REPORT_HEADER
            age = now - int(m.group(1))
            if age < -600:
                return None, 'rtx-pro byte report is dated in the future (%d)' % int(m.group(1))
            if age > RTX_REPORT_MAX_AGE_H * 3600:
                return None, 'rtx-pro byte report is %.1f h old (bound %g h)' % (age / 3600, RTX_REPORT_MAX_AGE_H)
            out = {}
            for ln in f:
                a = ln.rstrip('\n').split('\t')
                if len(a) == 4 and SHA64.fullmatch(a[0]) and a[2].isdigit() and a[3].isdigit():
                    out[(a[0], a[1], int(a[2]))] = int(a[3])
            return out, None
    except OSError as e:
        return None, 'rtx-pro byte report unreadable: %s' % (e.strerror or e)


def under_root(p, root):
    """p is an absolute, normalised path strictly under root (no '..' / '.' / '//' component can carry it outside)"""
    return isinstance(p, str) and p.startswith(root.rstrip('/') + '/') and os.path.normpath(p) == p


def row_fresh(seen, now):
    """a list row is kept only when its file was seen in the last ARCHIVED_ROW_MAX_AGE_H (and not in the future)"""
    return isinstance(seen, (int, float)) and -600 <= now - seen <= ARCHIVED_ROW_MAX_AGE_H * 3600


HOLD_DRIVER = r"""
# FLEET 12-25: the fleet copies on hold, proven on their own host: a paths.d line that says "no end date", the live holder process having the file or a folder
# above it open, and the sha256 of the bytes (cached by path, inode, ctime, size, mtime).  stdin: [[sha, size], ...]; stdout: {node, rows: [[sha, path, size]]}
import glob, hashlib, json, os, sys
state = os.path.expanduser('~/.local/state/ot-input-holder')
cachef = os.path.expanduser('~/.local/state/ot-delete-guard/held_sha_cache.json')
want = {(s, int(n)) for s, n in json.load(sys.stdin)}
sizes = {n for _s, n in want}
pid = int(json.load(open(state + '/status.json'))['pid'])
if b'ot_input_holder.py' not in open('/proc/%d/cmdline' % pid, 'rb').read():
    raise SystemExit('the holder process of status.json does not run')
fds = {}
for f in os.listdir('/proc/%d/fd' % pid):
    try:
        st = os.stat('/proc/%d/fd/%s' % (pid, f))
        fds[st.st_dev, st.st_ino] = 1
    except OSError:
        pass
try:
    cache = json.load(open(cachef))
except (OSError, ValueError):
    cache = {}
new, rows = {}, []
for lf in sorted(glob.glob(state + '/paths.d/*.txt')):
    for line in open(lf, errors='replace'):
        p, _t, why = line.rstrip('\n').partition('\t')
        p = p.strip()
        if line.lstrip().startswith('#') or 'no end date' not in why.lower() or 'expires' in why.lower() or not p.startswith('/') or not p.endswith('.odb'):
            continue
        try:
            st = os.lstat(p)
            if (st.st_mode & 0o170000) != 0o100000 or st.st_size not in sizes:
                continue
            up, held = os.path.realpath(p), False
            real = up
            while up.count('/') > 4 and not held:
                q = os.stat(up)
                held = (q.st_dev, q.st_ino) in fds
                up = os.path.dirname(up)
            if not held:
                continue
            key = '%s|%d|%d|%d|%d' % (real, st.st_ino, st.st_ctime_ns, st.st_size, st.st_mtime_ns)
            if key not in cache:
                h = hashlib.sha256()
                with open(p, 'rb') as fh:
                    for b in iter(lambda: fh.read(8 << 20), b''):
                        h.update(b)
                cache[key] = h.hexdigest()
            new[key] = cache[key]
            if (cache[key], st.st_size) in want:
                rows.append([cache[key], real, st.st_size])
        except OSError:
            continue
try:
    os.makedirs(os.path.dirname(cachef), exist_ok=True)
    json.dump(new, open(cachef + '.tmp%d' % os.getpid(), 'w'))
    os.replace(cachef + '.tmp%d' % os.getpid(), cachef)
except OSError:
    pass
print(json.dumps(dict(node=os.uname().nodename, rows=rows)))
"""


def held_copies(want, hosts, runner=None):
    """[[sha, node, path, size]] of the fleet copies of `want` ([sha, size]) that are on hold without an end date (HOLD_DRIVER, on every host).  A host that
    cannot be read or answers anything else adds nothing: the guard then refuses (fail closed); it is alerted."""
    def ssh(h, payload):
        return subprocess.run(SSH + [h, 'timeout 900 nice python3 -I -c %s' % shlex.quote(HOLD_DRIVER)], input=payload, capture_output=True, text=True, timeout=960)
    out = []
    for h in hosts:
        try:
            r = (runner or ssh)(h, json.dumps([list(w) for w in want]))
            if r.returncode:
                raise RuntimeError('rc %s: %s' % (r.returncode, (r.stderr or '').strip()[-160:]))
            d = json.loads(r.stdout)
            ok = {tuple(w) for w in want}
            got = [[s_, d['node'], p, n] for s_, p, n in d['rows'] if (s_, n) in ok and p.startswith('/') and not re.search(r'[\t\n]', p) and re.fullmatch(r'[\w.-]+', d['node'])]
        except Exception as e:      # noqa: BLE001
            alert('hold lists of %s not readable, its copies do not count: %s' % (h, str(e)[:200]), key='held ' + h)
            continue
        out += got
    return out


def build_guard_archived(rows, lookup=None, rtx_report=None, counted=(), now=None, prev=None, recheck=None, clock=None, held=None):
    """-> text of archived_dbs.txt.  rows: the AGIdock INDEX this drain read; counted: the counted shas (only they are looked up: only they are gated).
    A sha is listed once per verified copy: AGIdock (archive_lookup over its INDEX size, any path) or rtx-pro (rtx_db column, listed in the rtx-pro report
    with the very (sha, path, size) of an INDEX row and seen within ARCHIVED_ROW_MAX_AGE_H).  An exception from the lookup or an untrusted rtx-pro report
    -> '# archived-bytes-UNVERIFIED <epoch> <reason>' and no row.
    A copy that lies only in AGI_BYSHA gets the source 'agidock-trials', which releases nothing by itself: the guard also wants a 'held' row, a fleet copy of the
    same sha on hold without an end date (held([[sha, size]]) -> held_copies rows, stamped with the time before the question)."""
    now = time.time() if now is None else now
    searches = index_searches(rows, set(counted))
    fallback = False
    rtx_rows = set((sha, p, size) for p, size, sha in index_db_items(rows, 5, RTX_ROOT))

    def unverified(why):
        return '%s %d %s\n' % (ARCHIVED_UNVERIFIED, now, re.sub(r'\s+', ' ', why)[:300])
    try:
        res = (lookup or agidock_lookup)(searches)
        if len(res) != len(searches):
            raise RuntimeError('%d answers for %d searches' % (len(res), len(searches)))
    except Exception as e:      # noqa: BLE001 -- the full lookup failed: only the stat-only recheck of the last VERIFIED rows may still verify
        res = None
        if prev:
            try:
                res = (recheck or agidock_recheck)(searches, prev)
                if len(res) != len(searches):
                    raise RuntimeError('%d answers for %d searches' % (len(res), len(searches)))
                fallback = True
            except Exception as e2:     # noqa: BLE001
                return unverified('AGIdock archive lookup failed: %s; recheck of the last verified rows failed: %s' % (e, e2))
        if res is None:
            return unverified('AGIdock archive lookup failed: %s' % e)
    if clock is not None:       # TOOLFIX 12-23 (COORD): `now` was read before the lookup (up to 25 min); the rtx-pro report and the AGIdock rows are stamped DURING it
        now = max(now, clock())      # (01:15 list: "report is dated in the future" -> UNVERIFIED for every host); the age checks and the header use the clock after it
    rtx, why = read_rtx_report(rtx_report or os.path.join(STATE, 'rtx_verified_dbs.txt'), now=now)
    if rtx is None:
        return unverified(why)
    good = [(r[0], 'agidock' if under_root(r[2], AGI_ROOT) else 'agidock-trials', r[2], s[1], r[3]) for s, r in zip(searches, res)
            if r[1] == 'ok' and r[0] == s[0] and agi_archive_path(r[2], r[0]) and row_fresh(r[3], now)]
    lines = ['%s\t%s\t%s\t%d\t%d\n' % g for g in good]
    trials = [(g[0], g[3]) for g in good if g[1] == 'agidock-trials']
    if trials and held is not None:
        asked = time.time() if clock is not None else now
        lines += ['%s\theld\t/%s:%s\t%d\t%d\n' % (s_, node, p, n, asked) for s_, node, p, n in held(trials)]
    rtx_ok = [(k, v) for k, v in sorted(rtx.items()) if k in rtx_rows and row_fresh(v, now)]
    lines += ['%s\trtx-pro\t%s\t%d\t%d\n' % (k[0], k[1], k[2], v) for k, v in rtx_ok]
    st = collections.Counter(r[1] for r in res)
    head = '%s %d agidock=%d/%d rtx-pro=%d/%d counted_listed=%d/%d (agidock %s)%s\n' % (
        ARCHIVED_HEADER, now, st['ok'], len(searches), len(rtx_ok), len(rtx_rows),
        len({l.split('\t')[0] for l in lines} & set(counted)), len(set(counted)), ' '.join('%s=%d' % kv for kv in sorted(st.items())),
        ' FALLBACK-RECHECK (full lookup failed; rows re-checked unchanged by cache, none newly hashed)' if fallback else '')
    return head + ''.join(sorted(lines))


_ALERTED = {}


def alert(msg, key=None):
    """ALERT line in the drain log, and a COORD post at most once per hour per key (post.sh; never raises)"""
    say('ALERT ' + msg)
    k = key or msg
    if time.time() - _ALERTED.get(k, 0) < 3600:
        return
    _ALERTED[k] = time.time()
    try:
        post('ALERT ' + msg)
    except Exception as e:      # noqa: BLE001
        say('alert post failed: %s' % e)


def push_guard_file(out, name, hosts, epoch):
    """copy a guard list to every build host's ~/.local/state/ot-delete-guard/<name>: scp to <name>.new, then install it ONLY when the copy succeeded and
    the .new's header epoch (field 3) is `epoch`, this run's: a stale .new left by an earlier failed copy is never installed.  -> [(host, why)] failures"""
    bad = []
    for h in hosts:
        try:
            r = subprocess.run(SCP + [out, '%s:.local/state/ot-delete-guard/%s.new' % (h, name)], timeout=120, capture_output=True)
            if r.returncode:
                bad.append((h, 'copy failed rc %d' % r.returncode))
                continue
            chk = ('f="$HOME/.local/state/ot-delete-guard/%s"; [ "$(head -n 1 "$f.new" | cut -d " " -f 3)" = "%d" ] && mv -f "$f.new" "$f"' % (name, epoch))
            r = subprocess.run(SSH + [h, chk], timeout=120, capture_output=True)
            if r.returncode:
                bad.append((h, 'not installed: %s.new is not this run\'s list (epoch %d) or mv failed' % (name, epoch)))
        except Exception as e:      # noqa: BLE001
            bad.append((h, str(e)[-200:]))
    for h, why in bad:
        alert('guard %s push to %s: %s (the host keeps its old list, which ages out: counted databases stay refused)' % (name, h, why), key='push ' + h)
    return bad


def last_verified_text(path, now):
    """the text of the last FULL verified list when its header stamp is not in the future (more than 2 min ahead of now) and at most ARCHIVED_KEEP_MAX_H old (default 2 h), else None"""
    try:
        with open(path) as f:
            text = f.read()
    except OSError:
        return None
    m = re.match(re.escape(ARCHIVED_HEADER) + r' (\d+) ', text)
    if not m or not -120 <= now - int(m.group(1)) <= ARCHIVED_KEEP_MAX_H * 3600:
        return None
    return text


def header_epoch(head, default):
    """the epoch stamp of a guard list's header line (the 3rd space-separated field, what push_guard_file's remote check reads); `default` when the line has none"""
    f = head.split(' ')
    try:
        return int(f[2])
    except (IndexError, ValueError):
        return default


def write_guard_archived(rows, hosts, push=True, lookup=None, now=None, recheck=None, held=None):
    """hub, every drain: archived_dbs.txt (build_guard_archived) -> ~/.local/state/ot-delete-guard and every build host.  -> its header line, or None
    when another run holds archive_verify.lock (e.g. a manual `verify-archive --budget-s N` warm-up): the list stays as it was."""
    d = os.path.join(HOME, '.local/state/ot-delete-guard')
    os.makedirs(d, exist_ok=True)
    os.makedirs(STATE, exist_ok=True)
    clock = time.time if now is None else None        # an injected `now` (tests) is never moved
    now = int(time.time() if now is None else now)
    with open(os.path.join(STATE, 'archive_verify.lock'), 'a') as lk:
        try:
            fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            return None
        counted = set()
        try:
            counted = {l.split('\t')[0] for l in open(os.path.join(d, 'counted_dbs.txt')) if SHA64.match(l)}
        except OSError:
            pass
        last = os.path.join(d, 'archived_dbs.last_verified.txt')
        text = build_guard_archived(rows, lookup=lookup, counted=counted, now=now, prev=read_verified_rows(last), recheck=recheck, clock=clock, held=held or (lambda want: held_copies(want, hosts)))
        reason = None
        if not text.startswith(ARCHIVED_HEADER + ' '):
            # TOOLFIX 12-23 (COORD): a header-only UNVERIFIED file replaced the last verified list for the whole run, refusing every archived database fleet-wide.
            # The last VERIFIED list stays in force for at most ARCHIVED_KEEP_MAX_H (2 h, env OT_ARCHIVE_KEEP_MAX_H; PR-REVIEW-2: a database that left the archive must not stay
            # releasable for the guard's whole 12 h; its header keeps its own stamp); the failure is still alerted below with its reason.
            kept = last_verified_text(last, int(time.time()) if clock else now)
            if kept is not None:
                reason, text = text.split('\n', 1)[0], kept
        out = os.path.join(d, 'archived_dbs.txt')
        with open(out + '.tmp', 'w') as f:
            f.write(text)
        os.replace(out + '.tmp', out)
        if text.startswith(ARCHIVED_HEADER + ' ') and ' FALLBACK-RECHECK' not in text.split('\n', 1)[0]:
            with open(last + '.tmp', 'w') as f:     # only a list from the FULL lookup is the base of later rechecks (a fallback list never feeds itself)
                f.write(text)
            os.replace(last + '.tmp', last)
    head = text.split('\n', 1)[0]
    if reason is not None:
        alert('guard archived list rebuild NOT verified, the last verified list stays in force until it is %g h old: %s' % (ARCHIVED_KEEP_MAX_H, reason[:300]), key='archived-unverified')
    elif not text.startswith(ARCHIVED_HEADER + ' '):
        alert('guard archived list NOT verified (every counted database stays undeletable): %s' % head[:300], key='archived-unverified')
    if push:
        # TOOLFIX 12-23 (ARCHIVE-SPACE): the epoch the host checks is the one IN the list's own header (build_guard_archived stamps it from the clock at the END of the agidock
        # lookup, minutes after `now`, and a kept last-verified list carries its old stamp): `now` made the install check fail on every host, the .new was never installed
        push_guard_file(out, 'archived_dbs.txt', hosts, header_epoch(head, now))
    return head


def archive_lookup_cli(shas_file, rows, lookup, out=None):
    """`archive-lookup --shas FILE`: the same lookup the builder uses.  stdout: sha<TAB>path<TAB>size<TAB>verified epoch per verified copy; stderr: one line per
    sha without one (NOT-IN-INDEX, none, sha, pending).  -> 0"""
    out = out or sys.stdout
    shas = [l.split()[0] for l in open(shas_file) if l.split() and SHA64.fullmatch(l.split()[0])]
    searches = index_searches(rows, set(shas))
    res = lookup(searches)
    found = set()
    for s, r in zip(searches, res):
        if r[1] == 'ok' and r[0] == s[0]:
            found.add(s[0])
            out.write('%s\t%s\t%d\t%d\n' % (s[0], r[2], s[1], r[3]))
    have = {s[0] for s in searches}
    for sha in shas:
        if sha not in found:
            st = ','.join(r[1] for s, r in zip(searches, res) if s[0] == sha) if sha in have else 'NOT-IN-INDEX'
            sys.stderr.write('%s\t%s\n' % (sha, st))
    return 0


def send_rtx_verified(hub, report=None):
    """rtx-pro, each rtx-pull before the pulls: rtx_verified_report -> the hub's rtx_verified_dbs.txt (no report, or a failed send, leaves the hub copy to
    age out: the guard then releases nothing).  -> True when sent"""
    try:
        text = report if report is not None else rtx_verified_report()
        if text is None:
            say('rtx byte report: local INDEX unreadable, nothing sent')
            return False
        subprocess.run(SSH + [hub, 'cat > .local/state/ot-auto-export/rtx_verified_dbs.txt.new && mv -f .local/state/ot-auto-export/rtx_verified_dbs.txt.new .local/state/ot-auto-export/rtx_verified_dbs.txt'],
                       input=text, text=True, timeout=300, check=True)
        say('rtx byte report sent: %s' % text.split('\n', 1)[0])
        return True
    except Exception as e:      # noqa: BLE001 -- never stops the pull
        say('rtx byte report: %s' % e)
        return False


def drop_unreadable_binding(u, hs):
    """the kit binding files the host could not hash (unreadable, removed or edited into an error since the probe) leave u['files'] and are listed in u['kit_binding_missing'];
    a core file of the record is left for unreadable() to refuse as before.  -> the dropped (dir, name) pairs"""
    soft = [(d, f) for d, f in u['files'] if f in deferred_binding(u) and (hs.get(os.path.join(d, f)) or [None])[0] is None]
    if soft:
        u['files'] = [x for x in u['files'] if x not in soft]
        u['kit_binding_missing'] = sorted(set(u.get('kit_binding_missing') or []) | {f for _, f in soft})
    return soft


def unreadable(files, hs):
    """-> '' or 'path: reason' of the first record file the host could not hash (probe value [None, reason])"""
    for d, f in files:
        v = hs.get(os.path.join(d, f)) or [None, 'not hashed']
        if v[0] is None:
            return '%s: %s' % (os.path.join(d, f), v[1])
    return ''


def stored_sha(dest, f):
    """sha256 of a record file in an rtx-pro unit, read through the lossless .zst signed_compress leaves; None when neither is readable.
    FLEET-R3 12-03: a compressed unindexed unit raised FileNotFoundError here and every unit behind it stayed unpulled."""
    p, h = os.path.join(dest, f), hashlib.sha256()
    try:
        if not os.path.lexists(p) and os.path.isfile(p + '.zst'):
            z = subprocess.Popen(['zstd', '-dc', '-q', p + '.zst'], stdout=subprocess.PIPE)
            for b in iter(lambda: z.stdout.read(1 << 22), b''):
                h.update(b)
            z.stdout.close()
            return None if z.wait() else h.hexdigest()
        with open(p, 'rb') as fh:
            for b in iter(lambda: fh.read(1 << 22), b''):
                h.update(b)
    except OSError:
        return None
    return h.hexdigest()


def pull_started(part):
    """a .partial with content: a transfer wrote there.  An empty one (stream died before the first file) blocks nothing"""
    return os.path.lexists(part) and not (os.path.isdir(part) and not os.listdir(part))


def repoint_relocated(L, new, shas):
    """FLEET-R3 12-03: the autopilot relocates a signed kit and the pending unit keeps the dead paths for ever (SIGNOFF SOURCE HOLD
    'missing').  A new candidate with the same bytes takes over a waiting unit whose own files can no longer be read.  -> True if moved"""
    for old in L['units'].values():
        have = old.get('shas') or {}
        if old.get('state') not in ('agi', 'meta') or old.get('odb_sha') != shas.get('6_final.odb') or not have \
                or any(shas.get(f) != s for f, s in have.items()):
            continue
        try:
            hs = probe(old['host'], 'hash', dict(paths=[os.path.join(d, f) for d, f in old['files']]), timeout=3600)[0]
        except Exception as e:      # noqa: BLE001 -- an unreachable host is not a relocation
            say('relocation check %s: %s' % (old.get('signoff'), e))
            continue
        if not unreadable(old['files'], hs):
            continue
        say('relocated %s/%s: %s:%s -> %s:%s' % (old.get('die'), old.get('unit'), old['host'], old.get('signoff'), new['host'], new['signoff']))
        old.update({x: new[x] for x in ('host', 'odb', 'files', 'signoff') if x in new})
        return True
    return False


def make_room():
    """rtx-pro: below the reserve every unit is held and nothing can be merged-DRC'd or counted, so compress DEF/SPEF first"""
    try:
        compressor = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'signed_compress.py')
        subprocess.run(
            [sys.executable, '-I', compressor, '--root', RTX_ROOT, '--below', str(RESERVE_GB + 100)],
            check=True,
        )
    except Exception as e:      # noqa: BLE001 -- the pull still runs; its DISK HOLD lines say what is left
        say('signed_compress failed: %r' % e)


SCAN_CACHE = 'scan_candidates.json'
SCAN_TIMEOUT_S = float(os.environ.get('OT_SCAN_PROBE_S', 3600))     # the scan is off the drain's path: a slow host gets this long (900 s, the drain's wall, lost its whole answer every round)


def scan_pass(a):
    """TOOLFIX 12-24: the host scan alone.  Takes scan.lock (never drain.lock: a scan cannot delay the spool drain), writes the candidates atomically to
    STATE/scan_candidates.json and touches neither the ledger nor the spools.  Exit 0 also when a host timed out (logged; its candidates come with the next scan)."""
    os.makedirs(STATE, exist_ok=True)
    lk = open(os.path.join(STATE, 'scan.lock'), 'w')
    try:
        fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        say('another scan holds the lock')
        return 0
    SCAN_PROBE_S[0] = SCAN_TIMEOUT_S
    t0 = time.time()
    units = collect(a.hosts.split(',') if a.hosts else HOSTS, True, False)
    tmp = os.path.join(STATE, SCAN_CACHE + '.tmp%d' % os.getpid())
    with open(tmp, 'w') as f:
        json.dump(dict(at=t0, units=units), f)
    os.replace(tmp, os.path.join(STATE, SCAN_CACHE))
    say('scan: %d candidates in %.0f s' % (len(units), time.time() - t0))
    return 0


def read_scan_cache():
    """-> (at, units) of the last finished scan, or (None, [])"""
    try:
        with open(os.path.join(STATE, SCAN_CACHE)) as f:
            c = json.load(f)
        return float(c['at']), [dict(u, via='scan') for u in c['units']]
    except (OSError, ValueError, KeyError, TypeError):
        return None, []


def drain(a):
    os.makedirs(STATE, exist_ok=True)
    lk = open(os.path.join(STATE, 'drain.lock'), 'w')
    try:
        fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        say('another drain holds the lock')
        return 0
    t0 = time.time()
    L = load_ledger()
    rows = agi_index()
    have = {r[7] for r in rows}
    hosts = a.hosts.split(',') if a.hosts else HOSTS
    spool_only = getattr(a, 'spool_only', False)
    if not a.list_only and requeue_garbled(L, getattr(agi_index, 'garbled', set())):
        save_ledger(L)
    finish(L, have)
    if not a.list_only:
        kick_view_packs()
    try:
        write_guard_exported(L, rows, HOSTS)
    except Exception as e:
        say('guard exported list: %s' % e)
    try:          # ARCHIVED-BYTES 12-16: the counted-db guard's release list (verified archive bytes only); not in a spool pass (slow agidock walk: `verify-archive` runs it on the scan timer)
        if not getattr(a, 'list_only', False) and not spool_only:
            write_guard_archived(rows, HOSTS)
    except Exception as e:      # noqa: BLE001 -- the hosts' copy then ages out and the guard releases nothing
        say('guard archived list: %s' % e)
    if a.evidence:
        evidence_backfill(L, a.budget_s)
        return 0
    # 2. collect new candidates.  FLOW-FLEET-R1 11-22: spools first, the scan in the background with the spools polled again every SPOOL_POLL_S
    # while it runs: a scan (probe timeout 3 h per host; manual `drain --scan` runs held the lock 19:15-22:0x on 11-21) never delays a fresh sign-off
    scan = False if spool_only else (a.scan or (time.time() - L.get('last_scan', 0) > SCAN_H * 3600))
    import threading
    scan_box, scan_done = [], threading.Event()

    wall = None if (a.scan and not spool_only) else WALL_S          # an explicit --scan run keeps the long scan
    SCAN_PROBE_S[0] = 3 * 3600 if wall is None else wall

    def over():
        return stop[0] or (wall is not None and time.time() - t0 > wall)

    def _scan():
        try:
            scan_box.append(collect(hosts, True, False))
        finally:
            scan_done.set()
    if scan:      # a daemon thread: a drain that reached its budget exits without waiting for the scan
        threading.Thread(target=_scan, daemon=True).start()
    seen, listed = set(), []
    stop = [False]
    spent = [0.0]     # seconds spent exporting.  COUNT-RULE 12-03: the budget counted wall time, so a scan longer than it was dropped for ever
    guard_dirty = [False]
    last_poll = [time.time()]

    def poll_spool():
        if time.time() - last_poll[0] >= SPOOL_POLL_S:
            last_poll[0] = time.time()
            finish(L, have)           # units rtx-pro verified meanwhile get their INDEX row now, not after the scan
            process(collect(hosts, False), 'spool re-poll')

    def process(cands, what, repoll=False):
        if stop[0]:
            return
        if not a.list_only and backfill_equivalent(L, cands, rows):
            guard_dirty[0] = True
            save_ledger(L)
        if what.startswith('spool'):
            cands = apply_spool_triage(L, cands, rows)
        todo = pick(cands)
        if todo or what == 'spool':
            say('%d candidate DBs (%d from spool), %s, scan=%s' % (len(todo), sum(u['via'] == 'spool' for u in todo), what, scan))
        for u in todo:
            if spent[0] > a.budget_s:
                say('budget reached; rest next tick')
                stop[0] = True
                return
            began = time.time()
            try:      # one broken unit never stops the units behind it
                export_one(u)
            except Exception as e:      # noqa: BLE001
                say('export %s:%s failed: %r' % (u.get('host'), u.get('odb'), e))
            spent[0] += time.time() - began
            if repoll:
                poll_spool()

    marker_dead = set()      # hosts whose refusal marker probe already failed in this drain: not tried again (an unreachable host stalled every refusal)

    def pick(cands):
        todo = []
        named, held_ = receipt_handover(), export_hold()
        prune_counted_name_blocked(L, rows)
        for u in cands:
            if 'err' not in u:
                _why = export_hold_err(u, held_) or receipt_scope_err(u, named)
                if _why:
                    u['err'] = _why
            if 'err' in u:
                _line = skip_note(L, u)
                if _line:
                    say(_line)
                continue
            if u.get('via') in ('scan', 'stage1') and str(u.get('record')) in (L.get('counted_name_blocked') or {}):
                continue          # COORD R83 (4): already refused as a second database of a counted name; only a lane's spool enqueue reaches it
            key = '%s:%s' % (u['host'], u['odb'])
            prev = L['units'].get(key, {})
            k2 = supersede_key(key, u['record']) if isinstance(u.get('record'), str) else None
            # WRONG-DIE-SUPERSEDE-ORDER (12-15): checked BEFORE the plain k2 lookup -- see the matching note in spool_triage().  Without
            # this order, re-filing the SAME already-wrong-die-exported record (no new signing, --supersede-die on its own prior record)
            # collides with its own k2 unit and is silently treated as "already done", so the wrong-die branch is never reached.
            if (u.get('hint') or {}).get('supersede_die') and isinstance(u.get('record'), str):
                k3 = wrongdie_key(key, u['record'], wd_die(u, rows))   # WRONG-DIE-SUPERSEDE: own ledger unit; decided on the hashed bytes in export_one
                key, prev = k3, L['units'].get(k3) or {}
                u['supersedes'] = prev.get('supersedes') or ['-']
            elif (u.get('hint') or {}).get('regate_supersede') and k2:      # REGATE-SUPERSEDE 12-18: own ledger unit; decided on the hashed bytes in export_one
                key, prev = k2, L['units'].get(k2) or {}
                u['supersedes'] = prev.get('supersedes') or ['-']
            elif k2 in L['units']:                     # SUPERSEDE-RECORD: this record already has its own unit (err: retried like any unit)
                key, prev = k2, L['units'][k2] or {}
                u['supersedes'] = prev.get('supersedes') or ['-']
            elif prev.get('state') in ('done', 'skip') or (prev.get('state') in ('agi', 'meta') and u.get('tier') == 'ROUTED'):
                sup = superseded_records(L, u, prev.get('odb_sha'), rows)
                if sup:
                    key, prev = k2, {}
                    u['supersedes'] = sup
            if key in seen or prev.get('state') in ('agi', 'meta', 'done', 'skip') or (prev.get('tries', 0) >= 3 and not archive_full(prev)):
                continue
            seen.add(key)
            todo.append(u)
        return todo

    def export_one(u):
        if u.get('codex_lift') and CL.read_lift_file(CL.hub_lift_path()) is None:
            # the hub lift file is unreadable: wait (no hashing, no try counted) until it is readable again
            say('codex lift %s: hub lift file %s unreadable; unit waits, not hashed' % (u.get('odb'), CL.hub_lift_path()))
            return
        try:
            hs = probe(u['host'], 'hash', dict(paths=[os.path.join(d, f) for d, f in u['files']] +
                                                [os.path.join(d, f) for d, f in u.get('display') or ()]), timeout=3600)[0]
        except Exception as e:
            say('hash %s: %s' % (u['odb'], e))
            return
        drop_unreadable_binding(u, hs)      # TOOLFIX-E: unreadable / vanished kit binding files are listed and dropped, the unit exports without them
        bad = unreadable(u['files'], hs)
        if bad:       # COUNT-11 12-03: one vanished file made the size sum raise TypeError and killed the whole drain
            say('hash %s: unreadable, unit left for the next run: %s' % (u['odb'], bad))
            return
        if notreal_refuse(L, u, hs, a.list_only):         # NOTREAL-GATE 12-22: placeholder masters in the bytes -> never exported, whatever the record says
            if not a.list_only:
                save_ledger(L)
            return
        shas = {f: hs[os.path.join(d, f)][0] for d, f in u['files']}
        u['bytes'] = sum(hs[os.path.join(d, f)][1] or 0 for d, f in u['files'])
        u['sizes'] = {f: hs[os.path.join(d, f)][1] for d, f in u['files']}
        u['display_shas'] = {f: hs[os.path.join(d, f)][0] for d, f in u.get('display') or () if hs[os.path.join(d, f)][0]}
        u['display'] = [(d, f) for d, f in u.get('display') or () if f in u['display_shas']]
        if None in shas.values():
            say('hash failed %s' % u['odb'])
            return
        osha = shas['6_final.odb']
        if u.get("odb_expected_sha") and osha != u["odb_expected_sha"]:
            say('hash %s: the ECO database changed after the record' % u['odb'])
            return
        _why = codex_lift_export_err(u, osha)
        if _why:          # EXPORT-NOW 12-15: a unit let through on the Codex lift whose hashed database is not the lifted one
            say('codex lift %s: %s' % (u['odb'], _why))
            if not a.list_only:
                _k = '%s:%s' % (u['host'], u['odb'])
                L['units'][_k] = dict(state='err', err=_why, odb_sha=osha, signoff=u.get('signoff'), at=time.time(),
                                      tries=L['units'].get(_k, {}).get('tries', 0) + 1)
                save_ledger(L)
            return
        key = '%s:%s' % (u['host'], u['odb'])
        if not a.list_only and repoint_relocated(L, u, shas):
            save_ledger(L)
        # SUPERSEDE-RECORD: judged on the bytes just hashed (also finds a SIGNED record of an indexed ODB at a path the ledger has never seen)
        k2 = supersede_key(key, u['record']) if isinstance(u.get('record'), str) else None
        sup = superseded_records(L, u, osha, rows)
        own = L['units'].get(k2) or {} if k2 else {}
        _why = counted_name_err(u, rows, osha)
        if _why:
            # {record: {odb, blocker}}: pick() skips the record from now on (no re-hash on every scan tick of the 72 h window, no second log line, no second
            # marker); a spool enqueue is not affected.  Saved BEFORE the log line and the marker, so a crash after them cannot repeat them.
            _blk = counted_name_blocker(u, rows, osha)
            L.setdefault('counted_name_blocked', {})[str(u.get('record'))] = dict(odb=osha, blocker=str(_blk[3]) if _blk else '')
            if not a.list_only:
                save_ledger(L)
            _text = refusal_text(u, rows, osha)
            say('%s %s:%s: %s' % (u.get('via'), u.get('host'), u.get('signoff'), _text))
            if not a.list_only:
                if u['host'] not in marker_dead:
                    try:        # LANE-VISIBLE: the kit's own stage1 dir gets the same text (the lane that owns the kit reads it there); best effort, short timeout
                        probe(u['host'], 'refusal', dict(signoff=u['signoff'], text=_text), timeout=MARKER_TIMEOUT_S)
                    except Exception as e:      # noqa: BLE001
                        marker_dead.add(u['host'])
                        say('refusal marker %s: %s (no more marker tries on %s in this drain)' % (u.get('signoff'), e, u['host']))
            return
        wd = None
        if (u.get('hint') or {}).get('supersede_die'):
            wd, _why = wrongdie_supersedes(L, u, osha, rows)
            if not wd:
                say('wrong-die supersede %s record %s: refused, %s' % (key, str(u.get('record'))[:12], _why))
                u.pop('supersedes', None)
                return
        rg = None
        if (u.get('hint') or {}).get('regate_supersede') and not wd:
            rg, _why = regate_supersedes(L, u, osha, infer(u, rows)[0], rows, shas.get('6_final.v'))
            if not rg:
                say('regate supersede %s record %s: refused, %s' % (key, str(u.get('record'))[:12], _why))
                u.pop('supersedes', None)
                return
        if wd:
            wdie = wd_die(u, rows)
            if not (u.get('hint') or {}).get('die'):
                say('wrong-die supersede %s: die inferred as %s (supersede_die %s)' % (key, wdie, u['hint']['supersede_die']))
            u['hint'] = dict(u['hint'], die=wdie)               # infer() below then returns the same die
            key = wrongdie_key(key, u['record'], wdie)
            u['supersedes'] = wd
            u['superseded_die'] = u['hint']['supersede_die']
        elif rg:
            key = k2
            u['supersedes'] = rg
            u['regate'] = True
        elif sup or (u.get('supersedes') and own.get('odb_sha') == osha):
            key = k2
            u['supersedes'] = sup or own.get('supersedes') or u['supersedes']
        elif u.get('supersedes'):
            say('supersede %s record %s: not exported (ODB sha %s is no longer indexed only by not-SIGNED records)' % (key, u['record'][:12], osha[:12]))
            u.pop('supersedes')
            return
        elif osha in have or any(x.get('odb_sha') == osha and x.get('state') in ('agi', 'meta', 'done') for x in L['units'].values()):
            L['units'][key] = dict(state='skip', odb_sha=osha, why='ODB sha already in INDEX / ledger', signoff=u['signoff'])
            if not a.list_only and claim_equivalent_record(L, key, u, osha, rows):
                guard_dirty[0] = True
                save_ledger(L)
            return
        die, el, kind, how = infer(u, rows)
        # COORD 12-22 (#758): a record exported because it has its OWN measured result on an indexed database is a new RECORD of the SAME unit (replacement or addition),
        # never a new unit: its INDEX row carries the die and element of the rows of that database.  Anything else is refused here (unit count and denominators must not move).
        if u.get('supersedes') and not u.get('superseded_die') and not u.get('regate') and any(not row_not_signed(r) for r in rows if r[7] == osha):
            _units = {(r[0], r[1]) for r in rows if r[7] == osha}
            if (die, el) not in _units:
                say('supersede %s record %s: not exported, it would be a NEW unit %s/%s; the indexed database belongs to %s' % (
                    key, str(u.get('record'))[:12], die, el, ', '.join('%s/%s' % x for x in sorted(_units))))
                u.pop('supersedes')
                return
        mark = signed_drc_gate(u, osha, die, shas.get('6_final.v'))
        if mark:      # EXPORT-GATE 12-11: routed, not signed, not counted signed; shown with the mark
            if not (u.get('routed_ok') and u.get('short_sha') == osha):
                say('export-gate %s/%s: %s and not eligible as routed (short scan not of this database or tier predicate fails); not exported' % (die, el, mark))
                return
            u.update(tier='ROUTED', drc_router=u.get('drc_count') if u.get('drc_count') is not None else u.get('drc'), drc_gate=mark)
            say('export-gate %s/%s: %s, exported as ROUTED, not signed' % (die, el, mark))
        log_binding_note(L, u, die, el)
        u.update(die=die, element=el, kind=kind, how=how, odb_sha=osha, shas=shas,
                 unit='%s__ax_%s' % (el, osha[:10]) + ('__r%s' % u['record'][:10] if u.get('supersedes') else ''),
                 src='%s %s:%s (%s, die by %s) R-MINIMAL %s TT %s FF %s LEC %s%s%s' % (
            SRC_TAG, u['host'], u['signoff'], u['via'], how,
            'SIGNED' if u.get('verdict') in (None, 'SIGNED') else 'EXPORTED, count decided by the counter gates (record verdict %s)' % u['verdict'], u.get('tt'), ff_text(u),
            u.get('lec_status') or '-', ' DRV %s informational (OWNER 12-01)' % u['drv_info'] if u.get('drv_info') else '',
            ' SUPERSEDES record %s of the same ODB (archived record %s; its unit and row are kept)' % (','.join(x[:12] for x in u['supersedes']), 'has no short scan, this ROUTED record has one' if u.get('verdict') != 'SIGNED' else 'not SIGNED')
            if u.get('supersedes') and not u.get('superseded_die') and not u.get('regate') else
            ' SUPERSEDES the row of the same ODB filed under die %s (record %s; its unit and row are kept, WRONG-DIE-SUPERSEDE 12-14)' % (u['superseded_die'], ','.join(x[:12] for x in u['supersedes']))
            if u.get('supersedes') and u.get('superseded_die') else
            ' SUPERSEDES the TIER-ROUTED row of the same ODB and die (record %s; its unit and row are kept, REGATE-SUPERSEDE 12-18: export gate passes now)' % ','.join(x[:12] for x in u['supersedes'])
            if u.get('supersedes') else ''))
        if u.get('tier') == 'ROUTED':      # TIER-ROUTED 12-06: label the explorer row; no R-MINIMAL token, so the counter never reads it as a declared sign-off
            u['src'] = u['src'].replace(' R-MINIMAL ', ' TIER-ROUTED[router DRC %s, NOT signed off%s] ' % (u.get('drc_router'), ', ' + u['drc_gate'] if u.get('drc_gate') else ''), 1)
        if u.get('codex_lift'):           # EXPORT-NOW 12-15: the INDEX row (both stores) names the lift row this export was made under
            u['src'] += ' ' + CL.citation(u['codex_lift'])
        listed.append(u)
        if a.list_only:
            return
        grt_layer_row(die, el, osha, u)
        say('export %s/%s from %s:%s' % (die, u['unit'], u['host'], u['signoff']))
        err = export_agi_meta(u)
        if err:
            say('  FAIL', err)
            L['units'][key] = dict(u, state='err', err=err, at=time.time(), tries=L['units'].get(key, {}).get('tries', 0) + 1)
            save_ledger(L)
            return
        have.add(osha)
        L['units'][key] = dict(u, state='meta', agi_at=time.strftime('%Y-%m-%dT%H:%M:%S%z'))
        save_ledger(L)
        finish(L, have)
    if not a.list_only and release_held(L):
        save_ledger(L)
    process(collect(hosts, False), 'spool')
    if not over():
        process(collect_counted(L, hosts), 'counted')   # OWNER 11-29: every counted name is exported, whatever its verdict string
    if not over():
        process(collect_routed(L, hosts), 'stage1 routed')   # STAGE1-PROFILE 12-06: every ROUTED wave kit becomes an exported record without a lane action
    if spool_only and not over():
        cached_at, cached = read_scan_cache()      # the separate `scan` timer's result: judged like a scan result, after every spool
        if cached_at is not None:
            process(cached, 'scan')
            if not stop[0] and not a.list_only:
                L['last_scan'] = max(L.get('last_scan', 0), cached_at)
                try:
                    if read_scan_cache()[0] == cached_at:        # not replaced by a newer scan meanwhile
                        os.unlink(os.path.join(STATE, SCAN_CACHE))
                except OSError:
                    pass
    if scan:
        while not over() and not scan_done.wait(SPOOL_POLL_S if wall is None else max(0.01, min(SPOOL_POLL_S, t0 + wall - time.time()))):
            last_poll[0] = 0
            poll_spool()
        scanned = scan_box[0] if scan_done.is_set() and scan_box and not stop[0] else None
        if scanned is not None:
            if not a.list_only and not a.hosts:
                L['last_scan'] = t0
            process(scanned, 'scan', repoll=True)
    if not a.list_only:
        finish(L, have)           # units verified while this drain ran get their INDEX row before it ends
    if a.list_only:
        for u in listed:
            print('\t'.join([u['die'], u['element'], u['kind'], u['host'], u['signoff'], u['odb_sha'][:12], u['how']] +
                            (['SUPERSEDES ' + ','.join(x[:12] for x in u['supersedes']), 'record ' + u['record'][:12]] if u.get('supersedes') else [])))
    save_ledger(L)
    if guard_dirty[0]:
        try:
            write_guard_exported(L, rows, HOSTS)
        except Exception as e:
            say('guard exported list: %s' % e)
    return 0


def refresh_pending_lec(keys):
    """Update only exact meta units selected by the RTX pull under its own lock."""
    from concurrent.futures import ThreadPoolExecutor

    os.makedirs(STATE, exist_ok=True)
    with open(os.path.join(STATE, 'drain.lock'), 'a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return 0
        ledger = load_ledger()
        by_host = collections.defaultdict(list)
        for key in set(keys):
            u = ledger['units'].get(key, {})
            gate_sha = (u.get('shas') or {}).get('6_final.v')
            if u.get('state') == 'meta' and not u.get('lec') and gate_sha and u.get('host') in HOSTS:
                by_host[u['host']].append(dict(key=key, signoff=u['signoff'], record=u['record'], odb=u['odb'],
                                               odb_sha=u['odb_sha'], gate_sha=gate_sha))
        if not by_host:
            return 0

        def read_host(host, rows):
            try:
                return probe(host, 'late-lec', dict(rows=rows), timeout=36)
            except (OSError, RuntimeError, subprocess.TimeoutExpired):
                return []

        updated = 0
        with ThreadPoolExecutor(max_workers=len(by_host)) as pool:
            jobs = [(rows, pool.submit(read_host, host, rows)) for host, rows in by_host.items()]
            for rows, task in jobs:
                expected = {row['key'] for row in rows}
                for evidence in task.result():
                    key = evidence['key']
                    if key not in expected:
                        continue
                    u = ledger['units'][key]
                    if u.get('lec') or 'lec.json' in u['shas']:
                        continue
                    u['files'].append([os.path.dirname(evidence['lec']['src']), 'lec.json'])
                    u['shas']['lec.json'] = evidence['sha']
                    u.setdefault('sizes', {})['lec.json'] = evidence['size']
                    u['bytes'] += evidence['size']
                    u['lec'] = evidence['lec']
                    updated += 1
        if updated:
            save_ledger(ledger)
        return updated


def substitute_signoff(u, k, part, host_source):
    """write part/signoff.json from the preserved copy on the build host, else from the AGIdock metadata copy of the unit.  The unit's
    sha256 list still decides whether it is the record.  -> None or the error"""
    if host_source:
        c = subprocess.run(SSH + [u['host'], 'cat %s' % shlex.quote(host_source)], capture_output=True, timeout=600)
    else:
        c = subprocess.run(AGI + ['cat %s' % shlex.quote('%s/%s/signoff.json' % (AGI_ROOT, k))], capture_output=True, timeout=600)
    if c.returncode or not c.stdout:
        return 'no copy of signoff.json (rc %d)' % c.returncode
    if hashlib.sha256(c.stdout).hexdigest() != u['record']:
        return 'preserved signoff.json does not match pending record'
    with open(os.path.join(part, 'signoff.json'), 'wb') as f:
        f.write(c.stdout)
    return None


# ---- 3. rtx-pull (rtx-pro) --------------------------------------------------------------------------------------------
STREAM_MARGIN_GB = float(os.environ.get('OT_RTX_STREAM_MARGIN_GB', 50))     # COORD 12-22: below database size + this many GB free on the spool disk, a unit streams build host -> AGIdock with no local copy


def stream_wanted(u, free_bytes):
    """True when the local spool cannot hold this unit with STREAM_MARGIN_GB to spare (the normal local copy stays the default)"""
    return free_bytes < float(u.get('odb_size') or 0) + STREAM_MARGIN_GB * 1e9


LIB_ZST = os.environ.get('OT_EXPORT_LIB_ZST', '1') != '0'      # COORD 12-23 (archive nearly full): NEW exports keep a view .lib as .lib.zst (OT_EXPORT_LIB_ZST=0 = the old plain write)


DB_ZST = os.environ.get('OT_EXPORT_DB_ZST', '0') == '1'      # COORD 12-23 PR B: the routed database and its 6_final DEF/SPEF stored as .zst on AGIdock.  DEFAULT OFF: switched on only after PR A (the readers) is live
DB_ZST_NAMES = ('6_final.odb', '6_final.def', '6_final.spef')


def is_lib_name(n):
    """a name that may be stored as <name>.zst on AGIdock (READ side: always known to agi_sha_check; the switches below gate only the write)"""
    b = os.path.basename(n)
    return (b.endswith('.lib') and not n.endswith('.lib.zst')) or b in DB_ZST_NAMES


def zst_write_wanted(n):
    b = os.path.basename(n)
    return DB_ZST if b in DB_ZST_NAMES else (LIB_ZST and b.endswith('.lib'))


def agi_sha_check(directory, shas, names):
    """sha256 of `names` inside AGIdock `directory` against the hub's `shas` -> '' | error text.  Files without a hub sha (the live kit binding files) only have to exist.
    A .lib that is stored as <name>.zst is hashed through `zstd -dc`: the sha stays that of the PLAIN file (the hub's, the MANIFEST's)."""
    names = list(names)
    if not names:
        return 'nothing to check'
    parts = []
    for n in names:
        q = shlex.quote(n)
        if is_lib_name(n):
            parts.append('if [ -e %s ]; then sha256sum -- %s; elif [ -e %s ]; then printf "%%s  %%s\\n" "$(zstd -dc -- %s | sha256sum | cut -d" " -f1)" %s; fi'
                         % (q, q, shlex.quote(n + '.zst'), shlex.quote(n + '.zst'), q))
        else:
            parts.append('sha256sum -- %s' % q)
    r = subprocess.run(AGI + ['cd %s && { %s; }' % (shlex.quote(directory), '; '.join(parts))], capture_output=True, text=True, timeout=6 * 3600)
    if r.returncode:
        return 'archive sha256sum rc %d %s' % (r.returncode, r.stderr[-200:])
    got = {}
    for ln in r.stdout.splitlines():
        h, _, n = ln.partition('  ')
        got[n] = h
    bad = [n for n in names if n not in got or (shas.get(n) and got[n] != shas[n])]
    return ('sha mismatch or missing on AGIdock: %s' % bad[:5]) if bad else ''


def agi_zst_libs(part, final, shas, names):
    """AFTER every file of `part` (a <unit>.partial) passed agi_sha_check: each .lib the hub hashed becomes <name>.zst there (zstd -3 to a temp name, decompressed again and hashed
    against the hub's sha of the PLAIN file, only then renamed; then the plain .lib of this .partial is removed).  A .lib that already sits in `final` stays plain (nothing to merge
    twice).  Best effort: a failure leaves the plain file, which is what the old code stored.  -> number of libs compressed"""
    n = 0
    for f in names:      # OT_EXPORT_LIB_ZST / OT_EXPORT_DB_ZST gate only this WRITE (zst_write_wanted); agi_sha_check always reads a .zst
        h = (shas or {}).get(f)
        if not (h and zst_write_wanted(f)):
            continue
        q, z, t, fin = shlex.quote(f), shlex.quote(f + '.zst'), shlex.quote(f + '.zst.tmp'), shlex.quote('%s/%s' % (final, f))
        fz = shlex.quote('%s/%s.zst' % (final, f))
        same = '[ "$(zstd -dc -- %%s | sha256sum | cut -d" " -f1)" = %s ]' % shlex.quote(h)
        cmd = ('cd %s && [ -f %s ] && [ ! -e %s ] && ( ( [ -f %s ] && %s && rm -f -- %s ) || ( zstd -q -3 -f -o %s %s && touch -r %s %s && chmod --reference=%s %s && %s && mv -T %s %s && rm -f -- %s ) )'
               % (shlex.quote(part), q, fin, fz, same % fz, q, t, q, q, t, q, t, same % t, t, z, q))
        try:
            r = subprocess.run(AGI + [cmd + ' || { rm -f -- %s; exit 1; }' % t], capture_output=True, text=True, timeout=3600)
        except subprocess.TimeoutExpired:      # a multi-GB database: best effort means the plain file stays (the next pass removes a leftover temp name with the .partial)
            subprocess.run(AGI + ['rm -f -- %s/%s' % (shlex.quote(part), t)], capture_output=True, timeout=300)
            continue
        n += r.returncode == 0
    return n


def agi_link_same_db(u, part, names):
    """ONE-DB-ONE-COPY 12-24 (COORD): a new record of a database that is already archived (<element>__ax_<odb10>__r<record10>, or the same database under another element name) stored the
    whole database again (sle_fw_v2 e1ddaace17: 2 x 1.92 GB).  With OT_EXPORT_DB_ZST on, a 6_final.odb/.def/.spef that another unit folder of this database already holds as .zst with
    the hub's sha (of the PLAIN bytes, read through zstd -dc) is hard-linked into `part` instead of streamed.  Only .zst files are linked: a plain archived file stays single-link.
    The unit keeps its own folder and INDEX row; agi_sha_check(part) reads the linked files like streamed ones.  -> names linked (nothing on any doubt: they are streamed)"""
    odb = str(u.get('odb_sha') or '')
    if not DB_ZST or not re.fullmatch(r'[0-9a-f]{64}', odb):
        return []
    got = []
    for f in names:
        h = (u.get('shas') or {}).get(f)
        if f not in DB_ZST_NAMES or not re.fullmatch(r'[0-9a-f]{64}', str(h or '')):
            continue
        q = shlex.quote('%s/%s.zst' % (part, f))
        cmd = ('cd %s || exit 1; for z in */*__ax_%s*/%s.zst; do case "$z" in *.partial/*) continue;; esac; [ -f "$z" ] || continue; '
               '[ "$(zstd -dc -- "$z" 2>/dev/null | sha256sum | cut -d" " -f1)" = %s ] && ln -- "$z" %s && exit 0; done; exit 1' % (shlex.quote(AGI_ROOT), odb[:10], shlex.quote(f), h, q))
        try:
            if subprocess.run(AGI + [cmd], capture_output=True, text=True, timeout=3600).returncode == 0:
                got.append(f)
        except subprocess.TimeoutExpired:
            subprocess.run(AGI + ['rm -f -- %s' % q], capture_output=True, timeout=300)
    return got


def stream_to_archive(u, k):
    """STREAMING (COORD 12-22): the unit goes build host -> (this machine, a pipe only) -> AGIdock <AGI_ROOT>/<k>.partial; every file is hashed ON ARRIVAL against the hub's sha;
    only then .partial is renamed to <AGI_ROOT>/<k>.  Nothing is written locally.  -> '' | error text (the .partial is removed: the next pass starts again).
    An existing <AGI_ROOT>/<k> is never replaced: if it already holds exactly these bytes the unit counts as streamed, otherwise it is an error."""
    final, part = '%s/%s' % (AGI_ROOT, k), '%s/%s.partial' % (AGI_ROOT, k)
    names = [f for _d, f in u['files']]
    if len(set(names)) != len(names):      # the tar of every source dir extracts into ONE .partial and the hub's shas are keyed by file name: two files of one name would overwrite each other
        return 'stream refused: file name in two source dirs %s' % sorted({n for n in names if names.count(n) > 1})[:5]
    ex = subprocess.run(AGI + ['test -e %s' % shlex.quote(final)], capture_output=True, timeout=120)
    final_exists = ex.returncode == 0
    if final_exists and not agi_sha_check(final, u['shas'], names):
        return ''                    # every file is already there with the right sha: streamed before
    # The live order: the drain makes <final> (signoff.json, metadata) BEFORE the pull, so an existing <final> is normal.  The files are streamed and verified in .partial and then
    # moved INTO <final> one by one, never over an existing file: a file that is already there must have the same bytes, else the unit is an error and nothing is replaced.
    mk = subprocess.run(AGI + ['rm -rf %s && mkdir -p %s' % (shlex.quote(part), shlex.quote(part))], capture_output=True, text=True, timeout=120)
    if mk.returncode:
        return 'archive mkdir rc %d %s' % (mk.returncode, mk.stderr[-200:])
    linked = agi_link_same_db(u, part, names)
    if linked:
        say('rtx STREAM', k, 'already archived under another record, linked:', ' '.join(linked))
    groups = collections.OrderedDict()
    for d, f in u['files']:
        if f not in linked:
            groups.setdefault(d, []).append(f)
    err = ''
    for d, fs in groups.items():
        src = subprocess.Popen(SSH + [u['host'], host_tar(d, fs)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        dst = subprocess.run(AGI + ['tar xf - -C %s' % shlex.quote(part)], stdin=src.stdout, capture_output=True, timeout=6 * 3600)
        src.stdout.close()
        src.wait()
        if src.returncode or dst.returncode:
            err = 'archive stream rc %s/%s %s' % (src.returncode, dst.returncode, (dst.stderr or b'')[-200:])
            break
    err = err or agi_sha_check(part, u['shas'], names)
    if not err:
        agi_zst_libs(part, final, u['shas'], names)      # COORD 12-23: .lib -> .lib.zst inside the .partial, sha of the plain file checked again, before any rename
    if not err and not final_exists:
        mv = subprocess.run(AGI + ['mv -T %s %s' % (shlex.quote(part), shlex.quote(final))], capture_output=True, text=True, timeout=120)
        err = ('archive rename rc %d %s' % (mv.returncode, mv.stderr[-200:])) if mv.returncode else ''
    elif not err:
        merge = ('cd %s && find . -type f | while read -r f; do if [ -e %s/"$f" ]; then cmp -s "$f" %s/"$f" || { echo "CONFLICT $f"; exit 3; }; '
                 'else mkdir -p "%s/$(dirname "$f")" && mv -n "$f" %s/"$f" || exit 4; fi; done && cd / && rm -rf %s'
                 % (shlex.quote(part), shlex.quote(final), shlex.quote(final), final.replace('"', ''), shlex.quote(final), shlex.quote(part)))
        mv = subprocess.run(AGI + [merge], capture_output=True, text=True, timeout=3600)
        err = ('archive merge rc %d %s' % (mv.returncode, (mv.stdout + mv.stderr)[-200:])) if mv.returncode else ''
    if err:
        subprocess.run(AGI + ['rm -rf %s' % shlex.quote(part)], capture_output=True, timeout=300)
    return err


def archive_stream_receipt_ok(u, d):
    """hub side: an archive_stream receipt is believed only after the database is read on AGIdock again: sha256 and size equal the unit's"""
    a = d.get('archive_stream') or {}
    path = '%s/%s/%s/6_final.odb' % (AGI_ROOT, u['die'], u['unit'])
    if a.get('sha') != u.get('odb_sha') or a.get('path') != path or int(a.get('size') or -1) != int(u.get('odb_size') or -2):
        return False
    q = shlex.quote(path)
    # DB-ZST: the plain file when it is there, else <path>.zst read through zstd -dc (sha256 and byte count of the DECOMPRESSED stream); a broken .zst fails the pipeline
    cmd = ('if [ -f %s ]; then sha256sum -- %s && stat -c %%s -- %s; '
           'elif [ -f %s.zst ]; then set -o pipefail; zstd -dc -- %s.zst | { sha256sum | cut -d" " -f1; } && zstd -dc -- %s.zst | wc -c; else exit 1; fi' % ((q,) * 3 + (q,) * 3))
    r = subprocess.run(AGI + ['bash -c %s' % shlex.quote(cmd)], capture_output=True, text=True, timeout=6 * 3600)
    out = r.stdout.split()
    return r.returncode == 0 and len(out) >= 2 and out[0] == u['odb_sha'] and int(out[-1]) == int(u['odb_size'])


def send_receipts(hub, reports):
    """append the queued rtx-pro receipts to the hub's rtx_done.jsonl and empty the list (kept for the next call when the hub fails)"""
    batch = list(reports)
    if not batch:
        return
    inbox = '.local/state/ot-auto-export/rtx_done.jsonl'
    append = 'flock %s sh -c %s' % (shlex.quote(inbox + '.lock'), shlex.quote('cat >> ' + inbox))
    try:
        subprocess.run(SSH + [hub, append], input=''.join(json.dumps(x) + '\n' for x in batch),
                       text=True, timeout=120, check=True)
    except (OSError, subprocess.SubprocessError) as e:
        say('receipts deferred', e)
        return
    # Other workers append while SSH sends the snapshot.
    del reports[:len(batch)]


def rtx_pull(a):
    lk = open('/tmp/ot-auto-export-rtx.lock', 'w')
    try:
        fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return 0
    r = subprocess.run(SSH + [a.hub, 'cat .local/state/ot-auto-export/pending_rtx.json'], capture_output=True, text=True, timeout=120)
    if r.returncode:
        say('hub unreadable', r.stderr[-200:])
        return 1
    pending = json.loads(r.stdout or '[]')
    # The local pull lock is held. Do not refresh entries whose transfer already started.
    record = getattr(a, 'record', None)
    if record:
        pending = [u for u in pending if u['record'] == record]
    refresh = []
    for u in pending:
        dest = os.path.join(RTX_ROOT, u['die'], u['unit'])
        if u.get('mode') == 'host' and not u.get('lec') and not os.path.lexists(dest) and not pull_started(dest + '.partial'):
            refresh.append(u['key'])
    if refresh:
        hub_tool = os.environ.get('OT_AUTO_EXPORT_HUB_TOOL',
                                  '/srv/opentallas-scratch2/claude/rt/current/tools/autopilot/auto_export.py')
        try:
            refreshed = subprocess.run(
                SSH + [a.hub, 'python3 -I %s refresh-pending-lec' % shlex.quote(hub_tool)],
                input=json.dumps(refresh), capture_output=True, text=True, timeout=45)
            if refreshed.returncode == 0 and int(refreshed.stdout.strip()) > 0:
                updated = subprocess.run(SSH + [a.hub, 'cat .local/state/ot-auto-export/pending_rtx.json'],
                                         capture_output=True, text=True, timeout=45, check=True)
                pending = [u for u in json.loads(updated.stdout) if not record or u['record'] == record]
                say('pending routed LEC refreshed', refreshed.stdout.strip())
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            say('pending routed LEC refresh deferred', exc)
    if getattr(a, 'refresh_lec_only', False):
        return 0
    send_rtx_verified(a.hub)
    make_room()
    reports = []
    er = subprocess.run(SSH + [a.hub, 'cat .local/state/ot-auto-export/evidence_rtx.json'], capture_output=True, text=True, timeout=120)
    ev_reports = []
    for u in (json.loads(er.stdout or '[]') if er.returncode == 0 else []):
        dest = os.path.join(RTX_ROOT, u['die'], u['unit'])
        if not os.path.isdir(dest):
            continue
        err = None
        groups = collections.OrderedDict()
        for d, f in u['files']:
            groups.setdefault(d, []).append(f)
        for d, fs in groups.items():
            src = subprocess.Popen(SSH + [u['host'], host_tar(d, fs)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            dst = subprocess.run(['tar', 'xf', '-', '--skip-old-files', '-C', dest], stdin=src.stdout, capture_output=True, timeout=6 * 3600)
            src.stdout.close()
            src.wait()
            if src.returncode or dst.returncode:
                err = 'evidence stream rc %s/%s' % (src.returncode, dst.returncode)
                break
        if not err:
            bad = [f for f, sh_ in u['shas'].items() if stored_sha(dest, f) != sh_]
            err = 'evidence sha mismatch %s' % bad[:5] if bad else None
        ev_reports.append(dict(key=u['key'], ok=not err, err=err))
        say('evidence', u['die'], u['unit'], err or 'ok')
    if ev_reports:
        subprocess.run(SSH + [a.hub, 'cat >> .local/state/ot-auto-export/evidence_done.jsonl'], input=''.join(json.dumps(x) + '\n' for x in ev_reports), text=True, timeout=120, check=True)
    rcpt_lock = threading.Lock()
    def run_bulk(u, k, dest, bulk_files, soft_names):
        """the bulk groups of a unit whose INDEX row is written: database groups first, the kit binding files a group of their own, each file resumable; a failure is logged and
        reported (bulk_left / bulk_lost), never uncounts.  Sends its own receipt at the end."""
        names = [f for fs in bulk_files.values() for f in fs]
        shas_of = {f: (None if f in soft_names else u['shas'].get(f)) for f in names}
        before = bulk_progress(dest, names, shas_of)
        dropped = False
        for d, fs in sorted(bulk_files.items(), key=lambda g: not any(f.endswith('.odb') for f in g[1])):
            fs = [f for f in fs if not bulk_file_done(dest, f, None if f in soft_names else u['shas'].get(f))]
            if not fs:
                continue
            main, soft = [f for f in fs if f not in soft_names], [f for f in fs if f in soft_names]
            for part_files, tries, hashed in ((main, 3, True), (soft, 1, False)):         # the kit binding files are live kit files: no hub sha (an edited one lands as it is)
                if not part_files:
                    continue
                err = copy_bulk(u['host'], d, part_files, dest, tries=tries, shas=u['shas'] if hashed else {})
                dropped = dropped or bool(err and 'sha mismatch' in err)
                say('rtx bulk %s %s' % (k, 'ok' if not err else 'FAILED (record kept, row counted) %s in %s' % (err, d)))
        left = [f for fs in bulk_files.values() for f in fs if not bulk_file_done(dest, f, None if f in soft_names else u['shas'].get(f))]
        rep_ = dict(key=u['key'], ok=True, record_row=bool(u.get('supersedes')), **{'pass': uuid.uuid4().hex})     # pass: the hub counts a receipt once, whatever replays it
        if not left:
            rep_['bulk_done'] = True
        else:
            gone = source_missing(u['host'], [(d, f) for d, fs in bulk_files.items() for f in fs if f in left])
            if gone:
                rep_['bulk_lost'] = left                       # the kit is deleted: nothing more can come
                say('rtx bulk %s LOST (source gone on %s: %s)' % (k, u['host'], gone[0]))
            else:
                rep_['bulk_left'] = left
                rep_['progress'] = grew(before, bulk_progress(dest, names, shas_of))        # a finished file or new bytes: not a failed pass
                if dropped:
                    rep_['dropped'] = True                           # a part was dropped (changed source): the hub counts those apart, growth never resets them
        reports.append(rep_)
        with rcpt_lock:
            send_receipts(a.hub, reports)

    def resume_bulk(u, k, dest):
        soft_names = deferred_binding(u)
        want = set(u.get('bulk_pending') or ())
        groups = collections.OrderedDict()
        for d, f in u['files']:
            if f in want:
                groups.setdefault(d, []).append(f)
        say('rtx bulk %s resumes: %d file(s) pending' % (k, len(want)))
        run_bulk(u, k, dest, groups, soft_names)

    def pull_unit(u):                 # OWNER 12-06 (COORD): units run in RTX_WORKERS parallel workers, smallest first; a big unit never delays a small one's INDEX row
        with rcpt_lock:
            send_receipts(a.hub, reports)     # COUNT-11 12-03: a verified unit reaches the AGIdock INDEX now, not after the whole queue (hours)
        k = '%s/%s' % (u['die'], u['unit'])
        dest, part = os.path.join(RTX_ROOT, k), os.path.join(RTX_ROOT, k + '.partial')
        idx = os.path.join(RTX_ROOT, 'INDEX.tsv')
        if index_has(parse_index(open(idx).read()), u):       # SUPERSEDE-RECORD: ODB sha, and the record id for a superseding unit
            if u.get('bulk_pending'):
                resume_bulk(u, k, dest)                        # TOOLFIX-K: the row is there, the bulk is not: finish it (resume), never orphan it (a missing unit dir is made by the copy)
                return
            reports.append(dict(key=u['key'], ok=True, note='already in rtx INDEX', record_row=bool(u.get('supersedes'))))
            return
        needs_copy = not os.path.exists(dest)
        small_first = SMALL_FIRST and u.get('mode') == 'host' and not u.get('stage_only')
        bulk_files = collections.OrderedDict()           # small-first: bulk files copied after the INDEX row (best effort)
        soft_names = deferred_binding(u)
        for d, f in u['files']:
            if (small_first and is_bulk(f)) or (u.get('mode') == 'host' and f in soft_names):
                bulk_files.setdefault(d, []).append(f)
        if k in pending_lost():
            if needs_copy:
                say('PENDING-LOST %s (record kept, no retry)' % k)
            return
        if u.get('stage_only') and not needs_copy:
            return                      # full copy already staged; it is indexed when the archive can take the record
        if needs_copy:
            st = os.statvfs(RTX_ROOT)
            free = st.f_bavail * st.f_frsize
            if RESERVE_GB > 0 and free - u.get('bytes', 0) < RESERVE_GB * 1e9:
                say('DISK HOLD %s: %.0f GB free, unit %.1f GB, reserve %d GB; stays pending' % (k, free / 1e9, u.get('bytes', 0) / 1e9, RESERVE_GB))
                return
        substitute = None                  # (host path | None = AGIdock metadata copy) for a signoff.json that is not at its source
        if needs_copy and u.get('mode') == 'host':
            signoff = next((os.path.join(d, f) for d, f in u['files'] if f == 'signoff.json'), None)
            if signoff:
                try:
                    state = probe(u['host'], 'signoff-source',
                                  dict(signoff=signoff, record=u['record'], odb_sha256=u['odb_sha'], counted=bool(u.get('counted'))), timeout=30)
                except (OSError, RuntimeError, ValueError, subprocess.TimeoutExpired) as exc:
                    say('signoff source not read (report only)', k, str(exc))
                    state = []
                st = state[0] if len(state) == 1 else {}
                if st.get('state') == 'defect':
                    say('KNOWN DEFECT HOLD', k, st.get('why'))
                    return
                if st.get('state') == 'changed':       # another record at that path: the new one is exported as its own unit
                    say('signoff source holds another record, unit not copied', k)
                    return
                if st.get('state') in ('missing', 'diagnostic', 'same-odb-record'):
                    say('signoff source %s (report only, OWNER 12-03)' % st['state'], k)
                    substitute = (st.get('source'),)
        if needs_copy and u.get('mode') == 'host' and not u.get('stage_only') and substitute is None and stream_wanted(u, free):
            say('rtx STREAM %s: %.0f GB free < database %.1f GB + %.0f GB: build host -> AGIdock, no local copy' % (k, free / 1e9, float(u.get('odb_size') or 0) / 1e9, STREAM_MARGIN_GB))
            err = stream_to_archive(u, k)
            if err:
                say('rtx FAIL', k, err)
                reports.append(dict(key=u['key'], ok=False, err='archive stream: ' + err))
                return
            reports.append(dict(key=u['key'], ok=True, record_row=bool(u.get('supersedes')), **{'pass': uuid.uuid4().hex},
                                archive_stream=dict(sha=u['odb_sha'], size=u['odb_size'], path='%s/%s/6_final.odb' % (AGI_ROOT, k))))
            with rcpt_lock:
                send_receipts(a.hub, reports)
            return
        if needs_copy:
            os.makedirs(part, exist_ok=True)
            if u.get('mode') == 'host':     # OWNER split 11-18: the full record comes straight from the build host
                err = None
                groups = collections.OrderedDict()
                for d, f in u['files']:
                    if not (substitute and f == 'signoff.json') and not (small_first and is_bulk(f)) and not (u.get('mode') == 'host' and f in soft_names):
                        groups.setdefault(d, []).append(f)
                for d, fs in groups.items():
                    src = subprocess.Popen(SSH + [u['host'], host_tar(d, fs)],
                                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                    dst = subprocess.run(['tar', 'xf', '-', '-C', part], stdin=src.stdout, capture_output=True, timeout=6 * 3600)
                    src.stdout.close()
                    src.wait()
                    if src.returncode or dst.returncode:
                        err = 'host stream rc %s/%s %s' % (src.returncode, dst.returncode, (dst.stderr or b'')[-200:])
                        break
                if not err and substitute:
                    err = substitute_signoff(u, k, part, substitute[0])
                if err:
                    say('rtx FAIL', k, err)
                    reports.append(dict(key=u['key'], ok=False, err=err))
                    gone = source_missing(u['host'], [(d, f) for d, fs in groups.items() for f in fs])
                    if gone:      # FLEET-LOAD 12-06: unchanged inputs fail the same way every 5 min (one unit 542 times): stop retrying
                        mark_lost(k, 'source gone on %s: %s' % (u['host'], gone[0]))
                    return
            else:                           # units exported before the split: their full copy is on AGIdock
                c = subprocess.run(['rsync', '-a', '-e', ' '.join(AGI[:-1]), '%s:%s/%s/' % (AGI[-1], AGI_ROOT, k), part + '/'],
                                   capture_output=True, text=True, timeout=6 * 3600)
                if c.returncode:
                    say('rtx FAIL', k, 'rsync rc %d %s' % (c.returncode, c.stderr[-200:]))
                    reports.append(dict(key=u['key'], ok=False, err='rsync rc %d %s' % (c.returncode, c.stderr[-200:])))
                    return
        check_dir = part if needs_copy else dest
        bad = sha_mismatches(u['shas'], bulk_files, check_dir)
        if bad:
            say('rtx FAIL', k, 'sha mismatch or missing %s' % bad[:5])
            reports.append(dict(key=u['key'], ok=False, err='rtx sha mismatch %s' % bad[:5]))
            return
        if needs_copy:
            os.rename(part, dest)
        if u.get('stage_only'):           # archive full: the copy verified up to the deferred kit binding files (they follow when the unit is indexed) is kept here, no INDEX row and no report yet
            say('rtx staged %s (archive full)' % k)
            return
        with open(os.path.join(RTX_ROOT, 'INDEX.tsv.lock'), 'a') as l:
            fcntl.flock(l, fcntl.LOCK_EX)
            if not index_has(parse_index(open(idx).read()), u):
                with open(idx, 'a') as f:
                    f.write(index_row(u))
                row = lec_index_row(u)
                if row:
                    with open(os.path.join(RTX_ROOT, 'INDEX-LEC.tsv'), 'a') as f:
                        f.write(row)
        say('rtx done', k)
        left = [f for fs in bulk_files.values() for f in fs if not bulk_file_done(dest, f, None if f in soft_names else u['shas'].get(f))]
        # TOOLFIX-K (R98 Y98): the receipt that makes the hub write the AGIdock INDEX row goes out NOW, before the bulk copy (hours at 0.27 MB/s); it names the bulk still to come
        # (bulk_left) so the hub keeps the unit pending until it is done.  Nothing the bulk does can withdraw or delay it.
        reports.append(dict(key=u['key'], ok=True, record_row=bool(u.get('supersedes')), **{'pass': uuid.uuid4().hex}, **({'bulk_left': left} if left else {})))
        with rcpt_lock:
            send_receipts(a.hub, reports)
        if left:
            run_bulk(u, k, dest, bulk_files, soft_names)

    pending.sort(key=lambda x: x.get('bytes', 0))          # small units first (an INDEX row never waits behind a big unit's bulk)
    def safe_pull(u):
        try:
            pull_unit(u)
        except Exception as exc:   # noqa: BLE001 -- one unit's failure never stops the others
            say('rtx FAIL %s/%s worker error %s' % (u.get('die'), u.get('unit'), exc))
    with concurrent.futures.ThreadPoolExecutor(max_workers=RTX_WORKERS) as pool:
        list(pool.map(safe_pull, pending))
    send_receipts(a.hub, reports)
    try:      # FLEET-OPS 11-25: legacy-row record shas -> hub, unioned into the delete guard exported list
        leg = legacy_record_shas()
        subprocess.run(SSH + [a.hub, 'cat > .local/state/ot-auto-export/rtx_record_shas.txt.new && mv -f .local/state/ot-auto-export/rtx_record_shas.txt.new .local/state/ot-auto-export/rtx_record_shas.txt'],
                       input=''.join(x + '\n' for x in leg), text=True, timeout=300, check=True)
    except Exception as e:      # noqa: BLE001 -- the guard list just stays as it was
        say('legacy record shas: %s' % e)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    e = sub.add_parser('enqueue')
    e.add_argument('signoff')
    e.add_argument('--die')
    e.add_argument('--element')
    e.add_argument('--kind', choices=('t', 'c'))
    e.add_argument('--supersede-die', dest='supersede_die', help='the WRONG die an earlier export of this database was filed under; --die (a plan die) is optional, the drain infers it otherwise')
    e.add_argument('--regate-supersede', dest='regate_supersede', action='store_true', help='replace a same-die, same-database TIER-ROUTED INDEX row by this SIGNED record once its export gate passes (the drain refuses otherwise; the old row is kept)')
    d = sub.add_parser('drain')
    d.add_argument('--scan', action='store_true')
    d.add_argument('--list-only', action='store_true')
    d.add_argument('--hosts')
    d.add_argument('--evidence', action='store_true', help='backfill landing evidence + view packs of already exported units whose kit still exists')
    d.add_argument('--budget-s', type=float, default=2400)
    d.add_argument('--spool-only', dest='spool_only', action='store_true', help='TOOLFIX 12-24: the spool pass alone (spools, counted, stage-1 kits; NO host scan); takes only drain.lock, never scan.lock; the scan is the `scan` subcommand on its own timer, its candidates are ingested here')
    sc = sub.add_parser('scan', help='TOOLFIX 12-24: the 72 h host scan alone, under scan.lock only (never drain.lock): candidates go to scan_candidates.json for the next spool drain')
    sc.add_argument('--hosts')
    r = sub.add_parser('rtx-pull')
    r.add_argument('--hub', default='intel2')
    r.add_argument('--refresh-lec-only', action='store_true', help='refresh pending evidence and skip the normal archive pull')
    r.add_argument('--record', help='exact signoff digest for a targeted pending evidence refresh')
    sub.add_parser('refresh-pending-lec', help=argparse.SUPPRESS)
    sub.add_parser('view-packs', help='cut + publish the queued routed-layout packs (started by the drain)')
    v = sub.add_parser('verify-archive', help='hub: rebuild + push archived_dbs.txt now (warm-up: --budget-s N hashes AGIdock copies for N s)')
    v.add_argument('--budget-s', type=float, default=ARCHIVE_VERIFY_BUDGET_S)
    v.add_argument('--no-push', action='store_true')
    lu = sub.add_parser('archive-lookup', help='hub: content lookup of shas on AGIdock (sha<TAB>path<TAB>size<TAB>verified per found copy; the census tool)')
    lu.add_argument('--shas', required=True, help='file: one sha256 per line (first column); sizes come from the AGIdock INDEX')
    lu.add_argument('--budget-s', type=float, default=ARCHIVE_VERIFY_BUDGET_S)
    a = ap.parse_args(argv)
    if a.cmd == 'verify-archive':
        head = write_guard_archived(agi_index(), HOSTS, push=not a.no_push, lookup=lambda s: agidock_lookup(s, a.budget_s))
        print(head or 'another verification holds archive_verify.lock: nothing written')
        return 0 if head and head.startswith(ARCHIVED_HEADER + ' ') else 1
    if a.cmd == 'archive-lookup':
        return archive_lookup_cli(a.shas, agi_index(), lambda s: agidock_lookup(s, a.budget_s))
    if a.cmd == 'refresh-pending-lec':
        print(refresh_pending_lec(json.load(sys.stdin)))
        return 0
    if a.cmd == 'rtx-pull' and a.record and (not a.refresh_lec_only or not re.fullmatch(r'[0-9a-f]{64}', a.record)):
        ap.error('--record requires --refresh-lec-only and a full signoff SHA-256')
    if a.cmd == 'view-packs':
        return view_packs(a)
    if a.cmd == 'enqueue':
        try:
            a.die = canon_die(a.die)
        except UnknownDie as e:
            print('nothing queued: %s' % e)
            return 2
        if a.supersede_die and a.die is not None and (a.die not in DIES or a.supersede_die == a.die):
            print('--supersede-die needs --die (when given) to be a plan die (%s) different from it: nothing queued' % ', '.join(DIES))
            return 2
        if a.supersede_die and a.die is None:
            print('no --die: the drain infers the die with infer() and refuses when it equals %s' % a.supersede_die)
        if a.regate_supersede and (a.supersede_die or (a.die is not None and a.die not in DIES)):
            print('--regate-supersede excludes --supersede-die and needs --die (when given) to be a plan die (%s): nothing queued' % ', '.join(DIES))
            return 2
        try:
            p = enqueue(a.signoff, die=a.die, element=a.element, kind=a.kind, supersede_die=a.supersede_die, regate_supersede=a.regate_supersede)
        except UnknownDie as e:      # OT_EXPORT_DIE from the environment
            print('nothing queued: %s' % e)
            return 2
        print(p or 'not R-MINIMAL SIGNED: nothing queued')
        return 0
    if a.cmd == 'scan':
        return scan_pass(a)
    if a.cmd == 'drain' and a.spool_only:
        # EXIT CODE of the spool pass: 0 = the pass ran (also when single records failed to export: they are logged `export ... failed` / `FAIL`, stay spooled and are
        # retried next tick); 3 = the pass itself raised (logged, nothing dropped).  Exports never gate counting; a non-zero code only marks the systemd unit failed.
        try:
            return drain(a)
        except Exception as e:      # noqa: BLE001
            say('spool drain pass failed: %r' % (e,))
            return 3
    return drain(a) if a.cmd == 'drain' else rtx_pull(a)


if __name__ == '__main__':
    sys.exit(main())
