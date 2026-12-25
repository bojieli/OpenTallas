#!/usr/bin/env python3
"""Current-plan element layer for the release tree (INFRA lane, 2026-10-24; replaces the obsolete 10-21 element list).

Per die plan on origin/main:
  * G0C-clean partition types / total types   -- tools/die_plan/check.py --completeness, run from a git archive of
    origin/main in a tmp dir (cheap: ~90 s, < 1 GB, all five plans in sequence)
  * partition types and hard cores with a SIGNED signoff view -- signoff.py records (schema opentallas.signoff.v1,
    verdict SIGNED) found on origin/main (*signoff.json) and on every fleet host under /srv/opentallas-scratch{,2}
    (KIT/signoff/signoff.json, <kit>/signoff_tt_ff/signoff.json, ...). A record counts for a type when its
    face_guard top (or its name without the dp_/kr_ prefix) is the type's module/key, for a hard core when it is the
    core's module.
Closure order rule 3 (owner 2026-10-25 18:45, INFRA2): a SIGNED record counts only when it names its source commit +
flow release tag -- 'src_commit'/'flow_tag' in the signoff.json itself, else in the nearest PROVENANCE.json (verdict
SIGNED, written by the autopilot archive) or AUTOPILOT.json up to 6 directories above it.  Every record carries
'versioned'; signed_types/signed_cores hold versioned records only, unversioned_types/unversioned_cores the rest;
the cache says provenance_rule 'v1' (tools/autopilot/ownership.py counts only such caches).
RE-SIGN (COORD ruling 2026-10-30 02:03 (3b)): a hand-built SIGNED block counts when its SAME routed DB is re-signed
(signoff.py TT/FF/DRC + post-route LEC) with tools at a released flow tag; the re-sign dir holds signoff.json and a
PROVENANCE.json {kind: 'resign', verdict: 'SIGNED', src_commit: <tag commit>, flow_tag, routed_db, build_commit, lec}.
It counts only with all fields, LEC verdict EQUIVALENT, the routed DB present and flow_tag -> src_commit on origin.
GRANDFATHER (COORD ruling 2026-10-25 19:13): a SIGNED record completed before the first flow-* tag on origin (or while
no flow tag exists) counts as SIGNED-LEGACY -- in signed_types/signed_cores, ref suffixed 'SIGNED-LEGACY' -- when it
names a source commit or a run dir (its scanned path is the run dir; origin/main records name main).  The
src_commit + flow_tag requirement applies only to records generated after the first tag.
Cached in ~/.local/state/fleet-viz/release_tree_plan_cache.json; refreshed when older than REFRESH_S (the hourly
release-tree-render.timer calls this through release_tree_render.py). On any failure the last good per-die values are
kept and the error is reported (the page keeps rendering).
Run alone: python3 tools/release_tree_plan.py [--force] [--print]
"""
import argparse, hashlib, inspect, json, os, pathlib, re, shutil, subprocess, sys, tempfile, time, concurrent.futures as cf

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from count_signoff import REMOTE_PY
import record_keys   # the names a SIGNED record credits (one rule for every tool; flat hub copy: deploy record_keys.py beside this file)

REPO = pathlib.Path(os.environ.get('OT_COUNT_REPO') or '/home/ubuntu/OpenTallas')
NO_FETCH = bool(os.environ.get('OT_COUNT_NO_FETCH'))   # private proof runs: never fetch in the repo (tags come from OT_COUNT_TAGS)
TAGS_FILE = os.environ.get('OT_COUNT_TAGS')            # json {first_ts, tags {tag: commit}}, private proof runs
CACHE = pathlib.Path(os.environ.get('OT_COUNT_CACHE') or pathlib.Path.home() / '.local/state/fleet-viz/release_tree_plan_cache.json')
# COUNT-ARCHIVE-1 (OWNER 2026-11-08 22:3x: "the hosts are volatile and we cannot point anything from a counted record to
# inside the directory"): SIGNED records come from the durable store (signed_store.py, ~/coord/signed-store + AGIdock), not from
# a walk of the fleet.  OT_COUNT_SOURCE=hosts is the old walk; 'store' reads no host and any ssh raises (NoHostAccess).
SIGNED_SOURCE = os.environ.get('OT_COUNT_SOURCE', 'store')   # live since 2026-11-08: count from the store; OT_COUNT_SOURCE=hosts is the old walk
# COUNT-FRICTION-1 11-14 (OWNER 00:3x: no full plan check in the count): the count never waits on tools/die_plan/check.py (G0C, ~10-30 min);
# merge_with_cache carries the last G0C values per plan (g0c_stale_since).  OT_COUNT_G0C=1 runs the plan check again (private / die-owner use).
SKIP_G0C = not bool(os.environ.get('OT_COUNT_G0C'))
STORE_PINS = {}
REFRESH_S = 50 * 60
# release-tree die key -> (plan dir under physical/die_plan, plan-of-record file relative to the repo root).
# COUNT-REP (COORD 20:13 10-30, FLOW-12): count against the PLAN OF RECORD, not the stale <dir>/die_plan.json.
# Entry = (die key, plan dir below physical/die_plan, plan-of-record file (repo path, .json or .json.gz), overlays).
# The plan is materialised as <plan dir>/por__<name> (in place when it already lives there uncompressed) so its
# plan-relative tables (pins files, die_io, core_conns, ../census, bind/...) resolve as in the die owner's G0C; overlays =
# plan_of_record data dirs (below physical/die_plan) whose files (*.gz gunzipped, 'die_plan.json' skipped) are laid into
# the plan dir first, in order (HBM: d35a holds every referenced cores/*.json + side JSON as .gz).  Repo-relative
# 'results/...' tables the plan names are fetched too.  Re-point a line here when a die's plan of record changes.
_HBM_POR = 'physical/die_plan/hbm/plan_of_record/'
PLANS = [('s81', 's81', 'physical/die_plan/s81/events/s81_ready11r_1112/plan_ready11r_db1da17a93ab.json.gz', ()),   # WAVE-POR 11-12: pinned fallback = ready11r (last wave plan on main)
         # was: ('s81', 's81', 'physical/die_plan/s81/events/svc_prov_v5_por_1111/plan_h2_2249_pgr1_v5pi_64eb2c89c94c197f.json.gz', ()),   # S81 POR + PGR1 + svc_prov v5 + physinst fix (COORD 11-11 03:1x ruling (a); main e5cc5a2dc5f, pin tables 274aaaa2b61f; dry run 0 lost, +2 H4/IRG; SMC/SML/SMR/SMD follow with the S81 12:00 plan event)
         # was: ('s81', 's81', 'physical/die_plan/s81/plan_h2_2249.json', ()),                         # event3 composed (12.20)
         ('s81_head', 's81_head/plan_of_record/l48uo', 'physical/die_plan/s81_head/plan_of_record/l48uo/source_plan.json.gz',
          ('s81_head/plan_of_record/l48uo',)),   # HEAD l48uo (DIE-HEAD-82, COORD 11-07 13:14; main 2d1ee842c5a with native-reset + head_root_boot re-pin f140216c): plain plan-relative tables, plan latency = sidecar sched_lat; dry run 16 types + 4 cores, 0 lost
         # was l48un: ('s81_head', 's81_head/plan_of_record/l48ui', 'physical/die_plan/s81_head/plan_of_record/l48ui/source_plan_l48un.json.gz', ('s81_head/plan_of_record/l48ui',)),   # HEAD l48un (DIE-HEAD-81, COORD 11-07 09:4x): main l48ui (n4 FREG = the signed hd_st_n4) + hd_serdes same_edge data_inputs, repo-relative sink_bins; dry run same 16 types + 4 cores
         # was l48x: ('s81_head', 's81_head', 'results/die_head_52_1031/pin/source_plan_l48x.json', ('../../results/die_head_47_1031/l47',)),   # HEAD l48x (= l48w + 51 rst_start_raw pin moves; plan of record per COORD 19:0x 10-31, merged f3e4659f5; SIGNOFF-SPRINT-15); same plan-relative core_pins/native_domains refs as l47, laid from the l47 dir
         # was:   # SIGNOFF-SPRINT-11 10-31: plan-relative native_domains/ + core_pins/ (DIE-HEAD-48 fd132f2b694) laid beside the por__ copy   # HEAD l47 (APPROVED, main c68675660; ROOT-MERGE-AI 04:20 READY, SIGNOFF-SPRINT-11 10-31; was l46a)
         ('qwen_compute', 'qwen_compute/plan_of_record', 'physical/die_plan/qwen_compute/plan_of_record/plan_qc99_s27.json', ()),   # WAVE-POR 11-12: pinned fallback = s27 (last wave plan on main)
         # was: ('qwen_compute', 'qwen_compute/plan_of_record', 'physical/die_plan/qwen_compute/plan_of_record/plan_qc52u.json', ()),  # QC qc52u = qc52t + NK clock-pin event qc52u_nk_ck_event (NK-CK-1 ae9a80d2854d, main 0741e605dae; qfd_tile_nk_a0c ck to the as-built M5 position; COORD 11-09 18:xx)
        # was: ('qwen_compute', 'qwen_compute/plan_of_record', 'physical/die_plan/qwen_compute/plan_of_record/plan_qc52t.json', ()),  # QC qc52t = qc52n + tap-pair affinity on 25 types (QC-TYPES-6, main a09cbc70ae5; dry run 26 designs, 0 lost, G0C 616 unchanged; COORD 11-08 01:0x)
        # was: ('qwen_compute', 'qwen_compute/plan_of_record', 'physical/die_plan/qwen_compute/plan_of_record/plan_qc52n.json', ()),  # QC qc52n = qc52 + NL clock-pin event (DIE-QC-91, COORD 11-07 17:07 (5) / 18:00 (1); main a6b4cd1c5d3 in 18ed159e6b8): dry run 24 -> 25 designs (NL gained), 0 lost, G0C findings identical
         # was: ('qwen_compute', 'qwen_compute/plan_of_record', 'physical/die_plan/qwen_compute/plan_of_record/plan_qc52.json', ()),  # QC plan of record qc52 (0735589d; binds btab P8eco), COORD 12:43 10-31 SIGNOFF-SPRINT-13 (was plan_qc50)
         ('qwen_kvsys', 'qwen_kvsys/plan_of_record', 'physical/die_plan/qwen_kvsys/plan_of_record/plan_c.json', ()),  # event28w_c
         ('hbm', 'hbm/plan_of_record/d44v_por', _HBM_POR + 'd44v_gqi_cp1109_q3vm_smk_n4x/die_plan.json.gz',   # d44v_gqi_cp1109_q3vm_smk = d44v_gqi_cp1109_q3vm_opsb + smk_1109 (q_sm0..3 partition types with the 17 kid masters; train EE 80d3e9939471, main 390dd784999, COORD 11-09 17:3x). d44v_gqi_cp1109_q3vm_opsb = d44v_gqi_cp1109_q3vm + opsbpins_1109 (opsb_output pin table drops 9 unread lwa[375..383]; train DY main 97c15c2f48b, e99f414bff0, COORD 11-09 15:4x). d44v_gqi_cp1109_q3vm = d44v_gqi_cp1109 + P-Q3VM-2 q3_vm pin table (HBM-CORES-B 76e4bc2df01, COORD 11-09). d44v_gqi_cp1109 = d44v_gqi + corepins_1109 (24 pins_file: wbq_root_g1 vC5, svgr_own RF4T; COORD 11-09 08:55 (4), COUNT-ARCHIVE-2). d44v_gqi = d44v_epm + gqi8_1108 (gqi_issue drops 4 dead pins; HBM-HARD-9 11-09, main 82d8624efb7). d44v_epm = d44v + EP-MOD-1108/1108d: NW_io u_ep_N0, u_host_ep -> as-built EP modules (HBM-HARD-8 11-08; COORD ruling, DIE-HBM-94 CONFIRM 22:24, main 76c9a4e6e02)
          tuple('hbm/plan_of_record/' + x for x in ('d35a', 'd35b', 'd35c', 'd44v', 'd44v_epm', 'd44v_gqi', 'd44v_gqi_cp1109', 'd44v_gqi_cp1109_q3vm', 'd44v_gqi_cp1109_q3vm_opsb', 'd44v_gqi_cp1109_q3vm_smk', 'd44v_gqi_cp1109_q3vm_smk_n4x')))]
         # was: ('hbm', 'hbm/plan_of_record/d44v_por', _HBM_POR + 'd44v/die_plan.json.gz', tuple('hbm/plan_of_record/' + x for x in ('d35a', 'd35b', 'd35c', 'd44v')))   # d44v = HBM RE-FORM batch, FROZEN (COORD 11-03 11:01)
# PIN ALIASES (FLOW-15 2026-10-31, SIGNOFF-SPRINT-10 ASK (b)): a plan built in a lane tree may name a plan-relative pins
# file that is not on main under that name; its byte-identical main copy elsewhere is laid at the plan-relative path
# before the designs are read (sha256 checked: a different file is an error, never a silent substitute).  This wins
# over the same-name <die>/cores/ fallback in plan_designs.  Key = die key of PLANS; value {plan-relative path:
# (repo path on main, sha256)}.
PIN_ALIASES = {
    's81_head': {   # HEAD l46a lep_pair 777.6x492.48 (lane tree intel2 head_source_l46a/core_pins, sha 0e40649d CHECKED)
        'core_pins/lep_pair_pins_777.json': ('results/die_head_33_1029/lep/lep_pair_pins_777.json',
                                             '0e40649dca0fc3f1a6e55543e5d6679c327ffe1e7f81ba8ec846831ceea70351')},
}


# WAVE-POR (CORES-S81-1, COORD 11-12 03:2x): the counted plan per die FOLLOWS THE KIT WAVE.  PLANS above is only the
# pinned fallback (plan dir, overlays, last plan of record).  Each refresh reads the plan the wave builds each die on
# (autopilot/kit_wave.json dies.<die>: plan_sha256 when set, else the plan_sha of the die's newest plan_current rows
# in autopilot/kit_wave_stages.tsv; that column is sha256[:12] of the wave's plan file) and counts the origin/main
# file with that sha256 (index of plan-like files below physical/die_plan/<die top>, blob-sha cached).  The pinned
# plan dir + overlays stay (plan-relative tables resolve as before), only the plan file changes.  A wave plan that
# is NOT on origin/main is never counted (the counter reads no host): the pinned plan is counted and the die gets a
# 'PLAN DRIFT' error until its plan event is merged.  ent['plan_sha'] / ent['wave_plan_sha'] / ent['plan_drift']
# record it per plan; cache['plans_resolved'] is the list the other tools read through current_plans().
COORD_DIR = pathlib.Path(os.environ.get('OT_COORD_DIR') or pathlib.Path(__file__).resolve().parent.parent)
# PARITY 12-22 (TOOLFIX): every lane table (COUNT-DO-NOT-COUNT, -REVOKED, -CREDIT, -STRAP-EVIDENCE, RETIRED_SIGNOFFS, COUNT-DIRECT ...) is read below COORD_DIR.  Run from rt/current this file's
# parent.parent is the rt tree, which holds no lanes/: every table then read as EMPTY (a dry run counted 38 held units).  OT_COORD_DIR (count_hourly sets it) names the coordination checkout.


def require_lanes():
    """a counter whose coordination directory has no lanes/ reads every hold table as EMPTY and counts every held unit: stop, never warn"""
    if not (COORD_DIR / 'lanes').is_dir():
        raise SystemExit('release_tree_plan: STOP: %s has no lanes/ -- set OT_COORD_DIR to the coordination checkout (every hold table would read empty and every held unit would count)' % COORD_DIR)
WAVE_CFG = pathlib.Path(os.environ.get('OT_COUNT_WAVE_CFG') or COORD_DIR / 'autopilot' / 'kit_wave.json')
WAVE_STAGES = pathlib.Path(os.environ.get('OT_COUNT_WAVE_STAGES') or COORD_DIR / 'autopilot' / 'kit_wave_stages.tsv')
PLAN_INDEX = pathlib.Path(os.environ.get('OT_COUNT_PLAN_INDEX') or CACHE.with_name('release_tree_plan_index.json'))
PLAN_FILE_RE = re.compile(r'(^|/)(plan|source_plan|die_plan)[^/]*\.json(\.gz)?$')
WAVE_WINDOW_S = 24 * 3600
NO_WAVE = bool(os.environ.get('OT_COUNT_NO_WAVE'))   # private proof runs: count the pinned PLANS only


def wave_plan_shas(cfg_path=None, stages_path=None, window_s=WAVE_WINDOW_S):
    """{die: dict(sha=sha256[:12] or None, path=wave plan path, source, rows=...)} of the plan the kit wave builds each
    die on.  The sha comes ONLY from kit_wave.json dies.<die>.plan_sha256 (written with every repoint): the stages
    TSV plan_current votes flip between wave ticks (11-12 02:43 -> 03:04: 78 HBM t39w rows and 102 QC s27 rows lost
    plan_current), so they are reported as a cross-check (rows) and never pick the counted plan."""
    import csv, collections
    out = {}
    try: cfg = json.loads(pathlib.Path(cfg_path or WAVE_CFG).read_text())
    except Exception: cfg = {}
    votes = collections.defaultdict(collections.Counter)
    try:
        with open(stages_path or WAVE_STAGES, newline='') as f:
            for r in csv.DictReader(f, delimiter='\t'):
                if r.get('plan_current') == 'yes' and re.fullmatch(r'[0-9a-f]{12}', r.get('plan_sha') or ''):
                    votes[r.get('die')][r['plan_sha']] += 1
    except OSError: pass
    for die, d in (cfg.get('dies') or {}).items():
        exp = str((d or {}).get('plan_sha256') or '').lower()
        sha = exp[:12] if re.fullmatch(r'[0-9a-f]{64}', exp) else None
        out[die] = dict(sha=sha, path=(d or {}).get('plan'), rows=dict(votes[die].most_common(3)),
                        source='kit_wave.json plan_sha256' if sha else 'kit_wave.json has no plan_sha256 for this die')
    return out


def _sha12(b, gz):
    import gzip
    if gz:
        try: b = gzip.decompress(b)
        except Exception: return None
    return hashlib.sha256(b).hexdigest()[:12]


def main_plan_index(tops, repo=None, rev='origin/main', index_path=None, min_bytes=20000):
    """{sha256[:12] of the plan JSON: [repo paths]} over plan-like files on rev below physical/die_plan/<top>
    (gz content unzipped); blob -> sha cached in index_path, so a refresh hashes only new blobs"""
    repo = repo or REPO; ip = pathlib.Path(index_path or PLAN_INDEX)
    try: cache = json.loads(ip.read_text())
    except Exception: cache = {}
    paths = ['physical/die_plan/' + t for t in sorted(set(tops))]
    ls = subprocess.run(['git', '-C', str(repo), 'ls-tree', '-r', '-l', rev, '--'] + paths, capture_output=True, text=True, timeout=300)
    if ls.returncode: raise RuntimeError('git ls-tree %s failed: %s' % (rev, ls.stderr.strip()[-200:]))
    idx, seen = {}, {}
    for line in ls.stdout.splitlines():
        meta, path = line.split('\t', 1)
        _, typ, blob, size = meta.split()
        if typ != 'blob' or not PLAN_FILE_RE.search(path) or size == '-' or int(size) < min_bytes: continue
        if blob not in cache:
            b = subprocess.run(['git', '-C', str(repo), 'cat-file', 'blob', blob], capture_output=True, timeout=300).stdout
            cache[blob] = _sha12(b, path.endswith('.gz'))
        seen[blob] = cache[blob]
        if cache[blob]: idx.setdefault(cache[blob], []).append(path)
    try:
        ip.parent.mkdir(parents=True, exist_ok=True)
        t = ip.with_suffix('.tmp'); t.write_text(json.dumps(seen)); os.replace(t, ip)
    except OSError: pass
    return idx


def resolve_plans(plans, wave, index, prev=None):
    """-> (resolved [(key, pdir, src, ovl, info)], drift [str]).  info = dict(wave_plan_sha, wave_plan_path,
    wave_source, repointed_from, drift).  The plan file follows the wave when the wave's plan is on main
    (same die top, preferring a path under the pinned plan dir).  Else the die keeps the plan it counted last
    (prev {die: (pdir, src, overlays)} from the previous cache, when that file is still on main) with a drift note:
    a repoint to a lane-tree plan must not drop the count back to the stale pinned PLANS (11-12 03:37 S81 ready11p /
    QC s28 repoints would have reverted S81 to svc v5 and QC to qc52u); the pinned entry is the last resort."""
    prev = prev or {}
    on_main = {q for v in index.values() for q in v}
    out, drift = [], []
    for key, pdir, src, ovl in plans:
        w = wave.get(key)
        info = dict(wave_plan_sha=(w or {}).get('sha'), wave_plan_path=(w or {}).get('path'), wave_source=(w or {}).get('source'))
        top = 'physical/die_plan/' + pdir.split('/')[0] + '/'
        if not w or not w.get('sha'):
            info['drift'] = ('PLAN DRIFT %s: kit_wave.json dies.%s has no plan_sha256 (wave plan %s); counting the pinned %s'
                             % (key, key, (w or {}).get('path') or '?', plan_label(src)))
        else:
            cand = [p for p in index.get(w['sha'], []) if p.startswith(top)]
            if cand:
                pref = 'physical/die_plan/' + pdir + '/'
                cand.sort(key=lambda p: (p != src, not p.startswith(pref), len(p), p))
                if cand[0] != src: info['repointed_from'] = src
                src = cand[0]
            else:
                pv = prev.get(key)
                if pv and pv[1] in on_main and pv[1] != src:
                    info['kept_last'] = pv[1]; pdir, src, ovl = pv[0], pv[1], tuple(pv[2])
                info['drift'] = ('PLAN DRIFT %s: the kit wave builds plan sha %s (%s) which is not on origin/main; counting the %s %s '
                                 'until that plan event is merged' % (key, w['sha'], w.get('path') or '?',
                                                                      'last counted' if info.get('kept_last') else 'pinned', plan_label(src)))
        if info.get('drift'): drift.append(info['drift'])
        out.append((key, pdir, src, ovl, info))
    return out, drift


# COUNT-FRICTION-1 11-14 (COORD 05:2x "point EVERY die's count at the plan the kit wave builds"): a wave plan that is not on origin/main used to
# be a PLAN DRIFT note and the die was counted against its last main plan (QC 31/31 against plan_qc99_s28 while the wave builds s29 with 65 cores).
# The plan file (sha256 == kit_wave.json plan_sha256) is now read from the host that holds it, with the pins tables it names, into the tmp tree and
# counted; the pinned main plan remains the fallback when no host has it.  OT_COUNT_NO_HOST_PLAN=1 turns this off.
# COUNT-PLAN-TREE-1116 (COORD): a published marker tree (kw45/src_<die>_pin_*) carries the die plan in-tree and sits on the gen hosts the marker
# lists (epyc8/9/10 are not scan hosts), so the plan search also asks every host a tree_switch marker names, not only the scan HOSTS.
PLAN_EXTRA_HOSTS = ['epyc10', 'epyc13', 'epyc9', 'epyc8']


def plan_hosts(handoff=None):
    out = list(HOSTS)
    h = pathlib.Path(handoff) if handoff else pathlib.Path(os.path.expanduser('~/coord/lanes/handoff'))
    extra = list(PLAN_EXTRA_HOSTS)
    try:
        for f in sorted(h.glob('tree_switch_*.json')):
            extra += [x for x in (json.loads(f.read_text()).get('hosts') or []) if isinstance(x, str)]
    except (OSError, ValueError):
        pass
    for x in extra:
        if x not in out: out.append(x)
    return out


