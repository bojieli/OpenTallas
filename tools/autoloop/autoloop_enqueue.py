#!/usr/bin/env python3
"""AUTOLOOP enqueue: every current-plan type whose furthest verdict is a setup failure enters the automatic loop by itself.

Hook point (hub): tools/autopilot/type_status.py writes lanes/TYPE-STATUS.tsv hourly (cause column == SETUP, host + kit dir of
the evidence run, private kits included).  Before this tool that verdict ended at a human (kit_wave class PLAN, fail_route
NEEDS-ACTION).  autoloop-enqueue.timer runs `tick`:
  reconcile  every LAUNCHING / RUNNING ledger row: unit state + the loop's autoloop_state.json -> iter / step / wns / verdict;
             a PASS goes to the adoption step (adopt.py)
  select     SETUP rows, HBM excluded.  WATCH: another job holds the type (TYPE-STATUS live, NOPROG, kit-wave row, hub ot-run /
             run-item client, watch list) -- never a duplicate paid run; taken only when that job ends and the type still fails.
             NOADAPTER: no family adapter in tools/autoloop/families.json matches.  A STUCK type is retaken only on a new kit or
             a changed adapter registry.
             HELD-REDESIGN (OWNER 12-03, redesign.tsv): S81 column / leaf / svc / dsdv / serdes and KV types that are not on the
             representative allowlist (autoloop.json "representatives") are never rebuilt.  Once the driver has its hold (exit 30)
             they run it like any type (measure .. exact check, stop before REBUILD; final until the kit or the allowlist changes);
             until then they are ledger only.
  launch     transient hub unit al-<die>-<h>-<t> running one call of the driver (CORE CLI: `autoloop.py run --die D --type T
             --kit DIR --host H`; resumable, non-blocking, its heavy steps go through ot-run).  Exit 0 = PASS, 10 = in progress
             (called again at the next tick; the type stays owned), 20 = STUCK, 30 = HELD-REDESIGN, anything else = ERROR
             (retried, then left).
             State: <state_root>/<die>/<type>/autoloop_state.json.
Dedupe: one flock for the whole tick, the ledger lanes/AUTOLOOP.tsv, one lease file per die/type.

Entry point (DIECOMP 12-03): failing kits enter the die integration compiler through this timer; there is no second entry.

Launching is enabled PER FAMILY: autopilot/autoloop.json "auto": ["<family of families.json>" | "<DIE>/<family>", ...], empty by
default.  A family is listed only after ONE of its types has gone through EXACT (off / on / must-fail mutation actually run) and
one REBUILD launched by the driver itself with no hand step (DIECOMP rule; QC and HEAD first).  A type whose family is not listed
is NOT-AUTO in the ledger: visible, not owned, never launched.  S81 / KV families stay HELD-REDESIGN even when listed (analysis
only).  "mode": "dry" launches nothing at all, "off" does nothing; stop file autopilot/autoloop.stop: nothing new starts.
Every tick keeps the ledger lanes/AUTOLOOP.tsv and the list lanes/AUTOLOOP-DRY.tsv current.

  autoloop_enqueue.py plan [--coord D] [--out F] [--post]     dry list, launches nothing
  autoloop_enqueue.py tick [--coord D] [--mode dry|off]        the timer
"""
import argparse
import fcntl
import glob
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "autopilot"))
import cutreq  # noqa: E402
import ledger as L  # noqa: E402
import type_status as TS  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fleet"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "autopilot"))
import ot_hub as HUBID  # noqa: E402   COORD-MOVE 12-06: hub identity from one place (intel2 is a remote build host when the hub is elsewhere)
import foreign_drivers as FD  # noqa: E402   COORD-MOVE 12-06: units that still run on the old hub count as alive

LIMIT_PS = -42.0
DEFAULTS = {"mode": "run", "auto": [], "max_per_tick": 6, "max_live": 0, "error_retries": 3, "state_root": "~/coord/lanes/handoff/AUTOLOOP/state",
            "adopt": True, "representatives": {}, "redesign_released": [], "driver_holds": None, "rt": "/srv/opentallas-scratch2/claude/rt/current", "hosts": list(TS.HOSTS)}
WAVE_LIVE = ("RUNNING", "LAUNCHING", "ENQUEUED", "RETRY-INFRA")
UNIT_PREFIX = "al-"
WNS_RES = (r"TT setup estimate (-?\d+(?:\.\d+)?) ps", r"finish-stage TT setup (-?\d+(?:\.\d+)?) ps", r"TT setup (-?\d+(?:\.\d+)?) ps")


# ------------------------------------------------------------------ inputs (pure parsers)
def setup_wns(cause):
    """the measured setup WNS of a TYPE-STATUS cause text, None when it names no number (not a measured setup failure)"""
    for rx in WNS_RES:
        m = re.search(rx, cause or "")
        if m:
            return float(m.group(1))
    return None


