"""host_drain.py -- ONE drain-aware host filter for every launch path (FLOW-OPS-0900 fix 4, FABLE-FLOW-0745 class c).

A host is DRAINING while its scratch free GB is under its admit cap: the per-die dies.<die>.gen_host_min_free_gb of autopilot/kit_wave.json
(intel1 and epyc9 at 250 GB on 11-21, the restore-to-250-GiB rule), max over the dies, plus an optional top-level host_drain {host: GB}.
Before this the cap lived in kit_wave.json only and only the wave gen/place lists read it: ot-run obeyed an explicit --hosts, auto-resign pinned
to the DB host, the wave's frozen spec host lists and restage kept capped hosts, and every filter fell back to the full list when all were capped.

Readers: ot-run (refuses a job pinned only to draining hosts; drops them from a host list; --status prints DRAINING), kit_wave (gen hosts, the
place re-check, queued-wait repick, private-spec --host), auto_resign (DB host draining -> the staged any-host form).
Rule kept from the review: a job whose --dir already holds data on that host still runs there (no rail removed; memory admission, disk floors,
delete guard and OOM protection are untouched)."""
import json, os, socket, subprocess, sys, time

HUB = os.environ.get("OT_HUB_NAME", "intel2")
HUB_HOSTNAME = "tolerant-swine"      # as ot_m12_hold.HUB_HOSTNAME
DEFAULT_KIT_WAVE_JSON = os.path.expanduser("~/coord/autopilot/kit_wave.json")
KIT_WAVE_JSON = os.path.expanduser(os.environ.get("OT_KIT_WAVE_JSON", "~/coord/autopilot/kit_wave.json"))
CACHE = os.path.expanduser(os.environ.get("OT_DRAIN_CACHE", "~/.cache/ot-run/drain_caps.json"))
CACHE_S = int(os.environ.get("OT_DRAIN_CACHE_S", "60"))   # FLOW-OPS-1300 (FABLE-FLOW-1240 d): was 600 s, an undrain took up to 10 min to be seen off the hub
CACHE_OLD_S = 900     # a cached copy older than this is not trusted alone when the hub does not answer
_LOCAL_CAPS = (None, {})
_SAID = set()
REMOTE_PY = ("import json,os;c=json.load(open(os.path.expanduser('~/coord/autopilot/kit_wave.json')));"
             "print(json.dumps({'dies':{k:{'gen_host_min_free_gb':(v or {}).get('gen_host_min_free_gb') or {}} for k,v in (c.get('dies') or {}).items()},'host_drain':c.get('host_drain') or {}}))")


def caps_from_cfg(cfg):
    """{host: cap GB} = max over dies of gen_host_min_free_gb, and top-level host_drain.  Pure."""
    out = {}
    srcs = [(d or {}).get("gen_host_min_free_gb") or {} for d in ((cfg or {}).get("dies") or {}).values()] + [(cfg or {}).get("host_drain") or {}]
    for m in srcs:
        for h, v in m.items():
            try:
                v = int(v)
            except (TypeError, ValueError):
                continue
            if v > 0:
                out[h] = max(out.get(h, 0), v)
    return out


def _say(text):
    """one loud line per process and text on stderr"""
    if text not in _SAID:
        _SAID.add(text)
        sys.stderr.write("host_drain: WARNING: " + text + "\n")


def _file_caps():
    """caps of the local KIT_WAVE_JSON, None when it cannot be read"""
    global _LOCAL_CAPS
    try:
        with open(KIT_WAVE_JSON) as config:
            # One wave tick can check the same multi-megabyte config per candidate.
            # Identify the opened file so atomic replacement invalidates the parse.
            st = os.fstat(config.fileno())
            key = (KIT_WAVE_JSON, st.st_dev, st.st_ino, st.st_mtime_ns, st.st_ctime_ns, st.st_size)
            parsed_key, caps = _LOCAL_CAPS
            if parsed_key != key:
                caps = caps_from_cfg(json.load(config))
                _LOCAL_CAPS = key, caps
            return caps.copy()
    except (OSError, ValueError, TypeError, AttributeError):
        return None


def load_caps(now=None, fetch=None):
    """caps from the hub's kit_wave.json: read directly on the hub (or where $OT_KIT_WAVE_JSON names a file), elsewhere fetched by ssh and cached CACHE_S.
    DRAIN-OFFHUB 12-25 (FLEET): the workstation holds an old checkout with this file, so the hub was never asked and its drains were not seen; off the hub a file at the
    default path is not the hub's.  Hub unreachable: a cached copy up to CACHE_OLD_S old is used; an older or missing one is said on stderr, and the stricter of every
    limit known here (old copy, local file) holds."""
    now = time.time() if now is None else now
    if KIT_WAVE_JSON != DEFAULT_KIT_WAVE_JSON or socket.gethostname().split(".")[0] == HUB_HOSTNAME:
        caps = _file_caps()
        if caps is not None:
            return caps
    cached, age = None, None
    try:
        c = json.load(open(CACHE))
        cached, age = c.get("caps") or {}, now - float(c.get("t", 0))
        if caps_from_cfg({"host_drain": cached}) != cached:          # not {host: GB > 0} as written here: damaged, counts as no copy
            raise ValueError("damaged drain cache")
        if 0 <= age < CACHE_S:
            return cached
    except (OSError, ValueError, TypeError, AttributeError):
        cached = None
    try:
        if fetch is None:
            r = subprocess.run(["ssh", "-o", "ControlPath=none", "-o", "ConnectTimeout=10", "-o", "BatchMode=yes", HUB, "python3", "-I", "-c", repr(REMOTE_PY)],
                               capture_output=True, text=True, timeout=30)
            txt = r.stdout if r.returncode == 0 else ""
        else:
            txt = fetch()
        caps = caps_from_cfg(json.loads(txt)) if txt.strip() else None
    except (OSError, ValueError, TypeError, AttributeError, subprocess.SubprocessError):
        caps = None
    if caps is None:
        if cached is not None and 0 <= age <= CACHE_OLD_S:
            return cached
        local = _file_caps()
        known = [m for m in (cached, local) if m]
        out = {h: max(m.get(h, 0) for m in known) for h in sorted({h for m in known for h in m})}
        what = "no copy of its drain limits is cached here" if cached is None else "the cached drain limits are %.0f min old" % (age / 60)
        _say("the hub (%s) does not answer and %s; %s" % (HUB, what, "using the stricter of the limits known here: " + json.dumps(out) if out else
                                                          "NO host limits are known, only the disk floor + margin holds a host back"))
        return out
    try:
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        tmp = CACHE + f".{os.getpid()}"
        json.dump({"t": now, "caps": caps}, open(tmp, "w"))
        os.replace(tmp, CACHE)
    except OSError:
        pass
    return caps