def stage_host_plan(tmp, pdir, w, log=lambda *a: None):
    """-> (rel path under tmp, info dict) or None.  w = wave_plan_shas entry (sha, path)"""
    import base64
    import gzip

    path, sha = (w or {}).get('path'), (w or {}).get('sha')
    if os.environ.get('OT_COUNT_NO_HOST_PLAN') or not path or not sha:
        return None
    selected = None
    for h in plan_hosts():
        cmd = ['bash', '-c', 'cat %s' % shlex_quote(path)] if h == 'local' else \
            ['ssh', '-o', 'ConnectTimeout=8', '-o', 'BatchMode=yes', '-o', 'ControlPath=none', h, 'cat %s' % shlex_quote(path)]
        try:
            r = subprocess.run(cmd, capture_output=True, timeout=180)
            if r.returncode == 255 and b'resolve hostname' in r.stderr: r = subprocess.run(['bash', '-c', 'cat %s' % shlex_quote(path)], capture_output=True, timeout=180)
        except Exception:
            continue
        if r.returncode or _sha12(r.stdout, path.endswith('.gz')) != sha: continue
        data = gzip.decompress(r.stdout) if path.endswith('.gz') else r.stdout
        # Pins tables come from the exact plan's own tree, including its ancestor directories.
        P = json.loads(data)
        want = sorted({hc.get('pins_file') for v in (P.get('partition_types') or {}).values()
                       for hc in (v.get('hard_cores') or []) if hc.get('pins_file')})
        pins = {}
        if want:
            script = ("import sys,os,json,base64\n"
                      "pp,want=json.loads(sys.stdin.read())\nout={}\nb=os.path.dirname(pp)\nbases=[]\n"
                      "while b and b!='/':\n    bases.append(b)\n    if b.endswith('physical/die_plan') or b.endswith('physical'): break\n    b=os.path.dirname(b)\n"
                      "for f in want:\n    for b in bases:\n        q=os.path.join(b,f)\n"
                      "        if os.path.isfile(q) and os.path.getsize(q)<30000000:\n            out[f]=base64.b64encode(open(q,'rb').read()).decode(); break\n"
                      "print(json.dumps(out))\n")
            c2 = ['python3', '-c', script] if h == 'local' else ['ssh', '-o', 'ConnectTimeout=8', '-o', 'BatchMode=yes', '-o', 'ControlPath=none', h, 'python3 -c %s' % shlex_quote(script)]
            try:
                r2 = subprocess.run(c2, capture_output=True, text=True, timeout=300, input=json.dumps([path, want]))
                if r2.returncode == 255 and 'resolve hostname' in r2.stderr: r2 = subprocess.run(['python3', '-c', script], capture_output=True, text=True, timeout=300, input=json.dumps([path, want]))
                returned = json.loads(r2.stdout.strip().splitlines()[-1])
                for pf in want:
                    if pf in returned:
                        pins[pf] = base64.b64decode(returned[pf], validate=True)
            except Exception as e:
                log('wave plan pins %s: %s' % (h, str(e)[:100]))
        info = dict(host=h, path=path, sha=sha, pins_staged=len(pins), pins_named=len(want))
        complete = len(pins) == len(want)
        # A source heal can recreate the plan alone while a complete replica remains available.
        # Retain the original first-match fallback when no exact replica has the whole pins set.
        if selected is None or complete:
            selected = data, pins, info
        if complete:
            break
    if selected is None:
        return None
    data, pins, info = selected
    name = 'wave__' + pathlib.Path(path[:-3] if path.endswith('.gz') else path).name
    rel = 'physical/die_plan/%s/%s' % (pdir, name)
    f = pathlib.Path(tmp) / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(data)
    for pf, raw in pins.items():
        target = f.parent / pf
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw)
    return rel, info


def pick_plan_dir(root, src, pdir, overlays):
    """(pdir, overlays) for a repointed plan file: the pinned plan dir (+ overlays) or the file's own dir, whichever
    resolves more of the plan's hard-core pins files in the extracted tree root (tie: pinned).  S81 event plans name
    inputs/core_pins/ of the die dir; an HBM plan_of_record/<event>/ dir carries its own cores/."""
    import gzip
    root = pathlib.Path(root); f = root / src
    try:
        b = f.read_bytes(); P = json.loads(gzip.decompress(b) if src.endswith('.gz') else b)
    except Exception: return pdir, overlays
    pfs = {h.get('pins_file') for v in (P.get('partition_types') or {}).values() for h in (v.get('hard_cores') or []) if h.get('pins_file')}
    def score(d, ovs):
        bases = [root / 'physical/die_plan' / x for x in (d,) + tuple(ovs)]
        ok = lambda q: any((b_ / q).exists() or (b_ / (q + '.gz')).exists() or (b_ / 'cores' / pathlib.Path(q).name).exists() for b_ in bases)
        return sum(1 for q in pfs if ok(q))
    own = str(pathlib.PurePosixPath(src).parent)
    own = own[len('physical/die_plan/'):] if own.startswith('physical/die_plan/') else None
    if not own or own == pdir: return pdir, overlays
    return (own, ()) if score(own, ()) > score(pdir, overlays) else (pdir, overlays)


def current_plans(cache_path=None):
    """[(key, pdir, src, ovl)] the counter counted last (cache 'plans_resolved'), else the pinned PLANS.  Read by
    tools/fleet_viz/plan_now.py, tools/die_plan/obs_sync.py, lanes/plan-route-1/flags_cron.sh (route_supply_watch)."""
    try:
        c = json.loads(pathlib.Path(cache_path or CACHE).read_text())
        rp = c.get('plans_resolved')
        if rp: return [(r['die'], r['pdir'], r['src'], tuple(r.get('overlays') or ())) for r in rp]
    except Exception: pass
    return [tuple(p) for p in PLANS]


def materialize_pin_aliases(plan_dir, aliases, rev='origin/main', read=None):
    """lay each alias target (repo path on rev) at plan_dir/<plan-relative path> when that path is absent; -> laid paths.
    read(repo path) -> bytes (default: git show rev:path); RuntimeError on a sha256 mismatch or a missing target."""
    import hashlib
    def _git(path):
        r = subprocess.run(['git', '-C', str(REPO), 'show', '%s:%s' % (rev, path)], capture_output=True, timeout=120)
        if r.returncode: raise RuntimeError('pin alias target %s not on %s' % (path, rev))
        return r.stdout
    read = read or _git
    laid = []
    for rel, (target, want) in sorted((aliases or {}).items()):
        dst = pathlib.Path(plan_dir) / rel
        if dst.exists(): continue
        data = read(target)
        got = hashlib.sha256(data).hexdigest()
        if got != want: raise RuntimeError('pin alias %s -> %s sha256 %s != %s' % (rel, target, got[:12], want[:12]))
        dst.parent.mkdir(parents=True, exist_ok=True); dst.write_bytes(data); laid.append(rel)
    return laid


REF_RE = re.compile(r'"(results/[^":]+?\.(?:json|tsv|txt)(?:\.gz)?)[":]')


MEM_MACRO_LEF = 'physical/asap7_memory_macros'   # generated SRAM/ROM macros (rom_gen / sram views): not signed-off designs


def is_mem_macro(h):
    """a hard_cores entry that is a generated memory macro (LEF under physical/asap7_memory_macros*): these never carry a
    signoff.py record (OWNER 10-25 ROMs = generated macros), so they stay out of the hard-core design count (FLOW-12 ASK
    default, COUNT-REP); listed per plan as memory_macros."""
    return str(h.get('lef') or '').startswith(MEM_MACRO_LEF)


def hard_ip_types(T):
    """HARD-IP types (COORD DECIDES 2026-11-10): partition types whose only contents are a reused PHY macro with
    nothing to place or route -- plan 'hard': true, every contents entry status 'reuse' naming a committed lib, and no
    hard_cores, ft_slots or std cells.  They leave BOTH the type numerator and the denominator (no sign-off needed;
    the die uses the macro's committed LEF/libs).  Structural rule, no name list: a PHY type with rework/new contents,
    wrapper logic, cells or feedthrough slots (KV kv3_phy*, HBM PHY_N*) stays a type.  -> {type: {macros, lef, lib}}"""
    out = {}
    for k, v in (T or {}).items():
        c = v.get('contents') or []
        if v.get('hard') is not True or not c: continue
        if v.get('hard_cores') or v.get('ft_slots') or v.get('cells'): continue
        if not all(isinstance(x, dict) and x.get('status') == 'reuse' and x.get('lib') for x in c): continue
        out[k] = dict(macros=sorted({str(x.get('physical_master') or x.get('module')) for x in c}),
                      lef=sorted({x['lef'] for x in c if x.get('lef')}), lib=sorted({x['lib'] for x in c}))
    return out


def owner_retired_types(die, T):
    """types of die's plan the owner retired from the type count (lanes/COUNT-OWNER-RETIRED.tsv) -> {type: reason}"""
    import importlib.util
    here = pathlib.Path(__file__).resolve().parent
    for p in (here / 'count_alias.py', here.parent / 'autopilot' / 'count_alias.py'):
        if p.is_file():
            spec = importlib.util.spec_from_file_location('count_alias', p)
            m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
            return {t: why for (d, t), (_, why) in m.retired(COORD_DIR / 'lanes' / 'COUNT-OWNER-RETIRED.tsv').items() if d == die and t in (T or {})}
    raise RuntimeError('count_alias.py not found beside %s or in ../autopilot' % here)


def plan_label(src):
    """cache / page key of a plan of record: its path below physical/die_plan (else the repo path), without .gz"""
    s = src[:-3] if src.endswith('.gz') else src
    return s[len('physical/die_plan/'):] if s.startswith('physical/die_plan/') else s


def plan_archive_paths(plans=None):
    """git archive paths: tools, each plan's die dir (physical/die_plan/<first part>), plan files outside it"""
    plans = plans or PLANS
    dirs = {'tools'} | {'physical/die_plan/' + pd.split('/')[0] for _, pd, _, _ in plans}
    out = dirs | {src for _, _, src, _ in plans if not any(src.startswith(x + '/') for x in dirs)}
    # overlay dirs outside physical/die_plan (e.g. '../../results/<lane>/<plan dir>', SIGNOFF-SPRINT-11 10-31)
    out |= {os.path.normpath('physical/die_plan/' + ov) for _, _, _, ovs in plans for ov in ovs
            if not os.path.normpath('physical/die_plan/' + ov).startswith('physical/die_plan/')}
    return sorted(out)


def materialize_plan(root, plan_dir, src, overlays=()):
    """write the plan-of-record file `src` (repo-relative, .json or .json.gz, already extracted under root) as plain JSON
    into root/physical/die_plan/<plan_dir>/por__<name> (after laying the overlay dirs' files into plan_dir) and return
    that path (no copy when it already lives there uncompressed)."""
    import gzip
    root = pathlib.Path(root); base = root / 'physical/die_plan' / plan_dir
    for ov in overlays:
        od = root / 'physical/die_plan' / ov
        if not od.is_dir(): raise RuntimeError('plan overlay %s missing' % ov)
        for f in sorted(od.rglob('*')):
            if not f.is_file(): continue
            rel = f.relative_to(od).as_posix()
            rel = rel[:-3] if rel.endswith('.gz') else rel
            if rel in ('die_plan.json', 'SHA256SUMS'): continue
            t = base / rel; t.parent.mkdir(parents=True, exist_ok=True)
            t.write_bytes(gzip.decompress(f.read_bytes()) if f.name.endswith('.gz') else f.read_bytes())
    f = root / src
    name = pathlib.Path(src[:-3] if src.endswith('.gz') else src).name
    dst = base / name
    if f == dst: return dst
    dst = dst.with_name('por__' + name)   # never over an older plan file of that dir (hbm/die_plan.json is the 10-2x plan)
    data = gzip.decompress(f.read_bytes()) if src.endswith('.gz') else f.read_bytes()
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists() and dst.read_bytes() != data: raise RuntimeError('plan %s would overwrite a different %s' % (src, dst))
    dst.write_bytes(data)
    return dst


def fetch_results_refs(root, plan_path, rev='origin/main'):
    """extract the repo-relative results/... tables a plan names (existing on rev) under root; -> list of fetched paths"""
    refs = sorted(set(REF_RE.findall(pathlib.Path(plan_path).read_text())))
    have = [r for r in refs if not (pathlib.Path(root) / r).exists() and
            sh(['git', '-C', str(REPO), 'cat-file', '-e', '%s:%s' % (rev, r)], 30).returncode == 0]
    if have:
        p1 = subprocess.Popen(['git', '-C', str(REPO), 'archive', rev] + have, stdout=subprocess.PIPE)
        subprocess.run(['tar', '-x', '-C', str(root)], stdin=p1.stdout, capture_output=True, timeout=600); p1.wait(60)
    return have


HOSTS = ['local', 'intel2', 'epyc7', 'epyc8', 'epyc9', 'epyc10', 'epyc13', 'epyc14', 'intel3']   # ONBOARD-4 11-10: epyc8. ONBOARD-4 11-09: epyc7. ONBOARD-2 11-05: epyc5/epyc6 rented (same SCAN_ROOTS)
# DIE-KV-64 11-03 (COORD 10:5x KV 17->14): PRUNE-1103D moved intel2 scratch2 dirs (die-kv-49 pv/tx, die-kv-51 ectl, ...) to
# epyc4:/srv/opentallas-scratch3/claude/from-intel2-1103d and left symlinks (find -xdev does not follow them), so their SIGNED
# records (kv3_pv_pair pv_bkv_eA b-kv re-sign, ...) left the scan. Scan epyc4 (rented 11-03) and every host's scratch3.
# SIGNOFF-SPRINT-22 11-02: + epyc2 root scratch (OWNER 11-01: /home/ubuntu/scratch-root/claude = 2nd scratch root); KV
# qkd_ectlk_q2 q-kv re-sign (DIE-KV-62) and the S81-48/49 ECO/kits live there and were never scanned.
SCAN_ROOTS = '/srv/opentallas-scratch /srv/opentallas-scratch2 /srv/opentallas-scratch3 /home/ubuntu/scratch-root'
# COUNT-SCAN-1 11-07: a walk over 300 s lost epyc4 (counter 194 -> 192 with no data lost).  scratch3 is a bind mount of
# scratch-root on all 6 hosts, so that tree was walked twice: scan_cmd walks one root per dev:inode, first name wins.  The
# walk has a budget on the host itself (a killed ssh used to leave the remote find running); when it is cut, the records of
# the last cache are still read by path, so credit only moves on what was really read.  ionice -c3 changes nothing on the
# fleet nvme (scheduler none) and could starve on another scheduler, hence best-effort lowest.
# SIGNED-INGEST 12-16: epyc10 holds 42,791 signoff.json paths.  Its WALK finishes inside its own 900 s host-side cap, but the
# SERIAL record READ that follows (stat + json.load + PROVENANCE + sha256 per path, host at load 118) had no cap of its own and
# did not fit the 180 s the ssh budget left: scan_host raised TimeoutExpired at exactly 1080 s and the ingest threw the whole
# host away as 'unreachable' (04:53 and 05:53 on 12-16), losing every epyc10 record.  The walk already handles its own overrun
# by marking the host PARTIAL and keeping what it found; the read now does the same.  All three are settable so the ingest can
# be given room without moving the counter's refresh.
SCAN_WALK_S = int(os.environ.get('OT_SCAN_WALK_S') or 900)
SCAN_READ_S = int(os.environ.get('OT_SCAN_READ_S') or 180)    # host-side cap on reading the records; a cut read -> OT_READ_RC=124 -> PARTIAL
# The ssh budget must EXCEED walk + read, never equal it: the walk's own host-side cap is `timeout -k 10 900`, so a walk that
# uses all of it would leave the read exactly 0 s of ssh budget and scan_host would raise TimeoutExpired again.  The 60 s is
# ssh setup plus the stdout transfer of the record list.  (This is a deliberate +60 s on the old 1080 s default.)
SCAN_SSH_S = int(os.environ.get('OT_SCAN_SSH_S') or (SCAN_WALK_S + SCAN_READ_S + 60))   # + reading the records; count_hourly gives the whole refresh 25 min
# Directories never holding a sign-off record, by exact name.  epyc4 census 11-07: rtl, tools, arch and uarch of repo copies are
# about 29 of 53 M directory entries; 0 of the 57,620 + 44,946 records in the 11-06 21:30 and 11-07 01:53 caches sit below any of
# these names.  Not 'specs': physical/die_plan/s81/cores/legacy/specs/*/views holds records.  Check before adding a name.
SCAN_PRUNE = ('.git', '__pycache__', 'rtl', 'tools', 'arch', 'uarch', 'logs', 'reports', 'tests')
# RETIRED sign-offs (HEAD-CORE-R13 2026-10-27): a SIGNED record of a superseded build (older RTL / flow) that must not
# count for the current design. One line per record: '<scan_host>:<path>\t<date>\t<lane>\t<reason>' ('#' = comment).
# Matching records are dropped from signed_records / signed_* and listed in retired_records (visible, not deleted).
# RETIRE BY NAME (COORD ruling 2026-10-30 14:40, FLOW-11): a path line only covers that one copy, and a fresh worktree /
# release cache copies the same record to a new path.  Two rules close that:
#  (a) COPY: a SIGNED record with the same identity (name, face_guard top, generated) as a path-retired record is retired
#      too, wherever it lives;
#  (b) NAME line 'name:<die>:<type key or module>\t<date>\t<lane>\t<reason>' (<die> = release-tree die key, e.g. s81)
#      retires every SIGNED record of that die type / hard core generated BEFORE <date> ('YYYY-MM-DD[ HH:MM[ TZ]]', local
#      time; a record without a readable 'generated' is retired).  A fresh build signed off after <date> counts again.
RETIRED = COORD_DIR / 'RETIRED_SIGNOFFS.tsv'


def _retired_lines(path=None):
    try: lines = pathlib.Path(path or RETIRED).read_text().splitlines()
    except Exception: return []
    out = []
    for ln in lines:
        if not ln.strip() or ln.startswith('#'): continue
        f = ln.split('\t')
        out.append((f[0].strip(), f))
    return out


def retired_refs(path=None):
    """'<scan_host>:<path>' -> reason text (path lines only)"""
    return {k: '\t'.join(f[1:]).strip() for k, f in _retired_lines(path) if not k.startswith('name:')}


def _date_ts(s):
    import datetime
    m = re.match(r'^\s*(\d{4}-\d{2}-\d{2})(?:[ T](\d{1,2}:\d{2}))?', s or '')
    if not m: return None
    return datetime.datetime.strptime(m.group(1) + ' ' + (m.group(2) or '00:00'), '%Y-%m-%d %H:%M').timestamp()


def retired_names(path=None):
    """(die, type key or module) -> (cutoff unix time or None, reason text) for 'name:<die>:<name>' lines"""
    out = {}
    for k, f in _retired_lines(path):
        if not k.startswith('name:'): continue
        parts = k.split(':', 2)
        if len(parts) != 3 or not parts[1] or not parts[2]: continue
        out[(parts[1], parts[2])] = (_date_ts(f[1] if len(f) > 1 else ''), '\t'.join(f[1:]).strip())
    return out


def rec_ident(r):
    return (r.get('name'), r.get('top'), str(r.get('generated')))


def split_retired(recs, ret):
    """-> (kept, retired): path-retired records plus every copy of one (same name/top/generated at another path)"""
    ref = lambda r_: r_['scan_host'] + ':' + r_['path']
    ids = {rec_ident(r_): ret[ref(r_)] for r_ in recs if ref(r_) in ret and r_.get('generated') is not None}
    kept, gone = [], []
    for r_ in recs:
        why = ret.get(ref(r_))
        if why is None and r_.get('generated') is not None and rec_ident(r_) in ids:
            why = 'COPY of a retired record: ' + ids[rec_ident(r_)]
        (kept if why is None else gone).append(r_ if why is None else dict(r_, retired=why))
    return kept, gone


def name_retired(r_, die, names, keys):
    """reason when record r_ (matched to die type/core names 'keys') is retired by a 'name:' line, else None"""
    for k in keys:
        hit = names.get((die, k))
        if not hit: continue
        cut, why = hit
        t = gen_ts(r_)
        if cut is None or t is None or t < cut:
            return 'name:%s:%s %s' % (die, k, why)
    return None
# COUNT-REVOKED (COORD 2026-11-03 23:2x): one signed VIEW stops counting after a measured failure, and nothing else moves.
# lanes/COUNT-REVOKED.tsv: '<die>\t<design/type>\t<key>\t<reason>\t<date>'; <key> = 'sha256:<hex of 6_final.v>' (any record
# of that name on that netlist, wherever it was re-signed) or '<scan_host>:<view dir>' (a record there, or whose routed_db
# is there).  A new signed view of the same type has another netlist and path, so it counts again.  The routed DB and its
# signoff.json stay untouched; matches go to retired_records (visible).  <die> is documentation: name + key do the match.
COUNT_REVOKED = COORD_DIR / 'lanes' / 'COUNT-REVOKED.tsv'


def revoked_rows(path=None):
    try: lines = pathlib.Path(path or COUNT_REVOKED).read_text().splitlines()
    except Exception: return []
    out = []
    for ln in lines:
        if not ln.strip() or ln.startswith('#'): continue
        f = [x.strip() for x in ln.split('\t')]
        if len(f) >= 3 and f[1] and f[2]:
            out.append(dict(die=f[0], name=f[1], key=f[2], reason=f[3] if len(f) > 3 else '', date=f[4] if len(f) > 4 else ''))
    return out


def rec_netlist_sha(r):
    """sha256 of the record's routed 6_final.v on its scan host; None when it cannot be read"""
    if SIGNED_SOURCE == 'store': return r.get('netlist_sha')
    h = r.get('scan_host')
    if h == 'origin/main' or not r.get('path'): return None
    if r.get('routed_db'): g = shlex_quote(os.path.dirname(r['routed_db'])) + '/6_final.v'
    else: g = shlex_quote(os.path.dirname(os.path.dirname(r['path']))) + '/run/results/*/*/base/6_final.v'
    c = 'sha256sum ' + g
    try:
        o = sh_ssh(['ssh', '-n', '-o', 'BatchMode=yes', '-o', 'ControlPath=none', '-o', 'ConnectTimeout=20', h, c], 120) if h != 'local' else sh(['bash', '-c', c], 120)
    except Exception:
        return None
    w = o.stdout.split() if o.returncode == 0 else []
    return w[0] if len(w) == 2 else None   # two netlists under one kit: ambiguous, not a match


def revoke_hit(r, rows, sha=rec_netlist_sha):
    for row in rows:
        if row['name'] not in rec_keys(r): continue
        k = row['key']
        if k.startswith(('odb:', 'odb_sha256:')):
            if r.get('odb_sha') == k.partition(':')[2]: return row
        elif k.startswith('sha256:'):
            if sha(r) == k[7:]: return row
        else:
            h, _, d = k.partition(':'); d = d.rstrip('/') + '/'
            if h == r.get('scan_host') and any(str(r.get(a) or '').startswith(d) for a in ('path', 'routed_db')): return row
    return None


def split_revoked(recs, rows, sha=rec_netlist_sha):
    """-> (kept, revoked)"""
    if not rows: return recs, []
    kept, gone = [], []
    for r_ in recs:
        row = revoke_hit(r_, rows, sha)
        if row: gone.append(dict(r_, retired='COUNT-REVOKED %s %s %s %s' % (row['die'], row['name'], row['date'], row['reason'])))
        else: kept.append(r_)
    return kept, gone


# DO_NOT_COUNT (COORD 11-09 01:1x): the marker a lane leaves in a kit or sign-off dir.  The counter reads no host, so the
# hourly ingest (signed_store_ingest.py) copies each marker of a counted record to lanes/COUNT-DO-NOT-COUNT.tsv:
# '<scan_host>:<dir>\t<HOLD|PENDING|CLEARED>\t<marker text>\t<date>'.  Only HOLD stops a record; PENDING is a marker found by
# the 11-09 audit that waits for COORD's ruling, CLEARED a marker ruled stale, CLEARED-SUPERSEDED (COORD 11-29) a marker whose type a newer
# signed job covers (no rebuild).  A hit drops every alias of the record.
COUNT_DNC = COORD_DIR / 'lanes' / 'COUNT-DO-NOT-COUNT.tsv'


def _mdrc_gate():
    """merged_drc_gate.py: beside this file (the flat hub tool copy) or in ../autopilot (a checkout)"""
    import importlib.util
    here = pathlib.Path(__file__).resolve().parent
    for p in (here / 'merged_drc_gate.py', here.parent / 'autopilot' / 'merged_drc_gate.py'):
        if p.is_file():
            spec = importlib.util.spec_from_file_location("_mdrc_gate", p)
            m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
            return m
    raise RuntimeError('merged_drc_gate.py not found beside %s or in ../autopilot' % here)


def _mdrc_index_held(dnc_path):
    """{INDEX hold key: identities (ODB sha, record id) measured FAIL under it}; whatever cannot be read holds nothing"""
    try:
        m = _mdrc_gate()
        return m.index_held_by_key(dnc_path, pathlib.Path(dnc_path).parent / m.VERDICTS.rsplit('/', 1)[-1])
    except Exception:                                      # noqa: BLE001 - count as before these keys
        return {}