def type_rows(text):
    L_ = [ln.split("\t") for ln in text.splitlines() if ln.strip() and not ln.startswith("#")]
    return [dict(zip(L_[0], r)) for r in L_[1:]] if L_ else []


def candidates(rows):
    """-> (setup rows with a measured failure + 'wns', [(row, why)] left out)"""
    got, out = [], []
    for r in rows:
        if r.get("cause_class") != "SETUP":
            continue
        if r.get("die") == "HBM":
            out.append((r, "HBM parked"))
            continue
        w = setup_wns(r.get("cause"))
        if w is None:
            out.append((r, "setup not measured"))
        elif w >= LIMIT_PS:
            out.append((r, "setup passes the limit"))
        elif not r.get("host") or not r.get("kit_dir"):
            out.append((r, "no kit dir"))
        else:
            got.append(dict(r, wns=w))
    return got, out


def name_re(type_id):
    """the type as a path / argument component (col_h9_r0 must not match col_h9_r0_p1)"""
    return re.compile(r"(?<![A-Za-z0-9])" + re.escape(type_id) + r"(?:_\d{10})?(?=[/\s'\"|;:]|$)")


def die_of_path(p):
    m = re.search(r"/kit-wave/([^/\s]+)/", p or "")
    return L.short_die(m.group(1)) if m else ""


def client_hit(die, type_id, lines):
    """a hub ot-run / run-item client (queued jobs included) naming this type, not the loop's own"""
    rx = name_re(type_id)
    for ln in lines:
        if ("ot-run" not in ln and "run-item" not in ln) or L.is_autoloop_kit(ln) or "autoloop.py" in ln:
            continue
        for m in rx.finditer(ln):
            tok = ln[ln.rfind(" ", 0, m.start()) + 1:m.end()]
            if die_of_path(tok) in ("", die):
                return tok[-160:]
    return ""


def noprog_hit(die, type_id, rows):
    for x in rows:
        kit = (x.get("kit") or "").rstrip("/")
        if kit and TS.kit_name(kit) == type_id and die_of_path(kit) in ("", die) and not L.is_autoloop_kit(kit):
            return "%s %s %s" % (x.get("host"), x.get("stage"), kit[-120:])
    return ""


def wave_hit(die, type_id, items):
    for v in items:
        if L.short_die(v.get("die")) != die or v.get("item") != type_id:
            continue
        st, q = v.get("status"), str(v.get("q_status") or "")
        if st in WAVE_LIVE and not (st == "ENQUEUED" and q in ("FAIL", "SIGNED", "CANCELLED", "DONE")):
            return "kit-wave row %s/%s %s" % (st, q or "-", v.get("unit") or v.get("event") or "")
    return ""


def watch_rows(texts):
    out = []
    for text in texts:
        for ln in text.splitlines():
            f = ln.rstrip("\n").split("\t")
            if len(f) >= 5 and not ln.startswith("#"):
                out.append(dict(die=f[0], rx=f[1], lane=f[2], hours=float(f[3]), why=f[4]))
    return out


def watch_hit(die, type_id, watch, post_age_h):
    """post_age_h(lane) -> hours since its last post (None = no post file)"""
    for w in watch:
        if w["die"] != die or not re.fullmatch(w["rx"], type_id):
            continue
        age = post_age_h(w["lane"])
        if age is not None and age <= w["hours"]:
            return "%s: %s" % (w["lane"], w["why"])
    return ""


def held_by_other(row, ctx):
    """-> why another job / lane holds this type now, '' when free"""
    die, t = row["die"], row["type"]
    fix = row.get("fix_in_flight") or ""
    if fix.startswith("live:") and "(AUTOLOOP)" not in fix:
        return "TYPE-STATUS " + fix[:160]
    hit = noprog_hit(die, t, ctx.get("noprog") or [])
    if hit:
        return "NOPROG running " + hit
    hit = wave_hit(die, t, ctx.get("wave") or [])
    if hit:
        return hit
    hit = client_hit(die, t, ctx.get("clients") or [])
    if hit:
        return "hub client " + hit
    return watch_hit(die, t, ctx.get("watch") or [], ctx.get("post_age_h") or (lambda lane: None))


def adapter_for(die, type_id, families_path):
    try:
        return cutreq.lookup_family(die, type_id, families_path)
    except cutreq.CutError as e:
        return {"error": str(e).split("\n")[0]}


def redesign_rows(text):
    return [dict(die=f[0], rx=f[1], family=f[2].strip()) for f in (ln.split("\t") for ln in text.splitlines()) if len(f) >= 3 and not f[0].startswith("#")]


