#!/usr/bin/env python3
"""route_bind: tie the router's DRC record to the exact final database a sign-off signs (SIGNOFF-INTEG A 12-03).

The sign-off's DRC count is the router's own report.  A database edited after detail routing without a re-route kept the old count
(dsfd_node_NNfd 673d5d49: SIGNED with 3 real Lef58EolKeepOut markers).  signoff.py calls bind() for every sign-off, which measures
the DRC of such a database again.  It is a measurement, never a gate (OWNER 12-03: signed off = timing pass, DRC 0, detailed route
in the web explorer; nothing blocks on a missing record).  Order:

  1 seed = a routed checkpoint beside the signed database that is ANCHORED: the sha1 ORFS printed for the pre-hook router database
    (OT_PREHOOK_ODB, route_rule.py) or, only when every post-route hook merely reads, for 5_2_route.odb; or a router receipt whose
    report and log files still hash to what it states
  2 signed database byte-identical to the seed                                  -> BOUND-IDENTICAL, the router count stands
  3 a receipt (route_binding.json beside the database, or an earlier sign-off record of the kit) names the sha256 of the signed
    database and its evidence files verify and re-count (router and sign-off receipts only: a post-edit receipt carries no open
    check)                                                                      -> BOUND-RECEIPT
  4 routed-geometry digest of seed and signed database equal (route_digest.py)  -> BOUND-GEOMETRY, the router count stands
  5 else drt::check_drc on both (ADDED = final - seed, as a multiset), an open check of every signal net and check_antennas on the
    signed database: count = report count + added + open nets                   -> RECHECKED
  3b cheap pre-test, no container (flow_unedited): 5_2_route.odb is the anchored router output, no ECO tool left a copy or a
    receipt, the fill checkpoints are the ones their logs name and 6_final.odb dates from the flow's report step
                                                                                -> FLOW-UNEDITED, the router count stands, no digest
  6 no seed and no receipt, ONLY with OT_ROUTE_BIND_ITER0=1, and REPORT ONLY (the verdict stays the router's record: on 512 counted
    databases this check flagged 8 beside the 1 proven bad, 6 of them one VDD-vs-clock-root M3 marker): one detailed_route -droute_end_iter 0 on the signed database; markers and open nets count; a zero
    count is accepted only when the iteration changed no geometry.  The only markers set aside: M1/M2 Metal Spacing at a CLOCK or
    non-default-rule net (database attributes) where the measured geometry keeps the default spacing (exempt()).  Re-used for the
    same database, image and binding code                                       -> RECHECKED-ROUTER-ITER0
  otherwise (no memory, no time, no module, no usable database)                 -> UNBOUND: the sign-off's DRC verdict is what the
    router record gives, and the record carries the reason and the warning route_rule.WARN (route_sweep.py lists them)
(A bare check_drc is not comparable with zero: it marks same-net line ends on clean routes.)
The whole call has one wall-time budget: 30 min, OT_ROUTE_BIND_BUDGET_S (the ECO flows, which know they edited, ask for 3 h).
OT_ROUTE_BIND=off: UNBOUND "off".

MEMORY.  The sessions run after the timing corners, inside the memory the sign-off job was admitted with (their containers are
capped at it).  Nothing starts that is known not to fit, and an OOM kill is reported as one: UNBOUND "re-check needs N GB"
(binding.need_gb), for whoever measures it later.  A clean kit needs only the geometry digest.
Measured 12-03 (peak container memory; wall times on loaded 96-128 thread hosts):
  6_final.odb   digest                 check_drc (per database)   router iteration 0
    4.5 MB      0.14 GB      8 s         1.0 GB      3 s            -
   14-20 MB        -                        -                      1.8-2.3 GB    60-110 s
     94 MB         -                        -                      11.5 GB       280 s
  112-117 MB    0.55 GB    318 s(*)     21 GB      125 s             -
    214 MB      0.89 GB    341 s(*)     18 GB      170 s             -
    957 MB      9.9 GB     1007 s(+)   22 GB     1315 s      20.8 GB      2410 s (**)
   1.99 GB     20.4 GB    2168 s     28 GB     3040 s         32 GB     2411 s   (its metal digest 9.8 GB, 890 s)
  (*) with the open check of every signal net.  (+) equal digests, 2.5 million filler instances, no open check.
  (**) the layer variant that completed (M2-M9); the first variant ran 194 s at 10.7 GB without completing.
  That (957 MB) database passed: 75 markers, all clock/NDR-exempt, metal equal, 0 open nets; its before/after digest took 4.6 GB, 390 s.
  Whole binding: 957 MB without a checkpoint about 48 min, 1.99 GB about 60 min -- both beyond the 30 min default budget.

CLI:  route_bind.py check --odb WRITTEN.odb --image IMG     obstruction-free router check-only of a written database
      route_bind.py measure --odb DB --drc-rpt RPT --receipt route_binding.json --image IMG   MEASURE-1223: measurement + verdict of every exemption-eligible
                                                         marker on an EXISTING database (one geometry digest; no router, no receipt)
      route_bind.py receipt --odb ROUTED.odb --drc-rpt RPT --log ROUTE.log --tool NAME     a tool that RE-ROUTED a database
      route_bind.py status --base RESULTS_BASE [--kit KIT]                                 which checkpoint is anchored"""
import argparse
import datetime
import fcntl
import glob
import hashlib
import itertools
import json
import math
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import post_edit_drc as PED  # noqa: E402
import route_geom as G  # noqa: E402
import route_prehook as RP  # noqa: E402
import route_bind_need as RBN  # noqa: E402
import route_rule as RULE  # noqa: E402

SCHEMA = RULE.SCHEMA
RECEIPT = "route_binding.json"
WRITER = "route_bind"                           # entries[].written_by of every entry this module wrote itself (receipt guard 12-18)
OBSTRUCTION_SRC = re.compile(r"(?<![\w/])obstruction:")   # the router's source kind of a blockage ("srcs: net:a obstruction:"), not a net / instance name
COUNT_LINE = re.compile(r"(?:\[INFO DRT-0199\]\s+Number of violations =|OT_ECO2 DRT violations)\s*(\d+)", re.M)   # the router's (eco2's) count line, any prefix
LAST_COUNT = "OT_LAST_COUNT_LINE: "     # evidence log: the last count line of the whole log when the 64 KiB tail does not hold one
ROUTED_COPY = "5_2_route.odb.routed"          # where an editing tool keeps the router's own database when it replaces 5_2_route.odb
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
VERIFIED = RULE.VERIFIED
UNBOUND = "route DRC record not bound to the final database"
LOG_HASH = re.compile(r"^5_2_route\s+\.odb\s+\S+\s+\S+\s+([0-9a-f]{20})\s*$", re.M)
LOG_TAIL = 65536
DIGEST_FILES = ("route_digest.py", "route_geom.py")
# GB to admit each session with, by 6_final.odb size: the table and need_gb() live in route_bind_need.py (shared with ot-run's ot_mem_guard, 12-23).
NEED = RBN.NEED
TOOL_FILES = ("route_bind.py", "route_digest.py", "route_geom.py", "route_rule.py")      # an iteration-0 result is re-used only by the same code
# highest layer any signal wire of the database uses (DEF NETS section), at least M3: the router iteration's top layer
TOP_AWK = ('/^NETS /{f=1} /^END NETS/{f=0} f{for(i=1;i<NF;i++)if(($i=="ROUTED"||$i=="FIXED"||$i=="COVER"||$i=="NOSHIELD"||$i=="NEW")&&$(i+1)~/^M[0-9]+$/)'
           '{n=substr($(i+1),2)+0;if(n>m)m=n}} END{if(m<3)m=3;print m}')
# FIXED-WIRES 12-25 (COORD, QC-SIGN-A): the router's own check does not judge spacing between two wires of type FIXED (OpenROAD 26Q3-1510: 12 nm between two M3
# wires, 18 nm required: FIXED-FIXED not reported, FIXED-ROUTED and ROUTED-ROUTED reported; drt::check_drc reports all three).  Signal nets and wire
# paths per type, from the DEF the script writes anyway: "OT_WIRE_TYPES FIXED <nets> <paths>".
WIRE_TYPES_AWK = ('/^NETS /{f=1} /^END NETS/{f=0} f{if($1=="-"){n++;t=""} for(i=1;i<=NF;i++){if($(i-1)=="+"&&$i~/^(ROUTED|FIXED|COVER|NOSHIELD)$/){t=$i;p[t]++;'
                  'if(h[t]!=n){h[t]=n;c[t]++}}else if($i=="NEW"&&t!="")p[t]++}} END{for(t in c)print "OT_WIRE_TYPES",t,c[t],p[t]}')
ITER0_TCL = """read_db /in/final.odb
set f [open /w/ndr.txt w]
foreach n [[ord::get_db_block] getNets] {
  set r [$n getNonDefaultRule]
  if {[$n getSigType] eq "CLOCK" || ($r ne "NULL" && $r ne "")} { puts $f [$n getName] }
}
close $f
set top @TOP@
if {$top eq "auto"} {
  write_def /w/top.def
  set top M[exec awk {@AWK@} /w/top.def]
  puts [exec awk {@TYPES@} /w/top.def]
  file delete /w/top.def
}
puts "OT_TOP_LAYER $top"
set_routing_layers -signal M2-$top -clock M2-$top
detailed_route -droute_end_iter 0 -output_drc /w/iter0.drc.rpt -verbose 1
if {[catch {check_antennas} n]} { puts "OT_ANT_ERROR $n" } else { puts "OT_ANT_NETS $n" }
write_db /w/after.odb
puts OT_ITER0_DONE
"""
_SERIAL = itertools.count()


ITER0_NOTE = "router iteration 0 without a router checkpoint: %d findings, REPORT ONLY (the DRC verdict is the router's record)"
BUDGET_S = 1800             # wall time of the whole binding of one sign-off (OT_ROUTE_BIND_BUDGET_S)
ECO_BUDGET_S = 10800        # what the ECO flows ask for: they know their database was edited


class Budget(RuntimeError):
    """the binding used up its wall time"""


class Refused(ValueError):
    """check_only refuses the database for a named reason (code: obstructions, base-sha-mismatch, base-missing,
    base-unanchored, base-counted); main() prints it as
    one ROUTE_BIND REFUSED line and exits 3"""

    def __init__(self, code, text):
        super().__init__(text)
        self.code = code


class RecheckTimeout(RuntimeError):
    """a re-check session ran past its wall-time limit (OT_RECHECK_TIMEOUT_S): the run was KILLED, so there is no DRC result of any kind.
    State TIMEOUT; main() prints one ROUTE_BIND TIMEOUT line and exits 4, bind() records it as unbound. Never a verdict."""


class Oom(RuntimeError):
    """the re-check does not fit the sign-off job's memory; need = GB to admit it with"""

    def __init__(self, text, need):
        super().__init__("re-check needs %d GB: %s" % (need, text))
        self.need = need


need_gb = RBN.need_gb


def _hash(path, algo):
    h = hashlib.new(algo)
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def sha256(path):
    return _hash(path, "sha256")


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def n_markers(text):
    return len(re.findall(r"violation type", text))


def route_log(base):
    """logs/.../base/5_2_route.log of a results base (<x>/results/<platform>/<design>/base), else None"""
    p = Path(base).resolve().parts
    for i in range(len(p) - 4, -1, -1):
        if p[i] == "results":
            q = Path(*p[:i], "logs", *p[i + 1:], "5_2_route.log")
            return q if q.is_file() else None
    return None


def log_text(base):
    lg = route_log(base)
    return None if lg is None else lg.read_text(errors="replace")


def logged_route_sha1(base):
    h = LOG_HASH.findall(log_text(base) or "")
    return h[-1] if h else None


# ---- post-route hooks ------------------------------------------------------------------------------------------------
def _host_path(p, kit):
    if not kit:
        return None
    if p.startswith("/work/"):
        return Path(kit) / p[len("/work/"):]
    if p.startswith("/src/"):
        return Path(kit) / "src" / p[len("/src/"):]
    return None


def audit_hook(path, kit, depth=0):
    """is this hook file one that only reads: listed by content, or nothing but `source` of such files"""
    f = _host_path(path, kit)
    if f is None or not f.is_file() or depth > 4:
        return False
    if RULE.sha256_file(f) in RULE.AUDIT_HOOKS:
        return True
    lines = [x.strip() for x in f.read_text(errors="replace").splitlines() if x.strip() and not x.strip().startswith("#")]
    return bool(lines) and all(len(x.split()) == 2 and x.split()[0] == "source" and audit_hook(x.split()[1], kit, depth + 1) for x in lines)


def post_route_hooks(base, kit):
    """POST_DETAIL_ROUTE hooks of the route that wrote this base: the files the route log sources after detailed_route, and the
    kit config's declaration -> [paths]"""
    out = []
    t = log_text(base) or ""
    m = re.search(r"^detailed_route ", t, re.M)
    if m:
        out += re.findall(r"^source (\S+\.tcl)\s*$", t[m.start():], re.M)
    if kit and (Path(kit) / "config.mk").is_file():
        decl = re.findall(r"^[ \t]*(?:override[ \t]+)?(?:export[ \t]+)?POST_DETAIL_ROUTE_TCL[ \t]*[:+?]?=[ \t]*(\S+)",
                          (Path(kit) / "config.mk").read_text(errors="replace"), re.M)
        last = decl[-1] if decl else None
        if last and os.path.basename(last) == RP.NAME:      # a kit wrapped after this route ran: what the route sourced is its original
            if not any(os.path.basename(x) == RP.NAME for x in out):
                last = RP.original_of(kit) or last
        if last and not any(os.path.basename(last) == os.path.basename(x) for x in out):
            out.append(last)
    return list(dict.fromkeys(out))


# ---- receipts --------------------------------------------------------------------------------------------------------
def receipts(base):
    try:
        d = json.loads((Path(base) / RECEIPT).read_text())
        return [e for e in d["entries"] if isinstance(e, dict)] if d.get("schema") == SCHEMA else []
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return []


def log_tail(log_path):
    with open(log_path, "rb") as f:
        f.seek(max(0, os.path.getsize(log_path) - LOG_TAIL))
        return f.read()


def write_evidence(directory, odb_sha, rpt_text, log_path):
    """the DRC report and the router-log tail a receipt rests on, stored beside it -> evidence record"""
    directory = Path(directory)
    stem = "route_binding.%s" % odb_sha[:16]
    tail = log_tail(log_path)
    if not COUNT_LINE.search(tail.decode(errors="replace")):          # the clean line may lie before the tail: carry it along
        last = None
        with open(log_path, "rb") as f:
            for ln in f:
                if COUNT_LINE.search(ln.decode(errors="replace")):
                    last = ln.decode(errors="replace").strip()
        if last:
            tail += ("\n" + LAST_COUNT + last + "\n").encode()
    out = {}
    for key, name, data in (("rpt", stem + ".drc.rpt", rpt_text.encode()), ("log", stem + ".router.log", tail)):
        tmp = directory / (name + ".tmp%d" % os.getpid())
        tmp.write_bytes(data)
        os.replace(tmp, directory / name)          # a new file: never written through a hard link
        out[key], out[key + "_sha256"] = name, hashlib.sha256(data).hexdigest()
    return out