def _mdrc_superseded(dnc_path):
    """COREGDS-R2: hold keys whose every record now has a LATEST merged-DRC verdict PASS (lanes/MERGED-DRC.tsv beside the DNC file)"""
    try:
        m = _mdrc_gate()
        return m.superseded_holds(pathlib.Path(dnc_path).parent / m.VERDICTS.rsplit('/', 1)[-1])
    except Exception:
        return set()


def ledger_defect_rows(path=None):
    """OWNER 11-29: AUTO-EXPORT sets known_defect on a unit from checks that already ran; such a record is held like a KNOWN-DEFECT row."""
    try:
        units = json.loads(pathlib.Path(path or pathlib.Path.home() / '.local/state/ot-auto-export/ledger.json').read_text()).get('units') or {}
    except Exception:
        return []
    return [dict(host=u['host'], dir=os.path.dirname(u['signoff']) + '/', state='HOLD', date=str(u.get('generated') or '')[:10],
                 reason='KNOWN-DEFECT[%s]: set by AUTO-EXPORT: %s' % (u['known_defect'], str(u.get('defect_evidence') or '')[:300]))
            for u in units.values() if isinstance(u, dict) and u.get('known_defect') and u.get('host') and u.get('signoff')]


def dnc_rows(path=None):
    try: lines = pathlib.Path(path or COUNT_DNC).read_text().splitlines()
    except Exception: return []
    sup = _mdrc_superseded(path or COUNT_DNC)
    indexed = (_mdrc_index_held(path or COUNT_DNC)
               if any(l.startswith('INDEX:') and 'KNOWN-DEFECT[C-MERGED-DRC]' in l for l in lines) else {})
    out = []
    try: gate = _mdrc_gate()
    except Exception: gate = None                          # noqa: BLE001 - holds then match by host + path only, as before
    for ln in lines:
        if not ln.strip() or ln.startswith('#'): continue
        f = [x.strip() for x in ln.split('\t')]
        if len(f) >= 2 and ':' in f[0]:
            h, _, d = f[0].partition(':')
            st = f[1]
            if st == 'HOLD' and 'KNOWN-DEFECT[C-MERGED-DRC]' in ln and (h + ':' + d.rstrip('/') + '/') in sup:
                st = 'CLEARED-SUPERSEDED'          # newer merged-DRC PASS of the same record(s); the row itself stays
            if st == 'HOLD' and gate is not None and gate.logic_released(ln, pathlib.Path(path or COUNT_DNC).parent / 'MERGED-DRC.tsv'):
                st = 'CLEARED-FILLED'              # COUNT-INTEG 12-05: a filled merged-DRC PASS ends a logic-empty evidence hold
            out.append(dict(host=h, dir=d.rstrip('/') + '/', state=st, reason=f[2] if len(f) > 2 else '', date=f[3] if len(f) > 3 else ''))
            if st == 'HOLD' and gate is not None:      # ECO-SHORT 12-05: the record id (and, for geometry defects, the database) the row names
                out[-1]['rec_ids'], out[-1]['odb_ids'] = gate.hold_ids(out[-1]['reason'])
            if st == 'HOLD' and gate is not None:      # 12-08: an identity KEY (RECORD:<id>/ or db:<sha>/) holds that id itself, whatever the class of the hold
                key_recs, key_odbs = gate.key_ids(f[0])
                out[-1]['rec_ids'] = set(out[-1].get('rec_ids') or ()) | key_recs
                out[-1]['odb_ids'] = set(out[-1].get('odb_ids') or ()) | key_odbs
            if h == 'INDEX' and 'KNOWN-DEFECT[C-MERGED-DRC]' in ln:
                out[-1]['ids'] = indexed.get(h + ':' + d.rstrip('/') + '/', set())
    return out + ([] if path else ledger_defect_rows())


def dnc_hit(r, rows):
    for row in rows:
        if row['state'] == 'HOLD' and row.get('ids') and (r.get('odb_sha') in row['ids'] or r.get('store_id') in row['ids']):
            return row
        if row['state'] == 'HOLD' and row['host'] == r.get('scan_host') and any(str(r.get(a) or '').startswith(row['dir']) for a in ('path', 'routed_db')):
            return row
        # ECO-SHORT 12-05 (COORD): a copy of the held record anywhere (record id), and for a geometry defect every record of the same
        # database bytes (ODB sha); merged_drc_gate.hold_ids says which rows name what
        if row['state'] == 'HOLD' and (_id_match(r.get('store_id'), row.get('rec_ids')) or _id_match(r.get('odb_sha'), row.get('odb_ids'))):
            return row
    return None


def _id_match(value, prefixes):
    value = str(value or '')
    return len(value) >= 12 and any(value.startswith(p) for p in (prefixes or ()))


# STRAP-EVIDENCE-COUNT 11-24 (COORD after FABLE-FLOW 137fc4da1186 / FABLE-RC-ALL 00:39): for hd_lep0N and hd_lep0N_w the bind tie audit is the
# ONLY proof of their count straps (PIN_AUDIT no longer fails on unverified bits), so a record of these types counts only when its kit's
# count_strap_evidence.json reads COUNT_STRAP_EVIDENCE_CHECK VERIFIED with kit_plan_sha256 == bind_plan_sha256.
# OWNER 12-03 (sign off = timing pass + DRC 0 + routed export): the verdict is REPORT-ONLY, it is noted on the ref and never removes credit.  The counter reads no host:
# signed_store_ingest strap_sweep copies the verdicts to lanes/COUNT-STRAP-EVIDENCE.tsv
# '<scan_host>:<kit dir>\t<VERIFIED|UNVERIFIED|...>\t<kit plan sha256>\t<bind plan sha256>\t<date>'.  No row = noted on the ref.
STRAP_EVIDENCE_TYPES = ('hd_lep0N', 'hd_lep0N_w')
COUNT_STRAP = COORD_DIR / 'lanes' / 'COUNT-STRAP-EVIDENCE.tsv'


def strap_rows(path=None):
    try: lines = pathlib.Path(path or COUNT_STRAP).read_text().splitlines()
    except Exception: return {}
    out = {}
    for ln in lines:
        f = [x.strip() for x in ln.split('\t')]
        if len(f) >= 2 and ':' in f[0] and not ln.startswith('#'):
            h, _, d = f[0].partition(':')
            out[(h, d.rstrip('/'))] = dict(verification=f[1], kit_sha=f[2] if len(f) > 2 else '', bind_sha=f[3] if len(f) > 3 else '')
    return out


def strap_kit(r):
    p = str(r.get('pins_path') or '')
    return os.path.dirname(p).rstrip('/') if p.startswith('/') else ''


def strap_verdict(r, rows):
    """'' when the record's count-strap evidence is VERIFIED on matching plan shas, else the reason it does not count"""
    row = rows.get((r.get('scan_host'), strap_kit(r)))
    if not row:
        return 'no count_strap_evidence.json read for kit %s:%s' % (r.get('scan_host'), strap_kit(r) or '?')
    if row['verification'] != 'VERIFIED':
        return 'COUNT_STRAP_EVIDENCE_CHECK %s' % row['verification']
    if not row['kit_sha'] or row['kit_sha'] != row['bind_sha']:
        return 'kit plan sha %s != bind plan sha %s' % (row['kit_sha'][:12] or '-', row['bind_sha'][:12] or '-')
    return ''


def strap_filter(st, vrefs):
    """report-only (OWNER 12-03): refs of the strap types that did not come from a VERIFIED record (DEDUP / INHERIT credit carries no evidence)
    -> those refs; st is not changed"""
    out = {}
    for k in STRAP_EVIDENCE_TYPES:
        if k in st:
            bad = [x for x in st[k] if x not in vrefs]
            if bad:
                out[k] = bad
    return out


def split_pc_unchecked(recs, path=None):
    """KV PC 12-08: a PC record counts only when its database passed the pcc / pcf clock pin check (lanes/PCCLK-CHECK.tsv).  -> (kept, gone)"""
    try: lines = pathlib.Path(path or COUNT_DNC).with_name('PCCLK-CHECK.tsv').read_text().splitlines()
    except Exception: lines = []
    seen = {}
    for ln in lines:
        f = ln.split('\t')
        if len(f) >= 2 and re.fullmatch(r'[0-9a-f]{64}', f[0]): seen[f[0]] = seen.get(f[0], True) and f[1].strip() == 'PASS'
    kept, gone = [], []
    for r in recs:
        if re.match(r'^(dp_)?kv3_pc($|_)', str(r.get('top') or r.get('name') or '')) and not seen.get(str(r.get('odb_sha') or '')):
            gone.append(dict(r, retired='KV PC record without a passing pcc / pcf clock pin check of its database'))
        else: kept.append(r)
    return kept, gone


def split_wrong_outline(recs, path=None):
    """COORD 12-08: a record whose database is not the outline of its die slot does not count (lanes/DB-OUTLINE.tsv against
    SLOT-OUTLINES.tsv, agreed outlines in OUTLINE-AGREED.tsv).  Only a read, differing outline refuses here.  -> (kept, gone)"""
    base = pathlib.Path(path or COUNT_DNC)
    def tsv(name, n):
        try: return [f for f in (ln.split('\t') for ln in base.with_name(name).read_text().splitlines() if not ln.startswith('#')) if len(f) >= n]
        except Exception: return []
    slots = {}
    for f in tsv('SLOT-OUTLINES.tsv', 4): slots.setdefault(f[1], set()).add((float(f[2]), float(f[3])))
    for f in tsv('OUTLINE-AGREED.tsv', 4): slots.setdefault(f[1], set()).add((float(f[2]), float(f[3])))
    dbs = {f[0]: (float(f[1]), float(f[2])) for f in tsv('DB-OUTLINE.tsv', 3) if re.fullmatch(r'[0-9a-f]{64}', f[0])}   # a record without a database sha matches nothing
    kept, gone = [], []
    for r in recs:
        top = re.sub(r'^dp_', '', str(r.get('top') or r.get('name') or ''))
        wh, want = dbs.get(str(r.get('odb_sha') or '')), slots.get(top)
        if wh and want and not any(abs(wh[0] - w) < 0.01 and abs(wh[1] - h) < 0.01 for w, h in want):
            gone.append(dict(r, retired='outline %gx%g is not the die slot of %s' % (wh[0], wh[1], top)))
        else: kept.append(r)
    return kept, gone


def split_dnc(recs, rows):
    """-> (kept, held).  The record is one identity across its aliases: a marker beside any copy holds all of them."""
    if not any(row['state'] == 'HOLD' for row in rows): return recs, []
    key = lambda r: (r.get('name'), r.get('top'), str(r.get('generated')))
    hit = {}
    for r_ in recs:
        row = dnc_hit(r_, rows)
        if row: hit[key(r_)] = row
    kept, gone = [], []
    for r_ in recs:
        row = hit.get(key(r_))
        if row:
            kd = re.match(r'KNOWN-DEFECT\[([^\]]+)\]', row['reason'] or '')   # the defect stays visible as a record field
            gone.append(dict(r_, retired='DO_NOT_COUNT %s:%s %s %s' % (row['host'], row['dir'], row['date'], row['reason']), **({'known_defect': kd.group(1)} if kd else {})))
        else: kept.append(r_)
    return kept, gone


def mgd_waiting(g):
    """a held record that may still give TILE credit: only one WAITING for its merged DRC.  A measured FAIL (KNOWN-DEFECT[C-MERGED-DRC] ... FAIL) and a DO_NOT_COUNT
    marker (also one that names C-MERGED-DRC as known_defect) never do (COUNT-AUDIT 12-24: ot_s81_bftile__t1, 460 markers, gave 12 S81 columns credit)."""
    r = str(g.get('retired', ''))
    return r.startswith('MERGED-DRC-PENDING') and 'FAIL' not in r.upper()


def split_mgd(recs, done, failed=frozenset()):
    """OWNER 11-30: -> (kept, pending). A record that needs the merged-layout DRC counts only when lanes/MERGED-DRC.tsv passes its
    sign-off sha, or its host:dir, or the routed database; a routed database whose LATEST decisive verdict is a FAIL is a known defect."""
    gate = _mdrc_gate()
    kept, gone = [], []
    for r in recs:
        need = r.get('mgd_need')
        here = '%s:%s/' % (r.get('scan_host'), os.path.dirname(str(r.get('path') or '')))
        if r.get('odb_sha') in failed:
            gone.append(dict(r, retired='KNOWN-DEFECT[C-MERGED-DRC] (full merged-layout DRC FAIL of this routed database)'))
        elif need and not gate.passed((need, here, r.get('odb_sha')), done):     # a PASS is of the routed database
            gone.append(dict(r, retired='MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)'))
        else:
            kept.append(r)
    return kept, gone


def split_ported_holds(recs, coord=None):
    """the hub counter's holds that follow COUNT-DO-NOT-COUNT, in its order: merged DRC (a database with ANY FAIL / LANDING-FAIL row is held, as the flat counter does; a PASS or an
    owner-accepted deck-only FAIL (#639) or a WAIVED row in force (allowlist + closed ruled list + COUNT-DIRECT, gate.load_gate_passed, as the counter's gate reads it) releases a record that needs the check; a later FAIL ends a waiver), KV PC clock pin check, wrong die-slot outline.  -> (kept, gone)"""
    coord = pathlib.Path(coord or COORD_DIR)
    gate = _mdrc_gate()
    mgd_file = coord / gate.VERDICTS
    recs, gone = split_mgd(recs, gate.load_gate_passed(mgd_file), gate.load_failed(mgd_file))
    held = list(gone)
    recs, gone = split_pc_unchecked(recs, coord / 'lanes' / 'COUNT-DO-NOT-COUNT.tsv'); held += gone
    recs, gone = split_wrong_outline(recs, coord / 'lanes' / 'COUNT-DO-NOT-COUNT.tsv'); held += gone
    return recs, held


def revoked_module(m, rows):
    """an unreachable host's credit of a revoked name is not carried: its netlist cannot be checked on this refresh"""
    return any(row['name'] == m for row in rows)
# COUNT-CREDIT (COUNT-AUDIT-1 2026-11-05): a COORD ruling that credits one signed view the tools cannot version (e.g. KV
# order o4f, COORD 13:00: routed LEC UNPROVEN only on the u_sum.parts cones, BDD UNSAT on its own miter; resign.py fails
# closed on a non-EQUIVALENT lec.json, so no kind:resign PROVENANCE exists).  lanes/COUNT-CREDIT.tsv:
# '<die>\t<design/type>\t<scan_host>:<re-sign dir>\t<flow_tag>\t<ruling>\t<evidence>'.  A SIGNED record of that name below
# that dir on that host, not already versioned, is versioned at the row's flow tag (src_commit = the tag's commit on
# origin; a row whose tag is not a flow tag on origin credits nothing).  Pins / outline / RETIRED / COUNT-REVOKED still
# apply; the ref carries 'COUNT-CREDIT <ruling>' so the credit stays visible.  One row = one view; remove it once a tool
# path versions the view.
COUNT_CREDIT = COORD_DIR / 'lanes' / 'COUNT-CREDIT.tsv'
FLOW_TAG_RE = re.compile(r'^flow-\d{8}-[a-z]+(?:-(qc|s81|head|kv|hbm))?$')


def credit_rows(path=None):
    try: lines = pathlib.Path(path or COUNT_CREDIT).read_text().splitlines()
    except Exception: return []
    out = []
    for ln in lines:
        if not ln.strip() or ln.startswith('#'): continue
        f = [x.strip() for x in ln.split('\t')]
        if len(f) >= 4 and f[1] and ':' in f[2] and f[3]:
            out.append(dict(die=f[0], name=f[1], key=f[2], flow_tag=f[3], ruling=f[4] if len(f) > 4 else '',
                            evidence=f[5] if len(f) > 5 else ''))
    return out


def apply_credit(recs, rows, tag_commit=None):
    """version the records a COUNT-CREDIT row names; -> list of (row, record path) applied"""
    tag_commit = tag_commit or globals()['tag_commit']
    done = []
    for row in rows:
        h, _, d = row['key'].partition(':'); d = d.rstrip('/') + '/'
        full = tag_commit(row['flow_tag']) if FLOW_TAG_RE.match(row['flow_tag']) else ''
        if not full: continue
        for r_ in recs:
            if r_.get('versioned') or r_.get('scan_host') != h or not str(r_.get('path') or '').startswith(d): continue
            if row['name'] not in rec_keys(r_): continue
            r_.update(src_commit=full, flow_tag=row['flow_tag'], versioned=True,
                      credit=('%s %s' % (row['ruling'], row['evidence'])).strip())
            r_.pop('resign_error', None)
            done.append((row, r_['path']))
    return done
PROV_PY = REMOTE_PY + r'''
RESIGN_KEYS = ('src_commit', 'flow_tag', 'routed_db', 'build_commit', 'lec')
def reloc(x, f):
    # DIE-KV-64 11-03 (PRUNE-1103D): a moved run tree keeps PROVENANCE absolute paths of its old home; when that path is
    # gone, take the same suffix below the nearest ancestor (<=4 up) of file f whose name appears in it, if it exists there
    if os.path.exists(x): return x
    q = os.path.dirname(f)
    for _ in range(4):
        n = '/' + os.path.basename(q) + '/'
        i = x.rfind(n)
        if i >= 0 and os.path.exists(q + x[i + len(n) - 1:]): return q + x[i + len(n) - 1:]
        q = os.path.dirname(q)
    return x
def resign(f, x, load):
    # COORD ruling 2026-10-30 02:03 (3b): RE-SIGN record = a routed DB re-checked (signoff.py TT/FF/DRC + post-route LEC)
    # with tools at a released flow tag.  PROVENANCE.json {kind: resign, src_commit: tag commit, flow_tag, routed_db,
    # build_commit: original build commit, lec: post-route lec.json}.  Counts only when every field is present, the
    # routed DB exists and the LEC verdict is EQUIVALENT; the tag -> src_commit match is checked on the hub (refresh).
    miss = [k for k in RESIGN_KEYS if not x.get(k)]
    if miss:
        return dict(resign_error='re-sign PROVENANCE %s lacks %s' % (f, ','.join(miss)), prov_file=f)
    lp = x['lec'] if os.path.isabs(x['lec']) else os.path.join(os.path.dirname(f), x['lec'])
    db = x['routed_db'] if os.path.isabs(x['routed_db']) else os.path.join(os.path.dirname(f), x['routed_db'])
    lp, db = reloc(lp, f), reloc(db, f)
    try:
        lv = (load(lp) or {}).get('verdict')
    except Exception:
        lv = None
    if lv != 'EQUIVALENT':
        return dict(resign_error='re-sign LEC %s verdict %s' % (lp, lv), prov_file=f)
    if not os.path.exists(db):
        return dict(resign_error='re-sign routed DB %s missing' % db, prov_file=f)
    return dict(src_commit=x['src_commit'], flow_tag=x['flow_tag'], prov_file=f, resign=True, routed_db=db,
                build_commit=x['build_commit'], lec=lp)
def prov(p, d, load):
    if d.get('src_commit') and d.get('flow_tag'):
        return dict(src_commit=d['src_commit'], flow_tag=d['flow_tag'], prov_file=p)
    q = os.path.dirname(p)
    for _ in range(6):
        for n in ('PROVENANCE.json', 'AUTOPILOT.json'):
            f = os.path.join(q, n)
            try:
                x = load(f)
            except Exception:
                continue
            if not isinstance(x, dict):
                continue
            # SIGNOFF-SPRINT-6 10-30 (FLOW-11): a kit's own build record (lec.write_kit_provenance, schema
            # opentallas.kit_provenance.v1, no flow_tag) is not the sign-off provenance: skip it and keep looking
            # upward for the resign / tagged record (KV PHY103 was unversioned by it, SPRINT-4 13:10).
            if n == 'PROVENANCE.json' and str(x.get('schema', '')).endswith('kit_provenance.v1'):
                continue
            if n == 'PROVENANCE.json' and x.get('verdict') not in (None, 'SIGNED', 'LOCAL_PASS_NEEDS_PARENT'):
                return {}
            if n == 'PROVENANCE.json' and x.get('kind') == 'resign':
                return resign(f, x, load)
            if x.get('src_commit') and x.get('flow_tag'):
                # FLOW-FLEET-R1 11-22: a private family-plan kit (kit_wave run-item / private-provenance, kind private) names its private plan
                pv = x.get('private') if x.get('kind') == 'private' and isinstance(x.get('private'), dict) else {}
                return dict(src_commit=x['src_commit'], flow_tag=x['flow_tag'], prov_file=f,
                            **({'private_plan_sha': pv.get('plan_sha256') or '', 'private_plan': pv.get('plan') or '', 'src_manifest_hash': pv.get('src_manifest_hash') or ''} if pv else {}))
            return {}
        nq = os.path.dirname(q)
        if nq == q: break
        q = nq
    return {}
'''
SCAN_PY = r'''
import json, os, stat as _stat, sys, time
''' + PROV_PY + inspect.getsource(_mdrc_gate().mgd_hard_macros) + inspect.getsource(_mdrc_gate().mgd_blind) + inspect.getsource(_mdrc_gate().mgd_needed) + r'''
out = []
walk_rc, seen, read_rc, cand = None, set(), 0, []
# SIGNED-INGEST 12-16: two passes.  Pass 1 de-duplicates in the ORIGINAL order (walk names first, so 'first name wins' is
# unchanged) and stats each file -- cheap.  Pass 2 reads the records NEWEST FIRST under OT_SCAN_READ_S, because every consumer
# of a cut read wants the newest records (the ingest selects on a 96 h window) and find order is arbitrary.  A cut read prints
# OT_READ_RC=124 and the records it did reach, exactly as a cut walk prints OT_WALK_RC=124: the host is PARTIAL, never dropped.
_paths = sys.stdin.read().split()
# The deadline starts HERE, because sys.stdin.read() returns only when the walk has reached EOF: OT_SCAN_READ_S
# is the budget for everything AFTER the walk, stat pass included.  The stat pass may take at most half of it,
# so the read pass is always left at least half.  (Pass 1 costs the same two stats per path the old single loop
# paid -- os.stat(dirname) + os.stat(file) in place of os.stat(dirname) + os.path.getsize -- it is only paid up
# front now.)
_read_s = float(os.environ.get('OT_SCAN_READ_S') or 0)
_t0 = time.time()
_stat_end = (_t0 + _read_s / 2.0) if _read_s > 0 else None
_end = (_t0 + _read_s) if _read_s > 0 else None
for p in _paths:
    if p.startswith('OT_WALK_RC='):
        walk_rc = p[len('OT_WALK_RC='):]
        continue
    if _stat_end is not None and time.time() > _stat_end:
        read_rc = 124
        sys.stderr.write('OT_READ_CUT in the stat pass: %d paths kept\n' % len(cand))
        break
    try:
        # one record per directory, under the first name given: walk names come first, a known path naming the same dir
        # through a bind mount or symlink adds nothing.  A directory, because a signoff.json may be hard-linked into
        # another kit, whose PROVENANCE differs.
        st = os.stat(os.path.dirname(p))
        if (st.st_dev, st.st_ino, os.path.basename(p)) in seen: continue
        seen.add((st.st_dev, st.st_ino, os.path.basename(p)))
        f = os.stat(p)
        # SIGNED-INGEST 12-16: NEVER OPEN A NON-REGULAR FILE.  open() on a FIFO blocks for ever waiting for a
        # writer (wchan wait_for_partner), and no time budget can cut it: the read deadline is tested between
        # iterations and the process never returns from the call.  Measured on epyc10: walk 369 s and complete,
        # then the read blocked 1839 s on a FIFO named signoff.json with 1.27 s of CPU and 0 bytes of output,
        # which is why four scans in a row died at exactly their budget (1080, 1080, 1080, 1560 s).  `find
        # -size -8M` cannot filter it because find reports size 0 for a FIFO.  os.stat is already called here
        # and, unlike open, never blocks, so the mode test is free.
        if not _stat.S_ISREG(f.st_mode): continue
        if f.st_size > 8 << 20: continue
        cand.append((f.st_mtime, p))
    except Exception: continue
cand.sort(reverse=True)
for _i, (_mt, p) in enumerate(cand):
    if _end is not None and time.time() > _end:
        read_rc = 124
        sys.stderr.write('OT_READ_CUT after %d of %d records\n' % (_i, len(cand)))
        break
    try:
        d = json.load(open(p))
    except Exception: continue
    if not isinstance(d, dict) or not counts_signed(d): continue
    fg = d.get('face_guard') or {}
    r = dict(path=p, name=d.get('name'), top=fg.get('top') if isinstance(fg, dict) else None,
             generated=d.get('generated'), host=d.get('host'), pins_path=fg.get('pins') if isinstance(fg, dict) else None)
    if d.get('signed_period_ps') is not None: r['signed_period_ps'] = d.get('signed_period_ps')
    if mgd_needed(d):   # OWNER 11-30: a new block with hard-core macros counts only with a full merged-layout DRC PASS
        import hashlib
        r['mgd_need'] = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    # SIGNED-INGEST 12-16: prov() probes PROVENANCE.json / AUTOPILOT.json up to six levels up and
    # resign() loads a named lec.json, so those opens need the same non-regular guard.  os.path.isfile
    # is True only for a regular file, follows symlinks, and never blocks; prov() and resign() both
    # already treat a non-dict / None result as 'no provenance here'.
    r.update(prov(p, d, lambda f: json.load(open(f)) if os.path.isfile(f) else None))
    # SIGNOFF-SPRINT-19 11-01: an INTERNAL_CORE face_guard (endpoint census, signoff 9242a82) names no pins file, so the
    # record was never pin-fetched ('pins not readable', HEAD kp4_dchn e13a).  Key it on <record>/../pins.json: the
    # fetch reads the routed DEF of the PROVENANCE routed_db first anyway, then the kit pins / signed LEF as before.
    if not r.get('pins_path'):
        r['pins_path'] = os.path.join(os.path.dirname(os.path.dirname(p)), 'pins.json')
    r['versioned'] = bool(r.get('src_commit') and r.get('flow_tag'))
    out.append(r)
print('OT_WALK_RC=%s' % walk_rc)
print('OT_READ_RC=%s' % read_rc)
print(json.dumps(out))
'''