# FLOW-OPS-1300 / FABLE-FLOW-1900 (COORD URGENT 11-21: the 18:22-18:40 burst put 48 of 57 gens on drained hosts, epyc10 72 -> 35 GB under its floor; the
# drain was a hand-set 9999 cap that the gen pick never read).  The drain is COMPUTED for every host: a host whose scratch free GB is under
# floor + margin takes no new job dir.  floor = ot-run's scratch disk floor (OT_RUN_SCRATCH_DISK_FLOOR_GB[_HOSTS], default 50, never below 50),
# margin = OT_DRAIN_MARGIN_GB (default 40: room for the gens a burst starts before the next free-disk read).  A hand cap (gen_host_min_free_gb,
# host_drain) still raises it.  This module is THE admission function: ot-run, the wave gen-host pick and the wave hold all call draining() / admit().
HARD_FLOOR_GB = 50
DRAIN_MARGIN_GB = int(os.environ.get("OT_DRAIN_MARGIN_GB", "40"))


def floor_of(host):
    """ot-run's scratch disk floor for host (same env and the same 50 GB minimum as ot-run clamp_floor)"""
    per = {}
    for x in os.environ.get("OT_RUN_SCRATCH_DISK_FLOOR_GB_HOSTS", "").split(","):
        k, _, v = x.partition("=")
        try:
            per[k.strip()] = int(v)
        except ValueError:
            pass
    try:
        base = int(os.environ.get("OT_RUN_SCRATCH_DISK_FLOOR_GB", "50"))
    except ValueError:
        base = HARD_FLOOR_GB
    return max(HARD_FLOOR_GB, per.get(host, base))


def cap_of(caps, host, hub=HUB, computed=True):
    """the admit cap of host: max(hand cap, floor + margin).  computed=False = the hand cap only (old meaning)."""
    hand = int(caps.get(host) or (caps.get(hub) if host == "localhost" else 0) or 0)
    if not computed or os.environ.get("OT_DRAIN_COMPUTED", "1") == "0":
        return hand
    return max(hand, floor_of(host) + DRAIN_MARGIN_GB)


def admit(host, free_gb, need_gb=0, caps=None, hub=HUB):
    """-> (True, "") when host may take a new job dir needing need_gb, else (False, reason).  free_gb None = unknown = admitted."""
    if free_gb is None:
        return True, ""
    c = cap_of(caps if caps is not None else load_caps(), host, hub)
    if int(free_gb) - int(need_gb or 0) < c:
        return False, f"{host} DRAINING ({int(free_gb)} GB scratch free{', need %d' % need_gb if need_gb else ''}; cap {c} = max(hand cap, floor {floor_of(host)} + margin {DRAIN_MARGIN_GB}))"
    return True, ""


def draining(caps, free_gb, hub=HUB):
    """{host: (free, cap)} for hosts whose scratch free GB is under their cap.  free_gb {host: GB or None}; unknown free = not draining.  Pure."""
    out = {}
    for h, f in (free_gb or {}).items():
        c = cap_of(caps, h, hub)
        if c and f is not None and int(f) < c:   # FLOW-OPS-1300: c includes the computed floor + margin
            out[h] = (int(f), c)
    return out


def draining_from_status(caps, stt, hub=""):
    """same, from kit_wave.parse_otrun_status rows ({host: {scratch_gb}}; the hub is 'localhost' there)"""
    free = {}
    for h, v in (stt or {}).items():
        name = hub if (h == "localhost" and hub) else h
        free[name] = (v or {}).get("scratch_gb")
    return draining(caps, free, hub or HUB)


def describe(dr):
    return ", ".join(f"{h} DRAINING ({f} of {c} GB scratch free)" for h, (f, c) in sorted(dr.items()))


def filter_hosts(hosts, dr, keep=lambda h: False):
    """-> (kept, dropped): draining hosts are dropped unless keep(h) (the job's --dir already holds data there).  NO fall-back to the full list:
    an empty result means refuse / hold, never 'use the capped host anyway' (the bypass of the 11-21 filters)."""
    kept, dropped = [], []
    for h in hosts:
        (dropped if h in dr and not keep(h) else kept).append(h)
    return kept, dropped


def refusal(hosts, dr, alternatives):
    alt = [h for h in alternatives if h not in dr and h not in hosts]
    return (f"every requested host is draining: {describe({h: dr[h] for h in hosts if h in dr})}; a draining host takes no new job dir until its scratch is back over "
            f"its cap (dies.<die>.gen_host_min_free_gb in autopilot/kit_wave.json); a job whose --dir already holds data there still runs. Use --hosts "
            + (",".join(alt) if alt else "<another build host>"))