def evidence_count(directory, ev):
    """re-count a receipt's evidence -> DRC markers in its report, or None when a file is missing or changed"""
    try:
        for key in ("rpt", "log"):
            if os.path.basename(ev[key]) != ev[key] or sha256(Path(directory) / ev[key]) != ev[key + "_sha256"]:
                return None
        return n_markers((Path(directory) / ev["rpt"]).read_text(errors="replace"))
    except (OSError, KeyError, TypeError):
        return None


EXEMPT_RULE = "route_bind.exempt M1/M2 Metal Spacing clock/NDR, measured gap >= default spacing"
# HEAD-REBUILD 12-22 (hd_spn): the same class above M2 is exempt only where the measured gap meets ALL default rules of the layer
EXEMPT_RULE_ANY = ("route_bind.exempt Metal Spacing clock/NDR on any metal layer, measured gap >= the layer's default rules "
                   "(spacing, corner spacing, end-of-line end-to-end), signal against supply included")


def exempt_rule_of(markers):
    """the exempt_rule text a receipt must carry: the old M1/M2 text when every exempt marker is on M1/M2, else the any-layer text"""
    return EXEMPT_RULE_ANY if any((G.parse_marker(m) or {}).get("layer") not in ("M1", "M2") for m in markers) else EXEMPT_RULE


EXEMPT_KEYS = ("markers_total", "markers_exempt", "exempt_nets", "exempt_first", "exempt_rule", "measured", "special_nets")


def exempt_fault(e, text):
    """why an entry's claim that markers were exempt is not believed, else None (TOOLING-F 12-19, review 401).  Only a router entry
    (route_bind check) may carry the claim: any other kind with an exemption field is refused.  The claim is RE-DERIVED from the
    report: the entry stores the database's special nets that the report names (special_nets) and the measured geometry of every
    exempt marker (measured); the very exempt() the check used must pass exactly the markers the entry lists, with exactly the nets,
    first markers and counts it states.  Editing drc / markers_exempt / which markers / the measurement / the net list breaks it.
    (What no stored file can prove is that the measured values themselves were measured: a receipt forged consistently in every
    field, with a legal-looking gap for a real marker, is the one thing a re-derivation cannot see.)"""
    if not any(k in e for k in EXEMPT_KEYS):
        return None
    if e.get("kind") != "router":
        return "a %r entry carries exemption fields (%s): only route_bind check may" % (
            e.get("kind"), ", ".join(k for k in EXEMPT_KEYS if k in e))
    x = e.get("markers_exempt")
    if not isinstance(x, int) or isinstance(x, bool) or x <= 0:
        return "markers_exempt %r is not a positive count" % (x,)
    if any(type(e.get(k)) is not int for k in ("markers_total", "drc", "violations")):
        return "exemption counts must be integers"
    if e.get("markers_total") != e["drc"] + x:
        return "markers_total %r is not drc %r + markers_exempt %d" % (e.get("markers_total"), e.get("drc"), x)
    sp, ms = e.get("special_nets"), e.get("measured")
    if not isinstance(sp, list) or not sp or not all(isinstance(n, str) for n in sp) or not isinstance(ms, list) or not ms:
        return "%d exempt markers claimed without the special nets / measured gaps they rest on" % x
    meas = {}
    for d in ms:
        if not isinstance(d, dict) or not isinstance(d.get("marker"), str) or d["marker"] in meas:
            return "measured entry %r is not one measurement of one marker" % (d,)
        # Receipt JSON is untrusted. Check types before exempt() evaluates truth and ordering.
        if "inst_on_net" in d and type(d["inst_on_net"]) is not bool:
            return "inst_on_net must be a boolean"
        if "pairs_ok" in d and type(d["pairs_ok"]) is not bool:
            return "pairs_ok must be a boolean"
        for field in ("gap", "spacing", "rule_min", "pair_need"):
            if field in d:
                v = d[field]
                if type(v) not in (int, float) or v < 0 or (isinstance(v, float) and not math.isfinite(v)):
                    return "%s must be a finite nonnegative measurement" % field
        meas[d["marker"]] = {k: v for k, v in d.items() if k != "marker"}
    found = PED.drc_markers(text)
    derived = {m for m in found if exempt(m, meas.get(m), set(sp), any_layer=True)}
    if set(meas) != derived:
        return "re-derived from the report, exempt() passes %d marker(s) and the receipt lists %d (%s)" % (
            len(derived), len(meas), "swapped, forged or missing measurement / net" if derived != set(meas) else "")
    n = sum(found[m] for m in derived)
    if n != x or sum(found.values()) != e["markers_total"]:
        return "re-derived from the report: %d exempt of %d markers, the receipt says %d of %s" % (
            n, sum(found.values()), x, e.get("markers_total"))
    nets = sorted({k_n for m in derived for k, k_n in G.parse_marker(m)["srcs"] if k == "net"})
    if e.get("exempt_nets") != nets:
        return "exempt_nets %r is not the nets of the re-derived exempt markers %r" % (e.get("exempt_nets"), nets)
    if e.get("exempt_first") != sorted(m for m in derived for _ in range(found[m]))[:20]:
        return "exempt_first is not the first re-derived exempt markers"
    want = exempt_rule_of(derived)
    if e.get("exempt_rule") != want:
        return "exempt_rule is not %r" % want
    return None


def check_antenna_count(log):
    """Return the completed check-only session's measured net count, or None for absent or conflicting evidence."""
    lines = [line.strip() for line in log.splitlines()
             if any(tag in line for tag in ("ANT-0001", "ANT-0002", "OT_ANT_", "OT_CHECK_DONE"))]
    if len(lines) != 4 or lines[-1] != "OT_CHECK_DONE":
        return None
    nets = re.fullmatch(r"\[INFO ANT-0002\] Found ([0-9]{1,10}) net violations\.", lines[0])
    pins = re.fullmatch(r"\[INFO ANT-0001\] Found ([0-9]{1,10}) pin violations\.", lines[1])
    result = re.fullmatch(r"OT_ANT_NETS ([0-9]{1,10})", lines[2])
    if not (nets and pins and result):
        return None
    n, p = int(nets[1]), int(pins[1])
    if int(result[1]) == n and p >= n and bool(p) == bool(n):
        return n
    return None


def fault(directory, e):
    """why a receipt entry is NOT believed -> (field, file, reason), or None when it stands (receipt guard 12-18).  Applies to NEW
    sign-offs: an earlier sign-off record is read as it was written (find_receipt, kind "record").
      written_by   the entry was not written by this tool (a hand-written or lane-written receipt)
      evidence     the report or log file is missing, changed (sha256), empty without the router's own "Number of violations = 0",
                   or holds no violation table; the entry's report_sha256 / count disagree with the file
      obstruction  the report shows a blockage as a marker source that the final database does not hold (receipt kind router)"""
    f = str(Path(directory) / RECEIPT)
    if e.get("written_by") != WRITER:
        return "written_by", f, "%r, not %r: a receipt only route_bind.py writes" % (e.get("written_by"), WRITER)
    ev = e.get("evidence")
    if not isinstance(ev, dict):
        return "evidence", f, "no evidence record"
    try:
        paths = {}
        for key in ("rpt", "log"):
            name = ev[key]
            paths[key] = Path(directory) / name
            if os.path.basename(name) != name or not paths[key].is_file():
                return "evidence.%s" % key, str(paths[key]), "file missing"
            if sha256(paths[key]) != ev[key + "_sha256"]:
                return "evidence.%s_sha256" % key, str(paths[key]), "sha256 differs from the receipt"
        text = paths["rpt"].read_text(errors="replace")
        tail = paths["log"].read_text(errors="replace")
    except (OSError, KeyError, TypeError):
        return "evidence", f, "evidence record unreadable"
    bad = exempt_fault(e, text)
    if bad:
        return "markers_exempt", f, bad
    if e.get("kind") == "router":
        check_only_log = "OT_CHECK_DONE" in tail or e.get("tool") == "route_bind check-only"
        if e.get("antenna") is not None and check_only_log:
            if type(e["antenna"]) is not int or check_antenna_count(tail) != e["antenna"]:
                return "antenna", str(paths["log"]), "check-only antenna count disagrees with the saved router log"
        wb, named = e.get("work_box"), box_size_of(tail)       # WORKBOX-1222: receipt and saved log name the same box size
        if wb is not None or named is not None:
            if not isinstance(wb, dict) or wb.get("size") not in BOX_SIZES or wb.get("size") != named or wb.get("offset") != 0 \
                    or wb.get("reason") != "DRT-1231" or not wb.get("tried") \
                    or not all(isinstance(x, dict) and x.get("pin") and isinstance(x.get("size"), int) for x in wb["tried"]):
                return "work_box", str(paths["log"]), "work-box size: receipt and saved router log do not name the same size and pin"
        if e.get("report_sha256") != ev["rpt_sha256"]:
            return "report_sha256", str(paths["rpt"]), "the receipt does not name this report's sha256"
        if e.get("report") != ev["rpt"]:
            return "report", str(paths["rpt"]), "the receipt does not name this report file"
        if not isinstance(e.get("violations"), int) or not isinstance(e.get("drc"), int) \
                or e["violations"] != e["drc"] + (e.get("markers_exempt") or 0):
            return "violations", f, "missing, or not the count (drc) of the receipt plus its exempt markers"
    if not text.strip():
        counts = COUNT_LINE.findall(tail)
        if e.get("kind") == "router" and not (counts and int(counts[-1]) == 0):
            return "evidence.rpt", str(paths["rpt"]), "empty report and the last router count line of the log is not 0 (or there is none)"
    elif "violation type" not in text:
        return "evidence.rpt", str(paths["rpt"]), "no violation table"
    xe = (e.get("markers_exempt") or 0) if e.get("kind") == "router" else 0
    if not isinstance(e.get("drc"), int) or n_markers(text) != e["drc"] + xe:
        return "drc", str(paths["rpt"]), "the report holds %d violations, the receipt says %r%s" % (
            n_markers(text), e.get("drc"), " + %r exempt" % xe if xe else "")
    if e.get("kind") == "router" and (not isinstance(e.get("obstructions"), int) or isinstance(e.get("obstructions"), bool)
                                    or e["obstructions"] < 0):
        return "obstructions", f, "%r: no measured count of the database's obstructions (only route_bind.py check measures it)" % (
            e.get("obstructions"),)
    if e.get("kind") == "router":
        cited = [x for x in re.findall(r"^\s*srcs:(.*)$", text, re.M) if OBSTRUCTION_SRC.search(x)]
        if cited and not e.get("obstructions"):
            return "obstructions", str(paths["rpt"]), "the report shows %d marker(s) on an obstruction, the final database holds %r" % (
                len(cited), e.get("obstructions"))
    return None


def verified_entry(directory, e):
    return bool(e.get("odb_sha256")) and fault(directory, e) is None


def refusals(base, odb_sha):
    """every receipt entry of `base` that is not believed for the database `odb_sha`, with the field and file (the sign-off record
    keeps them: a refused receipt is a finding, not silence).  An entry for other bytes is listed only when no entry is for these."""
    mine, other, out = [], [], []
    for e in receipts(base):
        if e.get("kind") not in ("router", "signoff"):
            continue
        (mine if e.get("odb_sha256") == odb_sha else other).append(e)
    for e in mine:
        r = fault(base, e)
        if r:
            out.append(dict(kind=e.get("kind"), tool=e.get("tool"), field=r[0], file=r[1], reason=r[2]))
    if not mine:
        out += [dict(kind=e.get("kind"), tool=e.get("tool"), field="odb_sha256", file=str(Path(base) / RECEIPT),
                     reason="%s is not the database being signed (%s)" % (str(e.get("odb_sha256"))[:16], odb_sha[:16])) for e in other]
    return out