def sh(cmd, timeout, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, **kw)


SSH_RETRY_BACKOFF_S = (5, 15, 45)   # FLOW-21 COORD 11-01 09:2x: sshd resets under load (intel1 load 545) are not a down host


class NoHostAccess(RuntimeError):
    pass


def sh_ssh(cmd, timeout, retry_timeout=True, **kw):
    """sh() for an ssh command: an ssh transport failure (rc 255, or a timeout, with no output: kex reset / banner
    timeout) is retried 3 times with backoff before the caller may mark the host unreachable.  retry_timeout=False: a
    timeout raises at once (a scan that used its whole budget would use it again, 4 x 300 s on epyc4)."""
    import time
    if SIGNED_SOURCE == 'store': raise NoHostAccess('store-mode counter tried ssh: %s' % ' '.join(cmd)[:200])
    for i, wait in enumerate((0,) + SSH_RETRY_BACKOFF_S):
        if wait:
            print('ssh %s: transport failure, retry %d/%d in %d s' % (cmd[cmd.index('ControlPath=none') + 1] if 'ControlPath=none' in cmd else '?', i, len(SSH_RETRY_BACKOFF_S), wait), file=sys.stderr)
            time.sleep(wait)
        try:
            r = sh(cmd, timeout, **kw)
        except subprocess.TimeoutExpired:
            if not retry_timeout or i == len(SSH_RETRY_BACKOFF_S): raise
            continue
        if r.returncode != 255 or r.stdout.strip():
            return r
    return r


UNREACHABLE = set()   # hosts whose SIGNED scan or pins fetch failed in this refresh (SIGNOFF-SPRINT-17, COORD 11-01 09:2x)


PARTIAL = set()       # hosts whose walk hit SCAN_WALK_S in this refresh: known records read, new ones wait for the next walk


def is_local_host(h):
    """FLOW-HEALTH-1 11-15 (COORD): True when `h` (a fleet alias, a cherry name, 'local' / 'localhost') names the machine this code runs on.  The hub
    cannot ssh to its own fleet name (intel2 does not resolve on intel2); every per-host scan / probe reads local paths for it instead."""
    if h in ('local', 'localhost', None): return True
    try:
        me = {os.uname().nodename, os.uname().nodename.split('.')[0]}
        tab = COORD_DIR / 'tools/fleet_hosts.tsv'
        if tab.is_file():
            for ln in tab.read_text().splitlines():
                f = ln.split('\t')
                if len(f) >= 2 and not ln.startswith('#') and f[0] == h and f[1] in me: return True
        return h in me
    except Exception:
        return False


def scan_cmd(roots=None, walk_s=None, prune=None):
    """shell pipeline: known paths on stdin, plus the walk of each distinct root, into SCAN_PY"""
    roots = SCAN_ROOTS if roots is None else roots
    prune = SCAN_PRUNE if prune is None else prune
    distinct = "for r in %s; do stat -c '%%d:%%i %%n' \"$r\" 2>/dev/null; done | awk '!s[$1]++ {print $2}'" % roots
    skip = '\\( %s \\) -prune -o ' % ' -o '.join("-name '%s'" % n for n in prune) if prune else ''
    find = ("timeout -k 10 %d nice -n 15 ionice -c2 -n7 find $R -xdev %s\\( -name signoff.json -o -name '*.signoff.json' \\) "
            "-size -8M -print 2>/dev/null" % (SCAN_WALK_S if walk_s is None else walk_s, skip))
    return 'R=$(%s); { [ -n "$R" ] && %s; echo OT_WALK_RC=$?; cat; } | OT_SCAN_READ_S=%d python3 -c %s' % (distinct, find, SCAN_READ_S, shlex_quote(SCAN_PY))


def scan_host(h, known=()):
    cmd = scan_cmd()
    local = is_local_host(h)
    if local:
        cmd = ['bash', '-c', cmd]
    else:
        cmd = ['ssh', '-o', 'ConnectTimeout=10', '-o', 'BatchMode=yes', '-o', 'ControlPath=none', h, cmd]
    stdin = ''.join(p + '\n' for p in known)
    r = sh_ssh(cmd, SCAN_SSH_S, retry_timeout=False, input=stdin) if not local else sh(cmd, SCAN_SSH_S, input=stdin)
    if r.returncode != 0 and not r.stdout.strip():
        raise RuntimeError('%s: rc %d %s' % (h, r.returncode, r.stderr.strip()[-200:]))
    lines = r.stdout.strip().splitlines()
    if not lines: raise RuntimeError('%s: empty answer (rc %d) %s' % (h, r.returncode, r.stderr.strip()[-200:]))   # was IndexError
    recs = json.loads(lines[-1])
    if any(l in ('OT_WALK_RC=124', 'OT_WALK_RC=137', 'OT_READ_RC=124') for l in lines):   # a cut READ marks the host PARTIAL too
        PARTIAL.add(h)
    for x in recs: x['scan_host'] = h
    return recs


# COUNT-FRICTION-1 11-14 (OWNER: count a result without waiting for commit / tag / archive; COORD EXPERT-REVIEW-6 #5): sign-off paths of
# autopilot rows SIGNED-UNVERSIONED / WAIT-PARENT / TRIAL-SIGNED (state.json) and the rows of lanes/COUNT-DIRECT.tsv ('<host>\t<signoff.json path>')
# are read straight from their host (no walk: the paths only, parallel, short timeout) and judged by the same counts_signed (verdict SIGNED /
# R-MINIMAL gates).  A host that does not answer keeps its last read (direct_records.json).  The ingest still archives them for later.
DIRECT_STATUS = ('SIGNED-UNVERSIONED', 'WAIT-PARENT', 'TRIAL-SIGNED')
DIRECT_READ_S = 120


def direct_paths():
    out = {}
    try:
        jobs = json.loads((COORD_DIR / 'autopilot/state.json').read_text()).get('jobs') or {}
        for j in (jobs.values() if isinstance(jobs, dict) else jobs):
            if not isinstance(j, dict) or j.get('status') not in DIRECT_STATUS: continue
            c = j.get('chain') if isinstance(j.get('chain'), dict) else {}
            p = c.get('signoff') or j.get('signoff')
            if isinstance(p, str) and p.startswith('/') and j.get('host'):
                out.setdefault(j['host'], set()).add(p)
    except Exception:
        pass
    # FLOW-HEALTH-1 11-15 (FABLE-CENSUS-1815 class 10): a WAVE row that signed off (queue status SIGNED, q_signoff = the sign-off.json path on its
    # kit host) is read directly too.  Only autopilot/state.json jobs were: kv3_io_ft_v1 sat SIGNED in the wave from 10:53 and was never counted.
    try:
        for r in ((json.loads((COORD_DIR / 'autopilot/kit_wave_state.json').read_text()).get('items')) or {}).values():
            if not isinstance(r, dict): continue
            signed = r.get('q_status') == 'SIGNED' or r.get('status') in ('SIGNED', 'SIGNED-UNVERSIONED')
            p = r.get('q_signoff') or r.get('signoff')
            kit = str(r.get('kit') or '')
            h = kit.split(':', 1)[0] if ':' in kit else ''
            if signed and isinstance(p, str) and p.startswith('/') and h:
                out.setdefault(h, set()).add(p)
    except Exception:
        pass
    try:
        for l in (COORD_DIR / 'lanes/COUNT-DIRECT.tsv').read_text().splitlines():
            f = l.split('\t')
            if len(f) >= 2 and not l.startswith('#') and f[1].startswith('/'): out.setdefault(f[0], set()).add(f[1].strip())
    except OSError:
        pass
    # lanes/AUTO-RESIGN.tsv: die, name, host, dir (glob ok), ...: <dir>/signoff/signoff.json, else <dir>/signoff.json (glob expanded on the host)
    try:
        for l in (COORD_DIR / 'lanes/AUTO-RESIGN.tsv').read_text().splitlines():
            f = l.split('\t')
            if len(f) >= 4 and not l.startswith('#') and f[3].startswith('/') and f[2]:
                d = f[3].strip().rstrip('/')
                out.setdefault(f[2], set()).update([d + '/signoff/signoff.json', d + '/signoff.json'])
    except OSError:
        pass
    return {h: sorted(v) for h, v in out.items() if h in HOSTS or h.lower() == 'agidock'}   # AGIdock: archive-local read (read_archive_local), no ssh


def expand_globs(h, paths):
    """paths with a glob character are expanded on their host (one ssh); plain paths pass through; a missing file is just not read"""
    g = [p for p in paths if any(c in p for c in '*?[')]
    if not g: return paths
    script = "import glob,sys\nfor p in sys.stdin.read().split():\n    print(*glob.glob(p), sep='\\n')\n"
    cmd = ['python3', '-c', script]
    try:
        r = sh(['bash', '-c', 'python3 -c %s' % shlex_quote(script)] if h == 'local' else ['ssh', '-o', 'ConnectTimeout=8', '-o', 'BatchMode=yes', '-o', 'ControlPath=none', h, 'python3 -c %s' % shlex_quote(script)],
               60, input=''.join(p + '\n' for p in g))
        if r.returncode == 255 and 'resolve hostname' in r.stderr:
            r = sh(['bash', '-c', 'python3 -c %s' % shlex_quote(script)], 60, input=''.join(p + '\n' for p in g))
        ex = [x for x in r.stdout.split('\n') if x.startswith('/')]
    except Exception:
        ex = []
    return sorted(set([p for p in paths if p not in g] + ex))


DEDUP_FILE = pathlib.Path(os.environ.get('OT_COUNT_DEDUP') or COORD_DIR / 'autopilot' / 'dedup_members.tsv')


def dedup_rows(path=None):
    """autopilot/dedup_members.tsv (WAVE-FRICTION-1 friction 7): die, member type, owner type, owner job, credit id, identity.  -> [dict]"""
    out = []
    try:
        for l in pathlib.Path(path or DEDUP_FILE).read_text().splitlines():
            f = l.split('\t')
            if len(f) < 3 or not f[0] or f[0].startswith('#') or f[0] in ('die', 'time'): continue
            out.append(dict(die=f[0], member=f[1], owner=f[2], owner_job=f[3] if len(f) > 3 else '', credit_id=f[4] if len(f) > 4 else '',
                            identity=f[5] if len(f) > 5 else ''))
    except OSError:
        pass
    return out


def dedup_credit(die, st, tm, rows):
    """kit dedup (COORD 11-14): a member type whose kit has the owner's identity counts when the owner counts.  st {type: [refs]} (mutated), tm {type: module}
    of the plan.  The ref is the owner's, with 'via dedup <owner>' appended.  -> [member types credited].  An owner that is not counted credits nothing."""
    done = []
    for r in rows:
        m, o = r['member'], r['owner']
        if r['die'] != die or m in st or m not in tm or not st.get(o): continue
        st[m] = [x + ' via dedup %s (job %s, identity %s)' % (o, r['owner_job'], r['identity'][:12]) for x in st[o]]
        done.append(m)
    return done


def check_archive_listing(A, need, path):
    """ARCHIVE-LISTING 12-25: a listing that failed (AGIdock timeout: only agidock_error in it) is not an empty archive; it stops the reader"""
    if A.get('agidock_error') or A.get(need) is None:
        raise RuntimeError('ARCHIVE LISTING UNUSABLE %s: %s; an empty archive must not be read from it' % (path, A.get('agidock_error') or 'no ' + need))
    return A


def read_archive_local(paths):
    """COUNT-DIRECT host AGIdock: the record is read from the archive listing the archive host pushes every 15 min
    (agidock_archive_index.json, key agidock_signoffs: the signoff.json of every archive entry that has no routed database).
    The hub holds no archive key, so there is no ssh; a path the listing does not carry is simply not read."""
    f = CACHE.parent / 'agidock_archive_index.json'
    S = check_archive_listing(json.loads(f.read_text()), 'agidock_signoffs', f)['agidock_signoffs']
    out = []
    for p in sorted(paths):
        d = S.get(p)
        if not isinstance(d, dict) or not _PROV_NS['counts_signed'](d): continue
        fg = d.get('face_guard') if isinstance(d.get('face_guard'), dict) else {}
        out.append(dict(path=p, name=d.get('name'), top=fg.get('top'), generated=d.get('generated'), host='AGIdock', pins_path=None,
                        versioned=False, scan_host='AGIdock', direct=True, hard_ip=d.get('verdict') == 'HARD-IP'))
        if _mdrc_gate().mgd_needed(d): out[-1]['mgd_need'] = 'AGIdock'
        if d.get('signed_period_ps') is not None: out[-1]['signed_period_ps'] = d.get('signed_period_ps')
    return out


def read_direct(h, paths):
    if h.lower() == 'agidock': return read_archive_local(paths)
    cmd = ['ssh', '-o', 'ConnectTimeout=8', '-o', 'BatchMode=yes', '-o', 'ControlPath=none', h, scan_cmd(roots=' ')]
    if h == 'local': cmd = ['bash', '-c', scan_cmd(roots=' ')]
    paths = expand_globs(h, paths)
    r = sh(cmd, DIRECT_READ_S, input=''.join(p + '\n' for p in paths))
    if r.returncode == 255 and not r.stdout.strip() and 'resolve hostname' in r.stderr:   # the hub reading its own paths (it has no name for itself)
        r = sh(['bash', '-c', scan_cmd(roots=' ')], DIRECT_READ_S, input=''.join(p + '\n' for p in paths))
    lines = r.stdout.strip().splitlines()
    if not lines: raise RuntimeError('%s: empty answer (rc %d) %s' % (h, r.returncode, r.stderr.strip()[-200:]))   # was IndexError, a log line only
    recs = json.loads(lines[-1])
    for x in recs: x['scan_host'] = h; x['direct'] = True
    return recs


DIRECT_FAILED = {}    # host -> reason: a direct read that failed in this refresh (the last read is kept; the host is PARTIAL and the headline says so)


def direct_records(log=lambda *a: None):
    f = CACHE.parent / 'direct_records.json'
    try: last = json.loads(f.read_text())
    except Exception: last = {}
    want = direct_paths()
    out, new = [], {}
    with cf.ThreadPoolExecutor(max(1, len(want))) as ex:
        futs = {ex.submit(read_direct, h, ps): h for h, ps in want.items()}
        for fu, h in futs.items():
            try: rs = fu.result(timeout=DIRECT_READ_S + 30)
            except Exception as e:
                rs = last.get(h) or []; log('direct read %s failed (%s); last read kept (%d)' % (h, str(e)[:80], len(rs)))
                DIRECT_FAILED[h] = '%s %s' % (type(e).__name__, str(e)[:160])
            new[h] = rs; out += rs
    try:
        t = f.with_suffix('.tmp'); t.write_text(json.dumps(new)); os.replace(t, f)
    except OSError: pass
    return out


def known_paths(old, h):
    """record paths of host h in the last cache: its records, and the refs of a credit carried while the host was down"""
    ps = {r_['path'] for r_ in (old or {}).get('signed_records') or [] if r_.get('scan_host') == h and r_.get('path')}
    for ent in ((old or {}).get('plans') or {}).values():
        for a in ('signed_types', 'signed_cores', 'signed_designs'):
            for refs in (ent.get(a) or {}).values():
                for ref in refs:
                    rh, hp = _ref_host_path(ref)
                    if rh == h: ps.add(hp.split(':', 1)[1])
    return sorted(ps)


def shlex_quote(s):
    import shlex
    return shlex.quote(s)


def new_direct(recs, log=lambda *a: None, reader=None):
    """INGEST-FIX 11-17: ONE discovery of host-direct records for the counter and the signed-store ingest.  The ingest saw only the capped
    find walk and missed records the counter counts straight from their kit paths (kit_wave_state q_signoff, COUNT-DIRECT, AUTO-RESIGN,
    autopilot state): 5 QC R-MINIMAL records sat uncounted by the store for hours.  -> direct records whose (scan_host, path) is not in recs."""
    have = {(x.get('scan_host'), x.get('path')) for x in recs}
    seen, out = set(), []
    for x in (reader or direct_records)(log):
        k = (x.get('scan_host'), x.get('path'))
        if k in have or k in seen: continue
        seen.add(k); out.append(x)
    return out


def first_flow_tag_ts():
    """unix time of the oldest flow-* tag on origin, or None when no flow release exists yet (GRANDFATHER cutoff)."""
    if TAGS_FILE: return json.load(open(TAGS_FILE))['first_ts']
    sh(['git', '-C', str(REPO), 'fetch', '-q', '--tags', 'origin'], 180)
    r = sh(['git', '-C', str(REPO), 'for-each-ref', '--sort=creatordate', '--format=%(creatordate:unix)', 'refs/tags/flow-*'], 30)
    ts = [int(x) for x in r.stdout.split() if x.strip().isdigit()]
    return min(ts) if ts else None


_TAG_MEMO = {}


def tag_commit(tag):
    # COUNT-FRICTION-1 11-14: one git call per distinct tag, not per record (30,409 git subprocesses = 350 s of a count)
    if tag not in _TAG_MEMO: _TAG_MEMO[tag] = _tag_commit(tag)
    return _TAG_MEMO[tag]


def _tag_commit(tag):
    if TAGS_FILE: return (json.load(open(TAGS_FILE))['tags'].get(tag) or '')
    r = sh(['git', '-C', str(REPO), 'rev-parse', '-q', '--verify', 'refs/tags/%s^{commit}' % tag], 30)
    return r.stdout.strip() if r.returncode == 0 else ''


def check_resign_tag(r, tag_commit=tag_commit):
    """a RE-SIGN record counts only when its flow_tag is a flow release tag on origin whose commit is its src_commit
    (the re-sign tools ran at the released flow); otherwise it is unversioned with the reason."""
    if not r.get('resign'): return r
    full = tag_commit(r['flow_tag']) if FLOW_TAG_RE.match(r['flow_tag'] or '') else ''
    sc = str(r.get('src_commit') or '')
    if not full or len(sc) < 7 or not full.startswith(sc):
        r['resign_error'] = 're-sign flow_tag %s %s src_commit %s' % (r['flow_tag'], 'is at ' + full[:12] if full else 'not a flow tag on origin', sc[:12])
        r['versioned'] = False
    return r


def gen_ts(r):
    g = r.get('generated')
    if isinstance(g, (int, float)): return float(g)
    if isinstance(g, str):
        try:
            import datetime
            return datetime.datetime.fromisoformat(g.replace('Z', '+00:00')).timestamp()
        except Exception:
            return None
    return None


def is_legacy(r, cutoff):
    """GRANDFATHER: unversioned SIGNED record made before the first flow tag that names a src commit or run dir."""
    if r.get('versioned') or r.get('resign_error'): return False
    names = bool(r.get('src_commit') or r.get('source_commit') or r.get('path'))
    if not names: return False
    if cutoff is None: return True
    t = gen_ts(r)
    return t is not None and t < cutoff


_PROV_NS = {'os': os}
exec(PROV_PY, _PROV_NS)


def main_records(tree):
    out = []
    for p in tree.rglob('*signoff.json'):
        try: d = json.loads(p.read_text())
        except Exception: continue
        if isinstance(d, dict) and _PROV_NS['counts_signed'](d):
            fg = d.get('face_guard') or {}
            r = dict(path='origin/main:' + str(p.relative_to(tree)), name=d.get('name'), top=fg.get('top') if isinstance(fg, dict) else None,
                     generated=d.get('generated'), host=d.get('host'), scan_host='origin/main',
                     pins_path=fg.get('pins') if isinstance(fg, dict) else None)
            r.update(_PROV_NS['prov'](str(p), d, lambda f: json.loads(pathlib.Path(f).read_text())))
            if r.get('prov_file', '').startswith(str(tree)):
                r['prov_file'] = 'origin/main:' + str(pathlib.Path(r['prov_file']).relative_to(tree))
            r['versioned'] = bool(r.get('src_commit') and r.get('flow_tag'))
            if d.get('signed_period_ps') is not None: r['signed_period_ps'] = d.get('signed_period_ps')
            # FLOW-12 10-30: the view's own pins.json + config.mk beside its signoff.json (S81 cores/views/<m>/) on main
            mp = main_view_pins(p.parent)
            if mp: MAIN_PINS[r['path']] = mp
            out.append(r)
    return out


MAIN_PINS = {}   # origin/main record path -> {rows, outline_nm, read} (filled by main_records of this refresh)


def main_view_pins(d):
    try:
        doc = json.loads((d / 'pins.json').read_text())
    except Exception:
        return None
    ol = None
    try:
        for ln in (d / 'config.mk').read_text(errors='replace').splitlines():
            m = re.match(r'\s*(?:export\s+)?DIE_AREA\s*[:?]?=\s*(.*)$', ln)
            if m:
                da = [float(x) for x in m.group(1).split()]
                if len(da) == 4: ol = (_nm(da[2] - da[0]), _nm(da[3] - da[1]))
    except Exception:
        pass
    out = dict(rows=canon_pin_rows(doc), outline_nm=ol, read='origin/main:' + str(d / 'pins.json'))
    # FLOW-13: the view's signed LEF beside pins.json (its pin shapes, for pin_compare)
    lefs = sorted(d.glob('*.lef'))
    if len(lefs) == 1:
        try:
            sh_ = lef_pin_shapes(lefs[0].read_text(errors='replace'))
            if sh_: out['shapes'] = sh_
        except Exception:
            pass
    return out


_KEYS_MEMO = {}


def rec_keys(r):
    # COUNT-FRICTION-1 11-14: 8 M calls per count; the key set depends on (top, name) only
    k = (r.get('top'), r.get('name'))
    if k not in _KEYS_MEMO: _KEYS_MEMO[k] = frozenset(_rec_keys(r))
    return _KEYS_MEMO[k]


def _rec_keys(r):
    # the rule lives in record_keys.py (shared with autopilot/ownership.py, autopilot/auto_resign.py, die_plan/core_shape.py)
    return record_keys.rec_keys(r.get('top'), r.get('name'))


# COUNT PER DESIGN (OWNER 12.22 (3) 2026-10-30 18:44, lane COUNT-REP-1): a hard core counts per DESIGN, not per module
# name and not per instance.  Design = (module, outline, pin table without strap_* pins).  Every plan instance of a
# design -- other partitions / types, another orientation (R0/MX/MY/R180 placement of the same view) or other declared
# parent_id_straps values (owner 10-25 option B: ID straps tied at the parent) -- is an identical COPY and is credited
# when its design is signed off (owner 10-25 template-replica rule; copies keep the automated GEOM checks + 1-in-10
# visual sample, see replica_sample()).  NO FALSE CREDIT: a module whose plan entries use two or more different pin
# tables / outlines is two or more designs; a SIGNED record of that module credits only the design whose pin table
# its own face_guard pins file matches (same pin names, same layer, |dx|,|dy| <= PIN_TOL_NM) and whose outline its
# kit DIE_AREA matches; a record whose pins cannot be read or match no design credits none of them
# (design_unmatched).  Different module names are never merged here: the plan carries no netlist identity.
PIN_TOL_NM = 200