def redesign_family(die, type_id, redesign, cfg):
    """-> the family under redesign this type belongs to, '' when it may loop freely"""
    for w in redesign:
        if w["die"] == die and w["family"] not in cfg["redesign_released"] and re.fullmatch(w["rx"], type_id):
            return w["family"]
    return ""


def representative(family, type_id, cfg):
    """-> the representative entry {type[, host, kit]} when the architects named this type, else None"""
    for e in (cfg["representatives"] or {}).get(family) or []:
        e = {"type": e} if isinstance(e, str) else e
        if e.get("type") == type_id:
            return e
    return None


def rep_sig(rep):
    """identity of an allowlist entry ("-" = not listed): an analysis that stopped before REBUILD is final until it changes"""
    return hashlib.sha256(json.dumps(rep, sort_keys=True).encode()).hexdigest()[:8] if rep else "-"


def reg_of(fp):
    return str(fp or "").split("/")[0]


IN_CALL = ("analyse", "waiting")          # steps of a held type while a driver call of it is outstanding


def in_call(r):
    return r.get("verdict") == "HELD-REDESIGN" and r.get("step") in IN_CALL and bool(r.get("unit"))


def remote_unit_active(host, unit):
    if FD.unit_host(unit):                   # COORD-MOVE 12-06: alive on the old hub (or its registry cannot be read): never "ended"
        return True
    cmd = ["systemctl", "--user", "is-active", unit]
    if not HUBID.is_local(host):
        cmd = ["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", host] + cmd
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return True                          # cannot tell: treat as live
    return p.returncode not in (0, 3, 4) or p.stdout.strip() in ("active", "activating", "deactivating", "reloading")


def rep_busy(rep, ctx):
    """-> why the representative's own kit is busy ('' = free).  Only that kit counts: it is reused, nothing else is launched."""
    kit = (rep.get("kit") or "").rstrip("/")
    if rep.get("unit") and (ctx.get("remote_active") or remote_unit_active)(rep.get("host"), rep["unit"]):
        return "its owner's unit %s on %s is live" % (rep["unit"], rep.get("host"))
    base = os.path.dirname(os.path.dirname(kit)) if "/gen/" in kit else kit
    for x in ctx.get("noprog") or []:
        if base and (x.get("kit") or "").startswith(base):
            return "NOPROG running on its kit: %s %s" % (x.get("host"), x.get("stage"))
    for ln in ctx.get("clients") or []:
        if base and base in ln and "autoloop.py" not in ln:
            return "hub client on its kit"
    return ""


def is_auto(die, family, cfg):
    """True when launching is enabled for this adapter family (autoloop.json "auto")"""
    return bool(family) and (family in cfg["auto"] or "%s/%s" % (die, family) in cfg["auto"])


def decide(rows, ctx, ledger, cfg):
    """-> [decision] for every measured setup failure: action LAUNCH | WATCH | NOADAPTER | NOT-AUTO | HELD-REDESIGN | ACTIVE | DONE | STUCK | ERROR-OUT"""
    got, _ = candidates(rows)
    out = []
    for r in got:
        k = (r["die"], r["type"])
        prev = ledger.get(k) or {}
        d = dict(die=r["die"], type=r["type"], wns=r["wns"], stage=r.get("blocker_stage") or r.get("stage"), host=r["host"], kit=r["kit_dir"],
                 owner=r.get("owner_lane", ""), why="")
        v = prev.get("verdict")
        if v in ("LAUNCHING", "RUNNING"):
            d["action"], d["why"] = "ACTIVE", L.describe(prev)
        elif v in ("PASS", "ADOPTED"):
            d["action"], d["why"] = "DONE", L.describe(prev)
        else:
            hold = redesign_family(r["die"], r["type"], ctx["redesign"], cfg)
            rep = representative(hold, r["type"], cfg) if hold else None
            d["repsig"] = rep_sig(rep)
            if rep:                                   # the driver adopts the owner lane's kit named in the entry: no other private kit
                d["why"] = "representative of %s" % hold
            # the analysis of this kit already stopped before REBUILD (exit 30), under this same allowlist entry
            final = (v == "HELD-REDESIGN" and prev.get("step") == "held" and prev.get("kit") == r["kit_dir"]
                     and str(prev.get("fp") or "").endswith("/" + d["repsig"]))
            held = rep_busy(rep, ctx) if rep else held_by_other(r, ctx)
            fam = adapter_for(r["die"], r["type"], ctx["families"])
            same = (reg_of(prev.get("fp")) == ctx.get("fp") and (prev.get("kit") == r["kit_dir"] or L.is_autoloop_kit(r["kit_dir"])))
            spent = v == "ERROR" and same and int(prev.get("attempts") or 0) >= cfg["error_retries"]
            ok = bool(fam) and "error" not in fam
            if v == "STUCK" and same:
                d["action"], d["why"] = "STUCK", prev.get("note") or "same kit and adapters as the STUCK run"
            elif spent:
                d["action"], d["why"] = "ERROR-OUT", prev.get("note") or "retries used up"
            elif hold and not rep:
                d["action"], d["why"] = "HELD-REDESIGN", "family %s under redesign (OWNER 12-03): no rebuild%s" % (hold, ("; " + held) if held else "")
                d["analyse"] = bool(cfg.get("driver_holds") and ok and is_auto(r["die"], fam.get("family"), cfg) and not held and not final
                                    and not in_call(prev) and r["host"] in cfg["hosts"])
                if ok:
                    d["family"] = fam["family"]
            elif final:
                d["action"], d["why"], d["analyse"] = "HELD-REDESIGN", "representative analysed; waits for a new kit or allowlist entry", False
            elif held:
                d["action"], d["why"] = "WATCH", held
            elif r["host"] not in cfg["hosts"]:
                d["action"], d["why"] = "WATCH", "kit host %s is not a live host" % r["host"]
            elif not ok:
                d["action"], d["why"] = "NOADAPTER", (fam or {}).get("error") or "no family adapter matches"
            else:
                d["action"], d["family"] = "LAUNCH", fam["family"]
                if not is_auto(r["die"], fam["family"], cfg):
                    d["action"], d["why"] = "NOT-AUTO", "family %s is not in the auto list: not launched" % fam["family"]
        out.append(d)
    rank = lambda d: (-TS.RANK.get(d["stage"], 0), -d["wns"], d["die"], d["type"])      # closest to passing first
    return sorted(out, key=rank)