def add_receipt(base, entry):
    """add one entry to <base>/route_binding.json: under a lock on the directory, fsynced, atomically replaced (never written
    through a hard link).  A file that is there but cannot be read is left alone (raises)."""
    base = Path(base)
    p = base / RECEIPT
    fd = os.open(str(base), os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        old = []
        if p.exists():
            d = json.loads(p.read_text())
            if d.get("schema") != SCHEMA or not isinstance(d.get("entries"), list):
                raise ValueError("%s is not a route binding file: left alone" % p)
            old = d["entries"]
        keep = [e for e in old if (e.get("odb_sha256"), e.get("kind")) != (entry.get("odb_sha256"), entry.get("kind"))]
        tmp = base / (RECEIPT + ".tmp%d" % os.getpid())
        with open(tmp, "w") as f:
            f.write(json.dumps(dict(schema=SCHEMA, entries=keep + [dict(entry, at=entry.get("at") or now())]), indent=1) + "\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, p)
        os.fsync(fd)
    finally:
        os.close(fd)
    return p


def router_receipt(odb, drc_rpt, tool, log, antenna=None, drc=None, obstructions=None, how=None, open_nets=None, nets_checked=None,
                   design_obstructions=None, exempt_info=None, work_box=None, fixed_wires=None):
    """a tool that ran the router on `odb` (the exact bytes it wrote) names them, with the router's report and log.
    obstructions = blockages the database holds (None: not measured).  open_nets / nets_checked = the signal nets the open check found without a wire / the
    signal nets it checked (None: not measured): a repair that lost wires passes every marker count (R84).
    exempt_info (check_only, TOOLING-F 12-19): dict(free, measured) of the markers exempt() set aside with a measured gap; the receipt's drc
    is then the markers left, `violations` and the report sha256 stay those of the unfiltered report (fault() holds the arithmetic)"""
    odb = Path(odb)
    text = Path(drc_rpt).read_text(errors="replace")
    if drc is not None and int(drc) != n_markers(text):
        raise ValueError("route receipt: the tool counts %s violations, its report %s holds %d" % (drc, drc_rpt, n_markers(text)))
    s = sha256(odb)
    ev = write_evidence(odb.parent, s, text, log)
    total, free = n_markers(text), (exempt_info or {}).get("free") or []
    extra = {"design_obstructions": design_obstructions} if design_obstructions else {}
    if fixed_wires:
        extra["fixed_wires"] = fixed_wires                    # FIXED-WIRES 12-25: what the router's check cannot see, and what the strict check says about it
    if work_box:
        extra["work_box"] = work_box                          # WORKBOX-1222: a check with another box size names it and the pin
    if free:
        if len(free) > total:
            raise ValueError("route receipt: %d exempt markers of %d in the report" % (len(free), total))
        extra.update(markers_total=total, markers_exempt=len(free),
                     exempt_nets=sorted({n for m in free for k, n in G.parse_marker(m)["srcs"] if k == "net"}),
                     exempt_first=sorted(free)[:20], measured=exempt_info["measured"], special_nets=exempt_info["special_nets"],
                     exempt_rule=exempt_rule_of(free))
        if exempt_info.get("left_measured"):
            extra["unexempt_measured"] = exempt_info["left_measured"]      # MEASURE-1223: why each marker that stays is not exempt (a receipt with no
                                                                           # exempt marker keeps its old shape; route_bind.py measure covers that case)
    return add_receipt(odb.parent, dict(kind="router", odb=odb.name, odb_sha256=s, drc=total - len(free), antenna=antenna, tool=tool,
                                        how=how or "detailed route of exactly this database; count = its DRC report",
                                        written_by=WRITER, report=ev["rpt"], report_sha256=ev["rpt_sha256"], violations=total,
                                        obstructions=obstructions, open_nets=open_nets, nets_checked=nets_checked, evidence=ev, **extra))


# ---- seed ------------------------------------------------------------------------------------------------------------
def candidates(base):
    base = Path(base)
    names = ["5_2_route.odb", RULE.PREHOOK, ROUTED_COPY] + sorted(p.name for p in base.glob("5_2_route*odb*")) + ["5_route.odb"]
    return [base / n for n in dict.fromkeys(names) if (base / n).is_file()]


def find_seed(base, kit):
    """-> (seed dict or None, why not).  seed: path, sha256, anchor, receipt_drc, log"""
    text = log_text(base)
    pre = RULE.PREHOOK_LINE.findall(text or "")
    logged, why = None, []
    if pre:
        logged, label = pre[-1], "pre-hook router DB sha1 %s (5_2_route.log)" % pre[-1][:20]
    else:
        h = LOG_HASH.findall(text or "")
        if h:
            edit = [x for x in post_route_hooks(base, kit) if not audit_hook(x, kit)]
            if edit:
                why.append("post-route hook %s may have edited the database the log hash names and no pre-hook database was saved"
                           % ", ".join(os.path.basename(x) for x in edit))
            else:
                logged, label = h[-1], "router log sha1 %s (5_2_route.log)" % h[-1]
    router = {e["odb_sha256"]: e for e in receipts(base) if e.get("kind") == "router" and verified_entry(base, e)}
    seen = []
    for p in candidates(base):
        if logged and _hash(p, "sha1").startswith(logged):
            return dict(path=str(p), sha256=sha256(p), anchor=label, receipt_drc=None, log=str(route_log(base))), ""
        if router:
            s = sha256(p)
            if s in router:
                e = router[s]
                return dict(path=str(p), sha256=s, anchor="router receipt of %s" % e.get("tool"), receipt_drc=e["drc"],
                            log=str(Path(base) / e["evidence"]["log"])), ""
        seen.append(p.name)
    if seen:
        why.append("route checkpoint(s) %s present but not an anchored router output (sha1 / receipt mismatch)" % ", ".join(seen))
    else:
        why.append("no route checkpoint")
    return None, "; ".join(why)


def flow_unedited(base, odb, seed):
    """the cheap pre-test of an ordinary sign-off (no container, a few hashes): the signed database is plainly the flow's own output
    of the router database -- 5_2_route.odb still is what the route log names, no ECO tool left a router copy or a receipt, every
    fill checkpoint present is the one its log names, and 6_final.odb was written inside the flow's own report step.  Such a
    database is not digested (9.9 GB / 17 min at 957 MB, beyond the budget at 2 GB): the verdict is the router's record, as before."""
    base, odb, lg = Path(base), Path(odb), route_log(base)
    rep = lg and lg.with_name("6_report.log")
    if not rep or not rep.is_file() or (odb.name, odb.resolve().parent) != ("6_final.odb", base.resolve()):
        return False
    if Path(seed["path"]).name != "5_2_route.odb" or "receipt" in seed["anchor"] or (base / ROUTED_COPY).exists() or receipts(base):
        return False
    for stage in ("5_3_fillcell", "6_1_fill"):
        f, log = base / (stage + ".odb"), lg.with_name(stage + ".log")
        if f.is_file():
            h = re.findall(r"^%s\s+\.odb\s+\S+\s+\S+\s+([0-9a-f]{20})\s*$" % stage, log.read_text(errors="replace") if log.is_file() else "", re.M)
            if not h or not _hash(f, "sha1").startswith(h[-1]):
                return False
    return Path(seed["path"]).stat().st_mtime <= odb.stat().st_mtime <= rep.stat().st_mtime + 2


def record_paths(base, kit):
    """earlier sign-off records that may carry a verified binding of this database"""
    out = []
    for d in [kit, Path(base)]:
        if d:
            out += glob.glob(os.path.join(glob.escape(str(d)), "signoff*", "signoff.json"))
    out += glob.glob(os.path.join(glob.escape(str(base)), "signoff.json"))
    return sorted(set(out))


def find_receipt(base, kit, odb_sha):
    """the verified binding of exactly these database bytes -> dict(path, kind, drc, added, antenna, how, rechecked, evidence, dir) or
    None.  The sign-off stores this dict in its record: its keys never change (see find_receipt_entry for the entry behind it)."""
    got = find_receipt_entry(base, kit, odb_sha)
    return got[0] if got else None


def find_receipt_entry(base, kit, odb_sha):
    """find_receipt's pick together with the verified receipt entry / record binding it was taken from -> (receipt, entry) or None"""
    found = []

    def take(path, kind, e, state):
        found.append((dict(path=path, kind=kind, drc=e["drc"], added=int(e.get("added") or 0), antenna=e.get("antenna"), how=state,
                          rechecked=str(state).startswith("RECHECKED"), evidence=e["evidence"], dir=os.path.dirname(path)), e))
    for e in receipts(base):
        if e.get("odb_sha256") != odb_sha or not verified_entry(base, e):
            continue
        if e.get("kind") == "router":
            take(str(Path(base) / RECEIPT), "router", e, e.get("how"))
        elif e.get("kind") == "signoff" and e.get("state") in VERIFIED:      # post_edit entries hold no open check
            take(str(Path(base) / RECEIPT), e["kind"], e, e.get("rechecked_state") or e["state"])
    for p in record_paths(base, kit):
        try:
            b = json.loads(Path(p).read_text())["route"]["binding"]
            ok = b.get("schema") == SCHEMA and b.get("odb_sha256") == odb_sha and b.get("state") in VERIFIED and \
                isinstance(b.get("drc"), int) and evidence_count(os.path.dirname(p), b.get("evidence")) == b["drc"]
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            continue
        if ok:
            take(p, "record", b, b.get("rechecked_state") or b["state"])
    return max(found, key=lambda x: (x[0]["drc"], x[0]["rechecked"])) if found else None


# ---- containers ------------------------------------------------------------------------------------------------------
def mem_cap_gb():
    """memory cap of a re-check container: the job's own admission (ot-heavy exports it), else its cgroup limit, else 64"""
    for k in ("OT_RECHECK_MEM_GB", "OT_HEAVY_MEM_GB"):
        v = re.match(r"\s*(\d+)", os.environ.get(k, ""))
        if v and int(v.group(1)) > 0:
            return int(v.group(1))
    try:
        cg = next(x.split(":", 2)[2].strip() for x in open("/proc/self/cgroup") if x.startswith("0:"))
        v = open("/sys/fs/cgroup%s/memory.max" % cg).read().strip()
        if v != "max":
            return max(1, int(v) >> 30)
    except (OSError, StopIteration, ValueError):
        pass
    return 64


def docker_cmd(docker, image, mounts, args, env=None, mem=None, name=None):
    cmd = shlex.split(docker) + ["run", "--rm", "--network", "none", "--user", "%d:%d" % (os.getuid(), os.getgid())]
    if name:
        cmd += ["--name", name]
    if mem:
        cmd += ["--memory", "%dg" % mem, "--memory-swap", "%dg" % mem]
    for h, g, ro in mounts:        # --mount where possible: -v silently creates a root-owned directory for a source that vanished
        h = str(h)
        if "," not in h:
            cmd += ["--mount", "type=bind,source=%s,target=%s%s" % (h, g, ",readonly" if ro else "")]
        elif os.path.exists(h) and ":" not in h:
            cmd += ["-v", "%s:%s%s" % (h, g, ":ro" if ro else "")]
        else:
            raise ValueError("cannot mount %r" % h)
    for k, v in (env or {}).items():
        cmd += ["-e", "%s=%s" % (k, v)]
    return cmd + [image, OPENROAD] + args


def timeout_s(odb_bytes):
    """time limit of one re-check session: 30 min plus 20 s per MB of database, at most 24 h (957 MB: iteration 0 took 40 min; a
    2.1 GB column database on a loaded host needed more than 6 h).  OT_RECHECK_TIMEOUT_S (seconds) replaces the whole formula."""
    return float(os.environ.get("OT_RECHECK_TIMEOUT_S") or min(24 * 3600, 1800 + 20 * odb_bytes / 1e6))


def run_logged(cmd, log, limit=None):
    """run a named container; whatever ends the wait (time limit, signal, error) the container goes with it"""
    limit = limit or timeout_s(10 ** 12)
    name = cmd[cmd.index("--name") + 1] if "--name" in cmd else None
    ok = False
    try:
        with open(log, "w") as f:
            rc = subprocess.call(cmd, stdout=f, stderr=subprocess.STDOUT, timeout=limit)
        ok = True
        return rc
    finally:
        if not ok and name:
            subprocess.call(cmd[:cmd.index("run")] + ["rm", "-f", name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


class Session:
    def __init__(self, work, image, docker, runner, mem, deadline=None):
        self.work, self.image, self.docker, self.runner, self.mem = work, image, docker, runner, mem
        self.deadline = deadline                # time.monotonic() by which every session of this binding must end

    def left(self, tag):
        """seconds of the budget that remain (None = no budget); raises Budget when none do"""
        if self.deadline is None:
            return None
        left = self.deadline - time.monotonic()
        if left <= 0:
            raise Budget("budget: the route re-measurement ran out of its wall time before / in the %s session" % tag)
        return left

    def fits(self, kind, odb):
        """refuse before starting a container that is known not to fit (no silent OOM kill)"""
        need = need_gb(kind, os.path.getsize(odb))
        if need > self.mem:
            raise Oom("the %s session of a %d MB database; the sign-off job was admitted with %d GB"
                      % (kind, os.path.getsize(odb) // 10 ** 6, self.mem), need)

    def run(self, tag, mounts, args, env=None, image=None, size=0, kind="check_drc"):
        name = "ot-rb-%d-%d-%s" % (os.getpid(), next(_SERIAL), tag)
        log = self.work / (tag + ".log")
        cmd = docker_cmd(self.docker, image or self.image, mounts + [(self.work, "/w", False)], args, env, self.mem, name)
        left = self.left(tag)
        if self.runner is run_logged:
            limit = timeout_s(size or 10 ** 12)
            try:
                rc = run_logged(cmd, log, limit if left is None else min(limit, left))
            except subprocess.TimeoutExpired:
                self.left(tag)                  # the budget's end is reported as such
                raise RecheckTimeout("TIMEOUT: the %s session was killed after its %d s limit (OT_RECHECK_TIMEOUT_S); no result, not a verdict"
                                     % (tag, limit))
        else:
            rc = self.runner(cmd, log)
            if rc:
                self.left(tag)
        text = log.read_text(errors="replace") if log.is_file() else ""
        if rc in (137, -9) or "std::bad_alloc" in text:
            raise Oom("re-check OOM at %d GB (%s session, rc %s)" % (self.mem, tag, rc), max(2 * self.mem, need_gb(kind, size)))
        return rc, text

    def digest(self, seed, final, seed_sha, opens="differ", tag="digest", metal=False, markers=None):
        self.fits("digest", final)
        for n in DIGEST_FILES:
            shutil.copyfile(HERE / n, self.work / n)
        out = self.work / (tag + ".json")
        out.unlink(missing_ok=True)
        env = dict(OT_RD_SEED="/in/seed.odb", OT_RD_FINAL="/in/final.odb", OT_RD_OUT="/w/%s.json" % tag, OT_RD_TMP="/w/tmp_%s" % tag,
                   OT_RD_OPENS=opens, **({"OT_RD_METAL": "1"} if metal else {}))
        if markers:
            (self.work / (tag + ".markers.json")).write_text(json.dumps(markers))
            env["OT_RD_MARKERS"] = "/w/%s.markers.json" % tag
        mounts = [(seed, "/in/seed.odb", True), (final, "/in/final.odb", True)]
        # seed-half cache: inside this sign-off's own work directory unless OT_ROUTE_CACHE names another one ("0" = none).  A
        # directory of its own is a mount of its own, which a sealed job refuses: any failure is retried without it.
        cache, extra = os.environ.get("OT_ROUTE_CACHE", ""), None
        plain = (list(mounts), dict(env))
        if cache == "":
            env.update(OT_RD_CACHE="/w/seed_cache", OT_RD_SEED_SHA=seed_sha)
            (self.work / "seed_cache").mkdir(exist_ok=True)
        elif cache != "0":
            try:
                os.makedirs(cache, exist_ok=True)
                extra = (cache, "/cache", False)
                mounts.append(extra)
                env.update(OT_RD_CACHE="/cache", OT_RD_SEED_SHA=seed_sha)
            except OSError:
                pass
        try:
            rc, _ = self.run(tag, mounts, ["-python", "-no_init", "-exit", "/w/route_digest.py"], env, size=os.path.getsize(final),
                             kind="digest")
            if rc and extra:
                out.unlink(missing_ok=True)
                rc, _ = self.run(tag, plain[0], ["-python", "-no_init", "-exit", "/w/route_digest.py"], plain[1],
                                 size=os.path.getsize(final), kind="digest")
        finally:
            shutil.rmtree(self.work / ("tmp_%s" % tag), ignore_errors=True)
        if rc or not out.is_file():
            raise RuntimeError("geometry digest did not run (rc %s, %s)" % (rc, self.work / (tag + ".log")))
        d = json.loads(out.read_text())
        if d.get("schema") != "opentallas.route_digest.v2" or not isinstance(d.get("equal"), bool):
            raise RuntimeError("geometry digest wrote no usable record (%s)" % out)
        return d

    def check_drc(self, odb, tag, antenna=False, special=False):
        """drt::check_drc of one database (and check_antennas) -> (report text, antenna violating nets or None)"""
        self.fits("check_drc", odb)
        rpt = self.work / (tag + ".drc.rpt")
        rpt.unlink(missing_ok=True)
        tcl = "read_db /in/%s.odb\ndrt::check_drc -output_file /w/%s.drc.rpt\nputs OT_CHECK_DRC_DONE\n" % (tag, tag)
        if special:                              # clock / non-default-rule nets, for exempt()
            tcl += ('set f [open /w/%s.ndr.txt w]\nforeach n [[ord::get_db_block] getNets] {\n  set r [$n getNonDefaultRule]\n'
                    '  if {[$n getSigType] eq "CLOCK" || ($r ne "NULL" && $r ne "")} { puts $f [$n getName] }\n}\nclose $f\n' % tag)
        if antenna:
            tcl += 'if {[catch {check_antennas} n]} { puts "OT_ANT_ERROR $n" } else { puts "OT_ANT_NETS $n" }\n'
        (self.work / (tag + ".tcl")).write_text(tcl)
        rc, log = self.run(tag + ".drc", [(odb, "/in/%s.odb" % tag, True)],
                           ["-threads", str(min(8, os.cpu_count() or 8)), "-no_init", "-exit", "/w/%s.tcl" % tag], size=os.path.getsize(odb))
        if rc or not rpt.is_file() or "OT_CHECK_DRC_DONE" not in log:
            raise RuntimeError("drt::check_drc of the %s database did not run (rc %s, %s)" % (tag, rc, self.work / (tag + ".drc.log")))
        a = re.findall(r"^OT_ANT_NETS (\d+)\s*$", log, re.M)
        return rpt.read_text(errors="replace"), int(a[-1]) if a else None


def hidden_metal(d):
    """why a digest's final database cannot be judged at all, else """""
    u = d.get("unserialised") or {}
    if u.get("n"):
        return ("the final database holds %d wires of the wrong kind for their net (special-wire shapes on nets not flagged special, or "
                "a regular wire on a special net; first %s): metal that neither the router nor its check sees" % (u["n"], (u.get("first") or [""])[0]))
    return ""


def exempt(marker, info, special, any_layer=False):
    """the iteration-0 exemption: a re-check artefact seen on router-clean, never-edited builds is an M1/M2 Metal Spacing marker at the
    stacked access of a clock or non-default-rule net.  Exempt only when the database's own attributes make a source net such a net
    (special: sigType CLOCK or a non-default rule), an instance source is on that net, AND the measured geometry (route_geom.measure,
    info) shows no violation: two sources apart by at least the layer's default spacing, or (one source) no gap in that net's own
    metal at the box narrower than it.
    any_layer (route_bind check, HEAD-REBUILD 12-22, hd_spn): the same class on a layer ABOVE M2 is exempt only for a TWO-source marker
    (the other source may be a supply net: the check covers signal against PG too) whose measured gap reaches ALL the default rules of
    that layer, info["rule_min"] = the largest of its spacing, corner spacing and end-of-line end-to-end spacing from the tech LEF
    (route_geom.tech): a stricter NDR/clock routing rule that the router's own check applies is the only reason such a marker exists;
    no rule_min, no gap or a gap below it = a violation."""
    m = G.parse_marker(marker)
    if not m or m["type"] != "Metal Spacing":
        return False
    high = m["layer"] not in ("M1", "M2")
    if high and not (any_layer and re.fullmatch(r"M[3-9]|M1[0-3]", m["layer"] or "")):
        return False
    if not any(k == "net" and n in special for k, n in m["srcs"]):
        return False
    if info is None:
        return False
    if any(k == "inst" for k, _ in m["srcs"]) and not info.get("inst_on_net"):
        # EXEMPT-GEOM 12-23 (COORD ruling): an instance that is not on the net may be set aside ONLY when every shape of it on the layer was measured
        # (route_geom.measure: all its pin and OBS shapes at the box, source-net pins left out, via enclosures of the net included) and the geometry's
        # own requirement is met for each pair: Metal Spacing, two sources, clock/NDR net (checked above); anything unmeasured is refused as before.
        if not (len(m["srcs"]) == 2 and info.get("unread") is not True and info.get("pairs_ok") is True and type(info.get("pair_need")) in (int, float)
                and info["pair_need"] >= (info.get("spacing") or 0) > 0 and type(info.get("gap")) in (int, float) and info["gap"] > 0
                and all(type(n) is int and n > 0 for n in info.get("shapes") or [0])):
            return False
        return info["gap"] >= info.get("spacing")
    if high:
        rm, gap, sp = info.get("rule_min"), info.get("gap"), info.get("spacing")
        num = lambda v: type(v) in (int, float) and math.isfinite(v)  # noqa: E731 - bool is not a measurement
        if not (len(m["srcs"]) == 2 and num(rm) and num(gap) and num(sp) and gap > 0 and sp > 0):
            return False
        if gap >= max(sp, rm):
            return True
        # EXEMPT-GEOM 12-23 (COORD, cbf_q01): below the largest rule the marker is exempt only when the rules THE GEOMETRY triggers are all met: measured per
        # pair of shapes (route_geom.pair_need: default and corner spacing always, end-to-end only for two facing end edges with the other end inside the
        # WITHIN window).  pairs_ok says every pair closer than rule_min meets its own requirement; pair_need is the largest requirement found.  Absent,
        # not a bool, or from a layer whose rules were not read exactly (no geo): the largest value stays the bar, as before.
        pn = info.get("pairs_ok"), info.get("pair_need")
        return pn[0] is True and num(pn[1]) and pn[1] >= sp and pn[1] <= rm and gap >= sp
    if len(m["srcs"]) == 1:
        return info.get("notch_clear") is True
    gap = info.get("gap")
    return len(m["srcs"]) == 2 and gap is not None and gap > 0 and info.get("spacing") is not None and gap >= info["spacing"]


def exempt_verdict(marker, info, special, any_layer=False):
    """MEASURE-1223 (COORD, cbf_q01 / sle_fw_v3 / cl1cbb7497 / slw_hc3 / dc737267): the same decision as exempt(), with its reason.
    -> (verdict, why): "EXEMPT" | "VIOLATION" (measured: a requirement the geometry triggers is not met) | "UNMEASURED" (no measurement, or one
    that cannot be read: the marker stays non-exempt; nothing is excused by default).  Lengths in nm."""
    if exempt(marker, info, special, any_layer):
        return "EXEMPT", ""
    m = G.parse_marker(marker)
    if not m or m["type"] != "Metal Spacing":
        return "VIOLATION", "not a Metal Spacing marker: never set aside"
    if m["layer"] not in ("M1", "M2") and not (any_layer and re.fullmatch(r"M[3-9]|M1[0-3]", m["layer"] or "")):
        return "VIOLATION", "layer %s is not one the exemption covers" % m["layer"]
    if not any(k == "net" and n in special for k, n in m["srcs"]):
        return "VIOLATION", "no source net is a clock or non-default-rule net"
    if info is None:
        return "UNMEASURED", "no measurement of this marker (it could not be read in the database)"
    if info.get("unread") is True:
        return "UNMEASURED", "an instance cell has shapes the reader does not resolve"
    if len(m["srcs"]) == 1:
        if info.get("notch_clear") is None:
            return "UNMEASURED", "one source: the net's own metal at the box was not checked for a gap narrower than the default spacing"
        return "VIOLATION", "one source: the net's own metal has a gap narrower than the default spacing at the box"
    if len(m["srcs"]) != 2:
        return "VIOLATION", "%d sources: only a one- or two-source marker is set aside" % len(m["srcs"])
    gap, need, sp = info.get("gap"), info.get("pair_need"), info.get("spacing")
    if type(gap) not in (int, float) or gap <= 0:
        return "UNMEASURED", "no usable gap: a source has no shape in the window, or the shapes touch (gap %r)" % (gap,)
    if type(sp) in (int, float) and gap < sp:
        return "VIOLATION", "measured gap %s nm < the layer's default spacing %s nm (the required value is the default rule of the layer; the clock NDR's own larger spacing is what the router reports, not what the exemption asks)" % (gap, sp)
    if any(k == "inst" for k, _ in m["srcs"]) and not info.get("inst_on_net") and not (
            isinstance(info.get("shapes"), list) and info["shapes"] and all(type(n) is int and n > 0 for n in info["shapes"])):
        return "UNMEASURED", "the measurement lacks the shape counts of both sources (shapes %r): not every shape of the instance was measured" % (info.get("shapes"),)
    if info.get("pairs_ok") is None or type(need) not in (int, float):
        return "UNMEASURED", "a pair of shapes cannot be read (touching, or the layer's rules are not read exactly)"
    if info.get("pairs_ok") is False or gap < need:
        return "VIOLATION", "measured gap %s nm < %s nm required by the %s of the pair's geometry (layer default %s nm)" % (
            gap, need, info.get("need_rule") or "corner / end-to-end / keepout rules", sp)
    return "VIOLATION", "the measurement does not meet the exemption (gap %s nm, pair need %s nm)" % (gap, need)


def exempt_class(marker, info):
    """NDR-ONLY-1224 (COORD, sle_fw_v3 / cl1cbb7497): the class name a receipt gives an exempt marker whose instance is NOT on the net: the pair meets
    every default rule of the layer (route_geom.pair_need, polygon-merged edges), so only the net's own non-default routing rule (the router's NDR
    spacing, our routing preference) is missed.  NDR_ONLY_CELL_PIN: the net's shapes in the closest pairs are all pins of its own cells (or die pins);
    NDR_ONLY_WIRE: a routed wire or via is among them.  "" = any other exempt marker (instance on the net, one source, above M2 ...) or no pair record."""
    m = G.parse_marker(marker)
    if not m or len(m["srcs"]) != 2 or not isinstance(info, dict) or info.get("inst_on_net") is not False or info.get("pairs_ok") is not True:
        return ""
    pk = info.get("pair_kinds")
    if not (isinstance(pk, list) and len(pk) == 2 and all(isinstance(x, list) for x in pk)):
        return ""
    net_side = [pk[i] for i, (k, _) in enumerate(m["srcs"]) if k == "net"]
    if len(net_side) != 1 or not net_side[0]:
        return ""
    return "NDR_ONLY_CELL_PIN" if set(net_side[0]) <= {"cell pin", "die pin"} else "NDR_ONLY_WIRE"


def iter0(s, odb, odb_sha):
    """one detailed_route -droute_end_iter 0 on the final database, up to its highest routed layer
    -> dict(markers, exempt ..., antenna, digest, image, top_layer)"""
    after, rpt = s.work / "after.odb", s.work / "iter0.drc.rpt"
    s.fits("iter0", odb)
    try:
        after.unlink(missing_ok=True)
        rpt.unlink(missing_ok=True)
        (s.work / "iter0.tcl").write_text(ITER0_TCL.replace("@TOP@", "auto").replace("@AWK@", TOP_AWK).replace("@TYPES@", WIRE_TYPES_AWK))
        rc, log = s.run("iter0", [(odb, "/in/final.odb", True)],
                        ["-threads", str(min(8, os.cpu_count() or 8)), "-no_init", "-exit", "/w/iter0.tcl"],
                        size=os.path.getsize(odb), kind="iter0")
        if rc or "OT_ITER0_DONE" not in log or not rpt.is_file() or not after.is_file():
            raise RuntimeError("router iteration 0 did not run (%s rc %s: %s)"
                               % (s.image, rc, " ".join(re.findall(r"^\[ERROR[^\n]*", log, re.M)[:2])[:200]))
        used = re.findall(r"^OT_TOP_LAYER (M\d+)\s*$", log, re.M)
        special = {G.plain(x) for x in (s.work / "ndr.txt").read_text().split()}
        found = list(PED.drc_markers(rpt.read_text(errors="replace")).elements())
        ask = sorted({m for m in found if exempt(m, dict(inst_on_net=True, notch_clear=True, gap=10 ** 9, spacing=1, rule_min=0), special, any_layer=True)})
        d = s.digest(odb, after, odb_sha, opens="always", tag="iter0_digest", metal=True, markers=ask)
        gaps = d.pop("gaps", None) or {}
        free = [m for m in found if exempt(m, gaps.get(m), special)]
        left = [m for m in found if not exempt(m, gaps.get(m), special)]
        a = re.findall(r"^OT_ANT_NETS (\d+)\s*$", log, re.M)
        return dict(markers=len(left), first=sorted(left)[:20], total=len(found), exempt=len(free),
                    exempt_nets=sorted({n for m in free for k, n in G.parse_marker(m)["srcs"] if k == "net"}),
                    measured=[dict(marker=m, **gaps[m]) for m in sorted(gaps)[:20]],
                    antenna=int(a[-1]) if a else None, digest=d, image=s.image, top_layer=used[-1] if used else None)
    finally:
        after.unlink(missing_ok=True)


PROBE_TCL = 'read_db /in/final.odb\nputs "OT_OBSTRUCTIONS [llength [[ord::get_db_block] getObstructions]]"\nputs OT_PROBE_DONE\n'

# BASE-OBS-1219: one line per obstruction (layer, box in dbu, owning instance, slot / fill flags), so the obstruction set of a
# written database can be compared with the set of the counted base it was repaired from
OBS_LIST_TCL = ('puts "OT_DESIGN [[ord::get_db_block] getName]"\n'
                'foreach o [[ord::get_db_block] getObstructions] {\n'
                ' set b [$o getBBox]; set l [$b getTechLayer]; set i [$o getInstance]\n'
                ' puts "OT_OBS [expr {$l eq {NULL} ? {-} : [$l getName]}] [$b xMin] [$b yMin] [$b xMax] [$b yMax] '
                '[expr {$i eq {NULL} ? {-} : [$i getName]}] [$o isSlotObstruction] [$o isFillObstruction]"\n}\n')
OBS_PROBE_TCL = 'read_db /in/final.odb\nputs "OT_OBSTRUCTIONS [llength [[ord::get_db_block] getObstructions]]"\n' + OBS_LIST_TCL + 'puts OT_PROBE_DONE\n'


def obstruction_set(log):
    """the OT_OBS lines of a probe / check log -> (count, sha256 of the sorted lines, Counter of the lines)"""
    from collections import Counter
    lines = re.findall(r"^OT_OBS (.+?)\s*$", log, re.M)
    return len(lines), hashlib.sha256("\n".join(sorted(lines)).encode()).hexdigest(), Counter(lines)


# BASE-KIT 12-30 (S81-LINK, COORD): a unit that was never counted has no counted base.  Its design obstructions are the ones its own kit held before
# routing.  The caller names the KIT, never a database: each database used must carry the sha1 its own flow log printed when it was written, and the
# floorplan and global-route databases must hold the same obstructions (nothing added on the way).  The only removal applied is the kit's declared
# die_bays_off.tcl hook, and it is this tool tree's copy that runs.
KIT_ANCHORS = (("2_floorplan.odb", "2_4_floorplan_pdn"), ("5_1_grt.odb", "5_1_grt"), ("5_2_route.odb", "5_2_route"))
BAYS_HOOK = "die_bays_off.tcl"


def _declared_hook(kit, name):
    """True when config.mk's POST_DETAIL_ROUTE_TCL reaches `name` through `source /work/X` lines"""
    cfg = (kit / "config.mk").read_text(errors="replace") if (kit / "config.mk").is_file() else ""
    decls = list(RP.DECL.finditer(cfg))                              # the pattern the prehook wrapper itself reads (override / export / +=)
    todo = [w[len("/work/"):] for w in (decls[-1].group(3).split() if decls else []) if w.startswith("/work/")]
    seen = set()
    while todo:
        f = todo.pop()
        if f == name:
            return True
        if f not in seen and (kit / f).is_file():
            seen.add(f)
            todo += re.findall(r"(?m)^\s*source\s+/work/(\S+)", (kit / f).read_text(errors="replace"))
    return False


def kit_base(kit):
    """the unit's own kit as obstruction base -> dict(kit, odb, fp_odb, sha256, hook, tsv, env); Refused base-missing / base-unanchored"""
    kit = Path(kit).resolve()
    bases = sorted(glob.glob(str(kit / "run/results/asap7/*/base")))
    if len(bases) != 1:
        raise Refused("base-missing", "--base-kit %s holds %d results directories, need exactly one" % (kit, len(bases)))
    base = Path(bases[0])
    logs = kit / "run/logs/asap7" / base.parent.name / "base"
    for name, stage in KIT_ANCHORS:
        db, log = base / name, logs / (stage + ".log")
        if not db.is_file() or not log.is_file():
            raise Refused("base-missing", "--base-kit %s: %s or its flow log %s.log is missing" % (kit, name, stage))
        said = re.findall(r"(?m)^%s\s+\.odb\s+\S+\s+\S+\s+([0-9a-f]{20})\s*$" % stage, log.read_text(errors="replace"))
        got = _hash(db, "sha1")[:20]
        if not said or got != said[-1]:
            raise Refused("base-unanchored", "--base-kit %s: %s is not the database its flow wrote: sha1 %s, %s.log names %s"
                          % (kit, name, got, stage, said[-1] if said else "none"))
    out = dict(kit=kit, odb=base / "5_1_grt.odb", fp_odb=base / "2_floorplan.odb", route_odb=base / "5_2_route.odb", hook=None, tsv=None, env={},
               item=re.sub(r"^dp_", "", base.parent.name))
    out["sha256"] = sha256(out["odb"])
    if _declared_hook(kit, BAYS_HOOK):
        ours, theirs = HERE / BAYS_HOOK, kit / BAYS_HOOK
        if not theirs.is_file() or theirs.read_bytes() != ours.read_bytes():
            raise Refused("base-unanchored", "--base-kit %s: its %s is not this tool tree's (%s): the removal it makes is not accepted"
                          % (kit, BAYS_HOOK, ours))
        out["hook"] = ours
        if (base / "die_bays.tsv").is_file():
            out["tsv"] = base / "die_bays.tsv"
        mode = re.findall(r"(?m)^\s*export\s+OT_TAP_STATION_OBS\s*[:?]?=\s*([\w+]+)\s*$", (kit / "config.mk").read_text(errors="replace"))
        if mode:
            out["env"]["OT_TAP_STATION_OBS"] = mode[-1]
    elif (base / "die_bays.tsv").is_file():
        raise Refused("base-unanchored", "--base-kit %s holds die_bays.tsv but its POST_DETAIL_ROUTE_TCL chain does not reach %s: the removal it "
                      "makes is not recognised" % (kit, BAYS_HOOK))
    return out


# BASE-KIT (COORD 12-30): a counted unit uses the counted base and its sha (--base-odb), never its kit.  Read from the counted list the delete guard
# holds on every host (counted_dbs.py); no list, or one too old to know a recent count, refuses.
COUNTED_MAX_AGE_H = 24
COUNTED_LIST = None                                 # None = the guard's own path; tests set it


def counted_refusal(kit_info, design=None, odb_shas=()):
    sys.path.insert(0, str(HERE.parent / "fleet"))
    import ot_delete_guard as GD
    on, rows, built = GD.load_counted(COUNTED_LIST)
    if on is None or time.time() - built > COUNTED_MAX_AGE_H * 3600:
        raise Refused("base-counted", "--base-kit: cannot tell whether the unit is counted (%s)"
                      % (rows if on is None else "the counted list is %.0f h old, limit %d" % ((time.time() - built) / 3600, COUNTED_MAX_AGE_H)))
    names = {kit_info["item"]} | ({re.sub(r"^[a-z0-9]+p_", "", design), design} if design else set())
    hit = sorted(names & set(rows.values())) + [s[:12] for s in odb_shas if s in rows]
    if hit:
        raise Refused("base-counted", "--base-kit %s: %s is COUNTED: pass --base-odb and --base-sha256 of the counted database" % (kit_info["kit"], hit[0]))


def kit_obstructions(info, design, image, docker=None, runner=run_logged, mem=None):
    """the obstruction multiset the final database of this kit may hold -> (count, set sha256, Counter, hook record or None)"""
    def probe(db, hook):
        tcl, mounts = OBS_PROBE_TCL, []
        if hook:
            head = "set ::env(RESULTS_DIR) /res\n" + "".join("set ::env(%s) {%s}\n" % kv for kv in sorted(info["env"].items()))
            tcl = tcl.replace("read_db /in/final.odb\n", "read_db /in/final.odb\n" + head + "source /hook/%s\n" % BAYS_HOOK, 1)
            mounts = [(info["hook"], "/hook/" + BAYS_HOOK, True)] + ([(info["tsv"], "/res/die_bays.tsv", True)] if info["tsv"] else [])
        log = []
        got = base_obstructions(db, image, docker, runner, mem, tcl=tcl, mounts=mounts, log_out=log)
        name = re.findall(r"^OT_DESIGN (\S+)\s*$", log[0], re.M)
        if name[-1:] != [design]:
            raise Refused("base-unanchored", "--base-kit %s holds design %s, the checked database is %s" % (info["kit"], name[-1:], design))
        return got, log[0]

    (gcnt, gsha, grt), _ = probe(info["odb"], False)
    (_, fsha, fp), _ = probe(info["fp_odb"], False)
    if fp != grt:
        raise Refused("base-unanchored", "--base-kit %s: the floorplan and global-route databases hold different obstructions (%d added, %d "
                      "removed on the way): not design obstructions of one build" % (info["kit"], sum((grt - fp).values()), sum((fp - grt).values())))
    (_, _, route), _ = probe(info["route_odb"], False)                 # anchored by its log sha1: what the router itself left

    def as_routed(have):
        if have != route:
            raise Refused("base-unanchored", "--base-kit %s: the allowed obstructions are not those of 5_2_route.odb (%d more there, %d less): "
                          "die_bays.tsv or the database is not the one the route used" % (info["kit"], sum((route - have).values()),
                                                                                         sum((have - route).values())))

    if not info["hook"]:
        as_routed(grt)
        return gcnt, gsha, grt, None
    (cnt, ssha, have), log = probe(info["odb"], True)
    removed = re.findall(r"^OT_DIE_BAYS_OFF obstructions_removed=(\d+)\s*$", log, re.M)
    if have - grt or gcnt - cnt != (int(removed[-1]) if removed else 0):
        raise Refused("base-unanchored", "--base-kit %s: %s did not behave as a removal (%d -> %d)" % (info["kit"], BAYS_HOOK, gcnt, cnt))
    as_routed(have)
    return cnt, ssha, have, dict(file=BAYS_HOOK, sha256=sha256(info["hook"]), removed=gcnt - cnt,
                                 bays_tsv_sha256=sha256(info["tsv"]) if info["tsv"] else None)


def base_obstructions(base_odb, image, docker=None, runner=run_logged, mem=None, tcl=OBS_PROBE_TCL, mounts=(), log_out=None):
    """the obstruction set of the counted base database (read-only probe in the image) -> (count, set sha256, Counter);
    RuntimeError when it could not be measured"""
    import tempfile
    work = Path(tempfile.mkdtemp(prefix="route_bind_baseobs."))
    try:
        (work / "probe.tcl").write_text(tcl)
        s = Session(work, image, docker or os.environ.get("SIGNOFF_DOCKER", "docker"), runner, mem or mem_cap_gb())
        rc, log = s.run("probe", [(Path(base_odb).resolve(), "/in/final.odb", True)] + list(mounts), ["-no_init", "-exit", "/w/probe.tcl"],
                        size=os.path.getsize(base_odb), kind="iter0")
        if log_out is not None:
            log_out.append(log)
        n = re.findall(r"^OT_OBSTRUCTIONS (\d+)\s*$", log, re.M)
        if rc or "OT_PROBE_DONE" not in log or not n:
            raise RuntimeError("obstruction probe of the base %s did not run (rc %s)" % (base_odb, rc))
        got = obstruction_set(log)
        if got[0] != int(n[-1]):
            raise RuntimeError("obstruction probe of the base %s listed %d of %s obstructions" % (base_odb, got[0], n[-1]))
        return got
    finally:
        shutil.rmtree(work, ignore_errors=True)


def obstruction_count(odb, image, docker=None, runner=run_logged, mem=None):
    """block-level obstructions (blockages) of a database, counted in the ORFS image on a read-only mount -> int, or None when the
    count could not be taken (the receipt then carries None and is not believed).  For the tools that write a router receipt
    after their own router run (eco2, eco_loop): the same probe as CHECK_TCL, no router."""
    import tempfile
    work = Path(tempfile.mkdtemp(prefix="route_bind_obs."))
    try:
        (work / "probe.tcl").write_text(PROBE_TCL)
        s = Session(work, image, docker or os.environ.get("SIGNOFF_DOCKER", "docker"), runner, mem or mem_cap_gb())
        rc, log = s.run("probe", [(Path(odb).resolve(), "/in/final.odb", True)], ["-no_init", "-exit", "/w/probe.tcl"],
                        size=os.path.getsize(odb), kind="iter0")
        n = re.findall(r"^OT_OBSTRUCTIONS (\d+)\s*$", log, re.M)
        if not rc and "OT_PROBE_DONE" in log and n:
            return int(n[-1])
        why = "rc %s, %s" % (rc, "no OT_OBSTRUCTIONS line" if not n else "probe did not finish")
    except Exception as exc:  # noqa: BLE001 - a missing count only costs the receipt its belief
        why = "%s: %s" % (type(exc).__name__, str(exc)[:200])
    finally:
        shutil.rmtree(work, ignore_errors=True)
    print("ROUTE_BIND obstruction probe of %s gave no count (%s, image %s): the receipt is written but NOT believed" % (odb, why, image),
          flush=True)
    return None


# HOOK-BLOCKAGE gate (COORD 12-24): placement blockages named in the block properties ot_rowless_boxes / ot_rowless_fixed (the rowless_block hook's own record, kept in the
# written db) count here; plan-owned blockages are not in the record and stay allowed
HOOK_BLK_TCL = ('set rb_gb [ord::get_db_block]; array unset rb_hk; set rb_n 0\n'
                'foreach rb_pn {ot_rowless_boxes ot_rowless_fixed} { set rb_pr [odb::dbStringProperty_find $rb_gb $rb_pn]\n'
                ' if {$rb_pr ne "NULL" && $rb_pr ne ""} { foreach rb_e [split [$rb_pr getValue] ";"] { if {$rb_e ne ""} { set rb_hk($rb_e) 1 } } } }\n'
                'foreach rb_bk [$rb_gb getBlockages] { set rb_bb [$rb_bk getBBox]; if {[info exists rb_hk([$rb_bb xMin],[$rb_bb yMin],[$rb_bb xMax],[$rb_bb yMax])]} { incr rb_n } }\n'
                'puts "OT_HOOK_BLOCKAGES $rb_n"\n')
CHECK_TCL = ITER0_TCL.replace("read_db /in/final.odb\n", 'read_db /in/final.odb\nputs "OT_OBSTRUCTIONS [llength [[ord::get_db_block] getObstructions]]"\n'
                              + HOOK_BLK_TCL + OBS_LIST_TCL, 1) \
    .replace("OT_ITER0_DONE", "OT_CHECK_DONE").replace("iter0.drc.rpt", "check.drc.rpt")
# WORKBOX-1222 (COORD; hd_spn, "[ERROR DRT-1231] Pin PIN/clk_t33 does not have access point" on the COUNTED 1bd3fd857837 itself,
# control route_binding.1bd3fd857837cf2c.check, and on its repair db3e142513b9): the router iteration works in boxes of 7 x 7
# routing-grid cells from cell 0.  A worker that takes a pin into a net keeps only the access points INSIDE its box
# (FlexDRWorker::initNet_term) and raises DRT-1231 when none is: a pin that straddles a box border with all its access points on the
# other side stops the whole check, although pin access itself is complete (clk_t33: 12 points; border y 1727670 = grid line
# 7 x 433 cuts 22 dbu off the pin).  That is a property of the box grid, not of the database, so the check is repeated with another
# box SIZE (9, then 11 cells; offset stays 0: a negative offset aborts iteration 0 in initDR_mergeBoundaryPin, a positive one
# leaves the first cells unchecked), in single-step mode with the parameters of iteration 0 as FlexDR::main() runs it on a routed
# database (maze end 3, shape cost 8, marker cost 0, fixed shape cost 8, decay 0.95, rip-up mode 3 = INCR, follow guide).
# ONLY after DRT-1231, never for another error; every other limit of check_only (report count, open nets, geometry equal,
# obstruction set) is applied to that run unchanged, and the receipt names the size and the pin (work_box).  The log names the
# size again beside OT_CHECK_DONE so fault() can hold the receipt to it.
BOX_SIZE0 = 7
BOX_SIZES = (9, 11, 15)     # 15: QC su lanes l0 / l6, 12-28 (a pin without access point at 7, 9 and 11)
BOX_STEP = "%d 0 3 8 0 8 0.95 3 1"
BOX_TAG = "OT_CHECK_BOX_SIZE"
_ROUTE_LINE = "detailed_route -droute_end_iter 0 -output_drc /w/check.drc.rpt -verbose 1\n"
DRT1231 = re.compile(r"^\[ERROR DRT-1231\] Pin (\S+) does not have access point\s*$", re.M)


def rewired_nets(difference):
    """the net names a geometry digest difference lists (first_removed / first_added entries are `<net> terms=... wires=...`), sorted, each once"""
    got = set()
    if isinstance(difference, dict):
        for k in ("first_removed", "first_added"):
            for e in (difference.get("nets") or {}).get(k) or ():
                got.add(str(e).split(" terms=")[0])
    return sorted(got)


def keep_router_copy(after, work, odb):
    """TOOLFIX 12-24 (COORD, cl911743eb): the router's iteration-0 copy of a database it rewired is the evidence of what it would change, and the base a repair can start
    from.  It is moved (never copied: no extra GB) to <work>/router_changed.<odb sha12>.odb before check_only's `finally` removes `after`.  -> (path, sha256) or None"""
    try:
        if not Path(after).is_file():
            return None
        dst = Path(work) / ("router_changed.%s.odb" % sha256(odb)[:12])
        os.replace(after, dst)
        return dst, sha256(dst)
    except OSError:
        return None


def rewired_text(odb, difference, kept):
    nets = rewired_nets(difference)
    n = ""
    if isinstance(difference, dict) and isinstance(difference.get("nets"), dict):
        dn = difference["nets"]
        n = " (%s removed, %s added)" % (dn.get("removed"), dn.get("added"))
    text = ("the router iteration changed the geometry of %s%s: its report does not count the original (the router rewired net(s) %s; difference: %s). "
            "This database stays refused" % (odb, n, ", ".join(nets[:20]) + (" ..." if len(nets) > 20 else "") if nets else "not listed", difference or "digest differs"))
    if kept:
        text += (". The router's own output is kept: %s sha256 %s. It can be the NEXT base: check it (it must now be unchanged by the router) and sign its new sha off; "
                 "nothing is counted from it here" % (kept[0], kept[1]))
    return text


def check_tcl(size=None):
    """the check-only script: size None = the router's own iteration 0 (boxes of 7 cells); an int = the same iteration in single-step
    mode with work boxes of `size` cells"""
    t = CHECK_TCL.replace("@TOP@", "auto").replace("@AWK@", TOP_AWK).replace("@TYPES@", WIRE_TYPES_AWK)
    if size is None:
        return t
    if size not in BOX_SIZES or t.count(_ROUTE_LINE) != 1 or t.count("puts OT_CHECK_DONE\n") != 1:
        raise ValueError("check_tcl: no script for work-box size %r" % (size,))
    return t.replace(_ROUTE_LINE, _ROUTE_LINE.replace(" -output_drc", " -single_step_dr -output_drc")
                     + "drt::step_dr %s\ndrt::step_end\n" % (BOX_STEP % size)) \
        .replace("puts OT_CHECK_DONE\n", 'puts "%s %d"\nputs OT_CHECK_DONE\n' % (BOX_TAG, size))


def box_size_of(log):
    """the work-box size a finished single-step check-only log names (None: the plain iteration; 'conflict': more than one value)"""
    got = set(re.findall(r"^%s (\d+)\s*$" % BOX_TAG, log, re.M))
    return None if not got else int(got.pop()) if len(got) == 1 else "conflict"


LEFT_CAP = 200


def left_table(left, gaps, special):
    """the measurement of every marker the exemption left, with its verdict and reason (first LEFT_CAP; sorted)"""
    out = []
    for m in sorted(set(left))[:LEFT_CAP]:
        v, why = exempt_verdict(m, gaps.get(m), special, any_layer=True)
        out.append(dict(marker=m, verdict=v, why=why, **(gaps.get(m) or {})))
    return out


def check_exemption(s, odb, rpt, work):
    """TOOLING-F 12-19: exempt() as iter0() and the bind re-check apply it, on the check-only report of `odb` -> dict(total, free, left,
    measured).  Nothing is exempt unless the database's own attributes (ndr.txt the check wrote) AND a measured gap say so: no ndr.txt,
    no measurement, a failed digest, or a marker without its own measurement leaves the marker counted."""
    found = list(PED.drc_markers(Path(rpt).read_text(errors="replace")).elements())
    nets = Path(work) / "ndr.txt"
    special = {G.plain(x) for x in nets.read_text().split()} if nets.is_file() else set()
    ask = sorted({m for m in found if exempt(m, dict(inst_on_net=True, notch_clear=True, gap=10 ** 9, spacing=1, rule_min=0), special, any_layer=True)})
    gaps = {}
    if ask:
        try:
            gaps = s.digest(odb, odb, sha256(odb), tag="check_gaps", metal=True, markers=ask).get("gaps") or {}
        except Exception:  # noqa: BLE001 - no measurement: every marker counts
            gaps = {}
    free = [m for m in found if exempt(m, gaps.get(m), special, any_layer=True)]
    left = [m for m in found if not exempt(m, gaps.get(m), special, any_layer=True)]
    named = {n for m in found for k, n in (G.parse_marker(m) or {"srcs": []})["srcs"] if k == "net" and n in special}
    return dict(total=len(found), free=free, left=left,
                measured=[dict(marker=m, **dict(gaps[m], **({"exempt_class": c} if (c := exempt_class(m, gaps[m])) else {}))) for m in sorted(set(free))],
                special_nets=sorted(named), left_measured=left_table(left, gaps, special))


def wire_types(log):
    """{type: {nets, paths}} of the signal wires, from the check log; {} = the log does not say"""
    return {t: dict(nets=int(n), paths=int(k)) for t, n, k in re.findall(r"^OT_WIRE_TYPES ([A-Z]+) (\d+) (\d+)\s*$", log, re.M)}


PLANT_TCL = """set P /OpenROAD-flow-scripts/flow/platforms/asap7/lef
read_lef $P/asap7_tech_1x_201209.lef
read_lef $P/asap7sc7p5t_28_R_1x_220121a.lef
read_def /w/plant.def
write_db /w/plant.odb
puts OT_PLANT_DONE
"""


def plant_def():
    """two pairs of FIXED M3 wires, 18 nm wide: pair 0 at the legal 18 nm, pair 1 at 12 nm"""
    nets, pins = [], []
    for k, gap in enumerate((18, 12)):
        for side, x in (("a", 2016 + 1800 * k), ("b", 2034 + 1800 * k + gap)):
            n = "p%d%s" % (k, side)
            pins += ["- %s_%d + NET %s + DIRECTION %s + USE SIGNAL + LAYER M3 ( -9 -9 ) ( 9 9 ) + FIXED ( %d %d ) N ;" % (n, e, n, d, x, y)
                     for e, d, y in ((0, "INPUT", 5004), (1, "OUTPUT", 9000))]
            nets.append("- %s ( PIN %s_0 ) ( PIN %s_1 ) + USE SIGNAL + FIXED M3 ( %d 5004 ) ( * 9000 ) ;" % (n, n, n, x))
    return "\n".join(["VERSION 5.8 ;", 'DIVIDERCHAR "/" ;', 'BUSBITCHARS "[]" ;', "DESIGN plant ;", "UNITS DISTANCE MICRONS 1000 ;", "DIEAREA ( 0 0 ) ( 20016 20016 ) ;",
                      *("TRACKS %s 0 DO 556 STEP 36 LAYER %s ;" % (d, l) for l in ("M1", "M2", "M3") for d in "XY"),
                      "GCELLGRID X 0 DO 38 STEP 540 ;", "GCELLGRID Y 0 DO 38 STEP 540 ;", "PINS %d ;" % len(pins), *pins, "END PINS",
                      "NETS %d ;" % len(nets), *nets, "END NETS", "END DESIGN", ""])


def fixed_wire_check(s, odb, types, strict=None):
    """the spacing the router's check leaves out: between two FIXED signal wires -> the receipt's `fixed_wires` block, never a verdict of its own.
    drc_truth.py (drt::check_drc judged on the merged metal, the technology's minimum) on the same database, trusted only if it reports the planted
    12 nm pair, and only that one, in the same image.  A clock or other non-default rule's LARGER spacing is no part of it (that check ignores such
    rules): between two FIXED wires it stays unchecked, and the block says so.  None = fewer than two nets with FIXED wires."""
    n = types.get("FIXED", {}).get("nets", 0)
    if types and n < 2:
        return None
    out = dict(types=types, ndr_spacing="NOT CHECKED between two FIXED wires")
    if not types:
        return dict(out, state="NOT CHECKED", why="the check log names no wire types")
    import drc_truth
    strict = strict or drc_truth.run
    size = os.path.getsize(odb)
    try:
        s.fits("check_drc", odb)
        (s.work / "plant.def").write_text(plant_def())
        (s.work / "plant.tcl").write_text(PLANT_TCL)
        rc, log = s.run("plant", [], ["-no_init", "-exit", "/w/plant.tcl"], size=1)
        if rc or "OT_PLANT_DONE" not in log:
            raise RuntimeError("the planted database was not written (rc %s, %s)" % (rc, s.work / "plant.log"))
        kw = dict(image=s.image, docker=tuple(s.docker.split()), mem=s.mem, work=str(s.work), timeout=timeout_s(size))
        c = strict(s.work / "plant.odb", **kw)
        got = [sorted(r.get("nets") or []) for r in c.get("real_first") or []]
        if c.get("real_candidates") != 1 or got != [["p1a", "p1b"]]:
            raise RuntimeError("the planted error was not found as planted (%s real, nets %s)" % (c.get("real_candidates"), got))
        r = strict(Path(odb), **kw)
        if r.get("odb_sha256") != sha256(odb) or type(r.get("real_candidates")) is not int:
            raise RuntimeError("the strict check names another database or no count")
    except Exception as exc:  # noqa: BLE001 - not checked is said, never read as clean
        return dict(out, state="NOT CHECKED", why="%s: %s" % (type(exc).__name__, str(exc)[:300]))
    return dict(out, state="CHECKED", control="planted 12 nm pair found", real_candidates=r["real_candidates"], report_markers=r.get("report_markers"),
                by_rule=r.get("by_rule"), real_first=(r.get("real_first") or [])[:20], tool_sha256=r.get("tool_sha256"))


def fixed_line(e):
    """one line on the FIXED wires of a receipt, "" when it has none"""
    f = e.get("fixed_wires")
    if not f:
        return ""
    t = "; ".join("%s %s nets %s paths" % (k, v["nets"], v["paths"]) for k, v in sorted(f["types"].items())) or "types unknown"
    what = "strict check: %d real candidate(s)" % f["real_candidates"] if f["state"] == "CHECKED" else "NOT CHECKED (%s)" % f.get("why")
    return "ROUTE_BIND FIXED-WIRES %s | spacing between two FIXED wires, technology minimum: %s | clock / special rule spacing: %s" % (t, what, f["ndr_spacing"])


def check_only(odb, image, docker="sudo docker", runner=run_logged, work=None, tool="route_bind check-only", mem=None, base_odb=None,
               base_sha256=None, strict=None, base_kit=None):
    """the obstruction-free router check of a written database (receipt guard 12-18): the wave / repair pass has dropped every
    temporary obstruction and written the database; this measures that it holds none, runs the router check-only
    (detailed_route -droute_end_iter 0, on a copy: `odb` is never changed) and leaves the receipt.  -> receipt path.
    Raises ValueError for a database that still holds an obstruction (no receipt) and RuntimeError when the check did not run.
    BASE-OBS-1219: base_odb = the counted base the database was repaired from.  Obstructions the base holds IDENTICALLY (the same
    multiset of layer / box / instance / flag lines: the same count and set sha256) are design obstructions the router ran with,
    not temporary ones: they are accepted and recorded in the receipt.  An obstruction not in the base, a changed one or a missing
    one still refuses.  base_sha256 = the database sha256 of the COUNTED record (credit_repair plan / the record), named by the
    caller: a base path alone is not trusted (a lane could pass a base of its own making that holds its temporary obstructions),
    so the base's bytes must hash to it, else nothing runs.
    BASE-KIT 12-30: base_kit = the unit's own kit, for a unit with no counted database (kit_base: flow-log anchored, no database named by the
    caller); the obstruction set must equal it exactly after the kit's declared die_bays_off.tcl."""
    odb = Path(odb).resolve()
    design = None
    if base_kit is not None and base_odb is not None:
        raise Refused("base-unanchored", "--base-kit and --base-odb are two different bases: pass one")
    kinfo = kit_base(base_kit) if base_kit is not None else None
    if kinfo:
        shas = [sha256(p) for p in (odb, kinfo["odb"], kinfo["route_odb"], kinfo["route_odb"].with_name("6_final.odb")) if p.is_file()]
        counted_refusal(kinfo, odb_shas=shas)
    if base_odb is not None:
        want_sha = str(base_sha256 or "").lower()
        if not re.fullmatch(r"[0-9a-f]{64}", want_sha):
            raise Refused("base-sha-mismatch", "--base-odb %s needs --base-sha256 = the counted record's database sha256 (64 hex), got %r"
                          % (base_odb, base_sha256))
        if not Path(base_odb).is_file():
            raise Refused("base-missing", "--base-odb %s is not a file" % base_odb)
        got_sha = sha256(Path(base_odb))
        if got_sha != want_sha:
            raise Refused("base-sha-mismatch", "base %s is not the counted record's database: sha256 %s, the record names %s"
                          % (base_odb, got_sha, want_sha))
    work = Path(work or (odb.parent / ("route_binding.%s.check" % sha256(odb)[:16])))
    work.mkdir(parents=True, exist_ok=True)
    s = Session(work, image, docker, runner, mem or mem_cap_gb())
    s.fits("iter0", odb)
    rpt, after = work / "check.drc.rpt", work / "after.odb"
    box, tried = None, []
    try:
        for box in (None,) + BOX_SIZES:
            (work / "check.tcl").write_text(check_tcl(box))
            rpt.unlink(missing_ok=True)
            after.unlink(missing_ok=True)
            rc, log = s.run("check", [(odb, "/in/final.odb", True)],
                            ["-threads", str(min(8, os.cpu_count() or 8)), "-no_init", "-exit", "/w/check.tcl"],
                            size=os.path.getsize(odb), kind="iter0")
            pins = DRT1231.findall(log)
            if not (rc and pins and "OT_CHECK_DONE" not in log):
                break                                         # it ran, or failed for another reason: no retry
            tried.append(dict(size=box or BOX_SIZE0, pin=pins[0]))  # WORKBOX-1222: only DRT-1231 changes the box size
            shutil.copyfile(work / "check.log", work / ("check.size%d.log" % (box or BOX_SIZE0)))
        else:
            raise RuntimeError("router check-only stopped with DRT-1231 at every work-box size (%s): %s"
                               % (", ".join("%d: %s" % (x["size"], x["pin"]) for x in tried), work / "check.log"))
        if box_size_of(log) != box:
            raise RuntimeError("router check-only: the log names work-box size %r, the run asked for %r (%s)"
                               % (box_size_of(log), box, work / "check.log"))
        n = re.findall(r"^OT_OBSTRUCTIONS (\d+)\s*$", log, re.M)
        if rc or "OT_CHECK_DONE" not in log or not rpt.is_file() or not n:
            raise RuntimeError("router check-only did not run (rc %s: %s)" % (rc, work / "check.log"))
        hbn = re.findall(r"^OT_HOOK_BLOCKAGES (\d+)\s*$", log, re.M)
        if not hbn:                                    # COORD 12-24: fail closed; CHECK_TCL prints the line, a Tcl API error before it stops the script and leaves none
            raise Refused("hook_blockages", "no OT_HOOK_BLOCKAGES line in the check log of %s: the count of the rowless_block hook's placement blockages is unknown "
                          "(hook blockage not excluded)" % odb)
        if any(int(n) for n in hbn):                   # every line counts: one non-zero count is enough, whichever comes first or last
            raise Refused("hook_blockages", "hook blockage left: %s holds %s placement blockage(s) of the rowless_block hook (block property ot_rowless_boxes / ot_rowless_fixed): "
                          "remove them (the hook's post step) and write the database again" % (odb, max(int(n) for n in hbn)))
        if int(n[-1]):
            if base_odb is None and kinfo is None:
                raise Refused("obstructions", "%s holds %s obstruction(s): drop every temporary obstruction, write the database again, then "
                              "check it; design obstructions the counted base holds identically: pass --base-odb and --base-sha256 "
                              "(counted sha, tally col 9)" % (odb, n[-1]))
            cnt, ssha, have = obstruction_set(log)
            if cnt != int(n[-1]):
                raise RuntimeError("router check-only listed %d of %s obstructions (%s)" % (cnt, n[-1], work / "check.log"))
            hook = None
            if kinfo:
                name = re.findall(r"^OT_DESIGN (\S+)\s*$", log, re.M)
                if not name:
                    raise RuntimeError("router check-only printed no design name (%s)" % (work / "check.log"))
                counted_refusal(kinfo, design=name[-1])
                base_odb = kinfo["odb"]
                bcnt, bsha, want, hook = kit_obstructions(kinfo, name[-1], image, docker, runner, mem)
            else:
                bcnt, bsha, want = base_obstructions(base_odb, image, docker, runner, mem)
            if have != want:
                extra, missing = sum((have - want).values()), sum((want - have).values())
                raise Refused("obstructions", "%s holds %s obstruction(s) that are not the design obstructions of the base %s (%d): %d not "
                              "in the base, %d of the base missing or changed: drop every temporary obstruction, write the database "
                              "again, then check it" % (odb, n[-1], base_odb, bcnt, extra, missing))
            design = dict(base_odb=str(Path(base_odb).resolve()), base_odb_sha256=kinfo["sha256"] if kinfo else got_sha, count=cnt, set_sha256=ssha)
            if kinfo:
                design.update(base_kit=str(kinfo["kit"]), anchor="kit flow log sha1", floorplan_odb_sha256=sha256(kinfo["fp_odb"]), hook=hook)
        if not after.is_file():
            raise RuntimeError("router check-only left no database copy to compare (%s)" % (work / "check.log"))
        # the iteration runs on a copy and may REPAIR what it finds: its report then under-counts the original.  Receipt only when
        # the copy is geometrically the original (as iter0() accepts a zero count)
        d = s.digest(odb, after, sha256(odb), opens="always", tag="check_digest", metal=True)
        o = d.get("opens") or {}
        if hidden_metal(d):                                   # the same rules as iter0() / bind: metal the check does not see
            raise ValueError("%s: field unserialised: %s" % (odb, hidden_metal(d)))
        if not d.get("equal"):
            kept = keep_router_copy(after, work, odb)
            raise Refused("router-rewired", rewired_text(odb, d.get("difference"), kept))
        if o.get("unresolved") or not isinstance(o.get("open"), int):
            raise ValueError("%s: field opens: the open check of the database is incomplete (%s)" % (odb, o.get("first") or "no result"))
        if o["open"]:
            raise ValueError("%s: field opens: %d signal net(s) are open: a clean router count is not a clean database" % (odb, o["open"]))
    finally:
        after.unlink(missing_ok=True)
    ex = check_exemption(s, odb, rpt, work)                   # only now: geometry equal, no open net, no hidden metal
    how = ("router check-only (detailed_route -droute_end_iter 0 on a copy that the geometry digest shows equal to this database); "
           "count = its DRC report")
    if ex["free"]:
        how += "; %d of %d markers clock/NDR %sexempt (measured)" % (
            len(ex["free"]), ex["total"], "M1/M2 " if exempt_rule_of(ex["free"]) == EXEMPT_RULE else "")
    work_box = None
    if tried:
        work_box = dict(size=box, offset=0, step=BOX_STEP % box, reason="DRT-1231", tried=tried)
        how += "; work boxes of %d cells after DRT-1231 (%s)" % (
            box, ", ".join("size %d: pin %s" % (x["size"], x["pin"]) for x in tried))
    if design:
        how += "; holds the %d design obstructions of the %s %s identically (set %s)" % (
            design["count"], "unit's own kit pre-route database" if kinfo else "counted base", design["base_odb_sha256"][:12], design["set_sha256"][:12])
    # Only record a measurement reproducible from the log tail kept by write_evidence.
    antenna = check_antenna_count(log)
    if antenna is not None and check_antenna_count(log_tail(work / "check.log").decode(errors="replace")) != antenna:
        antenna = None
    fixed = fixed_wire_check(s, odb, wire_types(log), strict)
    if fixed:
        how += "; the router's check leaves out spacing between two FIXED wires (field fixed_wires)"
    return router_receipt(odb, rpt, tool, work / "check.log", antenna=antenna, obstructions=design["count"] if design else 0, how=how, fixed_wires=fixed,
                          open_nets=o["open"], nets_checked=o.get("checked"), design_obstructions=design, exempt_info=ex,
                          work_box=work_box)


def receipt_for(base, odb_sha):
    """the VERIFIED binding of exactly this database (find_receipt: the guard the sign-off uses; with several entries the worst
    count, not the last), else None.  Never the last entry of the file: an entry of another database, a hand-written one or one
    whose report changed afterwards is not this database's receipt."""
    return find_receipt_entry(base, None, odb_sha)


def ok_line(got):
    found, e = got
    d = e.get("design_obstructions") or {}
    line = "ROUTE_BIND OK sha %s drc %s obstructions %s design %s" % (str(e.get("odb_sha256"))[:12], found.get("drc"),
                                                                     e.get("obstructions"), d.get("count", 0))
    if e.get("markers_exempt"):
        line += " markers_total %s markers_exempt %s" % (e.get("markers_total"), e.get("markers_exempt"))
    return line


def refused_line(code, odb_sha, text):
    return "ROUTE_BIND REFUSED %s %s %s" % (code, odb_sha[:12] or "-", " ".join(str(text).split()))


def last_refusal(log_text):
    """the last ROUTE_BIND REFUSED line of a route_bind.log, else None"""
    got = re.findall(r"^ROUTE_BIND REFUSED .*$", log_text, re.M)
    return got[-1] if got else None


def tool_sha():
    h = hashlib.sha256()
    for n in TOOL_FILES:
        h.update((HERE / n).read_bytes())
    return h.hexdigest()[:16]


def previous_iter0(base, kit, odb_sha, image, tool):
    """an earlier sign-off's iteration-0 result for the same database, image and binding code, with its report and log still
    intact -> (record path, binding) or None"""
    for p in record_paths(base, kit):
        try:
            b = json.loads(Path(p).read_text())["route"]["binding"]
            it = b["iter0"]
            if (b["schema"], b["state"], b["odb_sha256"], it["image"], it["tool"]) == (SCHEMA, RULE.ITER0, odb_sha, image, tool) \
                    and isinstance(b["drc"], int) and evidence_count(os.path.dirname(p), it["evidence"]) == it["markers_total"]:
                return p, b
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            continue
    return None


def edit_known(b, base, kit):
    """evidence that the signed database WAS edited after route (else an unbound record only says the binding was not
    established): the digest differs, an ECO tool left a router copy or a receipt, or an editing post-route hook ran"""
    try:
        if (b.get("digest") or {}).get("equal") is False:
            return "geometry digest differs from the router database"
        if (Path(base) / ROUTED_COPY).exists() or any(e.get("kind") in ("router", "post_edit") for e in receipts(base)):
            return "an ECO tool left a router copy or a receipt"
        hooks = [h for h in post_route_hooks(base, kit) if not audit_hook(h, kit)]
        if hooks:
            return "editing post-route hook %s" % ", ".join(os.path.basename(h) for h in hooks)
    except Exception:  # noqa: BLE001 - a diagnostic field only
        pass
    return None


# ---- the binding -----------------------------------------------------------------------------------------------------
def _digest_summary(d):
    return {k: d.get(k) for k in ("seed_digest", "final_digest", "equal", "added_fillers", "rejected", "rejected_why", "difference",
                                  "halo", "opens", "seed_cached", "metal_only", "unserialised", "untapered")}


def bind(odb, base, kit, report_drc, report_source, out, image, docker="sudo docker", runner=run_logged, consumed_sha=None,
         report_antenna=None, drc_rpt=None):
    """-> the route binding record of the signed database `odb` (never raises; a failure is UNBOUND).  consumed_sha = the sha256
    the timing sessions started from: a database that changes during the sign-off is not bound.  The whole call has one wall-time
    budget (OT_ROUTE_BIND_BUDGET_S).  OT_ROUTE_BIND=off: nothing is evaluated, UNBOUND."""
    b = dict(schema=SCHEMA, state="UNBOUND", odb=str(odb), odb_sha256=None, seed=None, digest=None, added=None, markers=None,
             receipt=None, receipt_refusals=[], iter0=None, report_drc=report_drc, report_source=report_source, drc=None, source=None, reason=None,
             antenna=report_antenna, antenna_source=None, evidence=None, rechecked_state=None, need_gb=None, at=now())

    def unbound(why):
        b.update(state="UNBOUND", drc=None, reason="%s (%s)" % (UNBOUND, why), why=why, edited=edit_known(b, base, kit))
        return b

    def done(state, drc, how, added=None):
        if sha256(odb) != b["odb_sha256"]:
            return unbound("the database changed during the sign-off")
        b.update(state=state, drc=drc, added=added, source="%s; %s" % (b["report_source"], how))
        return b
    old = None
    if threading.current_thread() is threading.main_thread():
        def stop(num, frame):
            raise KeyboardInterrupt("signal %d" % num)
        old = signal.signal(signal.SIGTERM, stop)
    deadline = None
    try:
        if os.environ.get("OT_ROUTE_BIND", "").strip().lower() == "off":
            try:
                b["odb_sha256"] = sha256(odb)
            except OSError:
                pass
            return unbound("off: OT_ROUTE_BIND=off")
        b["budget_s"] = float(os.environ.get("OT_ROUTE_BIND_BUDGET_S") or BUDGET_S)
        deadline = time.monotonic() + b["budget_s"]
        odb, base = Path(odb), Path(base)
        b["odb_sha256"] = sha256(odb)
        if consumed_sha and consumed_sha != b["odb_sha256"]:
            return unbound("the database changed during the sign-off")
        seed, why = find_seed(base, kit)
        if seed:
            b["seed"] = {k: seed[k] for k in ("path", "sha256", "anchor")}
        seed_count = None if report_drc is None else max(report_drc, (seed or {}).get("receipt_drc") or 0)
        # A base without any router report (a copied database signed beside its routed twin): the count the router measured on the
        # seed is in the seed's receipt, which find_seed takes only after fault() verified it and its sha256 is the seed file's.
        if report_drc is None and drc_rpt is None and seed and type(seed.get("receipt_drc")) is int:
            seed_count, b["report_source"] = seed["receipt_drc"], "seed receipt"
        if seed and seed["sha256"] == b["odb_sha256"]:
            _evidence(b, out, base, seed_count, drc_rpt, "", seed["log"])
            return done("BOUND-IDENTICAL", seed_count, "signed DB is byte-identical to the router DB (%s)" % seed["anchor"])
        b["receipt_refusals"] = refusals(base, b["odb_sha256"])
        got = find_receipt_entry(base, kit, b["odb_sha256"])
        r = got[0] if got else None
        if r:
            b["receipt"] = r
            if got[1].get("markers_exempt"):          # a check-only receipt that set clock/NDR markers aside: the sign-off shows the split
                b["receipt_markers"] = dict(total=got[1]["markers_total"], exempt=got[1]["markers_exempt"])
            drc = r["drc"] if report_drc is None else max(report_drc, r["drc"])
            if report_drc is None:
                b["report_source"] = "receipt"
            if r["rechecked"] or r["antenna"] is not None:
                b["antenna"], b["antenna_source"] = r["antenna"], "receipt %s" % r["path"]
            if r["rechecked"]:
                b["rechecked_state"] = "RECHECKED"
            if drc == r["drc"]:               # the receipt's evidence travels with this record, so it can be re-used again
                try:
                    Path(out).mkdir(parents=True, exist_ok=True)
                    for k in ("rpt", "log"):
                        src, dst = Path(r["dir"]) / r["evidence"][k], Path(out) / r["evidence"][k]
                        if src.resolve() != dst.resolve():
                            shutil.copyfile(src, dst)
                    b["evidence"] = r["evidence"]
                except OSError:
                    pass
            return done("BOUND-RECEIPT", drc, "receipt for these DB bytes: %s %s" % (r["kind"], r["path"]), r["added"])
        if seed and flow_unedited(base, odb, seed):
            b["note"] = "final DB is the flow's own output of the router DB (%s): no sign of an edit, geometry not compared" % seed["anchor"]
            return done(RULE.FLOW, None, b["note"])
        work = (Path(out) / "route_binding").resolve()
        s = Session(work, image, docker, runner, mem_cap_gb(), deadline)
        if seed:
            work.mkdir(parents=True, exist_ok=True)
            d = s.digest(seed["path"], odb, seed["sha256"])
            b["digest"] = _digest_summary(d)
            if hidden_metal(d):
                return unbound(hidden_metal(d))
            if d["equal"]:
                _evidence(b, out, base, seed_count, drc_rpt, "", seed["log"])
                return done("BOUND-GEOMETRY", seed_count, "route DB geometry == final DB (%d post-route filler instances; %s)"
                            % (d.get("added_fillers") or 0, seed["anchor"]), 0)
            o = d.get("opens")
            if not o or o.get("unresolved"):
                return unbound("open check of the edited database incomplete: %s" % (o and o.get("first")))
            a, _ = s.check_drc(seed["path"], "seed")
            c, ant = s.check_drc(odb, "final", antenna=True, special=True)
            new = PED.drc_markers(c) - PED.drc_markers(a)
            # the clock / NDR M1/M2 artefact of this check can also appear as an ADDED marker at an edited clock net: the same
            # measured-gap exemption as iteration 0, measured on the signed database; exempt markers are recorded, not counted
            nets = work / "final.ndr.txt"
            special = {G.plain(x) for x in nets.read_text().split()} if nets.is_file() else set()
            ask = sorted(m for m in new if exempt(m, dict(inst_on_net=True, notch_clear=True, gap=10 ** 9, spacing=0), special))
            free = []
            if ask:
                try:
                    gaps = s.digest(odb, odb, b["odb_sha256"], tag="added_digest", metal=True, markers=ask).get("gaps") or {}
                except Exception:       # the gap measurement failed: other added markers are still measured defects and count
                    if not any(m not in ask for m in new):
                        raise
                    gaps = {}
                free = [m for m in ask if exempt(m, gaps.get(m), special)]
                for m in free:
                    del new[m]
            n = sum(new.values())
            entries = "".join(PED.raw_entries(c, new))
            (work / "added_markers.rpt").write_text(entries)
            b["markers"] = dict(file=str(work / "added_markers.rpt"), seed=sum(PED.drc_markers(a).values()),
                                final=sum(PED.drc_markers(c).values()), added=sorted(new.elements())[:50],
                                exempt=len(free), exempt_first=free[:20])
            if free:
                b["note"] = "%d added clock/NDR M1/M2 spacing marker(s) with a measured legal gap set aside, not counted" % len(free)
            b["antenna"], b["antenna_source"] = ant, "check_antennas on the final database"
            count = None if seed_count is None else seed_count + n + o["open"]
            b["rechecked_state"] = "RECHECKED"
            _evidence(b, out, base, count, drc_rpt, entries + "".join("violation type: open net\n\t%s\n" % x for x in o["first"][:o["open"]]),
                      seed["log"])
            return done("RECHECKED", count, "final DB differs from the router DB (%s): check_drc added %d markers, %d open nets"
                        % (",".join(sorted(d.get("difference") or {})), n, o["open"]), n)
        why = "%s, no binding receipt" % why
        if os.environ.get("OT_ROUTE_BIND_ITER0", "").strip() != "1":      # report-only and costly (module doc): on request
            return unbound("%s; router iteration 0 runs on request only (OT_ROUTE_BIND_ITER0=1) and is report-only" % why)
        tool = tool_sha()
        prior = previous_iter0(base, kit, b["odb_sha256"], image, tool)
        if prior:
            p, old_b = prior
            Path(out).mkdir(parents=True, exist_ok=True)
            for k in ("rpt", "log"):
                src, dst = Path(p).parent / old_b["iter0"]["evidence"][k], Path(out) / old_b["iter0"]["evidence"][k]
                if src.resolve() != dst.resolve():
                    shutil.copyfile(src, dst)
            b["digest"], b["antenna"], b["antenna_source"] = old_b["digest"], old_b["antenna"], old_b["antenna_source"]
            b["iter0"] = dict(old_b["iter0"], reused_from=p)
            if report_drc is None:
                b["report_source"] = "router iteration 0"
            bad = old_b["iter0"]["bad"]
            b["note"] = ITER0_NOTE % bad
            return done(RULE.ITER0, max(bad, report_drc or 0), "router iteration 0 of these bytes reused from %s: %d findings"
                        % (p, bad))
        work.mkdir(parents=True, exist_ok=True)
        r = iter0(s, odb, b["odb_sha256"])
        d = r["digest"]
        o = d.get("opens") or {}
        b["digest"] = _digest_summary(d)
        if hidden_metal(d):
            return unbound("%s; %s" % (why, hidden_metal(d)))
        bad = r["markers"] + (o.get("open") or 0)
        if bad == 0 and (not d["equal"] or o.get("unresolved") or o.get("open") is None):
            return unbound("%s; router iteration 0 %s: no silent repair is accepted" % (
                why, "changed the geometry (%s)" % ",".join(sorted(d["difference"])) if not d["equal"] else "left the open check incomplete"))
        b["iter0"] = dict(why_no_seed=why, image=r["image"], tool=tool, top_layer=r["top_layer"], markers_total=r["total"],
                          markers_exempt=r["exempt"], exempt_nets=r["exempt_nets"], first=r["first"], measured=r["measured"],
                          open_nets=o.get("open"), bad=bad, evidence=None)
        b["antenna"], b["antenna_source"] = r["antenna"], "check_antennas on the final database (iteration 0 session)"
        b["note"] = ITER0_NOTE % bad
        if report_drc is None:
            b["report_source"] = "router iteration 0"
        how = "detailed_route -droute_end_iter 0 on the final DB (%s, M2-%s): %d markers (%d clock/NDR M1/M2 exempt), %s open nets" \
            % (r["image"], r["top_layer"], r["markers"], r["exempt"], o.get("open"))
        if d["equal"] and not o.get("unresolved") and o.get("open") is not None:
            try:
                Path(out).mkdir(parents=True, exist_ok=True)
                b["iter0"]["evidence"] = write_evidence(out, b["odb_sha256"], (work / "iter0.drc.rpt").read_text(errors="replace"),
                                                        work / "iter0.log")
            except OSError:
                pass
        return done(RULE.ITER0, max(bad, report_drc or 0), how, None)
    except Budget as exc:
        return unbound(str(exc))
    except RecheckTimeout as exc:
        return unbound(str(exc))
    except Oom as exc:
        b["need_gb"] = exc.need
        return unbound(str(exc))
    except BaseException as exc:  # noqa: B036 - fail closed; a stop signal still ends the process below
        if isinstance(exc, (KeyboardInterrupt, SystemExit)):
            raise
        return unbound("re-check failed: %s: %s" % (type(exc).__name__, str(exc)[:300]))
    finally:
        if old is not None:
            signal.signal(signal.SIGTERM, old)


def _evidence(b, out, base, count, drc_rpt, extra, log):
    """put the report and router-log tail of a bound count into the sign-off output, so that the record can be re-used"""
    if not isinstance(count, int):
        return
    try:
        text = Path(drc_rpt).read_text(errors="replace") if drc_rpt else ""
        text += extra
        if n_markers(text) != count:
            return                    # the count does not come from this report: this record is not re-usable as a receipt
        Path(out).mkdir(parents=True, exist_ok=True)
        b["evidence"] = write_evidence(out, b["odb_sha256"], text, log)
    except (OSError, TypeError):
        b["evidence"] = None


def receipt_dir(base):
    """where a sign-off may leave a receipt beside the database: a writable ORFS results base, never an export or record copy"""
    base = Path(base).resolve()
    if route_log(base) is None or not os.access(base, os.W_OK) or re.search(r"signed-(export|1114|store)", str(base)):
        return None
    return base


def remember(base, b, out):
    """a sign-off leaves its verified binding beside the database (when that is a kit's results base) for a later re-sign without
    the route checkpoint; the record in `out` carries the same and is all an export gets"""
    d = receipt_dir(base)
    if d is None or b.get("state") not in VERIFIED or b.get("state") == "BOUND-RECEIPT" or not b.get("evidence"):
        return None
    try:
        ev = b["evidence"]
        for k in ("rpt", "log"):
            tmp = d / (ev[k] + ".tmp%d" % os.getpid())
            shutil.copyfile(Path(out) / ev[k], tmp)
            os.replace(tmp, d / ev[k])
        return add_receipt(d, dict(kind="signoff", odb_sha256=b["odb_sha256"], state=b["state"], rechecked_state=b.get("rechecked_state"),
                                   drc=b["drc"], added=b.get("added") or 0, antenna=b.get("antenna"), evidence=ev, tool="signoff.py",
                                   how=b.get("source"), written_by=WRITER))
    except (OSError, ValueError):
        return None


def keep_routed(src_base, dst_base, kit=None):
    """before a tool replaces (or leaves behind) the router's database: put the anchored checkpoint of src_base into dst_base as
    ROUTED_COPY, so the sign-off can compare the edited result with it.  -> path, or None when src_base has no anchored checkpoint"""
    dst = Path(dst_base) / ROUTED_COPY
    seed, _ = find_seed(src_base, kit)
    if not seed:
        return None
    if dst.exists():
        return dst if sha256(dst) == seed["sha256"] else None
    shutil.copy2(seed["path"], dst)
    if "receipt" in seed["anchor"]:
        e = next(e for e in receipts(src_base) if e.get("kind") == "router" and e.get("odb_sha256") == seed["sha256"])
        for k in ("rpt", "log"):
            if not (Path(dst_base) / e["evidence"][k]).exists():
                shutil.copy2(Path(src_base) / e["evidence"][k], Path(dst_base) / e["evidence"][k])
        add_receipt(dst_base, dict(e, odb=dst.name))
    return dst


def run_check(a):
    """route_bind.py check: `ROUTE_BIND OK sha <12> drc <n> obstructions <n> design <n>` and exit 0, or one
    `ROUTE_BIND REFUSED <code> <odb sha12> <text>` line on stdout and exit 3 (2 stays usage, 1 an unexpected error).
    Codes: obstructions, base-sha-mismatch, base-missing, base-unanchored, base-counted, oom, router-rewired, router-failed."""
    try:
        sha = sha256(Path(a.odb))
    except OSError:
        sha = ""
    try:
        path = check_only(a.odb, a.image, a.docker, base_odb=a.base_odb, base_sha256=a.base_sha256, base_kit=getattr(a, "base_kit", None))
    except Refused as exc:
        print(refused_line(exc.code, sha, exc), flush=True)
        return 3
    except Oom as exc:
        print(refused_line("oom", sha, exc), flush=True)
        return 3
    except RecheckTimeout as exc:                                  # killed by the wall-time limit: no result at all
        print("ROUTE_BIND TIMEOUT %s %s" % (sha[:12] or "-", " ".join(str(exc).split())), flush=True)
        return 4
    except (ValueError, RuntimeError) as exc:                  # the router did not run / its result cannot be believed
        print(refused_line("router-failed", sha, exc), flush=True)
        return 3
    found = receipt_for(Path(path).parent, sha)
    if found:
        print(ok_line(found))
        if fixed_line(found[1]):
            print(fixed_line(found[1]))
    print(path)
    return 0


def measure_markers(odb, rpt, special, image, docker="sudo docker", runner=run_logged, work=None, mem=None):
    """MEASURE-1223 (COORD): the measurement + verdict of every marker of a router report that the exemption could set aside, on an EXISTING
    database (one geometry digest, minutes; the 2-hour detailed route is NOT repeated).  Changes nothing, writes no receipt.
    -> dict(odb_sha256, total, eligible, rows=[dict(marker, verdict, why, gap, spacing, pair_need, pairs_ok, shapes, inst_on_net)])"""
    odb = Path(odb).resolve()
    sha = sha256(odb)
    work = Path(work or (odb.parent / ("route_binding.%s.measure" % sha[:16])))
    work.mkdir(parents=True, exist_ok=True)
    found = list(PED.drc_markers(Path(rpt).read_text(errors="replace")).elements())
    special = {G.plain(x) for x in special}
    ask = sorted({m for m in found if exempt(m, dict(inst_on_net=True, notch_clear=True, gap=10 ** 9, spacing=1, rule_min=0), special, any_layer=True)})
    gaps = {}
    if ask:
        s = Session(work, image, docker, runner, mem or mem_cap_gb())
        gaps = s.digest(odb, odb, sha, tag="check_gaps", metal=True, markers=ask).get("gaps") or {}
    rows = []
    for m in ask:
        v, why = exempt_verdict(m, gaps.get(m), special, any_layer=True)
        rows.append(dict(marker=m, verdict=v, why=why, **(gaps.get(m) or {})))
    return dict(odb_sha256=sha, total=len(found), eligible=len(ask), rows=rows)


def run_measure(a):
    special = [x for x in (a.special_nets or "").split(",") if x]
    if a.receipt:
        want = sha256(Path(a.odb))
        ents = [e for e in (json.loads(Path(a.receipt).read_text()).get("entries") or []) if e.get("odb_sha256") == want and e.get("kind") == "router"]
        if not ents:
            print("ROUTE_BIND MEASURE REFUSED: no router entry of this database in %s" % a.receipt)
            return 3
        special += list(ents[-1].get("special_nets") or [])
    if not special:
        print("ROUTE_BIND MEASURE REFUSED: no clock / non-default-rule net named (--special-nets A,B or --receipt)")
        return 3
    res = measure_markers(a.odb, a.drc_rpt, special, a.image, a.docker, work=a.work)
    for r in res["rows"]:
        if r["verdict"] != "EXEMPT" or a.all:
            print("%s\t%s\tgap %s\tneed %s\tdefault %s\t%s" % (r["verdict"], r["marker"], r.get("gap"), r.get("pair_need"), r.get("spacing"), r["why"]))
    n = sum(r["verdict"] != "EXEMPT" for r in res["rows"])
    print("ROUTE_BIND MEASURE sha %s markers %d eligible %d not-exempt %d" % (res["odb_sha256"][:12], res["total"], res["eligible"], n))
    if a.out:
        Path(a.out).write_text(json.dumps(res, indent=1))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    me = sub.add_parser("measure", help="measure + verdict of every exemption-eligible marker of a router report on an existing database (no router run, no receipt)")
    me.add_argument("--odb", required=True)
    me.add_argument("--drc-rpt", required=True)
    me.add_argument("--receipt", help="route_binding.json: the special nets come from the last router entry of this database")
    me.add_argument("--special-nets", help="comma-separated clock / non-default-rule nets (adds to the receipt's)")
    me.add_argument("--image", required=True)
    me.add_argument("--docker", default="sudo docker")
    me.add_argument("--work")
    me.add_argument("--out")
    me.add_argument("--all", action="store_true", help="print the exempt ones too")
    r = sub.add_parser("receipt")
    r.add_argument("--odb", required=True)
    r.add_argument("--drc-rpt", required=True)
    r.add_argument("--log", required=True)
    r.add_argument("--tool", required=True)
    c = sub.add_parser("check")
    c.add_argument("--odb", required=True, help="the written database, every temporary obstruction already dropped")
    c.add_argument("--image", required=True)
    c.add_argument("--docker", default="sudo docker")
    c.add_argument("--base-odb", help="the counted base the database was repaired from: obstructions it holds identically are accepted")
    c.add_argument("--base-sha256", help="the counted record's database sha256 (64 hex): --base-odb must hash to it")
    c.add_argument("--base-kit", help="a unit with no counted database: its own kit directory; its pre-route database (flow-log anchored) is the base")
    rd = sub.add_parser("read", help="the receipt of THIS database: ROUTE_BIND OK ... (exit 0), else NO RECEIPT with the refusal of the log (exit 3)")
    rd.add_argument("--odb", required=True)
    rd.add_argument("--log", help="route_bind.log of the check run: its refusal line names why there is no receipt")
    s = sub.add_parser("status")
    s.add_argument("--base", required=True, help="results base that holds the signed database")
    s.add_argument("--kit")
    a = ap.parse_args(argv)
    if a.cmd == "receipt":
        print(router_receipt(a.odb, a.drc_rpt, a.tool, a.log))
        return 0
    if a.cmd == "measure":
        return run_measure(a)
    if a.cmd == "check":
        return run_check(a)
    if a.cmd == "read":
        odb = Path(a.odb).resolve()
        e = receipt_for(odb.parent, sha256(odb)) if odb.is_file() else None
        if e:
            print(ok_line(e))
            return 0
        log = Path(a.log).read_text(errors="replace") if a.log and Path(a.log).is_file() else ""
        print("ROUTE_BIND NO RECEIPT %s" % (last_refusal(log) or "no ROUTE_BIND REFUSED line in the log"))
        return 3
    seed, why = find_seed(a.base, a.kit)
    print(json.dumps(dict(seed=seed, why=why, hooks=post_route_hooks(a.base, a.kit))))
    return 0 if seed else 1


if __name__ == "__main__":
    sys.exit(main())