def _nm(v):
    return int(round(float(v) * 1000))


def canon_pin_rows(doc):
    """{pin name: (layer, x_nm, y_nm)} of a pins file in any of its forms (list of {name|bus,bit, layer, x, y} or
    {"pins": [...]}); strap_* pins are left out (declared ID ties, owner 10-25 option B)."""
    rows = doc if isinstance(doc, list) else (doc.get('pins', []) if isinstance(doc, dict) else [])
    out = {}
    for q in rows:
        if not isinstance(q, dict): continue
        n = q.get('name')
        if n is None and q.get('bus') is not None:
            n = '%s[%s]' % (q['bus'], q['bit']) if q.get('bit') is not None else q['bus']
        if n is None or 'strap_' in str(n): continue
        try: out[str(n)] = (q.get('layer'), _nm(q['x']), _nm(q['y']))
        except Exception: out[str(n)] = (q.get('layer'), None, None)
    return out


def pins_sha(rows):
    import hashlib
    return hashlib.sha256(json.dumps(sorted([k] + list(v) for k, v in rows.items())).encode()).hexdigest()[:16]


def pins_close(a, b, tol=PIN_TOL_NM):
    """same pin names, same layer per pin, every pin within tol nm in x and y"""
    if not a or set(a) != set(b): return False
    for n, (la, xa, ya) in a.items():
        lb, xb, yb = b[n]
        if la != lb or None in (xa, ya, xb, yb) or abs(xa - xb) > tol or abs(ya - yb) > tol: return False
    return True


# FLOW-13 10-30 (COORD 22:5x): automatic pin compare, no person judges a difference.  Both sides are reduced to the same
# reference: pin-shape centre in core (LEF-origin) coordinates on the same layer.  A plan pin table names its source
# LEF and pick rule ('lef' + 'source': core_pins_gen.py / CORE-KS = centre of the pin's LARGEST non-M1 rect); a signed
# view keeps its own rects (e.g. only the edge port of a 2-port plan pin: S81 dsfd_node fi[0]/fo[0], plan centre of
# the 2.1-um stub y 1.0765 vs view edge port y 0.042, same M5 track).  Per pin:
#   match      same layer, centres within PIN_TOL_NM;
#   convention same layer, one side's centre lies inside one of the OTHER side's shapes of that pin on that layer
#              (exact track; GRID_NM rounding only) = the same pin under a different centre/edge convention;
#   moved      anything else (other layer, other track / position);
#   extra / missing  record-only / plan-only pin names.
# A record credits a design iff it has no moved, extra or missing pin (match + convention only).
GRID_NM = 1


def lef_pin_shapes(txt, mod=None):
    """{pin: [(layer, x0, y0, x1, y1) nm]} of every signal pin RECT in a LEF (MACRO mod, else the first MACRO)."""
    out, inm, cur, layer = {}, False, None, None
    for ln in txt.splitlines():
        t = ln.split()
        if not t: continue
        if not inm:
            inm = t[0] == 'MACRO' and len(t) > 1 and (mod is None or t[1] == mod)
            continue
        if cur is None:
            if t[0] == 'PIN' and len(t) > 1: cur, layer, rs, use = t[1], None, [], 'SIGNAL'
            elif t[0] == 'END' and len(t) > 1 and t[1] not in ('PROPERTYDEFINITIONS', 'OBS'):
                if mod is None or t[1] == mod: break
            continue
        if t[0] == 'END' and len(t) > 1 and t[1] == cur:
            if use not in ('POWER', 'GROUND') and 'strap_' not in cur: out[cur] = rs
            cur = None
        elif t[0] == 'USE' and len(t) > 1: use = t[1].rstrip(';')
        elif t[0] == 'LAYER' and len(t) > 1: layer = t[1]
        elif t[0] == 'RECT' and len(t) >= 5:
            try: rs.append((layer,) + tuple(_nm(x) for x in t[1:5]))
            except ValueError: pass
    return out


def _inside(pt, shapes, layer):
    x, y = pt
    return any(r[0] == layer and r[1] - GRID_NM <= x <= r[3] + GRID_NM and r[2] - GRID_NM <= y <= r[4] + GRID_NM for r in shapes or ())


def pin_compare(a, b, a_shapes=None, b_shapes=None, tol=PIN_TOL_NM):
    """record rows a vs plan rows b ({pin: (layer, x_nm, y_nm)}), optional shapes {pin: [(layer, x0, y0, x1, y1)]} per
    side -> {match, convention, moved, extra, missing: sorted pin names}"""
    a, b = a or {}, b or {}
    res = dict(match=[], convention=[], moved=[], extra=sorted(set(a) - set(b)), missing=sorted(set(b) - set(a)))
    for n in sorted(set(a) & set(b)):
        (la, xa, ya), (lb, xb, yb) = a[n], b[n]
        if la != lb or None in (xa, ya, xb, yb): res['moved'].append(n); continue
        if abs(xa - xb) <= tol and abs(ya - yb) <= tol: res['match'].append(n); continue
        if _inside((xa, ya), (b_shapes or {}).get(n), lb) or _inside((xb, yb), (a_shapes or {}).get(n), la):
            res['convention'].append(n)
        else:
            res['moved'].append(n)
    return res


def accept_die_owned_ft(cmp_, design):
    """move record-only pins the plan design declares die-owned feedthrough (core_die_owned_ft.v1) from 'extra' to
    'die_owned_ft' (accepted, not a miss)"""
    ftn = set((design or {}).get('die_owned_ft') or ())
    if ftn and cmp_['extra']:
        cmp_ = dict(cmp_, extra=[n for n in cmp_['extra'] if n not in ftn],
                    die_owned_ft=[n for n in cmp_['extra'] if n in ftn])
    # FLOW-15 10-31: pins the plan pin table itself declares excluded (excluded_clock / excluded_pg: the clock pin is
    # placed by the clock plan, PG by the PDN) are accepted record extras, not misses (HEAD lep_pair clk)
    exn = set((design or {}).get('plan_excluded') or ())
    if exn and cmp_['extra']:
        cmp_ = dict(cmp_, extra=[n for n in cmp_['extra'] if n not in exn],
                    plan_excluded=[n for n in cmp_['extra'] if n in exn])
    return cmp_


# APPROVED PIN EVENTS (SIGNOFF-SPRINT-21 11-02, COORD 18:2x "count NNfu"): a root-approved per-module pin event that is
# not yet in the plan-of-record pin table.  A record pin listed here that sits exactly at the event location (layer +
# centre within PIN_TOL_NM) is moved from 'moved' to 'pin_event' (accepted); any other moved pin still misses.
# {module: {pin: (layer, x_nm, y_nm, why)}}.  Remove an entry once the plan of record carries the event.
APPROVED_PIN_EVENTS = {
    m: {'clk[0]': ('M5', 21612, 38892, 'QBS centre-M5 clock event (Codex root-approved 30428e20f; COORD 11-02 18:2x)')}
    for m in ('dsfd_node_LLfu', 'dsfd_node_LLfd')}   # NNfu retired SS22 11-02: plan event merged (main 60905360932)
# HBM centre clock entry (SIGNOFF-SPRINT-22 ASK 11-03 00:01, COORD YES 00:1x: plan-defined centre clock entry = approved
# form, METHODOLOGY 12.8); DIE-HBM-59 lands the event in the HBM POR, then remove this entry.
APPROVED_PIN_EVENTS['ot_hbm_idx_qctl_static'] = {
    'clk_program': ('M5', 99384, 64800, 'HBM centre clock entry (COORD 11-03 00:1x)'),
    'clk_program_mem': ('M5', 99480, 64800, 'HBM centre clock entry (COORD 11-03 00:1x)')}
# DIE-HBM-93 11-08 (COORD 19:0x, fix a counter issue): gen_core_kit_hbm class M5-EW-PIN (DIE-HBM-62/FLOW, DRT-0422/0074 no
# access point) puts this M5 plan point, 3.26 um inside the E face, on the E face at the same y; the plan table keeps the
# point.  Exact location only.  Remove once the HBM POR pin table carries the face position.
APPROVED_PIN_EVENTS['hnx_vms_bank_q0_faces__vecd4ae'] = {
    'rst_n': ('M5', 269976, 313181, 'gen_core_kit_hbm M5-EW-PIN face projection, plan point (266.712, 313.181)')}


def accept_pin_events(cmp_, design, got_rows, events=None):
    ev = (APPROVED_PIN_EVENTS if events is None else events).get((design or {}).get('module')) or {}
    if not (ev and cmp_.get('moved')): return cmp_
    ok = []
    for n in cmp_['moved']:
        e, g = ev.get(n), (got_rows or {}).get(n)
        if e and g and g[0] == e[0] and None not in g[1:3] and abs(g[1] - e[1]) <= PIN_TOL_NM and abs(g[2] - e[2]) <= PIN_TOL_NM:
            ok.append(n)
    if not ok: return cmp_
    return dict(cmp_, moved=[n for n in cmp_['moved'] if n not in ok], pin_event=ok)


def pins_equiv(cmp_):
    return bool(cmp_['match'] or cmp_['convention']) and not (cmp_['moved'] or cmp_['extra'] or cmp_['missing'])


_LEF_SHAPES = {}


def repo_lef_shapes(path, module=None):
    """pin shapes of a LEF named by a plan pin table ('lef'), read from origin/main (.zst decompressed); None if absent"""
    k = (path, module)
    if k not in _LEF_SHAPES:
        v = None
        try:
            r = subprocess.run(['git', '-C', str(REPO), 'show', 'origin/main:' + path], capture_output=True, timeout=120)
            raw = r.stdout if r.returncode == 0 else None
            if raw and path.endswith('.zst'):
                raw = subprocess.run(['zstd', '-dc'], input=raw, capture_output=True, timeout=120).stdout
            if raw: v = lef_pin_shapes(raw.decode(errors='replace'), module) or None
        except Exception:
            v = None
        _LEF_SHAPES[k] = v
    return _LEF_SHAPES[k]


COMMITTED_POR_RE = re.compile(r'_por_[0-9a-f]{12}\.json(\.gz)?$|_launch_[0-9a-f]{12}\.json(\.gz)?$')   # the PLAN-PIN artefact names (#88)


class UnreadablePinsError(RuntimeError):
    """a design id that depends on a pins table was asked for while that table is not readable"""


def plan_designs(P, plan_dir, read=None, strict=False):
    """-> (designs {design id: {module, outline_um, pins_sha, pins_files, entries, instances, types, orients,
    strap_variants}}, rows {design id: canonical pin rows}).  design id = module when the module has one design,
    else module#<outline>/<pins sha>."""
    def _read(f):
        # FLOW-12 10-30: a plan built in a lane tree names core_pins/<x>.json that is not on main (HEAD l46a, ASK (b));
        # fall back to the die's checked-in pins of the same name, <die dir>/cores/<x>.json (HEAD l46a elemA/elemB/
        # lep_pair checked byte/pin-identical to the lane tree's core_pins 10-30 21:5x)
        q = pathlib.Path(plan_dir) / f
        if not q.exists() and (pathlib.Path(plan_dir) / 'cores' / pathlib.Path(f).name).exists():
            q = pathlib.Path(plan_dir) / 'cores' / pathlib.Path(f).name
        b = q.read_bytes()
        raws[f] = hashlib.sha256(b).hexdigest()[:12]
        return json.loads(b)
    raws = {}   # COUNT-ARCHIVE-2 11-09 (DIE-HBM-97 12:00): pins file -> sha256[:12] of its bytes = the kit wave's module__v<sha12> key
    read = read or _read
    T = P.get('partition_types') or {}
    tcount = {}
    for p in P.get('partitions') or []:
        tcount[p.get('type')] = tcount.get(p.get('type'), 0) + 1
    cache, groups, rows, lefs, excl = {}, {}, {}, {}, {}
    for tk, v in T.items():
        for h in v.get('hard_cores') or []:
            m = h.get('module')
            if not m or is_mem_macro(h): continue
            pf = h.get('pins_file')
            if pf not in cache:
                try: doc = read(pf) if pf else None
                except Exception: doc = None
                r = canon_pin_rows(doc) if doc is not None else None
                cache[pf] = (pins_sha(r), r) if r else ('file:%s' % pf, None)
                # FLOW-13: the table's source LEF (pick-rule reference for pin_compare)
                lefs[pf] = doc.get('lef') if isinstance(doc, dict) and isinstance(doc.get('lef'), str) else None
                excl[pf] = sorted({str(n) for k in ('excluded_clock', 'excluded_pg') for n in
                                   ((doc.get(k) or []) if isinstance(doc, dict) and isinstance(doc.get(k), list) else [])})
            ps, r = cache[pf]
            ol = tuple(_nm(x) for x in (h.get('outline_um') or []))
            g = groups.setdefault((m, ol, ps), dict(module=m, outline_um=[x / 1000 for x in ol], pins_sha=ps, pins_files=[],
                                                    entries=0, instances=0, types=[], orients=[], strap_variants=[]))
            rows[(m, ol, ps)] = r
            g['entries'] += 1; g['instances'] += tcount.get(tk, 0)
            if lefs.get(pf) and not g.get('pins_lef'): g['pins_lef'] = lefs[pf]
            if excl.get(pf): g['plan_excluded'] = sorted(set(g.get('plan_excluded', [])) | set(excl[pf]))
            for k, x in (('pins_files', pf), ('types', tk), ('orients', h.get('orient') or 'R0'),
                         ('strap_variants', json.dumps(h.get('parent_id_straps'), sort_keys=True) if h.get('parent_id_straps') else None)):
                if x is not None and x not in g[k]: g[k].append(x)
    # FLOW-14 10-31: declared die-owned feedthrough ports (opentallas.core_die_owned_ft.v1 sidecars anywhere below the
    # plan dir, e.g. cores/ or cores/su/signed/: the die routes them through the core, e.g. HBM ring_ag mp_isl*) are accepted record extras of the design
    # whose pins file the sidecar names (plan_core_pins), or of every design of its module when it names none
    ft = []
    for f in sorted(pathlib.Path(plan_dir).rglob('*die_owned_ft*.json')):
        try: doc = json.loads(f.read_text())
        except Exception: continue
        if isinstance(doc, dict) and doc.get('schema') == 'opentallas.core_die_owned_ft.v1' and doc.get('module'):
            ft.append((doc['module'], pathlib.Path(doc.get('plan_core_pins') or '').name,
                       sorted(str(q.get('name')) for q in doc.get('die_owned_ft_pins') or [] if q.get('name')), f.name))
    for (m, _, _), g in groups.items():
        for fm, fp, names, fn in ft:
            if fm == m and names and (not fp or fp in {pathlib.Path(x).name for x in g['pins_files']}):
                g['die_owned_ft'] = sorted(set(g.get('die_owned_ft', [])) | set(names))
                g.setdefault('die_owned_ft_files', []).append(fn)
    nmod = {}
    for (m, _, _) in groups: nmod[m] = nmod.get(m, 0) + 1
    D, R = {}, {}
    for (m, ol, ps), g in groups.items():
        if strict and ps.startswith('file:') and nmod[m] > 1:
            # COUNT-AUDIT-P0 12-17: an unreadable pins file used to rename the design to file-<12 hex of its NAME>, so the
            # signed records of the 16-hex id no longer matched and 4 S81 cores silently left routed / signed (412 -> 407).
            # strict (a plan committed as a *_por_<sha12>.json.gz artefact, whose pins tables MUST be committed beside it): when the
            # id would depend on that file, the plan cannot be counted -- fail loudly, naming the files.  Not strict for HBM, whose
            # pins tables are gone from every host by design and whose file-<name> ids are pinned by test_release_tree_designs.
            raise UnreadablePinsError(
                'plan_designs: %s has %d designs distinguished by their pins tables and %s cannot be read, so the design id would '
                'fall back to file-<name hash> and orphan its signed records; commit the pins file(s) next to the plan' %
                (m, nmod[m], sorted(g['pins_files'])))
        tag = ps if not ps.startswith('file:') else 'file-' + pins_sha({ps: ()})[:12]   # unreadable pins file: its name decides
        did = m if nmod[m] == 1 else '%s#%gx%g/%s' % (m, ol[0] / 1000 if ol else 0, ol[1] / 1000 if len(ol) > 1 else 0, tag)
        assert did not in D, did
        g['strap_variants'] = len(g['strap_variants'])
        wk = sorted({'%s__v%s' % (m, raws[f]) for f in g['pins_files'] if f in raws})
        if wk: g['wave_keys'] = wk   # kit-wave item names of this design (failure_breakdown matches rows on them)
        D[did] = g; R[did] = rows[(m, ol, ps)]
    return D, R


REC_PINS_PY = r"""
import glob, json, os, re, sys
out = {}
# FLOW-14 10-31 (SIGNOFF-SPRINT-10 HBM ring_ag): the pins a record signed are the ROUTED DB's pins, not the kit INPUT
# pins.json (what the flow was asked to place).  Order: (0) routed DEF = PROVENANCE.json routed_db (re-sign record) with
# .def beside the .odb, else the one <kit>/run/results/*/*/base/6_final.def of the record's kit; (1) the face_guard kit
# pins.json; (2) <kit>/pins.json; (3) the signed abstract LEF beside the record.  'read' names the file, 'source' the kind.
_OR = {'N': lambda x, y: (x, y), 'S': lambda x, y: (-x, -y), 'E': lambda x, y: (-y, x), 'W': lambda x, y: (y, -x),
       'FN': lambda x, y: (-x, y), 'FS': lambda x, y: (x, -y), 'FE': lambda x, y: (y, x), 'FW': lambda x, y: (-y, -x)}
def reloc(x, f):
    # DIE-KV-64 11-03 (PRUNE-1103D): a moved run tree keeps PROVENANCE absolute paths of its old home; when that path is
    # gone, take the same suffix below the nearest ancestor (<=4 up) of file f whose name appears in it, if it exists there
    if os.path.exists(x): return x
    q = os.path.dirname(f)
    for _ in range(4):
        n = '/' + os.path.basename(q) + '/'
        i = x.rfind(n)
        if i >= 0 and os.path.exists(q + x[i + len(n) - 1:]): return q + x[i + len(n) - 1:]
        q = os.path.dirname(q)
    return x
def _routed_def(key, sp):
    rd = os.path.dirname(sp)
    for pv in (os.path.join(rd, 'PROVENANCE.json'), os.path.join(os.path.dirname(rd), 'PROVENANCE.json')):
        try: db = json.load(open(pv)).get('routed_db')
        except Exception: continue
        if isinstance(db, str):
            c = os.path.splitext(reloc(db, pv))[0] + '.def'
            if os.path.isfile(c): return c
    for kit in (os.path.dirname(rd), os.path.dirname(key)):
        c = glob.glob(os.path.join(kit, 'run', 'results', '*', '*', 'base', '6_final.def'))
        if len(c) == 1: return c[0]
    return None
def _read_def(path):
    # PINS section of a DEF: signal pins -> (name, layer, centre um) of the first PORT shape + every shape (nm)
    u, da, pins, shapes, cur, inp = 1000.0, None, [], {}, None, False
    def flush():
        if cur and cur['use'] not in ('POWER', 'GROUND') and cur['rects'] and cur['pl']:
            px, py, o = cur['pl']; f = _OR.get(o, _OR['N']); rs = []
            for (L, x0, y0, x1, y1) in cur['rects']:
                ax, ay = f(x0, y0); bx, by = f(x1, y1)
                rs.append((L, px + min(ax, bx), py + min(ay, by), px + max(ax, bx), py + max(ay, by)))
            L, x0, y0, x1, y1 = rs[0]
            pins.append(dict(name=cur['name'], layer=L, x=round((x0 + x1) / 2 / u, 4), y=round((y0 + y1) / 2 / u, 4)))
            shapes[cur['name']] = [[r[0]] + [int(round(v * 1000.0 / u)) for v in r[1:]] for r in rs]
    import mmap
    with open(path, 'rb') as fb:   # header lines, then jump past COMPONENTS to the PINS section (mmap find, no full parse)
        mm = mmap.mmap(fb.fileno(), 0, access=mmap.ACCESS_READ)
        try:
            i = mm.find(b'\nPINS ')
            if i < 0: return [], None, {}
            j = mm.find(b'\nEND PINS', i)
            head = mm[:min(i, 1 << 20)].decode(errors='replace').splitlines()
            body = mm[i + 1:(j if j > 0 else len(mm))].decode(errors='replace').splitlines()
        finally: mm.close()
    for ln in head:
        if ln.startswith('UNITS DISTANCE MICRONS'): u = float(ln.split()[3])
        elif ln.startswith('DIEAREA'):
            v = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', ln)]
            if len(v) >= 4: da = [v[0] / u, v[1] / u, v[2] / u, v[3] / u]
    if True:
        for ln in body:
            if not inp:
                inp = ln.startswith('PINS ')
                continue
            if ln.startswith('END PINS'): break
            m = re.match(r'\s*-\s+(\S+)\s', ln)
            if m:
                flush(); cur = dict(name=m.group(1).replace('\\', ''), use='SIGNAL', rects=[], pl=None, layer=None)
            if cur is None: continue
            m = re.search(r'\+\s*USE\s+(\w+)', ln)
            if m: cur['use'] = m.group(1)
            for m in re.finditer(r'\+\s*LAYER\s+(\S+)(?:\s+MASK\s+\d+)?(?:\s+SPACING\s+\d+|\s+DESIGNRULEWIDTH\s+\d+)?\s*\(\s*(-?\d+)\s+(-?\d+)\s*\)\s*\(\s*(-?\d+)\s+(-?\d+)\s*\)', ln):
                if cur['pl'] is None or not cur['rects']:
                    cur['rects'].append((m.group(1),) + tuple(int(m.group(i)) for i in range(2, 6)))
            m = re.search(r'\+\s*(?:FIXED|PLACED|COVER)\s*\(\s*(-?\d+)\s+(-?\d+)\s*\)\s*(\w+)', ln)
            if m and cur['pl'] is None: cur['pl'] = (int(m.group(1)), int(m.group(2)), m.group(3))
        flush()
    return pins, da, shapes
for key, sp in json.loads(sys.stdin.read()):
    rdef = _routed_def(key, sp)
    if rdef:
        try:
            pins, da, shapes = _read_def(rdef)
            if pins:
                out[key] = dict(doc=pins, die_area=da, read=rdef, source='routed_def', shapes=shapes); continue
        except Exception: pass
    # face_guard pins file; when it is gone, the kit's own pins.json beside <kit>/signoff/signoff.json
    p, d = None, None
    for c in (key, os.path.join(os.path.dirname(os.path.dirname(sp)), 'pins.json')):
        try:
            if os.path.getsize(c) > 32 << 20: continue
            d = json.load(open(c)); p = c; break
        except Exception: continue
    if p is None:
        # FLOW-12 10-30: the kit's pins file is gone (retired host / pruned run) -> the signed abstract beside the
        # record: <record dir>/*.lef, pin = first RECT centre of its first PORT, outline = SIZE
        rd = os.path.dirname(sp)
        lefs = []
        for sub in ('', 'views/' + os.path.basename(rd)):   # <record dir>/*.lef, else <record dir>/views/<record dir name>/*.lef
            try: lefs = sorted(os.path.join(sub, f) for f in os.listdir(os.path.join(rd, sub)) if f.endswith('.lef'))
            except Exception: lefs = []
            if lefs: break
        if len(lefs) != 1: continue
        p = os.path.join(rd, lefs[0])
        try: txt = open(p, errors='replace').read()
        except Exception: continue
        pins, da, shapes = [], None, {}
        m = re.search(r'\bSIZE\s+([\d.]+)\s+BY\s+([\d.]+)', txt)
        if m: da = [0.0, 0.0, float(m.group(1)), float(m.group(2))]
        for pm in re.finditer(r'\n[ \t]*PIN[ \t]+(\S+)', txt):
            em = re.compile(r'\n[ \t]*END[ \t]+' + re.escape(pm.group(1)) + r'[ \t]*\n').search(txt, pm.end())
            if not em: continue
            body = txt[pm.end():em.start()]
            if re.search(r'\bUSE\s+(POWER|GROUND)\b', body): continue
            lm = re.search(r'\bLAYER\s+(\S+)\s*;\s*RECT\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)', body)
            if not lm: continue
            x0, y0, x1, y1 = (float(lm.group(i)) for i in range(2, 6))
            pins.append(dict(name=pm.group(1), layer=lm.group(1), x=round((x0 + x1) / 2, 4), y=round((y0 + y1) / 2, 4)))
            # FLOW-13: every RECT of the pin (pin_compare convention class)
            cl, rs = None, []
            for t in re.finditer(r'\bLAYER\s+(\S+)\s*;|\bRECT\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)', body):
                if t.group(1): cl = t.group(1)
                else: rs.append([cl] + [int(round(float(t.group(i)) * 1000)) for i in range(2, 6)])
            shapes[pm.group(1)] = rs
        out[key] = dict(doc=pins, die_area=da, read=p, source='signed_lef', shapes=shapes)
        continue
    da = None
    try:
        for ln in open(os.path.join(os.path.dirname(p), 'config.mk'), errors='replace'):
            m = re.match(r'\s*(?:export\s+)?DIE_AREA\s*[:?]?=\s*(.*)$', ln)
            if m: da = [float(x) for x in m.group(1).split()]
    except Exception: pass
    out[key] = dict(doc=d, die_area=da, read=p, source='kit_pins_json')
print(json.dumps(out))
"""