def pick(decisions, cfg, live_now):
    todo = [d for d in decisions if d["action"] == "LAUNCH"] + [d for d in decisions if d.get("analyse")]
    n = cfg["max_per_tick"]
    if cfg["max_live"]:
        n = min(n, max(0, cfg["max_live"] - live_now))
    return todo[:n]


# ------------------------------------------------------------------ gathering
def read_text(p):
    try:
        return open(p, errors="replace").read()
    except OSError:
        return ""


def registry_fp(families_path):
    h = hashlib.sha256()
    for p in [families_path] + sorted(glob.glob(os.path.join(os.path.dirname(families_path), "adapters", "*.py"))):
        h.update(read_text(p).encode())
    return h.hexdigest()[:12]


def hub_clients():
    try:
        p = subprocess.run(["ps", "-eww", "-o", "args="], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return None
    out = p.stdout
    for h in FD.hosts():                     # COORD-MOVE 12-06: clients started before the hub moved still run on the old hub; no answer = cannot tell
        try:
            q = subprocess.run(HUBID.argv(h, "ps -eww -o args="), capture_output=True, text=True, timeout=90)
        except (OSError, subprocess.TimeoutExpired):
            return None
        if q.returncode != 0:
            return None
        out += "\n" + q.stdout
    return [ln[:20000] for ln in out.splitlines() if "ot-run" in ln or "run-item" in ln]


def post_age_fn(coord, now=None):
    def age(lane):
        try:
            return ((now or time.time()) - os.stat(os.path.join(coord, "lanes/posts", lane + ".md")).st_mtime) / 3600.0
        except OSError:
            return None
    return age


def load_cfg(coord):
    cfg = dict(DEFAULTS)
    try:
        cfg.update(json.loads(read_text(os.path.join(coord, "autopilot/autoloop.json")) or "{}"))
    except ValueError as e:
        raise SystemExit("autoloop.json unreadable: %s" % e)
    return cfg


def gather(coord, cfg):
    rt = cfg["rt"]
    families = cfg.get("families") or os.path.join(rt, "tools/autoloop/families.json")
    if not os.path.isfile(families):
        families = os.path.join(HERE, "families.json")
    try:
        wave = list((json.loads(read_text(os.path.join(coord, "autopilot/kit_wave_state.json")) or "{}").get("items") or {}).values())
    except ValueError:
        wave = None
    clients = hub_clients()
    if wave is None or clients is None:
        raise SystemExit("autoloop: kit_wave_state / process list unreadable: cannot rule out a duplicate run, nothing done")
    ts = read_text(os.path.join(coord, "lanes/TYPE-STATUS.tsv"))
    if not ts:
        raise SystemExit("autoloop: no lanes/TYPE-STATUS.tsv")
    watch = watch_rows([read_text(os.path.join(HERE, "watch_seed.tsv")), read_text(os.path.join(coord, "autopilot/autoloop/WATCH.tsv"))])
    redesign = redesign_rows(read_text(os.path.join(HERE, "redesign.tsv")))
    if not redesign:
        raise SystemExit("autoloop: redesign.tsv unreadable or empty: cannot apply the 12-03 redesign hold, nothing done")
    return type_rows(ts), dict(redesign=redesign, noprog=TS.tsv_rows(os.path.join(coord, "lanes/NOPROG.tsv")), wave=wave, clients=clients, watch=watch,
                               post_age_h=post_age_fn(coord), families=families, fp=registry_fp(families))


def live_ready(cfg, ctx):
    """-> '' when the loop can run live, else what is missing"""
    drv = os.path.join(cfg["rt"], "tools/autoloop/autoloop.py")
    if not os.path.isfile(drv):
        return "driver tools/autoloop/autoloop.py not in the runtime"
    try:
        if not cutreq.load_families(ctx["families"])["families"]:
            return "no family adapter registered"
    except cutreq.CutError as e:
        return "families.json bad: %s" % str(e).split("\n")[0]
    p = subprocess.run([sys.executable, drv, "run", "--help"], capture_output=True, text=True, timeout=120)
    if p.returncode or not all(x in p.stdout for x in ("--die", "--type", "--kit")):
        return "autoloop.py run --help does not offer --die --type --kit"
    return ""


def driver_holds(cfg):
    """True once the runtime driver stops a held type before REBUILD itself (exit 30, state HELD-REDESIGN)"""
    if cfg.get("driver_holds") is not None:
        return bool(cfg["driver_holds"])
    return "HELD-REDESIGN" in read_text(os.path.join(cfg["rt"], "tools/autoloop/autoloop.py"))


def launch_block(want, cfg, ctx):
    """-> why nothing may be launched this tick, '' when launches of the auto families are allowed"""
    if want == "dry":
        return "mode dry"
    return live_ready(cfg, ctx)


# ------------------------------------------------------------------ launch / reconcile
def unit_name(die, type_id, now):
    return "%s%s-%s-%d" % (UNIT_PREFIX, die.lower(), hashlib.sha1(type_id.encode()).hexdigest()[:8], int(now))


def launch_argv(d, cfg, unit, log):
    drv = [os.environ.get("OT_AL_PYTHON", "python3"), os.path.join(cfg["rt"], "tools/autoloop/autoloop.py"), "run",
           "--die", d["die"], "--type", d["type"], "--kit", d["kit"], "--host", d["host"], "--root", state_root(cfg)]
    if d["action"] == "HELD-REDESIGN" and not cfg.get("driver_holds"):
        raise ValueError("a held family is never run before the driver stops it before REBUILD (exit 30)")
    sh = "exec >> %s 2>&1; echo AL_START %s; %s; echo AL_RC=$?" % (shlex.quote(log), unit, shlex.join(["env", "OT_LANE=" + L.OWNER] + drv))
    return ["systemd-run", "--user", "--unit", unit, "--collect", "--quiet", "--setenv=PATH=%s" % os.environ.get("PATH", ""), "bash", "-c", sh]


def state_root(cfg):
    return os.path.expanduser(cfg["state_root"])


def lease_path(coord, die, type_id):
    return os.path.join(coord, "autopilot/autoloop/leases", "%s__%s.json" % (die, type_id))


def unit_active(unit):
    if FD.unit_host(unit):                   # COORD-MOVE 12-06
        return True
    p = subprocess.run(["systemctl", "--user", "is-active", unit + ".service"], capture_output=True, text=True, timeout=60)
    return p.stdout.strip() in ("active", "activating", "deactivating", "reloading")


def take_lease(coord, d, unit, active=unit_active):
    p = lease_path(coord, d["die"], d["type"])
    os.makedirs(os.path.dirname(p), exist_ok=True)
    for _ in range(2):
        try:
            fd = os.open(p, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
        except FileExistsError:
            try:
                old = json.loads(read_text(p)).get("unit")
            except ValueError:
                old = None
            if old and active(old):
                return False
            os.replace(p, p + ".stale")
            continue
        with os.fdopen(fd, "w") as f:
            json.dump({"unit": unit, "die": d["die"], "type": d["type"], "kit": d["kit"], "host": d["host"], "t": time.time()}, f)
        return True
    return False


def drop_lease(coord, die, type_id):
    p = lease_path(coord, die, type_id)
    if os.path.exists(p):
        os.replace(p, p + ".done")


def read_state(cfg, die, type_id):
    """the driver's <state_root>/<die>/<type>/autoloop_state.json -> (dict or None, path)"""
    p = os.path.join(state_root(cfg), die, type_id, "autoloop_state.json")
    try:
        return json.loads(read_text(p)), p
    except ValueError:
        return None, ""


def state_fields(st):
    if not isinstance(st, dict):
        return {}
    summ = st.get("summary") if isinstance(st.get("summary"), dict) else {}
    w = st.get("wns_ps", st.get("wns", summ.get("wns_ps")))
    fam = st.get("families") or summ.get("by_family")
    if isinstance(fam, dict):
        fam = ",".join("%s=%s" % (k, v) for k, v in sorted(fam.items()) if v)
    elif isinstance(fam, list):
        fam = ",".join(map(str, fam))
    return {"iter": st.get("iter"), "step": st.get("step"), "wns_ps": w, "families": fam or None, "note": st.get("reason") or st.get("note")}


def exit_code(log_tail):
    m = re.findall(r"^AL_RC=(\d+)", log_tail, re.M)
    return m[-1] if m else None


def judge(active, log_tail):
    """-> (verdict, note) of one driver call; WAIT = exit 10, in progress, call again; HELD = exit 30, stopped before REBUILD"""
    if active:
        return "RUNNING", ""
    rc = exit_code(log_tail)
    if rc in ("0", "10", "20", "30"):
        return {"0": "PASS", "10": "WAIT", "20": "STUCK", "30": "HELD"}[rc], ""
    last = next((ln for ln in reversed(log_tail.strip().splitlines()) if ln.strip() and not ln.startswith("AL_RC")), "")
    return "ERROR", "driver call ended without a verdict (AL_RC=%s): %s" % (rc or "none", last[-200:])


def log_path(unit):
    return os.path.join(os.path.expanduser("~/.local/state/autoloop/logs"), unit + ".log")


def reconcile(coord, cfg, rows, now, active=unit_active, state=read_state, adopt=None):
    """update the rows with a driver call (and adopt PASS rows) in place -> ([event lines], [keys to call again])"""
    events, again = [], []
    for k, r in sorted(rows.items()):
        held = in_call(r)
        if r.get("verdict") in ("LAUNCHING", "RUNNING") or held:
            if active(r["unit"]):
                continue
            st, _ = state(cfg, *k)
            v, note = judge(False, TS._tail(log_path(r["unit"]), 20000))
            f = state_fields(st)
            if note:
                f["note"] = note
            drop_lease(coord, *k)
            if v == "WAIT":
                again.append(k)
                f.pop("note", None)
                f.pop("step" if held else "_", None)
                L.set_row(rows, k[0], k[1], now, verdict="HELD-REDESIGN" if held else "RUNNING", **dict(f, step="waiting") if held else f)
                continue
            if v == "HELD":
                L.set_row(rows, k[0], k[1], now, verdict="HELD-REDESIGN", **dict(f, step="held"))
            else:
                L.set_row(rows, k[0], k[1], now, verdict=v, **f)
            events.append("%s %s/%s iter %s wns %s %s %s %s" % ("HELD-REDESIGN" if v == "HELD" else v, k[0], k[1], rows[k].get("iter") or 0,
                                                               rows[k].get("wns_ps") or "?", r["host"], rows[k].get("families") or "", note[:160]))
        r = rows[k]
        if r.get("verdict") == "PASS" and cfg.get("adopt") and adopt:
            st, spath = state(cfg, *k)
            ok, note = adopt(coord, cfg, r, st, spath)
            if ok:
                L.set_row(rows, k[0], k[1], now, verdict="ADOPTED", note=note)
                events.append("ADOPTED %s/%s %s" % (k[0], k[1], note[:200]))
            elif note != r.get("note"):
                L.set_row(rows, k[0], k[1], now, note=note)
                events.append("ADOPT-PENDING %s/%s %s" % (k[0], k[1], note[:200]))
    return events, again


def call_again(coord, cfg, rows, k, now, run=subprocess.run, active=unit_active):
    """the next call of a loop that returned in progress; a type that fell under the redesign hold meanwhile is only classified"""
    r = rows[k]
    adapter = adapter_for(k[0], k[1], cfg["families_path"]) or {}
    if not is_auto(k[0], adapter.get("family"), cfg):
        return ""                                     # family taken off the auto list: the row waits, nothing is started
    held = r["verdict"] == "HELD-REDESIGN"
    fam = redesign_family(k[0], k[1], cfg.get("redesign_rows") or [], cfg)
    if fam and not representative(fam, k[1], cfg):
        held = True                                   # fell off the allowlist: the driver may only go up to the exact check
        L.set_row(rows, k[0], k[1], now, verdict="HELD-REDESIGN", step="waiting", note="family %s under redesign" % fam)
        r = rows[k]
        if not cfg.get("driver_holds"):
            L.set_row(rows, k[0], k[1], now, step="", unit="")
            return "HELD-REDESIGN %s/%s: loop not continued" % k
    elif held:                                        # newly on the allowlist: the next tick launches it as a representative
        return ""
    d = dict(die=k[0], type=k[1], kit=r["kit"], host=r["host"], action="HELD-REDESIGN" if held else "LAUNCH")
    unit = unit_name(k[0], k[1], now)
    if not take_lease(coord, d, unit, active):
        return ""
    log = log_path(unit)
    os.makedirs(os.path.dirname(log), exist_ok=True)
    L.set_row(rows, k[0], k[1], now, unit=unit)
    L.write(rows, coord)
    p = run(launch_argv(d, cfg, unit, log), capture_output=True, text=True, timeout=120)
    if p.returncode:
        drop_lease(coord, *k)
        return "ERROR %s/%s next call not started: %s" % (k[0], k[1], (p.stderr or "")[-160:])
    return ""


def run_adopt(coord, cfg, r, st, spath):
    import adopt
    return adopt.from_ledger(coord, cfg, r, st, spath)


def post(coord, text):
    try:
        p = subprocess.run(["bash", os.path.join(coord, "bin/post.sh"), L.OWNER, text], capture_output=True, text=True, timeout=300)
        if p.returncode:
            print("autoloop: post failed: %s" % p.stderr[-300:], file=sys.stderr)
    except (OSError, subprocess.TimeoutExpired) as e:
        print("autoloop: post failed: %s" % e, file=sys.stderr)


def launch(coord, cfg, d, rows, fp, now, run=subprocess.run, active=unit_active):
    """lease + ledger row first (a killed tick never launches twice), then the unit -> event line or ''"""
    unit = unit_name(d["die"], d["type"], now)
    if not take_lease(coord, d, unit, active):
        return ""
    log = log_path(unit)
    os.makedirs(os.path.dirname(log), exist_ok=True)
    prev = rows.get((d["die"], d["type"])) or {}
    again = prev.get("verdict") == "ERROR" and reg_of(prev.get("fp")) == fp and prev.get("kit") == d["kit"]
    held = d["action"] == "HELD-REDESIGN"
    L.set_row(rows, d["die"], d["type"], now, verdict="HELD-REDESIGN" if held else "LAUNCHING", iter="0", step="analyse" if held else "start", wns_ps=d["wns"], families=d.get("family"),
              host=d["host"], unit=unit, kit=d["kit"], fp="%s/%s" % (fp, d.get("repsig") or "-"), launched=L.stamp(now), attempts=str((int(prev.get("attempts") or 0) if again else 0) + 1), note="")
    L.write(rows, coord)
    p = run(launch_argv(d, cfg, unit, log), capture_output=True, text=True, timeout=120)
    if p.returncode:
        L.set_row(rows, d["die"], d["type"], now, verdict="ERROR", note="systemd-run rc %d: %s" % (p.returncode, (p.stderr or "")[-200:]))
        L.write(rows, coord)
        drop_lease(coord, d["die"], d["type"])
        return "ERROR %s/%s launch failed" % (d["die"], d["type"])
    return "%s %s/%s wns %s on %s unit %s" % ("ANALYSE-HELD" if held else "LAUNCHED", d["die"], d["type"], d["wns"], d["host"], unit)


DRY_COLS = ("action", "die", "type", "stage", "wns", "host", "family", "owner", "why", "kit")


def dry_text(decisions, left, mode_note, now=None):
    n = {}
    for d in decisions:
        n[d["action"]] = n.get(d["action"], 0) + 1
    summ = "SETUP rows %d measured (+%d left out: %s) | %s" % (
        len(decisions), len(left), ", ".join("%s %d" % (w, sum(1 for _, y in left if y == w)) for w in sorted({y for _, y in left})) or "-",
        ", ".join("%s %d" % kv for kv in sorted(n.items())) or "-")
    per = ", ".join("%s %d" % (die, sum(1 for d in decisions if d["die"] == die and d["action"] in ("LAUNCH", "NOT-AUTO", "NOADAPTER")))
                    for die in sorted({d["die"] for d in decisions}))
    held = ", ".join("%s %d" % (die, sum(1 for d in decisions if d["die"] == die and d["action"] == "HELD-REDESIGN"))
                     for die in sorted({d["die"] for d in decisions if d["action"] == "HELD-REDESIGN"}))
    per = "%s; held for redesign: %s" % (per or "-", held or "-")
    head = "# AUTOLOOP dry list %s PST%s\n# %s\n# free to take (LAUNCH + NOT-AUTO + NOADAPTER) by die: %s\n" % (
        L.stamp(now), (" (not live: %s)" % mode_note) if mode_note else "", summ, per or "-")
    body = "\t".join(DRY_COLS) + "\n" + "".join("\t".join(L._clean(d.get(c, "")) for c in DRY_COLS) + "\n" for d in decisions)
    return head + body, summ, per


LEDGER_VISIBLE = ("WATCH", "NOADAPTER", "NOT-AUTO", "HELD-REDESIGN")      # rows that only show a setup-failing type: nothing owned


def record(ledger, decisions, now):
    """write the not-owned view of every setup-failing type into the ledger (in place); rows that left the list are dropped"""
    for d in decisions:
        k = (d["die"], d["type"])
        prev = ledger.get(k) or {}
        if d["action"] in ("WATCH", "NOADAPTER", "NOT-AUTO"):
            L.set_row(ledger, d["die"], d["type"], now, verdict=d["action"], wns_ps=d["wns"], host=d["host"], kit=d["kit"], unit="", note=d["why"])
        elif d["action"] == "HELD-REDESIGN":
            if in_call(prev):
                L.set_row(ledger, d["die"], d["type"], now, note=d["why"])      # its outstanding call keeps host / kit
            else:
                keep = prev.get("kit") == d["kit"]
                L.set_row(ledger, d["die"], d["type"], now, verdict=d["action"], wns_ps=d["wns"], host=d["host"], kit=d["kit"], note=d["why"],
                          step=None if keep else "", unit=None if keep else "", families=None if keep else "")
    seen = {(d["die"], d["type"]) for d in decisions}
    for k in [k for k, r in ledger.items() if r.get("verdict") in LEDGER_VISIBLE and k not in seen and not in_call(r)]:
        del ledger[k]                                  # no longer a setup failure: the watched job moved it on


def write_list(path, text):
    with open(path + ".tmp", "w") as f:
        f.write(text)
    os.replace(path + ".tmp", path)


def tick(coord, mode=None, now=None, out=None, do_post=False, plan_only=False):
    cfg = load_cfg(coord)
    want = "dry" if plan_only else (mode or cfg["mode"])
    if want == "off":
        print("autoloop: off")
        return 0
    now = now or time.time()
    os.makedirs(os.path.join(coord, "autopilot/autoloop"), exist_ok=True)
    lockf = open(os.path.join(coord, "autopilot/autoloop/tick.lock"), "a")
    try:
        fcntl.flock(lockf, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print("autoloop: another tick is running")
        return 0
    rows, ctx = gather(coord, cfg)
    blocked = launch_block(want, cfg, ctx)
    cfg.update(driver_holds=driver_holds(cfg), redesign_rows=ctx["redesign"], families_path=ctx["families"])
    _, left = candidates(rows)
    path = out or os.path.join(coord, "lanes/AUTOLOOP-DRY.tsv")
    if plan_only:                                      # list only: no ledger row, nothing launched
        text, summ, per = dry_text(decide(rows, ctx, L.read(coord), cfg), left, blocked if want != "dry" else "", now)
        write_list(path, text)
        print(text)
        if do_post:
            post(coord, "STATE [AUTOLOOP/WIRE -> AUTOLOOP, COORD] enqueue DRY list: %s. Free by die: %s. %s" % (summ, per, path))
        return 0
    with L.locked(coord):
        ledger = L.read(coord)
        events, again = reconcile(coord, cfg, ledger, now, adopt=run_adopt)
        if not blocked:
            events += [e for e in (call_again(coord, cfg, ledger, k, now) for k in again) if e]
        L.write(ledger, coord)
        decisions = decide(rows, ctx, ledger, cfg)
        record(ledger, decisions, now)
        L.write(ledger, coord)
        stopped = os.path.exists(os.path.join(coord, "autopilot/autoloop.stop"))
        live_now = sum(1 for r in ledger.values() if r.get("verdict") in ("LAUNCHING", "RUNNING"))
        todo = [] if stopped or blocked else pick(decisions, cfg, live_now)
        started = [e for e in (launch(coord, cfg, d, ledger, ctx["fp"], now) for d in todo) if e]
        L.write(ledger, coord)
    write_list(path, dry_text(decisions, left, blocked, now)[0])
    n = {}
    for r in ledger.values():
        n[r["verdict"]] = n.get(r["verdict"], 0) + 1
    summ = ", ".join("%s %d" % kv for kv in sorted(n.items()))
    print("autoloop %s: auto families %s; launched %d%s%s; ledger: %s" % (
        L.stamp(now), ",".join(cfg["auto"]) or "none", len(started), " (%s)" % blocked if blocked else "", " (stop file)" if stopped else "", summ))
    for e in started + events:
        print(e)
    if started or events:
        post(coord, "STATE [AUTOLOOP -> COORD] %s. %s. Ledger lanes/AUTOLOOP.tsv" % (" | ".join((started + events)[:12]) +
             (" | +%d more" % (len(started + events) - 12) if len(started + events) > 12 else ""), summ))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=("plan", "tick"))
    ap.add_argument("--coord", default=L.default_coord())
    ap.add_argument("--mode", choices=("dry", "off"))
    ap.add_argument("--out")
    ap.add_argument("--post", action="store_true")
    a = ap.parse_args(argv)
    os.environ.setdefault("TZ", "America/Los_Angeles")
    time.tzset()
    return tick(a.coord, a.mode, out=a.out, do_post=a.post, plan_only=a.cmd == "plan")


if __name__ == "__main__":
    sys.exit(main())