def fetch_rec_pins(recs, log=lambda *a: None, _direct=False):
    """{(scan_host, pins_path): {rows, outline_nm | None, read}} for the records' face_guard pins files (kit pins.json +
    kit config.mk DIE_AREA; <kit>/pins.json beside <kit>/signoff/ when the face_guard file is gone).  origin/main records name fleet paths of unknown host: not fetched (unmatched)."""
    # FLOW-12 10-30 (credit on pins for every module): an origin/main record uses its view's pins.json on main when it
    # has one; any other record's pins path is asked of its own host first, then of every fleet host (origin/main records
    # name fleet kit paths of unknown host; a kit pins file may sit on another host than the record that names it)
    by = {}; want = []
    out = {}
    if SIGNED_SOURCE == 'store' and not _direct:
        for r_ in recs:
            k = (r_.get('scan_host'), r_.get('pins_path'))
            if r_.get('scan_host') == 'origin/main' and r_.get('path') in MAIN_PINS: out[('origin/main', r_.get('pins_path'))] = MAIN_PINS[r_['path']]
            elif k in STORE_PINS: out[k] = STORE_PINS[k]
        # COUNT-FRICTION-1 11-14: a DIRECT-READ record (COUNT-DIRECT / AUTO-RESIGN / job row) is not in the store, so its pins file is read from its host
        # (same reader; plain ssh, short timeout); without it a core counted as a module but never as a design ('pins not readable')
        dr = [r_ for r_ in recs if r_.get('direct') and r_.get('pins_path') and (r_.get('scan_host'), r_.get('pins_path')) not in out]
        if dr:
            out.update(fetch_rec_pins(dr, log, _direct=True))
        return out
    for r_ in recs:
        if r_.get('scan_host') == 'origin/main' and r_.get('path') in MAIN_PINS:
            out[('origin/main', r_.get('pins_path'))] = MAIN_PINS[r_['path']]; continue
        if r_.get('pins_path'):
            want.append((r_.get('scan_host'), r_['pins_path']))
            for h in ([r_.get('scan_host')] if _direct else HOSTS):
                by.setdefault(h, set()).add((r_['pins_path'], r_['path'] if h == r_.get('scan_host') else r_['pins_path']))
    found = {}
    for h, ps in by.items():
        cmd = ['python3', '-c', REC_PINS_PY] if h == 'local' else \
            ['ssh', '-o', 'ConnectTimeout=10', '-o', 'BatchMode=yes', '-o', 'ControlPath=none', h, 'python3 -c %s' % shlex_quote(REC_PINS_PY)]
        try:
            r = (sh(cmd, 90 if _direct else 300, input=json.dumps(sorted(ps))) if (h == 'local' or _direct) else
                 sh_ssh(cmd, 300, input=json.dumps(sorted(ps))))
            if _direct and r.returncode == 255 and 'resolve hostname' in r.stderr:   # the hub reading its own paths
                r = sh(['python3', '-c', REC_PINS_PY], 90, input=json.dumps(sorted(ps)))
            if not r.stdout.strip(): raise RuntimeError('rc %d %s' % (r.returncode, r.stderr.strip()[-200:]))
            got = json.loads(r.stdout.strip().splitlines()[-1])
        except Exception as e:
            if not _direct: UNREACHABLE.add(h)
            log('design pins fetch %s: %s' % (h, e)); continue
        for p, x in got.items():
            da = x.get('die_area')
            ol = (_nm(da[2] - da[0]), _nm(da[3] - da[1])) if da and len(da) == 4 else None
            found[(h, p)] = dict(rows=canon_pin_rows(x.get('doc')), outline_nm=ol, read='%s:%s' % (h, x.get('read')),
                                 source=x.get('source'))
            if x.get('shapes'): found[(h, p)]['shapes'] = {k: [tuple(r) for r in v] for k, v in x['shapes'].items()}
    for sh_, p in want:
        for h in ([sh_] if sh_ in HOSTS else []) + [h for h in HOSTS if h != sh_]:
            if (h, p) in found:
                out[(sh_, p)] = found[(h, p)]; break
    return out


def _plan_shapes_default(designs, did):
    g = designs.get(did) or {}
    return repo_lef_shapes(g['pins_lef'], g.get('module')) if g.get('pins_lef') else None


def design_pin_cmp(got, did, designs, rows, plan_shapes=None):
    """pin_compare of a record (got) against plan design did, with the plan table's source-LEF shapes and the record's
    own shapes (signed LEF) when known"""
    ps = (plan_shapes or (lambda d: _plan_shapes_default(designs, d)))(did)
    return accept_pin_events(accept_die_owned_ft(pin_compare(got['rows'], rows.get(did), got.get('shapes'), ps), designs.get(did)),
                             designs.get(did), got['rows'])


def _cmp_text(c, a=None, b=None):
    parts = []
    for k in ('moved', 'extra', 'missing', 'convention'):
        if c[k]:
            e = c[k][0]
            ex = ' e.g. %s %s vs plan %s' % (e, a.get(e) if a else '', b.get(e) if b else '') if k in ('moved', 'convention') else ' e.g. %s' % e
            parts.append('%s %d%s' % ({'moved': 'moved pin', 'extra': 'extra pin (record only)', 'missing': 'missing pin (plan only)',
                                         'convention': 'same pin, other convention'}[k], len(c[k]), ex))
    return '; '.join(parts) or 'match'


def miss_why(got, ds, designs, rows, plan_shapes=None):
    """why a record credits no plan design: record pins not readable / plan design has no pin table / outline differs /
    per-pin classes (moved / extra / missing; convention-only differences are not a miss) -- against each plan design"""
    if not got: return 'pins not readable'
    if not ds: return 'module has no plan design'
    out = []
    for did in ds:
        b = rows.get(did)
        if not b: out.append('plan design %s has no pin table on main' % did); continue
        ol = tuple(_nm(x) for x in designs[did]['outline_um'])
        if got['outline_nm'] is not None and tuple(got['outline_nm']) != ol:
            out.append('outline %s nm vs plan %s nm' % (tuple(got['outline_nm']), ol)); continue
        c = design_pin_cmp(got, did, designs, rows, plan_shapes)
        n = len(c['match']) + len(c['convention']) + len(c['moved'])
        out.append('%d/%d pins: %s' % (len(c['moved']) + len(c['extra']) + len(c['missing']), n + len(c['extra']), _cmp_text(c, got['rows'], b)))
    return 'pins match no plan design: ' + '; '.join(out[:2])


# DIGEST-KEEP (EXPERT-REVIEW-4 / COORD 2026-11-13 18:1x, lane PROFILE-1): a plan event must not drop a counted type
# whose plan block is unchanged.  Block digest = the kit wave's plan block identity (plan_block_identity RAW:
# sha256 of {'type': partition_types[t], 'budget': budgets[t]}, sort_keys) -- the type NAME is not in it, so a class
# re-split that renames an unchanged block (slice_station__t30__cl<old> -> __cl<new>) keeps the same digest.  Every
# refresh records, per die, digest -> the type + refs it was counted with (BLOCK_LEDGER).  A plan type with no
# name-matched SIGNED record whose digest is in the ledger is credited with those refs, tagged DIGEST-KEEP, while at
# least one of the refs is still a live counted record in this refresh (a retired / revoked / DNC record never
# carries).  A changed block gets no carry (it builds again); name matching is unchanged.
BLOCK_LEDGER = pathlib.Path(os.environ.get('OT_BLOCK_LEDGER') or CACHE.parent / 'release_tree_block_ledger.json')
DIGEST_TAG = ' DIGEST-KEEP '


def type_blocks(P):
    """{plan type: block digest} -- identical to kit_wave / plan_block_identity RAW block_sha"""
    T = P.get('partition_types') or {}
    bud = P.get('budgets'); bud = bud if isinstance(bud, dict) else {}
    return {k: hashlib.sha256(json.dumps({'type': v, 'budget': bud.get(k)}, sort_keys=True, default=str).encode()).hexdigest()
            for k, v in T.items()}


def load_ledger(path=None):
    try: d = json.loads(pathlib.Path(path or BLOCK_LEDGER).read_text())
    except Exception: return {}
    return d if isinstance(d, dict) else {}


def save_ledger(led, path=None):
    q = pathlib.Path(path or BLOCK_LEDGER); q.parent.mkdir(parents=True, exist_ok=True)
    tmp = q.with_suffix('.tmp'); tmp.write_text(json.dumps(led, indent=1, sort_keys=True)); os.replace(tmp, q)


def sibling_signed(k, ks, tm):
    """GATE-HOLES 12-05: the sibling type a record names when it reaches plan type k only through the module k shares
    with it, else None.  sle_fe_v2 (36 buses) counted on three dp_sle_fe_v3 (9 buses) databases, and cbf_q01_s2 sat as
    'signed, archive key missing' on dp_cbf_q01 records while its own route was still running.  A record that names a
    plan type signs that type; copies of it are credited only by the dedup / inherit rows.  A record that names no
    plan type (run name = module) still credits every type of the module, as before."""
    if k in ks: return None
    return next((s for s, m in sorted(tm.items()) if s != k and m == tm.get(k) and s in ks), None)


def digest_keep(die, blocks, signed, ledger, live, plan_sha=None, now=None, denied=None):
    """blocks {type: digest} of the counted plan; signed {type: [refs]} (name-matched, mutated: kept types added);
    ledger {die: {digest: {type, refs, plan_sha, ts}}} (mutated: this plan's counted types recorded); live = the
    '<host>:<path>' / path heads of every counted record in this refresh.  -> {type: why} for the kept types."""
    L = ledger.setdefault(die, {})
    kept = {}
    for t, b in sorted(blocks.items()):
        if t in signed: continue
        e = L.get(b)
        if not e or not e.get('refs'): continue
        refs = [r for r in e['refs'] if r.split(' ', 1)[0] in live and r.split(' ', 1)[0] not in (denied or {}).get(t, ())]
        if not refs: continue
        why = 'block %s unchanged: counted as %s in plan %s' % (b[:12], e.get('type'), e.get('plan_sha'))
        signed[t] = [r.split(DIGEST_TAG, 1)[0] + DIGEST_TAG + why for r in refs]
        kept[t] = why
    for t, refs in signed.items():
        b = blocks.get(t)
        if b and t not in kept and refs:
            L[b] = dict(type=t, refs=[r.split(DIGEST_TAG, 1)[0] for r in refs], plan_sha=plan_sha, ts=now or time.time())
    return kept


def credit_designs(designs, rows, core_recs, rec_pins, plan_shapes=None):
    """-> (signed {design id: [refs]}, unmatched {module: [refs]}).  core_recs {module: [(ref, record)]} are the
    counted (versioned / legacy, not retired) records of each module.  A record credits the plan-of-record design(s)
    its own pins file matches (pin_compare: every pin match or same-pin-other-convention, no moved / extra / missing
    pin; + outline), and so all their copies; otherwise none (no false credit).
    FLOW-12 10-30 (COORD / SIGNOFF-SPRINT-8 ASK): this holds for a module with ONE plan design too -- that case used to
    credit any versioned record unchecked (KV rx counted before its pin fix merged).
    plan_shapes: did -> {pin: shapes} (default: the plan pin table's source LEF on origin/main)."""
    per_mod = {}
    for did, g in designs.items():
        per_mod.setdefault(g['module'], []).append(did)
    signed, unmatched = {}, {}
    for m, recs in core_recs.items():
        ds = per_mod.get(m) or []
        for ref, r_ in recs:
            got = rec_pins.get((r_.get('scan_host'), r_.get('pins_path')))
            hit = []
            # COUNT-FRICTION-1 11-14 (COORD): a module with ONE plan design that has no pin table on main (nothing to compare) is credited by its
            # record's outline alone (the record's pins were read; outline must equal the plan's when both are known)
            if got and len(ds) == 1 and not rows.get(ds[0]) and (got['outline_nm'] is None or tuple(got['outline_nm']) == tuple(_nm(x) for x in designs[ds[0]]['outline_um'])):
                signed.setdefault(ds[0], []).append(ref + ' DESIGN-MATCH outline only (plan design has no pin table on main)')
                continue
            for did in ds:
                if not (got and rows.get(did)) or not (got['outline_nm'] is None or tuple(got['outline_nm']) == tuple(_nm(x) for x in designs[did]['outline_um'])):
                    continue
                c = accept_pin_events(accept_die_owned_ft(pin_compare(got['rows'], rows[did]), designs[did]), designs[did], got['rows'])   # fast path: centres within tolerance
                if not pins_equiv(c) and not (c['extra'] or c['missing']):
                    c = design_pin_cmp(got, did, designs, rows, plan_shapes)
                if pins_equiv(c):
                    hit.append((did, c))
            for did, c in hit:
                signed.setdefault(did, []).append(ref + ' DESIGN-MATCH pins' + (
                    ' (same pin, other convention %d: %s)' % (len(c['convention']), ' '.join(c['convention'][:4])) if c['convention'] else '') + (
                    ' (+%d declared die-owned FT)' % len(c['die_owned_ft']) if c.get('die_owned_ft') else '') + (
                    ' (+%d plan-excluded %s)' % (len(c['plan_excluded']), ' '.join(c['plan_excluded'][:4])) if c.get('plan_excluded') else '') + (
                    ' (+%d approved pin event %s)' % (len(c['pin_event']), ' '.join(c['pin_event'][:4])) if c.get('pin_event') else '') + (
                    ' [pins from %s]' % got.get('source') if got.get('source') else ''))
            if not hit:
                unmatched.setdefault(m, []).append(ref + ' (%s)' % miss_why(got, ds, designs, rows, plan_shapes))
    return signed, unmatched


def replica_sample(designs, signed, every=10):
    """owner 10-25 template-replica rule: copies of a signed design pass on the automated GEOM checks with 1 in
    'every' sampled for visual review.  -> [(design id, copy index)] deterministic sample (copy 1 is the template)."""
    out = []
    for did in sorted(signed):
        n = (designs.get(did) or {}).get('instances') or 0
        out += [(did, i) for i in range(2, n + 1) if (i - 2) % every == 0]
    return out


# RTPTMP_1101 (COORD 11-01 19:5x: a 1-1.6 GB /tmp/release-tree-plan.* dir was left behind per run, 22 = 25.5 GB on
# localhost root): the scratch dir carries the owner pid, SIGTERM unwinds through the rmtree, and each refresh first
# removes leftovers older than 2 h whose pid is dead (or that carry no pid: pre-fix names).
TMP_PREFIX = 'release-tree-plan.'
STALE_TMP_S = 2 * 3600


def _pid_alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True


def sweep_stale_tmp(root=None, now=None):
    root = pathlib.Path(root or tempfile.gettempdir())
    now = time.time() if now is None else now
    gone = []
    for d in root.glob(TMP_PREFIX + '*'):
        try:
            st = d.lstat()
            if d.is_symlink() or not d.is_dir() or st.st_uid != os.getuid() or now - st.st_mtime < STALE_TMP_S:
                continue
            m = re.match(re.escape(TMP_PREFIX) + r'(\d+)\.', d.name)
            if m and _pid_alive(int(m.group(1))):
                continue
            shutil.rmtree(d, ignore_errors=True)
            gone.append(str(d))
        except OSError:
            pass
    return gone


def _term_unwinds():
    """SIGTERM -> SystemExit so the finally: rmtree of the scratch dir runs (main thread only; else a no-op)"""
    import signal
    def h(*_):
        raise SystemExit(143)
    try:
        return signal.signal(signal.SIGTERM, h)
    except ValueError:
        return None


G0C_KEEP = CACHE.parent / 'g0c_reports'   # last G0C report per plan (error classes for COORD / die owners)


# DIE-KV-93 11-08: KV check.py took 886 s, then hit the 900 s cap every refresh; the G0C runs in parallel with the
# fleet scan (SCAN_SSH_S), so the same budget adds no refresh time
G0C_S = SCAN_SSH_S


def _g0c_run(tmp, pj, out):
    t0 = time.time()
    sh([sys.executable, str(tmp / 'tools/die_plan/check.py'), str(pj), '--completeness', '--quiet', '--out', str(out)],
       G0C_S, cwd=str(tmp))
    return round(time.time() - t0, 1)


def keep_g0c_report(label, rep):
    try:
        G0C_KEEP.mkdir(parents=True, exist_ok=True)
        f = G0C_KEEP / (label.replace('/', '_') + '.g0_report.json')
        t = f.with_suffix('.tmp'); t.write_text(json.dumps(rep)); os.replace(t, f)
    except OSError:
        pass


INHERIT_FILE = pathlib.Path(os.environ.get('OT_COUNT_INHERIT') or COORD_DIR / 'autopilot' / 'inherit_members.tsv')
INHERIT_SCHEMA = 'opentallas.col_inherit.v1'
# SIGN-INHERIT (OWNER 11-20 decision (3), tools/fleet/netlist_inherit.py): a type whose synthesized netlist equals a signed sibling's after
# ROM contents are masked and instance / net names canonicalised (proved by graph isomorphism), with the same outline / pins / plan rows,
# inherits the sibling's sign-off; its ROM views are still generated (real weights), no P&R.  Counted with the reason 'INHERIT <sibling>'.
NETLIST_INHERIT_SCHEMA = 'opentallas.netlist_inherit.v1'
INHERIT_SCHEMAS = (INHERIT_SCHEMA, NETLIST_INHERIT_SCHEMA)


# ABUTMENT (OWNER 12-03 "count it once the tiles are signed"): a type DIECOMP composes of abutted tiles counts when every tile is signed off.
# The mapping is read ONLY from origin/main physical/die_plan/<die>/diecomp/composition.json (generated; hub handoff/DIECOMP/INPUT-SCHEMA.md
# v1.1 / v1.1a, schema diecomp.composition.v1).  Seam DRC, seam timing and port hold are die-level obligations: reported, never gating.
def composition_doc(die, read=None):
    def git(path):
        o = sh(['git', '-C', str(REPO), 'show', 'origin/main:' + path], 60)
        return o.stdout if o.returncode == 0 else None
    text = (read or git)('physical/die_plan/%s/diecomp/composition.json' % die)
    if not text:
        return {}
    doc = json.loads(text)
    if doc.get('schema') != 'diecomp.composition.v1':
        raise ValueError('composition.json of %s: schema %r' % (die, doc.get('schema')))
    return doc


def tile_keys(r):
    """COL-TILES 12-05: record keys for the abutment tile match only: rec_keys plus the variant-suffix strip (ot_s81_bftile__t1 -> ot_s81_bftile).
    Kept out of rec_keys, whose other users match plan cores such as slice_station__t30 that must not credit their base name."""
    ks = set(rec_keys(r))
    for k in list(ks):
        ks.add(re.sub(r"__t\d+$", "", k))
    return ks


# COL-TILES 12-05 (COORD ruling: no over-crediting by tile name).  A tile of a die in TILE_CONTRACT_DIES counts only when the composition names
# BOTH a stage contract and an abstract-LEF sha for it and the signed record carries the same two values.  Records do not carry them in
# signoff.json, so lanes/TILE-CONTRACTS.tsv binds them: '<die>\t<module>\t<sha256 of the record signoff.json (the record's mgd_need)>\t<contract>\t<lef_sha256>\t<evidence>'.
# contract = tools/tile_contract.py contract_of(...) (sha256 of the canonical stage table of the tile boundary); lef_sha256 = sha256 of the exported abstract LEF.
TILE_CONTRACT_DIES = ('s81',)
TILE_CONTRACTS = COORD_DIR / 'lanes' / 'TILE-CONTRACTS.tsv'


def tile_contract_rows(path=None):
    out = []
    try: lines = pathlib.Path(path or TILE_CONTRACTS).read_text().splitlines()
    except OSError: return out
    for ln in lines:
        f = [x.strip() for x in ln.split('\t')]
        if len(f) >= 5 and f[0] and not f[0].startswith('#') and f[0] != 'die':
            out.append(dict(die=f[0], module=f[1], rec=f[2], contract=f[3], lef_sha256=f[4], odb_sha256=f[6] if len(f) > 6 else '', export=f[7] if len(f) > 7 else ''))
    return out


def tile_attrs(r, die, module, rows):
    """-> {contract, lef_sha256} of record r for tile `module`: the record's own fields, else its TILE-CONTRACTS row (keyed on the signoff.json sha256)"""
    out = {a: r.get(a) for a in ('contract', 'lef_sha256') if r.get(a)}
    for row in rows:
        if row['die'] == die and row['module'] == module and row['rec'] and row['rec'] == r.get('mgd_need'):
            for a in ('contract', 'lef_sha256'): out.setdefault(a, row[a])
            if row.get('odb_sha256') and row.get('export'): out['export'] = row['export']   # OWNER 12-06: a tile counts only with an EXPORTED record bound by db hash
    return out


def abutment_credit(die, st, tm, doc, recs, names, contract_rows=None, require=None):
    """-> (credited {type: [tile module]}, waiting {type: [why]}, tiles set, obligations {type: [..]}); st gains the credited types.  A tile
    is signed when a record that survived every count filter (timing, DRC, merged DRC, holds, revocations) bears its module name; a contract /
    lef_sha256 given for a tile must also be on that record."""
    credited, waiting, tiles_seen, obligations = {}, {}, set(), {}
    by_type = doc.get('types') or {}
    for k, m in tm.items():
        entry = by_type.get(k) or by_type.get(m)
        if not isinstance(entry, dict) or entry.get('form') != 'abutted':
            continue
        tiles = entry.get('tiles') or []
        tiles_seen.update(t['module'] for t in tiles if isinstance(t, dict) and t.get('module'))
        obligations[k] = ['%s %s' % (o.get('kind'), o.get('status')) for o in entry.get('obligations') or []]
        if k in st:
            continue
        if entry.get('glue') != 'none' or not tiles or not all(isinstance(t, dict) and t.get('module') and int(t.get('count') or 0) >= 1 for t in tiles):
            waiting[k] = ['composition entry unusable (needs glue "none" and tiles with module and count)']
            continue
        refs, why = [], []
        need = (die in TILE_CONTRACT_DIES) if require is None else require
        crows = (tile_contract_rows() if contract_rows is None else contract_rows) if need else []
        # COL-TILES 12-06 (COORD): a tile whose positions are different designs (ETILE ET00..ET04: relay flops at the boundary differ) lists
        # "variants": [{module: <record name, exact>, count, contract, lef_sha256}]; counts must add up to the tile count and EVERY variant needs its own
        # signed record matching its own contract + LEF (a record of one variant never credits another: the match is the exact record name).
        units = []
        for t in tiles:
            vs = t.get('variants')
            if vs is None:
                units.append((t, False)); continue
            if not (isinstance(vs, list) and vs and all(isinstance(v, dict) and v.get('module') and int(v.get('count') or 0) >= 1 for v in vs)
                    and sum(int(v['count']) for v in vs) == int(t.get('count') or 0)):
                why.append('tile %s: variants unusable (need module and count per variant, counts adding up to the tile count)' % t['module'])
                continue
            units += [(v, True) for v in vs]
        for t, exact in units:
            if need and not (t.get('contract') and t.get('lef_sha256')):
                why.append('tile %s: composition names no stage contract / abstract LEF sha256' % t['module'])
                continue
            hit = [r for r in recs if t['module'] in (rec_keys(r) if exact else tile_keys(r)) and not name_retired(r, die, names, (t['module'],))
                   and all(not t.get(a) or (tile_attrs(r, die, t['module'], crows) if need else r).get(a) == t[a] for a in ('contract', 'lef_sha256'))
                   and (not need or tile_attrs(r, die, t['module'], crows).get('export'))]
            if not hit:
                why.append('tile %s not signed off%s' % (t['module'], ' with the listed contract / LEF' if t.get('contract') or t.get('lef_sha256') else ''))
                continue
            r = max(hit, key=lambda x: str(x.get('generated') or ''))
            refs.append(r['scan_host'] + ':' + r['path'] if r['scan_host'] != 'origin/main' else r['path'])
        if why:
            waiting[k] = why
            continue
        credited[k] = [t['module'] for t in tiles]
        note = ' ABUTMENT ' + ','.join('%sx%d' % (t['module'], int(t['count'])) for t in tiles)
        st[k] = [x + note for x in refs]
    return credited, waiting, tiles_seen, obligations


def inherit_rows(path=None):
    """autopilot/inherit_members.tsv (S81-COL-INHERIT 11-14): die, member type, representative type, record json path, record sha256.  -> [dict]"""
    out = []
    try:
        for l in pathlib.Path(path or INHERIT_FILE).read_text().splitlines():
            f = l.split('\t')
            if len(f) < 4 or not f[0] or f[0].startswith('#') or f[0] in ('die', 'time'): continue
            out.append(dict(die=f[0], member=f[1], rep=f[2], record=f[3], sha=f[4] if len(f) > 4 else ''))
    except OSError:
        pass
    return out


def inherit_record_ok(row):
    """the inherited record a row names must exist, match its sha when given, and say: this schema, this sibling and representative,
    credit true (representative gates passed, LEF/lib/ROM-image checks equal, no failed LEC).  -> (ok, why)"""
    try:
        raw = pathlib.Path(row['record']).read_bytes()
        rec = json.loads(raw)
    except (OSError, ValueError) as e:
        return False, 'record unreadable: %s' % e
    if row.get('sha') and hashlib.sha256(raw).hexdigest() != row['sha']:
        return False, 'record sha256 differs from the row'
    if rec.get('schema') not in INHERIT_SCHEMAS: return False, 'wrong schema'
    if rec.get('schema') == NETLIST_INHERIT_SCHEMA and not (rec.get('proof') or {}).get('isomorphic'):
        return False, 'netlist record has no isomorphism proof'
    if rec.get('sibling') != row['member'] or rec.get('representative') != row['rep']: return False, 'record names another identity'
    if rec.get('credit') is not True: return False, 'record credit is not true: %s' % (rec.get('credit_blockers') or 'unspecified')
    return True, ''


def _inherit_schema(row):
    try: return json.loads(pathlib.Path(row['record']).read_text()).get('schema')
    except (OSError, ValueError, KeyError): return None


def inherit_credit(die, st, tm, rows, ok=inherit_record_ok):
    """S81-COL-INHERIT (OWNER via COORD 11-14): a sibling pv identity counts when its representative counts and its inherited record
    (tools/fleet/col_inherit.py: gates of the representative's signoff.json, param-set sha, ROM image sha list, LEF/lib sha equal,
    via-mask DRC, LEC) says credit.  st {type: [refs]} (mutated), tm {type: module}.  The ref is the representative's with
    'via inherit <rep>' appended.  -> [members credited].  A member with its own record keeps it."""
    done = []
    for r in rows:
        m, o = r['member'], r['rep']
        if r['die'] != die or m in st or m not in tm or not st.get(o): continue
        good, _why = ok(r)
        if not good: continue
        tag = 'INHERIT' if _inherit_schema(r) == NETLIST_INHERIT_SCHEMA else 'via inherit'
        st[m] = [x + ' %s %s (record %s)' % (tag, o, (r.get('sha') or '')[:12] or r['record']) for x in st[o]]
        done.append(m)
    return done


ABORT_TAG = 'COUNT REFRESH ABORTED'


class CountRefreshAborted(RuntimeError):
    """the plan tree could not be unpacked whole: the scan ends (no cache write, exit 3), it never counts with a broken tree"""


def exit_on_abort(err):
    """the cache stays as it was: no row, no count on a broken tree"""
    if err and err.startswith(ABORT_TAG):
        print(err, file=sys.stderr); sys.exit(3)


def extract_origin_main(repo, paths, dest):
    """git archive origin/main <paths> | tar -x -C dest, or a RuntimeError that says why (COORD 12-23: the 14:05 refresh ran out of
    file slots / inodes on the hub /tmp and the scan went on with an incomplete plan tree).  Every failure mode ends the scan:
    git or tar cannot start, either exits non-zero, tar reports an error, or a requested path is missing from the extracted tree."""
    dest = pathlib.Path(dest)
    try:
        p1 = subprocess.Popen(['git', '-C', str(repo), 'archive', 'origin/main'] + list(paths),
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        try:
            r = subprocess.run(['tar', '-x', '-C', str(dest)], stdin=p1.stdout, capture_output=True, timeout=600)
        finally:
            p1.stdout.close()
        gerr = p1.stderr.read().decode('utf-8', 'replace').strip()[-300:]
        p1.stderr.close()
        p1.wait(60)
    except (OSError, subprocess.SubprocessError) as e:
        raise CountRefreshAborted(ABORT_TAG + ': cannot unpack origin/main into %s (%s: %s); the plan tree is not trustworthy, nothing was counted'
                           % (dest, type(e).__name__, e))
    if r.returncode or p1.returncode or r.stderr.strip():
        raise CountRefreshAborted(ABORT_TAG + ': git archive origin/main failed (git rc %s %s; tar rc %s %s); the plan tree is incomplete, nothing was counted'
                           % (p1.returncode, gerr, r.returncode, r.stderr.decode('utf-8', 'replace').strip()[-300:]))
    missing = [x for x in paths if not (dest / x).exists()]
    if missing:
        raise CountRefreshAborted(ABORT_TAG + ': the unpacked origin/main tree lacks %s; the plan tree is incomplete, nothing was counted'
                           % ', '.join(missing[:6]))


COUNT_DROP_ACK = COORD_DIR / 'lanes' / 'COUNT-DROP-ACK.tsv'
UNDER_REVIEW = ' UNDER-REVIEW'
DROP_KINDS = ('signed_types', 'signed_designs')


def drop_acks(path=None):
    """COUNT-DROP-ACK.tsv, written by COORD after telling the user: '<plan key>\t<signed_types|signed_designs>\t<name>\t<date>\t<ruling>' -> {(plan, kind, name)}"""
    out = set()
    try: lines = pathlib.Path(path or COUNT_DROP_ACK).read_text().splitlines()
    except OSError: return out
    for ln in lines:
        f = [x.strip() for x in ln.split('\t')]
        if len(f) == 5 and f[0] and not f[0].startswith('#') and f[1] in DROP_KINDS and f[2] and f[3] and f[4]:   # exactly five columns, date and ruling filled
            out.add((f[0], f[1], f[2]))
    return out


def count_drops(old, new):
    """-> {plan key: {kind: [names]}} counted in the previous cache (`old`, ungated) and not counted in `new` (types and designs).  UNIFY 12-24 (COORD): a counted
    unit never leaves the count unreported, whatever the reason (a merged-DRC row naming a wrong core, a hold, a retired record)."""
    out = {}
    for d, ent in ((old or {}).get('plans') or {}).items():
        now = ((new or {}).get('plans') or {}).get(d)
        if now is None: continue
        for kind in DROP_KINDS:
            was = set((ent or {}).get(kind) or {})
            if not was: continue
            gone = sorted(was - set(now.get(kind) or {}) - (set(now.get('abutment_credited') or {}) if kind == 'signed_types' else set()))
            if gone: out.setdefault(d, {})[kind] = gone
    return out


def _drop_keys(old_ent, kind, name):
    m = (old_ent.get('plan_types') or {}).get(name) if kind == 'signed_types' else str(name).split('#')[0]
    return {name, m} - {None}


def _full_sha(x):
    """a whole sha256 as both sides hold it: 64 lower-case hex digits, else None (never compared by a prefix)"""
    x = str(x or '').strip().lower()
    return x if re.fullmatch(r'[0-9a-f]{64}', x) else None


def _archive_gate():
    """archive_gate.py by path: the count runs under python3 -I (the script dir is not on sys.path)"""
    import importlib.util as _ilu
    sp = _ilu.spec_from_file_location('archive_gate', pathlib.Path(__file__).resolve().parent / 'archive_gate.py')
    m = _ilu.module_from_spec(sp); sp.loader.exec_module(m)
    return m


def archive_index_rows(path=None):
    """INDEX rows of agidock_archive_index.json (key agidock_index_tsv; header die element kind record db rtx_db size sha256 pack meta status src; sha256 = the
    database, record = the sign-off record id) -> [dict]; an unreadable or missing file is no rows (nothing moved is then proven); a failed listing raises"""
    f = pathlib.Path(path or (CACHE.parent / 'agidock_archive_index.json'))
    try:
        A = check_archive_listing(json.loads(f.read_text()), 'agidock_index_tsv', f)
        lines = [l for l in A['agidock_index_tsv'].splitlines() if l.strip() and not l.startswith('#')]
        head = lines[0].split('\t')
        return [dict(zip(head, l.split('\t'))) for l in lines[1:]]
    except (OSError, ValueError, IndexError, AttributeError):
        return []


def moved_to_archive(r, rows):
    """COUNT-MOVED-TO-ARCHIVE (COUNT-AUDIT 12-24): the counted record r (store_id = record sha, odb_sha) whose host path is gone is NOT gone when an INDEX row that the archive
    gate itself accepts (row_complete; no control row, no PARTIAL / NO-DB row) names the same record AND the same database (two whole sha256) and says where the database
    and the metadata lie.  -> the row or None"""
    odb, rid = _full_sha(r.get('odb_sha')), _full_sha(r.get('store_id'))
    if not odb or not rid: return None
    gate = _archive_gate()
    for x in rows:
        st = str(x.get('status') or '')
        if _full_sha(x.get('sha256')) != odb or _full_sha(x.get('record')) != rid: continue
        if not gate.row_complete(x) or gate.row_control(x) or 'PARTIAL' in st or 'NO-DB' in st: continue
        if (x.get('db') or x.get('rtx_db')) and x.get('meta'):
            return x
    return None


def moved_hold(r):
    """the reason that takes a record out of the count in refresh(), asked again for a record the scan no longer sees (its files are on AGIdock): retired line, COUNT-REVOKED,
    DO_NOT_COUNT, merged DRC and the other ported holds.  None = no hold.  A revocation by netlist sha is judged on the record's own field; without one it cannot be excluded."""
    rows = revoked_rows()
    recs, gone = split_retired([r], retired_refs())
    if recs: recs, gone = split_revoked(recs, rows, sha=lambda x: x.get('netlist_sha'))
    if recs and not r.get('netlist_sha'):
        for row in rows:
            if row['key'].startswith('sha256:') and row['name'] in rec_keys(r):
                return 'COUNT-REVOKED %s names a netlist sha256; this record holds none, so it cannot be excluded: %s' % (row['name'], row['reason'])
    if recs: recs, gone = split_dnc(recs, dnc_rows())
    if recs: recs, gone = split_ported_holds(recs)
    return None if recs else str(gone[0]['retired'])


def review_drops(old, new, acks=None, today=None, now=None, index_rows=None):
    """COORD 12-24: a counted unit that is not counted now is neither dropped nor carried silently.  Without an acknowledgement row (COUNT-DROP-ACK.tsv) it STAYS in the
    published number as UNDER REVIEW with the date it was first seen and the reason, listed in new['count_under_review'] {plan: {kind: {name: {since, reason, refs}}}}.  With
    a row it leaves the count (new['count_drop_acked']).  Exception: the unit's record is gone (database missing) or has another database sha -> an ERROR, no publish.
    `old` is the previous CREDITED state (archive_gate.ungate of the cache: signed + pending archive) and `now` the CREDITED state of `new` (ungate(new)); a unit that is only pending
    archive is credited, not dropped, and a pending unit that vanished is a drop.  Comparing against the gated sets would hide the one and fake the other.  now=None: `new` is already ungated.
    -> (new, [fatal error strings])"""
    acks = drop_acks() if acks is None else acks
    today = today or time.strftime('%Y-%m-%d')
    drops = count_drops(old, new if now is None else now)
    fatal, review, acked, moved = [], {}, [], []
    idx = [index_rows]          # the INDEX is read once, and only when a record is gone
    new_recs = {(r.get('scan_host'), r.get('path')): r for r in new.get('signed_records') or []}
    gone_recs = {(r.get('scan_host'), r.get('path')): r for r in new.get('retired_records') or []}
    scanned = None if new.get('scanned') is None else set(new['scanned'])     # hosts read in this run; a record of a host that was not read is not 'gone'
    for d, kinds in drops.items():
        oent = old['plans'][d]
        nent = new['plans'][d]
        for kind, names in kinds.items():
            for name in names:
                if (d, kind, name) in acks:
                    acked.append(dict(plan=d, kind=kind, name=name)); continue
                keys = _drop_keys(oent, kind, name); unseen = held = None
                # a record that moved to the archive is in no later scan: it travels with the review entry and is proven again on every run
                was_moved = ((((old.get('count_under_review') or {}).get(d) or {}).get(kind) or {}).get(name) or {}).get('moved_records') or []
                mine = [r for r in old.get('signed_records') or [] if keys & set(rec_keys(r))]
                have, moved_recs = {(r.get('scan_host'), r.get('path')) for r in mine}, []
                for r in mine + [r for r in was_moved if (r.get('scan_host'), r.get('path')) not in have]:
                    k = (r.get('scan_host'), r.get('path'))
                    n = new_recs.get(k) or gone_recs.get(k)
                    if n is None and scanned is not None and k[0] not in scanned and r not in was_moved:
                        unseen = 'its host %s was not scanned in this run (unreachable); the record could not be read' % k[0]; continue    # not read is not gone: the unit stays under review
                    if n is None:
                        if idx[0] is None: idx[0] = archive_index_rows()
                        arow = moved_to_archive(r, idx[0])
                        if arow is not None:
                            line = 'COUNT-MOVED-TO-ARCHIVE %s record %s odb %s row %s' % (name, str(r['store_id'])[:8], str(r['odb_sha'])[:8], arow.get('db') or arow.get('meta') or '?')
                            moved.append(line); moved_recs.append(r); held = held or moved_hold(r); unseen = line + ' (the record left %s:%s, its database is archived on AGIdock)' % (k[0], k[1]); continue
                        fatal.append('COUNT-DROP %s %s %s: record %s:%s is gone (database missing): no publish' % (d, kind, name, k[0], k[1])); break
                    if r.get('odb_sha') and n.get('odb_sha') and r['odb_sha'] != n['odb_sha']:
                        fatal.append('COUNT-DROP %s %s %s: record %s:%s now has another database sha (%s -> %s): no publish' % (d, kind, name, k[0], k[1], str(r['odb_sha'])[:12], str(n['odb_sha'])[:12])); break
                why = (held + '; ' + unseen if held else unseen) or next((str(r.get('retired'))[:200] for r in new.get('retired_records') or [] if keys & set(rec_keys(r))), 'not counted in this run; no retiring row names it')
                since = (((((old.get('count_under_review') or {}).get(d) or {}).get(kind) or {}).get(name)) or {}).get('since') or today
                refs = [str(x).split(UNDER_REVIEW)[0] for x in oent.get(kind, {}).get(name) or []]
                nent.setdefault(kind, {})[name] = [x + UNDER_REVIEW + ' since ' + since + ': ' + why for x in refs]
                review.setdefault(d, {}).setdefault(kind, {})[name] = dict(since=since, reason=why, refs=refs, **({'moved_records': moved_recs} if moved_recs else {}))
    new['count_under_review'] = review
    new['count_drop_acked'] = acked
    new['count_dropped'] = drops
    new['count_moved_to_archive'] = moved
    return new, fatal


def refresh(log=lambda *a: None, old=None):
    require_lanes()
    errs = []
    for g in sweep_stale_tmp():
        log('removed stale scratch dir %s' % g)
    UNREACHABLE.clear(); PARTIAL.clear(); DIRECT_FAILED.clear()
    res = dict(generated=time.time(), errors=errs, dies={}, plans={}, provenance_rule='v1')
    sha = None
    r = sh(['git', '-C', str(REPO), 'fetch', '-q', 'origin', 'main'] if not NO_FETCH else ['true'], 180)
    if r.returncode: errs.append('git fetch origin main failed: %s' % r.stderr.strip()[-200:])
    sha = sh(['git', '-C', str(REPO), 'rev-parse', '--short=10', 'origin/main'], 30).stdout.strip()
    res['origin_main'] = sha
    old_term = _term_unwinds()
    tmp = pathlib.Path(tempfile.mkdtemp(prefix='%s%d.' % (TMP_PREFIX, os.getpid())))
    try:
        paths = plan_archive_paths()
        extract_origin_main(REPO, paths, tmp)
        # WAVE-POR: the plan file per die follows the kit wave when its plan is on main (the archive above already
        # holds every die top, so a repointed file is in tmp); a wave plan not on main is a PLAN DRIFT error
        if NO_WAVE:
            active = [(k, pd, sr, ov, {}) for k, pd, sr, ov in PLANS]
        else:
            try:
                wave = wave_plan_shas()
                prev = {r['die']: (r['pdir'], r['src'], r.get('overlays') or ()) for r in ((old or {}).get('plans_resolved') or [])}
                active, drift = resolve_plans(PLANS, wave, main_plan_index([pd.split('/')[0] for _, pd, _, _ in PLANS]), prev)
                errs.extend(drift)
            except Exception as e:
                errs.append('PLAN DRIFT check failed (%s); counting the pinned PLANS' % e)
                active = [(k, pd, sr, ov, {}) for k, pd, sr, ov in PLANS]
        for i, (k, pd, sr, ov, inf) in enumerate(active):
            if inf.get('repointed_from'):
                pd2, ov2 = pick_plan_dir(tmp, sr, pd, ov)
                active[i] = (k, pd2, sr, tuple(ov2), inf)
        res['plans_resolved'] = [dict(die=k, pdir=pd, src=sr, overlays=list(ov), **{x: y for x, y in inf.items() if y})
                                 for k, pd, sr, ov, inf in active]
        design_rows = {}
        try: wave_by_die = {} if NO_WAVE else wave_plan_shas()
        except Exception: wave_by_die = {}
        # SIGNED records: fleet scan in parallel while the G0C checks run here
        with cf.ThreadPoolExecutor(len(HOSTS)) as ex:
            futs = {} if SIGNED_SOURCE == 'store' else {ex.submit(scan_host, h, known_paths(old, h)): h for h in HOSTS}
            g0c_ex, g0c_jobs = cf.ThreadPoolExecutor(len(active)), []
            for key, pdir, src, ovl, inf in active:
                d = plan_label(src)
                ent = dict(plan=d, plan_src=src, **{x: y for x, y in inf.items() if y})
                try:
                    st_ = stage_host_plan(tmp, pdir, wave_by_die.get(key), log) if inf.get('drift') and wave_by_die.get(key, {}).get('sha') else None
                    if st_:
                        ent['plan_counted'] = st_[1]; inf = dict(inf, drift=None); errs[:] = [e_ for e_ in errs if not e_.startswith('PLAN DRIFT %s:' % key)]
                        log('wave plan %s counted from %s:%s (%d/%d pins tables)' % (key, st_[1]['host'], st_[1]['path'], st_[1]['pins_staged'], st_[1]['pins_named']))
                    pj = materialize_plan(tmp, pdir, st_[0] if st_ else src, ovl)
                    ent['plan_sha'] = hashlib.sha256(pj.read_bytes()).hexdigest()[:12]
                    ent['refs_fetched'] = len(fetch_results_refs(tmp, pj))
                    ent['pin_aliases'] = materialize_pin_aliases(pj.parent, PIN_ALIASES.get(key))
                    P = json.loads(pj.read_text())
                    T = P.get('partition_types') or {}
                    # HARD-IP (COORD DECIDES 11-10): a type that is only a reused PHY macro (nothing to place or
                    # route) is out of BOTH the type numerator and denominator; the die uses its committed LEF/libs
                    hip = hard_ip_types(T)
                    ent['hard_ip_types'] = hip; ent['types_incl_hard_ip'] = len(T)
                    gone_t = owner_retired_types(key, T)
                    ent['owner_retired_types'] = gone_t
                    out_t = set(hip) | set(gone_t)     # out of both the type numerator and denominator
                    ent['types'] = len(T) - len(out_t); ent['partitions'] = len(P.get('partitions') or [])
                    ent['type_modules'] = {k: (v.get('module') or k) for k, v in T.items() if k not in out_t}
                    ent['type_blocks'] = {k: b for k, b in type_blocks(P).items() if k not in out_t}
                    ent['hard_cores'] = sorted({h.get('module') for v in T.values() for h in (v.get('hard_cores') or []) if h.get('module') and not is_mem_macro(h)})
                    ent['memory_macros'] = sorted({h.get('module') for v in T.values() for h in (v.get('hard_cores') or []) if h.get('module') and is_mem_macro(h)})
                    ent['designs'], design_rows[d] = plan_designs(P, pj.parent, strict=bool(COMMITTED_POR_RE.search(src)))
                    out = tmp / ('g0c_' + d.replace('/', '_'))
                    # RTP-PAR-1102 (FLOW-22): the five G0C checks run in parallel (sequential 12.8 min > the render
                    # unit's 600 s start timeout since 11-01 21:40, so the cache froze at a0f8f0ad60); materialization
                    # above stays sequential (shared tmp tree)
                    if not SKIP_G0C: g0c_jobs.append((d, ent, [k for k in T if k not in out_t], out, g0c_ex.submit(_g0c_run, tmp, pj, out)))
                except Exception as e:
                    errs.append('plan %s: %s' % (d, e)); ent['error'] = str(e)
                res['plans'][d] = dict(ent, die=key)
            for d, ent, tl, out, fu in g0c_jobs:
                try:
                    secs = fu.result()
                    rep = json.loads((out / 'g0_report.json').read_text())
                    keep_g0c_report(d, rep)
                    gs = g0c_split(rep, tl)
                    ent.update(g0c_verdict=rep.get('verdict'), g0c_errors=rep.get('errors'), g0c_clean=gs['clean'],
                               g0c_types=gs['types'], g0c_die_level=gs['die_level'], g0c_bad_types=gs['by_type'],
                               geom_report=gs['geom_report'], check_s=secs)
                    log('G0C %s: %s/%s clean (%s, %s errors, %.0fs)' % (d, ent['g0c_clean'], ent['g0c_types'], ent['g0c_verdict'], ent['g0c_errors'], ent['check_s']))
                except Exception as e:
                    errs.append('plan %s: %s' % (d, e)); ent['error'] = str(e)
                res['plans'][d] = dict(ent, die=res['plans'][d]['die'])
            g0c_ex.shutdown(wait=True)
            recs = main_records(tmp)
            scanned = ['origin/main']
            if SIGNED_SOURCE == 'store':
                sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
                import signed_store
                srecs, pins = signed_store.load_records(eligible=_PROV_NS['counts_signed'])
                if not srecs: raise RuntimeError('signed-store empty or unreadable: %s' % signed_store.STORE)   # keeps the last good cache
                for k, v in pins.items():
                    STORE_PINS[k] = dict(v, shapes={a: [tuple(x) for x in b] for a, b in v['shapes'].items()}) if v.get('shapes') else v
                recs += srecs; scanned.append('signed-store')
                log('signed-store: %d records, %d pin tables' % (len(srecs), len(pins)))
            try:
                dr = new_direct(recs, log)
                recs += dr; scanned.append('direct:%d' % len(dr)); log('direct reads: %d records not in the store' % len(dr))
            except Exception as e:
                errs.append('DIRECT read: %s' % e)
            for h in sorted(DIRECT_FAILED):
                PARTIAL.add(h); errs.append('DIRECT read %s failed (%s); its last direct read is kept, records signed since then wait' % (h, DIRECT_FAILED[h]))
            for f, h in futs.items():
                try:
                    recs += f.result(timeout=SCAN_SSH_S + 60); scanned.append(h)
                except Exception as e:
                    # the bare futures timeout has empty text; TimeoutExpired text is the whole scan script
                    UNREACHABLE.add(h); errs.append('SIGNED scan %s: %s' % (h, ('%s %s' % (type(e).__name__, e))[:300]))
            for h in sorted(PARTIAL):
                errs.append('SIGNED scan %s: walk cut at %d s; known records re-read, new records wait for the next walk' % (h, SCAN_WALK_S))
        cutoff = first_flow_tag_ts(); res['first_flow_tag_ts'] = cutoff
        for r_ in recs:
            check_resign_tag(r_)
        res['credited'] = [dict(row, path=p) for row, p in apply_credit(recs, credit_rows())]
        for r_ in recs:
            r_['legacy'] = is_legacy(r_, cutoff)
        recs, res['retired_records'] = split_retired(recs, retired_refs())
        recs, gone = split_revoked(recs, revoked_rows()); res['retired_records'] += gone
        recs, gone = split_dnc(recs, dnc_rows()); res['retired_records'] += gone; dnc_gone = gone
        recs, gone = split_ported_holds(recs); res['retired_records'] += gone
        # OWNER 12-06: merged DRC is stage 3.  A tile record waiting only for its merged DRC still counts for stage-1 TILE credit (exported routing +
        # contract/LEF bind); a merged-DRC FAIL (real defect) stays out.  Every other known defect (route short, unpowered macros, ...) still keeps the tile out.
        # COUNT-AUDIT 12-24: only a record WAITING for its merged DRC passes.  A measured FAIL (retired 'KNOWN-DEFECT[C-MERGED-DRC] (full merged-layout DRC FAIL ...)') and a DO_NOT_COUNT
        # marker (retired 'DO_NOT_COUNT ...', also when its text names C-MERGED-DRC) stay out: 12 S81 columns had credit from failed tiles (ot_s81_bftile__t1: 460 markers).
        _mgd = mgd_waiting
        tile_recs = recs + [{k: v for k, v in g.items() if k not in ('retired', 'known_defect')} for g in list(gone) + list(dnc_gone) if _mgd(g)]
        names = retired_names()
        res['signed_records'] = recs; res['scanned'] = scanned
        ledger = load_ledger()
        srows, vrefs = strap_rows(), set()
        live = set()
        # match SIGNED records to plan types / hard cores
        for d, ent in res['plans'].items():
            if 'types' not in ent: continue
            tm = ent.pop('type_modules')
            ent['plan_types'] = tm   # carry_unreachable: a carried type must still be in the plan
            st, sc, ut, uc = {}, {}, {}, {}
            core_recs = {}
            denied = {}                                 # type -> {ref head} refused by sibling_signed
            for r_ in recs:
                ks = rec_keys(r_)
                ref = r_['scan_host'] + ':' + r_['path'] if r_['scan_host'] != 'origin/main' else r_['path']
                live.add(ref)   # COUNT-FRICTION-1: every counting record is live, tagged or not
                if r_.get('versioned'):
                    ref += ' src %s flow %s' % (str(r_['src_commit'])[:12], r_['flow_tag'])
                    if r_.get('resign'):
                        ref += ' RE-SIGN build %s db %s' % (str(r_['build_commit'])[:12], r_['routed_db'])
                    if r_.get('credit'):
                        ref += ' COUNT-CREDIT ' + r_['credit']
                elif r_.get('resign_error'):
                    ref += ' SIGNED-NO-TAG (re-sign provenance not used: ' + r_['resign_error'] + ')'
                elif r_.get('legacy'):
                    ref += ' SIGNED-LEGACY'
                else:
                    ref += ' SIGNED-NO-TAG'   # COUNT-FRICTION-1 11-14 (OWNER): no src commit / flow tag needed to count
                if r_.get('direct'): ref += ' DIRECT-READ (not yet in signed-store)'
                if r_.get('signed_period_ps') is not None: ref += ' PERIOD %g' % float(r_['signed_period_ps'])
                T, C = st, sc
                for k, m in tm.items():
                    if k in ks or m in ks:
                        if sibling_signed(k, ks, tm):
                            denied.setdefault(k, set()).add(ref.split(' ', 1)[0])
                            continue
                        why = name_retired(r_, ent['die'], names, (k, m))
                        if why: res['retired_records'].append(dict(r_, retired=why, retired_type=k))
                        else:
                            note = strap_verdict(r_, srows) if k in STRAP_EVIDENCE_TYPES else ''
                            T.setdefault(k, []).append(ref + (' STRAP-EVIDENCE-NOTE ' + note if note else ''))
                            if k in STRAP_EVIDENCE_TYPES and not note: vrefs.add(ref)
                for m in ent['hard_cores']:
                    if m in ks:
                        why = name_retired(r_, ent['die'], names, (m,))
                        if why: res['retired_records'].append(dict(r_, retired=why, retired_core=m))
                        else:
                            C.setdefault(m, []).append(ref)
                            if C is sc: core_recs.setdefault(m, []).append((ref, r_))
            try:
                ent['dedup_credited'] = dedup_credit(ent['die'], st, tm, dedup_rows())
            except Exception as e:
                errs.append('DEDUP credit %s: %s' % (d, e))
            try:
                ent['inherit_credited'] = inherit_credit(ent['die'], st, tm, inherit_rows())
            except Exception as e:
                errs.append('INHERIT credit %s: %s' % (d, e))
            _sd = strap_filter(st, vrefs)
            if _sd: ent['strap_evidence_missing'] = _sd
            ent['signed_types'] = st; ent['signed_cores'] = sc
            if ent.get('type_blocks'):
                try:
                    ent['digest_kept'] = digest_keep(ent['die'], ent.pop('type_blocks'), st, ledger, live, ent.get('plan_sha'),
                                                     denied=denied)
                    for k in ent['digest_kept']: ut.pop(k, None)
                except Exception as e:
                    errs.append('DIGEST-KEEP %s: %s' % (d, e))
            try:   # after digest-keep: an abutment credit is recomputed from its tiles each refresh, never carried by the ledger
                got = abutment_credit(ent['die'], dict(st), tm, composition_doc(ent['die']), tile_recs, names)   # OWNER 12-07: provisional, never signed_types
                ent['abutment_credited'], ent['abutment_waiting'], ent['abutment_tiles'], ent['abutment_obligations'] = got[0], got[1], sorted(got[2]), got[3]
            except Exception as e:
                errs.append('ABUTMENT %s: %s' % (d, e))
            if ent.get('designs') is not None:
                rp = fetch_rec_pins([r_ for m in core_recs for _, r_ in core_recs[m]], log) if core_recs else {}
                ent['signed_designs'], ent['design_unmatched'] = credit_designs(ent['designs'], design_rows.get(d) or {}, core_recs, rp)
                ent['replica_sample'] = replica_sample(ent['designs'], ent['signed_designs'])
            ent['unversioned_types'] = {k: v for k, v in ut.items() if k not in st}
            ent['unversioned_cores'] = {k: v for k, v in uc.items() if k not in sc}
        if live:
            try: save_ledger(ledger)
            except Exception as e: errs.append('DIGEST-KEEP ledger save: %s' % e)
    except CountRefreshAborted:
        raise
    except Exception as e:
        errs.append('refresh: %s' % e)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
        if old_term is not None:
            import signal
            signal.signal(signal.SIGTERM, old_term)
    res['unreachable_hosts'] = sorted(UNREACHABLE); res['partial_hosts'] = sorted(PARTIAL)
    return res


UNREACH_TAG = ' [host-unreachable, last verified '


def _ref_host_path(ref):
    """'<host>:<path> src ...' -> ('<host>', '<host>:<path>')"""
    hp = ref.split(' ', 1)[0]
    return hp.split(':', 1)[0], hp


def carry_unreachable(new, old, retired=None, names=None):
    """OWNER rule 'an older pass still counts' (COORD 11-01 09:2x): when a host could not be read in this refresh (sshd
    reset / timeout under load), a design or partition type whose last verified SIGNED credit rests only on records of
    that host keeps that credit, tagged '[host-unreachable, last verified <time>]'.  It is dropped only on a real change
    seen on a reachable host (verdict change / missing file -> the host was read and the record is gone) or a RETIRED
    line (path line for that record, or a name line for that die/module dated after the last verification).
    COUNT-SCAN-1 11-07: types were never carried; epyc4's timeout took 3 types off the count (194 -> 192)."""
    down = set(new.get('unreachable_hosts') or [])
    if not old or not down: return new
    retired = retired_refs() if retired is None else retired
    names = retired_names() if names is None else names
    when = time.strftime('%Y-%m-%d %H:%M %Z', time.localtime(old.get('generated') or 0))
    carried = new.setdefault('carried_unreachable', [])

    def keep_refs(refs, die, mods):
        """the tagged refs when this credit may be carried, else None"""
        hosts = {_ref_host_path(r)[0] for r in refs}
        if not hosts or not hosts <= down: return None
        if any(_ref_host_path(r)[1] in retired for r in refs): return None
        for m in mods:
            cut = (names.get((die, m)) or (None, ''))[0] if names else None
            if cut is not None and cut > (old.get('generated') or 0): return None
            if revoked_module(m, revoked_rows()): return None
        return [r if UNREACH_TAG in r else r + UNREACH_TAG + when + ']' for r in refs]

    def row(d, kind, name, keep):
        return {'plan': d, kind: name, 'hosts': sorted({_ref_host_path(r)[0] for r in keep}),
                'last_verified': keep[0].split(UNREACH_TAG, 1)[1].rstrip(']')}

    for d, ent in (new.get('plans') or {}).items():
        o = (old.get('plans') or {}).get(d) or {}
        die = o.get('die') or ent.get('die')
        st, T = ent.get('signed_types'), ent.get('plan_types') or {}
        for k, refs in (o.get('signed_types') or {}).items() if st is not None else ():
            if k in st or k not in T or k in (o.get('abutment_credited') or {}): continue     # composed is never carried as signed
            keep = keep_refs(refs, die, (k, T[k]))
            if keep is None: continue
            st[k] = keep
            (ent.get('unversioned_types') or {}).pop(k, None)
            carried.append(row(d, 'type', k, keep))
        osd, sd = o.get('signed_designs') or {}, ent.get('signed_designs')
        if sd is None or not osd: continue
        D = ent.get('designs') or {}
        for did, refs in osd.items():
            if did in sd or did not in D: continue
            m = D[did].get('module')
            keep = keep_refs(refs, die, (m,))
            if keep is None: continue
            sd[did] = keep
            (ent.get('design_unmatched') or {}).pop(m, None)
            if m and m not in (ent.get('signed_cores') or {}):
                ent.setdefault('signed_cores', {})[m] = keep
            carried.append(row(d, 'design', did, keep))
        if ent.get('designs') is not None:
            ent['replica_sample'] = replica_sample(ent['designs'], sd)
    return new


G0C_FIELDS = ('g0c_verdict', 'g0c_errors', 'g0c_clean', 'g0c_types', 'g0c_die_level', 'g0c_bad_types', 'geom_report',
              'check_s')


def current_plans_of(cache):
    rp = (cache or {}).get('plans_resolved')
    return [(r['die'], r['pdir'], r['src'], tuple(r.get('overlays') or ())) for r in rp] if rp else [tuple(p) for p in PLANS]


def wave_check(cache, wave=None):
    """[(die, counted plan sha, wave plan sha, ok)] from a counter cache and the kit-wave state"""
    wave = wave_plan_shas() if wave is None else wave
    out = []
    for r in (cache or {}).get('plans_resolved') or []:
        ent = (cache.get('plans') or {}).get(plan_label(r['src'])) or {}
        w = (wave.get(r['die']) or {}).get('sha')
        out.append((r['die'], ent.get('plan_sha'), w, bool(w) and ent.get('plan_sha') == w))
    return out


def merge_with_cache(new, old):
    """keep the last good per-plan values when this refresh failed for a plan or for the SIGNED scan"""
    if not old: return new
    cur = {plan_label(src) for _, _, src, _ in current_plans_of(new)}
    for d, ent in (old.get('plans') or {}).items():
        if d not in cur: continue   # plan no longer of record (e.g. hbm_arch/B2n -> d41v): drop, never carry it forward
        n = new['plans'].get(d)
        if n and n.get('plan_counted'): continue   # COUNT-FRICTION-1: the G0C values of the old main plan do not describe the wave plan
        if n and 'types' in n and 'signed_cores' in n and 'g0c_clean' not in n and 'g0c_clean' in ent:
            # DIE-KV-93 11-08 (COUNT-STALE-G0C): only the G0C check failed (KV check.py 886 s, then > the 900 s cap):
            # the plan materialized and this refresh matched the SIGNED records, so keep them and carry ONLY the last
            # good G0C values.  Carrying the whole old entry froze KV signed_cores at 06:40 (prompt vR re-sign lost).
            n = dict(n, **{k: ent[k] for k in G0C_FIELDS if k in ent})
            n['g0c_stale_since'] = ent.get('g0c_stale_since') or ent.get('stale_since') or old.get('generated')
            new['plans'][d] = n
            continue
        if (not n or 'g0c_clean' not in n) and 'g0c_clean' in ent:
            ent = dict(ent, stale_since=ent.get('stale_since') or old.get('generated'))
            if old.get('provenance_rule') not in (new.get('provenance_rule'), None):   # GRANDFATHER: pre-rule-3 (None) lists are SIGNED-LEGACY
                for a in ('types', 'cores'):
                    ent['unversioned_' + a] = dict(ent.get('unversioned_' + a) or {}, **(ent.get('signed_' + a) or {}))
                    ent['signed_' + a] = {}
            new['plans'][d] = ent
    return new


def exclude_known_defect_units(new, path=None):
    """OWNER sign-off definition: no known defect.  lanes/SIGNED-EXCLUDE.tsv  die <tab> unit <tab> reason  takes a unit out of the signed
    sets (its measured mismatch is in the database it is counted on); delete the row once a proven record counts.  Applied last."""
    try: lines = pathlib.Path(path or COUNT_DNC).with_name('SIGNED-EXCLUDE.tsv').read_text().splitlines()
    except Exception: return new
    die = {'S81': 's81', 'HEAD': 's81_head', 'QC': 'qwen_compute', 'KV': 'qwen_kvsys', 'HBM': 'hbm'}
    out = {(die.get(f[0], f[0]), f[1]) for f in (ln.split('\t') for ln in lines if ln and not ln.startswith('#')) if len(f) >= 3 and f[2].strip()}
    for ent in (new.get('plans') or {}).values():
        for key in ('signed_types', 'signed_designs', 'signed_cores'):
            hit = [u for u in (ent.get(key) or {}) if (ent.get('die'), u.split('#')[0]) in out or (ent.get('die'), u) in out]
            for u in hit:
                ent.setdefault('excluded_known_defect', {})[u] = ent[key].pop(u)
    return new


def load(force=False, log=lambda *a: None, refresh_stale=True):
    """returns (cache dict or None, error string or None); refreshes when the cache is older than REFRESH_S."""
    old = None
    try: old = json.loads(CACHE.read_text())
    except Exception: pass
    if not force and old and time.time() - old.get('generated', 0) < REFRESH_S:
        return old, None
    if not force and not refresh_stale:
        return old, ('plan layer cache stale; scheduled refresh pending' if old else 'plan layer not cached; run with --refresh-plan')
    try:
        # ARCHIVE GATE (OWNER 11-14, EXPLORER-FABLE-1): signed = credited AND archived on AGIdock; the rest is pending archive.
        # The carry-over logic works on the credited sets (signed + pending), the gate runs last, on what is saved.
        archive_gate = _archive_gate()
        cred = archive_gate.ungate(old)
        new = exclude_known_defect_units(archive_gate.apply(merge_with_cache(carry_unreachable(refresh(log, cred), cred), cred)))
        new, fatal = review_drops(cred, new, now=archive_gate.ungate(new))
        if fatal:
            return old, 'COUNT-DROP: ' + '; '.join(fatal[:6]) + (' ...' if len(fatal) > 6 else '')
        for line in new.get('count_moved_to_archive') or []:
            new.setdefault('errors', []).append(line)
        for d, kinds in sorted((new.get('count_under_review') or {}).items()):
            for kind, units in kinds.items():
                new.setdefault('errors', []).append('COUNT-DROP %s: %d %s under review (kept in the count): %s' % (d, len(units), kind, ', '.join(sorted(units)[:12])))
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        import fcntl                                        # REVIEW-R26: two count services; an older scan never replaces a newer one
        with open(CACHE.with_suffix('.lock'), 'w') as lk:
            fcntl.flock(lk, fcntl.LOCK_EX)
            try: kept = json.loads(CACHE.read_text()); have = float(kept.get('generated') or 0)
            except Exception: kept, have = None, 0.0
            if have <= float(new.get('generated') or 0):
                tmp = CACHE.with_suffix('.tmp'); tmp.write_text(json.dumps(new, indent=1)); os.replace(tmp, CACHE)
            elif kept is not None:       # COORD 12-24: the guard kept the newer cache, so the number returned is the KEPT one and nothing new is published (number and cache never disagree)
                return kept, 'older scan (generated %s) not published; the newer cache (generated %s) is kept' % (new.get('generated'), have)
        return new, ('; '.join(new['errors']) or None)
    except CountRefreshAborted as e:
        return old, str(e)
    except Exception as e:
        return old, 'plan layer refresh failed (%s); %s' % (e, 'using the cached copy' if old else 'no cache')


def design_counts(ent):
    """COUNT PER DESIGN (OWNER 12.22 (3)): cores / signed_cores count DESIGNS (module + outline + pin table) and the
    signed list names designs; instances / signed_instances count every placed copy.  A cache entry from before the
    design layer (no 'designs') keeps the module counts."""
    D = ent.get('designs')
    if D is None: return {}
    sd = ent.get('signed_designs') or {}
    # COUNT-AUDIT-2 11-07 (report only, no gate change): design_unmatched lists modules with records that miss the plan
    # pins.  A module is reported NOT credited only while one of its plan designs has no credit; a fully credited module
    # whose other records (older / flipped forms, legacy worktree copies) miss is listed apart, as unmatched_extra.
    um = ent.get('design_unmatched') or {}
    open_mods = {g['module'] for k, g in D.items() if k not in sd}
    return dict(cores=len(D), signed_cores=len(sd), instances=sum(g['instances'] for g in D.values()),
                signed_instances=sum(D[k]['instances'] for k in sd if k in D),
                signed_list=sorted(ent.get('signed_types') or {}) + sorted(sd),
                design_unmatched=sorted(m for m in um if m in open_mods or m not in {g['module'] for g in D.values()}),
                design_unmatched_extra=sorted(m for m in um if m not in open_mods and m in {g['module'] for g in D.values()}))


def g0c_split(rep, type_names):
    """FLOW-13 10-31 (COORD 00:2x, AUTOBUILD-GATE-1 826b0c4003f): check.py's summary.g0c counts every g0c-flagged
    finding, including plan_geom REPORT-mode items (level WARN, check geom_*, msg '[G0C-GEOM] ...'), so the G0C-clean
    type count fell (S81 203->85, QC 23->3, KV 29->2, HBM 71->7) with no gate change.  G0C clean = types with no GATE
    finding (every g0c finding except a WARN geom_* one; plan_geom 'enforce' items are ERROR and still count);
    REPORT-mode geom findings are counted separately: geom_report {types (with >=1 finding), by_check {check: n},
    by_type}.  Same per-type/die-level keys as check.g0c_summary."""
    names = set(type_names)
    gate, die, geo, gcnt = {}, {}, {}, {}
    for i in rep.get('findings') or []:
        if not i.get('g0c'): continue
        key = i['check'] + (':%s' % i['field'] if i.get('field') else '')
        tn = i.get('type')
        if str(i.get('check', '')).startswith('geom_') and i.get('level') == 'WARN':
            if tn in names: geo.setdefault(tn, {}); geo[tn][key] = geo[tn].get(key, 0) + 1
            gcnt[i['check']] = gcnt.get(i['check'], 0) + 1
            continue
        tgt = gate.setdefault(tn, {}) if tn in names else die
        tgt[key] = tgt.get(key, 0) + 1
    # COORD 11-06: check.py can stop at die-level schema errors before any per-type check (HBM d44v showed 81/81
    # "clean" until bff6b336f6 fixed the schema, then 22/81). Errors but no per-type finding = per-type checks NOT RUN.
    errs = rep.get('errors') or 0
    clean = None if (errs and not gate and not geo and die) else len(names) - len(gate)
    return dict(types=len(names), clean=clean, die_level=die, by_type=gate,
                geom_report=dict(types=len(geo), by_check=gcnt, by_type=geo))


def die_counts(cache, key):
    """per release-tree die key: list of per-plan rows"""
    rows = []
    for d, ent in sorted(((cache or {}).get('plans') or {}).items()):
        if ent.get('die') != key: continue
        rows.append(dict(plan=d, types=ent.get('types'), clean=ent.get('g0c_clean'), verdict=ent.get('g0c_verdict'),
                         errors=ent.get('g0c_errors'), bad=ent.get('g0c_bad_types') or {}, die_level=ent.get('g0c_die_level') or {},
                         signed_types=len(ent.get('signed_types') or {}), cores=len(ent.get('hard_cores') or []),
                         pending_archive_types=len(ent.get('pending_archive_types') or {}), pending_archive_cores=len(ent.get('pending_archive_designs') or ent.get('pending_archive_cores') or {}),
                         pending_archive_list=sorted(ent.get('pending_archive_types') or {}) + sorted(ent.get('pending_archive_cores') or {}),
                         signed_cores=len(ent.get('signed_cores') or {}), signed_list=sorted(ent.get('signed_types') or {}) + sorted(ent.get('signed_cores') or {}),
                         modules=len(ent.get('hard_cores') or []), signed_modules=len(ent.get('signed_cores') or {}),
                         stale=ent.get('stale_since'), error=ent.get('error'),
                         geom_report_types=(ent.get('geom_report') or {}).get('types'),
                         hard_ip_types=sorted(ent.get('hard_ip_types') or {}), types_incl_hard_ip=ent.get('types_incl_hard_ip')))
        rows[-1].update(design_counts(ent))
    return rows


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--force', action='store_true'); ap.add_argument('--print', action='store_true')
    ap.add_argument('--plans-jsonl', action='store_true', help='print the counted plans as route_supply_watch.py input and exit')
    ap.add_argument('--check-wave', action='store_true', help='per die: counted plan sha vs kit-wave plan sha (cache only); exit 1 on drift')
    a = ap.parse_args()
    if a.plans_jsonl:
        for k, pd, sr, ov in current_plans():
            print(json.dumps({'die': k, 'plan': sr, 'refs': list(ov)}))
        sys.exit(0)
    if a.check_wave:
        try: c = json.loads(CACHE.read_text())
        except Exception as e: print('no cache: %s' % e); sys.exit(1)
        rows = wave_check(c)
        for d, cs, ws, ok in rows: print('%-13s counted %s wave %s %s' % (d, cs, ws, 'OK' if ok else 'DRIFT'))
        sys.exit(0 if rows and all(x[3] for x in rows) else 1)
    c, err = load(a.force, log=lambda *x: print(*x, file=sys.stderr))
    exit_on_abort(err)
    if err: print('WARN', err, file=sys.stderr)
    if a.print:
        for key in ('s81', 's81_head', 'qwen_compute', 'qwen_kvsys', 'hbm'):
            for r in die_counts(c, key):
                print('%-13s %-14s G0C %s/%s clean (%s) [geom report: %s types] ; SIGNED types %d/%s ; SIGNED hard-core designs %d/%d (modules %d/%d, copies %s/%s) ; PENDING ARCHIVE types %d cores %d%s %s' % (
                    key, r['plan'], r['clean'], r['types'], r['verdict'], r.get('geom_report_types'), r['signed_types'], r['types'], r['signed_cores'], r['cores'],
                    r['signed_modules'], r['modules'], r.get('signed_instances', '?'), r.get('instances', '?'), r['pending_archive_types'], r['pending_archive_cores'],
                    (' UNMATCHED %s' % r['design_unmatched'] if r.get('design_unmatched') else '') + (
                        ' (counted; other records miss: %d modules)' % len(r['design_unmatched_extra']) if r.get('design_unmatched_extra') else ''), r['signed_list'][:8]))
