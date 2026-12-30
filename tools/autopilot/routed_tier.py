#!/usr/bin/env python3
"""routed_tier.py -- the reporting tier ROUTED-DRC-OPEN (OWNER 12-06) and a read-only classifier of every record.

Four tiers, flags on each record (a type counts in every tier it meets).  Nested (see nest()): SIGNED OFF is inside ROUTED+DRC and
ROUTED+TIMING, both inside ROUTED; ROUTED+DRC and ROUTED+TIMING stay independent of each other:
  ROUTED           routing clean (OWNER 12-06): detail-routed export on the explorer, bound by record id (64 hex) AND database hash (64 hex,
                   equal to the exported database sha256; no hashless record), macros powered (record pg evidence; static PWR-PRECHECK
                   sidecar lanes/PWR-PRECHECK.tsv is ESTIMATE), all-layer short scan of THAT database = 0, router DRC count from
                   5_2_route.json recorded (any value) beside the fresh drt::check_drc count when recorded.
  ROUTED+DRC       ROUTED and router DRC == 0.
  ROUTED+TIMING    ROUTED and EXTRACTED TT setup >= -42 ps and internal FF hold >= 0 (input-port-start hold is the parent's job); DRC may be
                   open.  An ESTIMATE timing never qualifies.
  SIGNED OFF       the clean sign-off the counter already credits (count_hourly.archived_index_rows), unchanged; the headline is exactly this.
The record's "tier" label is its highest meeting set; the four counts are reported per die and never merged or added to a headline.
Values read from a record are EXTRACTED; values from a static check or inferred are ESTIMATE.  Read-only: writes nothing unless
--write-tsv / --write-json are given.
An indexed Stage 1 receipt may have separate native timing. Each row in lanes/STAGE2-TIMING.tsv names the Stage 1 receipt SHA,
ODB SHA and Stage 2 receipt SHA in that order. The unchanged native Stage 2 JSON is lanes/stage2_timing/<receipt SHA>.json.
The separate timing receipt must use the 833 ps period, 60 ps setup and 25 ps hold in its golden SDC and applied policy for timing credit.

    python3 routed_tier.py [--index <agidock_archive_index.json>] [--cache <release cache>] [--write-tsv F] [--write-json F]

PUBLISH-PATH-TRUTH 12-16: do NOT pass --coord ~/coord.  With no --coord the ledgers AND the outputs
resolve the one absolute hub path (hub_coord.HUB_COORD) and the run refuses anywhere else; ~/coord is
the hub only on intel2.  --rate-row calls stage1_tally.write(), so this is a publish path too.  Set
COUNT_COORD for a test or a deliberate dry run.
"""
import base64
import gzip
import hashlib
import json
import math
import os
import re
import sys
import tempfile
import time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
for _p in (HERE.parent / "explorer" / "tools", HERE.parent / "fleet"):
    sys.path.insert(0, str(_p))
import record_meta  # noqa: E402  (stdlib only; the explorer reads the same extractor)
import archive_pending  # noqa: E402  (COORD 12-24: host-held archive marker; tools/fleet)
import host_held_stage1  # noqa: E402  (COORD 12-26: finished stage-1 routes held on two hosts; tools/fleet)
import hub_coord  # noqa: E402  (PUBLISH-PATH-TRUTH 12-16: one absolute hub path for ledgers and outputs)

SO, RT1, RD, RT, NONE = "SIGNED-OFF", "ROUTED", "ROUTED+DRC", "ROUTED+TIMING", "NOT-ROUTED"
CLEAN, OPEN, NOT_ROUTED = SO, RT1, NONE      # tier labels kept under the old names for callers
FLAGS = ("signed_off", "routed", "routed_drc", "routed_timing")
HEX64 = re.compile(r"^[0-9a-f]{64}$")
EXPORT_STATUS = ("ARCHIVED", "RTX-FULL-AGI-META", "ARCHIVE-PENDING")      # ARCHIVE-PENDING (COORD R37 C7 12-10): AGIdock copy done, rtx-pro verification outstanding: export never blocks the count


def sidecar(path, ncols):
    """lanes tsv -> list of column lists (comments skipped)"""
    out = []
    try:
        for ln in Path(path).read_text().splitlines():
            f = ln.split("\t")
            if ln.strip() and not ln.startswith("#") and len(f) >= ncols:
                out.append(f)
    except OSError:
        pass
    return out


def nonzero(v):
    try:
        return float(v) > 0
    except ValueError:
        return False


PIN_SWEEP = "evidence/LAYERS2/pinsweep/results"      # <odb sha256>.json of the pin-aware scanner (main d918ab17ac5 or later)


def pin_sweep(lanes):
    """-> {database sha256: shorts} of the databases the pin-aware scanner has read"""
    out = {}
    for p in (Path(lanes) / PIN_SWEEP).glob("*.json"):
        try:
            j = json.loads(p.read_text())
        except (OSError, ValueError):
            continue
        if HEX64.match(p.stem) and "pin_shapes" in j and isinstance(j.get("shorts"), int):
            out[p.stem] = j["shorts"]
    return out


def load_sidecars(coord):
    """lanes/SHORT-SCAN.tsv   db sha256 <tab> shorts <tab> source        (a scan of exactly that database, EXTRACTED)
       lanes/PWR-PRECHECK.tsv db sha256 <tab> POWERED|UNPOWERED <tab> source   (static pre-launch check, ESTIMATE)"""
    lanes = hub_coord.lanes(coord)
    scans = {}
    for f in sidecar(lanes / "SHORT-SCAN.tsv", 3):
        if HEX64.match(f[0]) and not (f[0] in scans and nonzero(scans[f[0]][1])):     # R22: a non-zero row sticks
            scans[f[0]] = f
    for sha, n in pin_sweep(lanes).items():                                          # R22: the pin-aware re-scan
        if n > 0:
            scans[sha] = [sha, str(n), "pin sweep (pins-only scan)"]
    pwr = {f[0]: f for f in sidecar(lanes / "PWR-PRECHECK.tsv", 3) if HEX64.match(f[0])}
    return scans, pwr


def merged_column(coord, rid, db):
    """latest decisive merged-DRC verdict of this record / database (informational), or None"""
    last = None
    for f in sidecar(hub_coord.lanes(coord) / "MERGED-DRC.tsv", 6):
        if f[5] in ("PASS", "FAIL", "LANDING-FAIL") and (f[0] == rid or f[1] == db or (db and f[0] == db)):
            last = f[5]
    return last


def timing_passes(evidence):
    tt, ff = evidence["tt_ps"], evidence["ff_ps"]
    internal = evidence["internal_ff_ps"]
    ok_hold = (ff is not None and ff >= 0) or (evidence["hold_port_only"] and (internal is None or internal >= 0))
    return tt is not None and tt >= -42.0 and ok_hold


def join_stage2_timing(result, stage1, lanes, binding):
    """Read a separately retained native timing receipt for this exact indexed Stage 1 result."""
    if not binding or not result["routed"] or result["signed_off"] or stage1.get("stage") != 1:
        return
    if result["tt_ps"] is not None or result["ff_ps"] is not None:
        return
    route_record, odb, timing_record = binding[:3]
    if (route_record != result["record"] or odb != result["odb_sha256"]
            or stage1.get("tier") != RT1 or not HEX64.fullmatch(timing_record)):
        return
    try:
        raw = (lanes / "stage2_timing" / f"{timing_record}.json").read_bytes()
        if hashlib.sha256(raw).hexdigest() != timing_record:
            return
        timing = json.loads(raw)
        if timing.get("schema") != "opentallas.signoff.v1" or timing["inputs"]["odb_sha256"] != odb:
            return
        for corner in ("tt", "ff"):
            native = timing["corners"][corner]
            if native.get("done") is not True or native.get("parasitics") not in ("rcx", "spef"):
                return
        evidence = record_meta.tier_evidence(timing)
    except (OSError, UnicodeError, ValueError, KeyError, TypeError, AttributeError):
        return
    if any(v is None or not math.isfinite(v) for v in (evidence["tt_ps"], evidence["ff_ps"])):
        return
    result.update(tt_ps=evidence["tt_ps"], ff_ps=evidence["ff_ps"], stage2_record=timing_record)
    policy = timing.get("policy")
    sdc = policy.get("sdc_uncertainty_ps") if isinstance(policy, dict) else None
    required_frame = (
        isinstance(sdc, dict) and policy.get("period_ps") == 833.0
        and policy.get("uncertainty_setup_ps") == sdc.get("setup") == 60.0
        and policy.get("uncertainty_hold_ps") == sdc.get("hold") == 25.0
    )
    result["routed_timing"] = required_frame and timing_passes(evidence)
    if result["routed_timing"]:
        result["tier"] = RT1 + ("+DRC" if result["routed_drc"] else "") + "+TIMING"


def drc_truth_gate(rec):
    """COORD 12-08 count rule for the DRC-dependent tiers: -> (ok, note).  A record WITHOUT a checks.drc_truth section (every record
    counted before the classifier) is unchanged: ok.  A record with one needs count_rule_ok (router 0 bound by sha AND 0 real
    candidates); NOT MEASURED (crash / timeout) or a failed rule is never read as 0 real candidates.  Tier ROUTED does not call this."""
    t = ((rec or {}).get("checks") or {}).get("drc_truth")
    if not isinstance(t, dict):
        return True, None
    if t.get("count_rule_ok") is True:
        return True, "absolute DRC count: 0 real candidates"
    return False, "absolute DRC count: " + str(t.get("count_rule") or t.get("error") or "not measured")


def record_drc_mark(rec):
    """COUNT-AUDIT (REVIEW R79, t15): -> the mark text of a record whose OWN DRC count rule (checks.drc_truth) is not met, else ''.  drc_truth_gate withholds the
    routed+DRC tier for such a record, but tier ROUTED stays true and nothing reached the tally: 187 counted units failed their own rule with no mark.  A record
    WITHOUT the section (every record counted before the classifier) and a record whose rule is met carry no mark; a mark is never a count change."""
    t = ((rec or {}).get("checks") or {}).get("drc_truth")
    if not isinstance(t, dict) or t.get("count_rule_ok") is True:
        return ""
    rule = str(t.get("count_rule") or "")
    if rule.startswith("router DRC"):                    # router violations: the router_drc column already says it (28 live rows duplicated it)
        return ""
    if rule.startswith("NOT MEASURED") or not rule:      # the classifier did not run (CalledProcessError / PermissionError ...): a re-run, not a repair
        said = str(t.get("error") or rule)
        said = re.sub(r"^NOT MEASURED \(absolute DRC count did not run: ", "", said)
        return "record DRC NOT MEASURED: %s" % (re.split(r"[:)]", said, maxsplit=1)[0].strip()[:60] or "no count rule recorded")
    return "record DRC rule FAIL: %s of %s markers (router %s)" % (rule, t.get("report_markers", "?"), t.get("router_drc", "?"))


def plan_unjudged_mark(rec):
    """GATE-SCOPE 12-25 (COORD): -> "PLAN GATE PARTLY UNJUDGED (plan ...): ..." of a record whose kit came from a bind that left findings on other types
    unjudged (signoff.put_gate_scope_mark), else ''.  A mark, never a count change."""
    c = ((rec or {}).get("checks") or {}).get("plan_gate_scope")
    return str(c.get("mark") or "") if isinstance(c, dict) else ""


def wire_top(rec):
    """-> the highest metal layer number that carries SIGNAL / CLOCK wire in the record's own route evidence (0 = not recorded).  Read from checks.route_layer.wire_layers
    (signoff.route_layer_check: {"M2": nets, ..., "M11": nets}), else the record's short_scan.wire_layers census; a layer counts only with a non-zero count.  COORD 12-19:
    the old-stack mark is derived from this every publish, not from a hand-kept file (OLD-STACK.tsv listed only what layers_measured could measure: 5369 of 6637 UNMEASURED)."""
    rec = rec or {}
    for wl in (((rec.get("checks") or {}).get("route_layer") or {}).get("wire_layers"), (rec.get("short_scan") or {}).get("wire_layers")):
        if isinstance(wl, dict) and wl:
            tops = [int(k[1:]) for k, n in wl.items() if isinstance(k, str) and re.fullmatch(r"M\d+", k) and n]
            if tops:
                return max(tops)
    return 0


M11_GRT_GATE = 999        # = m11_exception.M9_FAIL_GATE: a count at exactly 999 passes


def grt_overflow(rec):
    """-> the Total overflow of the kit's LAST GRT-0096 report as signoff.route_layer_check recorded it (checks.route_layer.grt_overflow), or None (not recorded: an older record or a kit without a GRT log)"""
    v = (((rec or {}).get("checks") or {}).get("route_layer") or {}).get("grt_overflow")
    return v if isinstance(v, int) and not isinstance(v, bool) and v >= 0 else None


def grt_gate_why(top, ov):
    """R100 / COUNT-AUDIT 12-21 item 2, for EVERY counted route whose top wire is M11 or above (the exception writer's check_grt_gate only ran for exception rows, and a 124 nm M11 unit needs none):
    a last GRT overflow above 999 means GRT was not closed: not ROUTED.  Unread (no number recorded) is not a refusal here: it is counted in the publish (`GRT GATE` line), never read as 0"""
    if top >= 11 and ov is not None and ov > M11_GRT_GATE:
        return "GRT overflow %d (last GRT-0096 Total) is above the gate %d on a route with wire on M%d: a run that did not close GRT is not counted" % (ov, M11_GRT_GATE, top)
    return ""


def kit_hooks_gate(rec):
    """SILENT-SKIP 12-08: -> (ok, note).  A record without a checks.kit_hooks section (older) is unchanged.  A kit that needs the PRL
    spacing hook but whose database carries the stock table (or whose table was not measured) is not ROUTED+DRC; tier ROUTED is unaffected."""
    h = ((rec or {}).get("checks") or {}).get("kit_hooks")
    if not isinstance(h, dict):
        return True, None
    if h.get("prl_ok") is True and not h.get("missing"):
        return True, None
    why = ("required hook file(s) missing: %s" % ", ".join(h["missing"][:3])) if h.get("missing") else \
        ("PRL spacing rule not in the database (M4/M5 w24 prl20 = %s)" % (h.get("spacing_table_w24_prl20"),)) if h.get("prl_required") else \
        str(h.get("error") or "kit hooks not verified")
    return False, "kit hooks: " + why


def _scan_outline(rec, odb_sha):
    """Minimal signoff keeps die_um in the detailed scan, outside checks.short_scan.
    Never fill a summary from another database or replace an explicit measurement."""
    rec = rec if isinstance(rec, dict) else {}
    checks = rec.get("checks") or {}
    summary = checks.get("short_scan") if isinstance(checks, dict) else None
    detail = rec.get("short_scan")
    scan = summary or detail
    if not isinstance(scan, dict):
        return None
    if summary and "die_um" not in summary:
        if not isinstance(detail, dict) or not isinstance(odb_sha, str) or not HEX64.fullmatch(odb_sha):
            return None
        for source in (summary, detail):
            if source.get("odb_sha256") != odb_sha or source.get("verdict") != "PASS":
                return None
            if any(source.get(key, 0) != 0 for key in ("shorts", "short_pairs")):
                return None
        scan = detail
    wh = scan.get("die_um")
    if not isinstance(wh, (list, tuple)) or len(wh) != 2 or any(isinstance(v, bool) for v in wh):
        return None
    try:
        size = tuple(float(v) for v in wh)
    except (TypeError, ValueError, OverflowError):
        return None
    return size if all(math.isfinite(v) and v > 0 for v in size) else None


def _scan_size_text(rec, odb_sha=None):
    size = _scan_outline(rec, odb_sha)
    return "%gx%g" % size if size else ""


def read_recheck(lanes, row, bodies):
    """Optional evidence for an INDEX record verified by record_bodies, never an unverified fallback."""
    rid, db = row.get("record"), row.get("sha256")
    if not all(isinstance(x, str) and HEX64.fullmatch(x) for x in (rid, db)) or rid not in bodies:
        return None
    root = Path(lanes) / "evidence/OPS-LANE/routed-rechecks" / rid
    if not root.is_dir() or root.is_symlink():
        return None
    stem = "route_binding." + db[:16]
    paths = [root / name for name in (stem + ".router.log", stem + ".drc.rpt", "drc_truth.json")]
    try:
        if any(p.is_symlink() or not p.is_file() or p.stat().st_size > 1 << 20 for p in paths):
            return None
        return tuple(p.read_bytes() for p in paths)
    except OSError:
        return None


def verified_recheck(rec, db, evidence):
    """A native RECHECKED zero is distinct from the original route's DRC count.
    Require both the final database receipt and its independently measured absolute DRC."""
    if not evidence or rec.get("verdict") != "SIGNED" or rec.get("schema") != "opentallas.signoff.v1":
        return False
    try:
        log, report, raw = evidence
        route, drc = rec["route"], rec["checks"]["drc"]
        b = route["binding"]
        if (b["schema"] != "opentallas.route_binding.v1" or b["state"] != "RECHECKED" or b["rechecked_state"] != "RECHECKED"
                or drc["binding"] != "RECHECKED added=0" or drc["verdict"] != "PASS"
                or not (route["drc_source"] == b["source"] == drc["source"])
                or not b["source"].endswith("check_drc added 0 markers, 0 open nets")):
            return False
        antenna = rec["checks"]["antenna"]
        if (antenna["verdict"] != "NOT RUN" or antenna["count"] is not None or antenna["source"] is not None
                or route["antenna_nets"] is not None or route["antenna_source"] is not None
                or b["antenna_source"] != "check_antennas on the final database"
                or any(b[k] is not None for k in ("receipt", "iter0", "reason"))
                or b["source"] != b["report_source"] + "; final DB differs from the router DB (nets): check_drc added 0 markers, 0 open nets"):
            return False
        truth = json.loads(raw)
        if not (db == b["odb_sha256"] == rec["inputs"]["odb_sha256"] == drc["odb_sha256"] == rec["checks"]["short_scan"]["odb_sha256"] == truth["odb_sha256"]):
            return False
        seed, digest = b["seed"], b["digest"]
        if (seed != drc["seed"] or {k: digest[k] for k in ("seed_digest", "final_digest", "equal", "added_fillers")} != drc["digest"] or not seed["anchor"] or seed["sha256"] == db
                or digest["equal"] is not False or digest["seed_digest"] == digest["final_digest"]):
            return False
        hashes = (db, seed["sha256"], digest["seed_digest"], digest["final_digest"], truth["tool_sha256"], truth["geo_sha256"])
        if not all(isinstance(v, str) and HEX64.fullmatch(v) for v in hashes):
            return False
        markers, opens = b["markers"], digest["opens"]
        if type(opens["checked"]) is not int or opens["checked"] <= 0 or opens["first"] != []:
            return False
        zero = (route["drc"], b["drc"], b["report_drc"], b["added"], b["antenna"], markers["exempt"], digest["rejected"], opens["open"], opens["unresolved"],
                drc["count"], drc["report_count"], drc["added"], drc["open_nets"], drc["antenna_measured"], truth["real_candidates"])
        if not all(type(v) is int and v == 0 for v in zero):
            return False
        counts = [markers["seed"], markers["final"], truth["report_markers"], *truth["by_rule"].values(), *(truth["class_" + x] for x in "abcde")]
        if not all(type(v) is int and v >= 0 for v in counts) or markers["final"] > markers["seed"]:
            return False
        if (truth["schema"] != "opentallas.drc_truth.v1" or truth.get("error") or truth["real_first"] != []
                or markers["added"] != [] or markers["final"] != truth["report_markers"]
                or markers["final"] != sum(truth["class_" + x] for x in "abcde")
                or markers["final"] != sum(truth["by_rule"].values())):
            return False
        if (markers["exempt_first"] != [] or not isinstance(markers["file"], str)
                or not markers["file"].endswith("/added_markers.rpt") or markers["file"] != drc["added_markers"]):
            return False
        totals = {"ARTIFACT-" + x: 0 for x in "ABCDE"}
        for name, n in truth["by_rule"].items():
            label, _, rule = name.partition(" ")
            if label not in totals or not rule.strip() or not n:
                return False
            totals[label] += n
        if any(totals["ARTIFACT-" + x] != truth["class_" + x.lower()] for x in "ABCDE"):
            return False
        ev = b["evidence"]
        stem = "route_binding." + db[:16]
        return bool(log and report == b"" and ev["log"] == stem + ".router.log" and ev["rpt"] == stem + ".drc.rpt"
                    and ev["log_sha256"] == hashlib.sha256(log).hexdigest() and ev["rpt_sha256"] == hashlib.sha256(report).hexdigest())
    except (AttributeError, KeyError, TypeError, ValueError):
        return False


def classify_record(rec, row, *, clean=False, recheck=None, scans=None, pwr=None, record_db=None, merged=None):
    """-> dict(tier, reason, + columns).  rec: signoff record dict or None; row: INDEX row dict (die, element, record, sha256, status).
    clean: the counter already credits this row.  Pure: no file access."""
    from merged_drc_gate import record_db_sha
    scans, pwr = scans or {}, pwr or {}
    ev = record_meta.tier_evidence(rec)
    rid, rsha = (row or {}).get("record") or "", (row or {}).get("sha256") or ""
    out = dict(die=(row or {}).get("die"), element=(row or {}).get("element"), record=rid, odb_sha256=rsha,
               drc_router=ev["drc_router"], drc_fresh_check=ev["drc_fresh_check"], short_scan=ev["short_scan"],
               power=ev["power"], power_label="EXTRACTED", tt_ps=ev["tt_ps"], ff_ps=ev["ff_ps"],
               merged_drc=merged or ev["merged_drc"], label="EXTRACTED", timing_label="EXTRACTED",
               signed_off=bool(clean), routed=False, routed_drc=False, routed_timing=False, hash_bound=False, excluded=False,
               generated=str((rec or {}).get("generated") or ""),
               scan_die_um=_scan_size_text(rec, rsha))                       # the record's own short-scan die size "WxH" (outline gate input), '' when absent     # R49-21: the record time, used by the tally to pick the newest of equal-evidence records

    def done(reason):
        if out["signed_off"]:
            top = SO
        elif out["routed"]:
            top = "+".join(["ROUTED"] + (["DRC"] if out["routed_drc"] else []) + (["TIMING"] if out["routed_timing"] else []))
        else:
            top = NONE
        return dict(out, tier=top, reason=reason)
    why = _routed_reason(rec, row, ev, rid, rsha, out, scans, pwr, record_db, clean, recheck) or grt_gate_why(wire_top(rec), grt_overflow(rec))
    if why:
        return done(("signed off by the counter; not ROUTED: " if clean else "") + why)
    out["routed"] = True
    truth_ok, truth_note = drc_truth_gate(rec)
    hook_ok, hook_note = kit_hooks_gate(rec)
    if not hook_ok:
        truth_ok, truth_note = False, hook_note
    out["routed_drc"] = ev["drc_router"] == 0 and truth_ok
    out["record_drc"] = record_drc_mark(rec)
    out["plan_unjudged"] = plan_unjudged_mark(rec)
    out["wire_top"] = wire_top(rec)
    out["grt_overflow"] = "" if grt_overflow(rec) is None else grt_overflow(rec)
    out["routed_timing"] = out["timing_label"] == "EXTRACTED" and timing_passes(ev)
    source = "RECHECKED DRC 0 verified" if out.get("verified_recheck") else "router DRC %s recorded" % ev["drc_router"]
    if out["record_drc"].startswith("record DRC NOT MEASURED") and not out.get("verified_recheck"):
        source += " (router count only; the record's own DRC %s: a re-run is owed)" % out["record_drc"].replace("record DRC ", "")      # COORD R82 N5
    return done("routed export, hash-bound, %s, short scan 0, powered" % source
                + ("" if truth_ok else "; routed+DRC withheld, " + truth_note))


# COORD 12-07: records of a superseded database, off the count
SUPERSEDED_RECORDS = {"9a23f9a4063094d8ef2dbe487f39ad68bebdac92a8ca3d12c4612930b4acee64": "kv3_sys_c: superseded database (current: f948c5ee8853)"}


# COORD 12-08: from the moment the pin-metal check (CFG7 open clock) was on main, a record of a unit WITH macros must carry its result;
# kits bundle their own sign-off tools, so an old kit would otherwise record a database nobody checked.  Earlier records are untouched.
PIN_METAL_SINCE = "2026-12-08T14:35:00"


def pin_metal_missing(rec, odb_sha=None):
    """-> reason, or None.  rec: signoff record dict"""
    pg = rec.get("pg_connectivity") if isinstance(rec.get("pg_connectivity"), dict) else {}
    try:
        macros = int(pg.get("macros") or 0)
    except (TypeError, ValueError):
        macros = 0
    if macros <= 0 or str(rec.get("generated") or "")[:19] < PIN_METAL_SINCE:
        return None
    # Stage 1 stores the full scan under checks. Stage 2 puts a summary of
    # the scan there and retains the detailed macro landing result at top level.
    detail = rec.get("short_scan")
    scan = (rec.get("checks") or {}).get("short_scan") or detail
    scan = scan if isinstance(scan, dict) else {}
    if scan.get("macro_pin_landing") is not None:
        return None
    if (odb_sha and isinstance(detail, dict) and detail.get("odb_sha256") == odb_sha
            and detail.get("verdict") == scan.get("verdict") and detail.get("macro_pin_landing") is not None):
        return None
    return "macro unit recorded without the pin-metal check result (sign-off tools older than 12-08 14:35Z): record again"


RECEIPT_FRAGMENT = "receipt for these DB bytes"


def receipt_binding_remark(rec, rsha, src_=""):
    """TOOLFIX 12-24 -> None, or the 'UNPROVEN-RECEIPT: ...' remark.  A route-DRC receipt (text fragment 'receipt for these DB bytes', or a
    BOUND-RECEIPT binding) counts for the record's routed database only when route.binding.odb_sha256 IS that database, or the binding's
    digest proof (digest.equal true) names BOTH shas.  19 counted records carried the receipt of database 016f78086baf (another layout):
    the text fragment alone never named a database.  Remark only for now: the caller keeps the unit counted."""
    route = rec.get("route") if isinstance(rec, dict) else None
    binding = route.get("binding") if isinstance(route, dict) else None
    if RECEIPT_FRAGMENT not in (src_ or "") and not (isinstance(binding, dict) and binding.get("state") == "BOUND-RECEIPT"):
        return None
    if not isinstance(binding, dict):
        return "UNPROVEN-RECEIPT: receipt text but no route.binding"
    bsha = binding.get("odb_sha256")
    if not (isinstance(bsha, str) and len(bsha) == 64):
        return "UNPROVEN-RECEIPT: route.binding names no database sha"
    if bsha == rsha:
        return None
    proof = binding.get("digest")
    if (isinstance(proof, dict) and proof.get("equal") is True
            and {rsha, bsha} <= {v for v in proof.values() if isinstance(v, str)}):
        return None
    return "UNPROVEN-RECEIPT: receipt is of database %s, record routed database %s" % (bsha[:12], rsha[:12])


def _routed_reason(rec, row, ev, rid, rsha, out, scans, pwr, record_db, clean=False, recheck=None):
    """-> why the record is not ROUTED (tier 1), or None.  Mutates out for sidecar-filled columns."""
    from merged_drc_gate import record_db_sha
    no = lambda r: r
    if rid in SUPERSEDED_RECORDS:
        return no(SUPERSEDED_RECORDS[rid])
    if not isinstance(rec, dict):
        return no("no sign-off record")
    missing_pin_metal = pin_metal_missing(rec, rsha)
    if missing_pin_metal:
        return no(missing_pin_metal)
    status = (row or {}).get("status") or ""
    if record_meta.child_macro_credit((row or {}).get("element"), (row or {}).get("src"), rec.get("name")):
        return no("record is of a child landing macro (%s), not of this type" % str(rec.get("name"))[:60])
    if not status.startswith(EXPORT_STATUS) or not ((row or {}).get("db") or (row or {}).get("rtx_db")):
        return no("no routed export (status %r)" % status[:40])
    if not HEX64.match(rid) or not HEX64.match(rsha):
        return no("hashless record (record id / database sha256 not 64 hex)")
    dbsha = record_db_sha(rec, rid, record_db)
    if not dbsha:
        return no("hashless record (record names no database sha)")
    if dbsha != rsha:
        return no("record database sha %s != exported database %s" % (dbsha[:12], rsha[:12]))
    # record id and database sha are both 64-hex and consistent with each other from here on: every later reason in this
    # function (and every post-classify gate keyed on it, e.g. drop_unswept / drop_pc_unchecked / drop_deck_failed) is a
    # SOFT / pending label on a real, hash-bound candidate, never a structural rejection -- so those gates must still run.
    out["hash_bound"] = True
    src_ = str(ev["drc_router_source"] or "")
    # 12-09 COORD: a count the record took from a router receipt bound to these database bytes (route_binding.json; source says "receipt for these DB bytes")
    route = rec.get("route")
    binding = route.get("binding") if isinstance(route, dict) else None
    native = isinstance(binding, dict) and binding.get("state") == "RECHECKED"
    # Existing rechecks with an actual 5_2_route.json source keep their normal route.
    # A source substring cannot turn a record:drc binding into one of those records.
    if native and not (binding.get("report_source") == "5_2_route.json" and src_.startswith("5_2_route.json; ")
                       and src_ == binding.get("source") == route.get("drc_source")):
        if not clean or ev["drc_router"] != 0 or not verified_recheck(rec, rsha, recheck):
            return no("router DRC count from 5_2_route.json not recorded")
        out["verified_recheck"] = True
    elif ev["drc_router"] is None or not ("5_2_route" in src_ or "receipt for these DB bytes" in src_ or src_ == "route.binding BOUND-RECEIPT odb %s" % rsha):
        return no("router DRC count from 5_2_route.json not recorded")
    out["receipt_binding"] = None if native else receipt_binding_remark(rec, rsha, src_)     # remark only: never changes the tier
    scan, shorts = ev["short_scan"], ev["short_scan_shorts"]
    if ev["short_scan_odb"] not in (None, rsha):
        return no("short scan was of another database (%s)" % ev["short_scan_odb"][:12])
    if scan == "NONE" and rsha in scans:
        try:
            n = int(float(scans[rsha][1]))
        except ValueError:
            n = None
        out["short_scan"] = scan = ("PASS" if n == 0 else "FAIL" if n else "NOT RUN")
        shorts = n
    out["short_basis"] = {"PASS": "RECORD-SCAN"}.get(scan, "NONE")
    if scan == "PASS" and rsha in scans:
        out["short_basis"] = "SIDECAR-SCAN"
    if scan == "PASS" and ev["short_scan"] == "NONE":
        out["short_basis"] = "SIDECAR-SCAN"
    if scan == "NONE" and clean:
        # a signed-off record passed the sign-off judge; the all-layer short-scan gate joined it 12-05/06 (policy.short_scan).  A record that
        # carries no scan result was judged before the gate: counted in the tiers, basis UNVERIFIED and listed (lanes/ROUTED-UNVERIFIED.tsv)
        gated = bool(((rec.get("policy") or {}).get("short_scan")))
        out["short_basis"] = "SIGNOFF-GATE" if gated else "UNVERIFIED"
        scan = "PASS"
    if scan != "PASS":
        return no("all-layer short scan %s%s" % (scan, " (%s shorts)" % shorts if shorts else ""))
    power = ev["power"]
    if power == "NO-EVIDENCE" and rsha in pwr:
        power = pwr[rsha][1]
        out.update(power=power, power_label="ESTIMATE")
    if power != "POWERED":
        return no("macros not powered (%s)" % power)
    out["power_basis"] = ev["power_basis"] or ("PWR-PRECHECK" if rsha in pwr else None)
    return None


def current_plan_names(cache):
    """{die: set of plan type / module / hard-core names} from the release-tree cache"""
    out = defaultdict(set)
    for e in ((cache or {}).get("plans") or {}).values():
        k = out[e.get("die")]
        for t, m in (e.get("plan_types") or {}).items():
            k.add(t)
            if m:
                k.add(m)
        k.update(e.get("hard_cores") or [])
    return out


def in_current_plan(die, element, names):
    import count_hourly as CH
    el = element
    return el in names.get(die, ()) or CH.VARIANT.sub("", el) in names.get(die, ())


# 12-07: an export routed above its kit's layer ceiling, or one its owner superseded, counts in no routed tier either
NEVER_ROUTED_HOLDS = ("KNOWN-DEFECT[C-ROUTE-ABOVE-LAYER]", "KNOWN-DEFECT[C-SUPERSEDED-EXPORT]",
                      "KNOWN-DEFECT[C-ROUTE-DRC-REAL]", "KNOWN-DEFECT[C-FUNC-PERIOD]",
                      "KNOWN-DEFECT[C-ROUTE-DRC-AFTER-TRIM]", "KNOWN-DEFECT[C-HIDDEN-MACRO-SHORT]", "KNOWN-DEFECT[C-HIDDEN-MACRO-M3-SHORT]",
                      "KNOWN-DEFECT[C-PG-MACRO-UNPOWERED]", "KNOWN-DEFECT[C-COL3-PG-OMISSION]", "KNOWN-DEFECT[C-PG-OPEN-SUPPLY]",
                      "KNOWN-DEFECT[C-KEPT-REGISTER-MISSING]", "KNOWN-DEFECT[C-LEC-PROVEN-DIFF]", "KNOWN-DEFECT[C-RST-PINREG-DROPPED]",
                      "KNOWN-DEFECT[C-SYNTH-REG-DROP]", "KNOWN-DEFECT[C-DIE-PORT-MISSING]", "KNOWN-DEFECT[C-SLOT-OUTLINE]", "KNOWN-DEFECT[C-FALSE-CLOCK-PIN]")      # COORD 12-08: a real route violation (PIN-SHORT / CFG7 open
                      # clock included) or a wrong netlist is not a valid route; a clean record of the unit counts again by itself


def known_short_ids(coord):
    """-> (record id prefixes, database sha prefixes) of the shorted-child-core HOLD rows of lanes/COUNT-DO-NOT-COUNT.tsv.  A child-core
    short is not visible to a scan of the parent database (the child is an abstract there), so the sidecar scan alone does not remove
    such a parent.  Other geometry holds (a spacing violation) are not shorts: stage 1 allows router DRC."""
    import merged_drc_gate as MG
    recs, odbs = set(), set()
    for f in sidecar(hub_coord.lanes(coord) / "COUNT-DO-NOT-COUNT.tsv", 3):
        if f[1].strip() == "HOLD" and f[2].lstrip().startswith("KNOWN-DEFECT[C-CHILD-CORE-SHORT]"):
            r, o = MG.hold_ids(f[2])
            recs |= r
            odbs |= o
        elif f[1].strip() == "HOLD" and f[2].lstrip().startswith(NEVER_ROUTED_HOLDS):
            recs |= set(re.findall(r"\brecord ([0-9a-f]{12,64})\b", MG.held_text(f[2])))
            odbs |= set(re.findall(r"\bODB ([0-9a-f]{12,64})\b", MG.held_text(f[2])))
            key_recs, key_odbs = MG.key_ids(f[0])
            recs |= key_recs
            odbs |= key_odbs
    return recs, odbs


def known_hold_paths(coord):
    """-> path keys ('host:dir/' or 'INDEX:die/element/') of the HOLD rows of the NEVER_ROUTED classes.  12-08: such a row names no id, so
    known_short_ids never saw it (cbf_q01 unpowered macros stayed at stage 1)."""
    out = set()
    for f in sidecar(hub_coord.lanes(coord) / "COUNT-DO-NOT-COUNT.tsv", 3):
        key = f[0].strip()
        host, _, rest = key.partition(":")
        if f[1].strip() == "HOLD" and host not in ("db", "RECORD") and rest.strip("/") and f[2].lstrip().startswith(NEVER_ROUTED_HOLDS):
            out.add(key.rstrip("/") + "/")
    return out


def drop_path_held(result, paths):
    """a NEVER_ROUTED hold keyed by the export's own source directory (or INDEX:die/element) removes it from every routed tier"""
    src = result.get("src") or ""
    own = "INDEX:%s/%s/" % (result.get("die"), result.get("element"))
    if own in paths or any(p in src for p in paths if not p.startswith("INDEX:")):
        result.update(routed=False, routed_drc=False, routed_timing=False, routed_evidence=False, routed_drc_evidence=False,
                      routed_timing_evidence=False, tier=SO if result.get("signed_off") else NONE, excluded=True,
                      reason="HOLD row on this export's directory (defect of the route, power or netlist); held, not deleted")


NO_PIN_PAIR = "no pin-pair scan of this database"
# Version 3 includes explicit DEF RECT patches. Keep this in sync with odb_short_scan.SCANNER_VERSION
# so records missing usable pin evidence report the pending rescan when appropriate.
NO_PIN_PAIR_RESCAN = "scanner version changed: re-scan pending"
NO_PIN_PAIR_RESCAN_NOVER = NO_PIN_PAIR_RESCAN + " (no version recorded)"
SCAN_SCANNER_VERSION = 3


def _mandatory_evidence_candidate(result):
    """-> True for every record a post-nest mandatory-evidence gate (drop_unswept / drop_pc_unchecked / drop_wrong_outline /
    drop_deck_failed / drop_diebay_unread) must still evaluate, by this point in classify_all (after nest()).  Used by all five
    uniformly -- not just the three whose un-gated reason text happens not to be in stage1_tally.EXPORT_ONLY_OK today -- because
    correctness must not depend on a separate file's current allow-list contents (third review pass, 12-15):
      hash_bound   a real, hash-bound candidate record (set once in _routed_reason) whose OWN evidence -- router DRC, short scan,
                   power -- simply has not landed yet; routed is still False, reason is one of stage1_tally.EXPORT_ONLY_OK's allowed
                   soft labels (this is the COUNT-CHANGES flap, 12-15: skipping the gate here let the soft label alone get it credited).
      routed       nest() has ALREADY promoted this record to routed=True on its signed-off flag alone (tier_basis SIGNOFF), despite
                   an early _routed_reason failure that left hash_bound False -- e.g. a signed-off record missing the post-12-08
                   pin-metal check, a hashless record, a child-landing-macro record, or a SUPERSEDED_RECORDS entry, none of which are
                   in nest.CONFLICT.  Skipping the gate here (as a hash_bound-only check would) let a real defect on one of these
                   nest-promoted records silently count as ROUTED/SIGNED-OFF -- found on review of this very fix, 12-15.
    EXCEPT when `excluded` is already True: an earlier gate in this same post-classify_record pipeline (drop_known_short,
    drop_path_held, drop_wrong_outline's UNREAD branch, or one of these three gates itself) has already made a final,
    more specific exclusion call and stamped its own reason -- hash_bound/routed from the record's EARLIER state must not
    make a later gate re-fire and clobber that diagnosis with an unrelated, equally-excluding reason (found on review of
    this fix, 12-15: drop_known_short's "known short (...)" or drop_path_held's "HOLD row ..." getting silently overwritten
    by drop_unswept's "no pin-pair scan of this database" purely because hash_bound, a structural fact from classify_record,
    was never cleared by the later hold).  A record that is neither a candidate nor already excluded is not this gate's
    business either way."""
    return bool((result.get("hash_bound") or result.get("routed")) and not result.get("excluded"))


def drop_unswept(result, rec, swept):
    """COORD 12-08: a routed record is taken in only with a block pin-to-pin check of its database (drt::check_drc reports no pin-pin
    overlap; scanners before d918ab17ac5 did not read block pins).  Evidence: a pins-only sweep result of the database, or the record's own
    all-layer scan that says how many block pin shapes it read -- under checks.short_scan, or at top level for a stage-2-profile record.
    BUGFIX (COUNT-CHANGES flap, 12-15): gate on _mandatory_evidence_candidate, never on routed alone -- see that function's docstring."""
    if not _mandatory_evidence_candidate(result):
        return
    sha = result.get("odb_sha256") or ""
    if sha in swept:                                              # a non-zero result is dropped by drop_known_short
        return
    rec = rec if isinstance(rec, dict) else {}
    # BUGFIX 12-16: read BOTH places, as pin_metal_missing (above) and auto_export.routed_tier_pass already do for the macro landing result.
    # A record written by the stage-2 / "minimal" profile keeps only a SUMMARY (verdict, shorts, no block_pin_shapes) under
    # checks.short_scan and retains the FULL scan at top level, so the old `or` chain stopped at the summary, read 0 block pin shapes and
    # dropped a record whose evidence sat in the next key (84 of 105 drops, 12-16).  Same binding guard as pin_metal_missing: a scan that
    # names a database must name THIS one; one that names none stays as lenient as before.
    for scan in ((rec.get("checks") or {}).get("short_scan"), rec.get("short_scan")):
        if (isinstance(scan, dict) and scan.get("verdict") == "PASS" and (scan.get("block_pin_shapes") or 0) > 0
                and scan.get("odb_sha256") in (None, sha)):
            return
    # a scan with no scanner_version at all is from before the number existed: older than any current scanner
    ver = [scan.get("scanner_version") for scan in ((rec.get("checks") or {}).get("short_scan"), rec.get("short_scan"))
           if isinstance(scan, dict) and scan.get("verdict") in ("PASS", "FAIL") and scan.get("odb_sha256") in (None, sha)
           and (scan.get("scanner_version") is None or (isinstance(scan["scanner_version"], int) and scan["scanner_version"] < SCAN_SCANNER_VERSION))]
    reason = NO_PIN_PAIR if not ver else (NO_PIN_PAIR_RESCAN if all(v is not None for v in ver) else NO_PIN_PAIR_RESCAN_NOVER)
    result.update(routed=False, routed_drc=False, routed_timing=False, routed_evidence=False, routed_drc_evidence=False,
                  routed_timing_evidence=False, tier=SO if result.get("signed_off") else NONE, excluded=True, reason=reason)


SLOT_DIE = {"s81": "S81", "s81_head": "HEAD", "qwen_compute": "QC", "qwen_kvsys": "KV"}


OUTLINE_FILES = ("SLOT-OUTLINES.tsv", "OUTLINE-AGREED.tsv")     # the plan side of load_outlines (kit_wave private-spec reads only these)


def load_outlines(lanes, databases=True):
    """-> (slots {(die, unit): (w, h)}, databases {sha256: (w, h)}, agreed [(die, unit prefix, w, h)])
    lanes/SLOT-OUTLINES.tsv die unit w h plan; lanes/DB-OUTLINE.tsv sha256 w h source; a pin sweep result's stats.die_um;
    lanes/OUTLINE-AGREED.tsv die unit_prefix w h why (an agreed other outline: counted, listed as layout to be replaced).
    databases=False: the plan side only (OUTLINE_FILES; databases {}), for a caller judging a plan outline, not a built database."""
    lanes = Path(lanes)
    slots = {(f[0], f[1]): (float(f[2]), float(f[3])) for f in sidecar(lanes / "SLOT-OUTLINES.tsv", 4)}
    agreed = [(f[0], f[1], float(f[2]), float(f[3])) for f in sidecar(lanes / "OUTLINE-AGREED.tsv", 4)]
    if not databases:
        return slots, {}, agreed
    dbs = {}
    for p in (lanes / PIN_SWEEP).glob("*.json"):
        try:
            wh = (json.loads(p.read_text()).get("stats") or {}).get("die_um")
        except (OSError, ValueError, AttributeError):
            continue
        if wh and HEX64.match(p.stem):
            dbs[p.stem] = (float(wh[0]), float(wh[1]))
    for f in sidecar(lanes / "DB-OUTLINE.tsv", 3):
        if HEX64.match(f[0]):
            dbs[f[0]] = (float(f[1]), float(f[2]))
    return slots, dbs, agreed


def slot_of(slots, die, unit):
    die = SLOT_DIE.get(die, die)
    for key in (unit, unit[:-5] if unit.endswith("#core") else unit, unit.split("#")[0]):
        if (die, key) in slots:
            return slots[(die, key)]
    return None


def outline_verdict(outlines, die, unit, db, scan_um=None):
    """-> "" (fits, agreed, or no plan slot to compare) | "UNREAD" | "MISMATCH wxh, plan WxH" """
    slots, dbs, agreed = outlines
    slot = slot_of(slots, die, unit)
    if not slot:
        return ""
    wh = dbs.get(db) or scan_um
    if not wh:
        return "UNREAD"
    same = lambda a, b: abs(float(a[0]) - b[0]) < 0.01 and abs(float(a[1]) - b[1]) < 0.01
    if same(wh, slot) or any(a[0] == SLOT_DIE.get(die, die) and unit.startswith(a[1]) and same(wh, a[2:4]) for a in agreed):
        return ""
    return "MISMATCH %gx%g, plan %gx%g" % (float(wh[0]), float(wh[1]), slot[0], slot[1])


def diebay_gates(lanes):
    """lanes/DIEBAY-GATE.tsv  die <tab> unit <tab> allowed db sha256 [,sha256...] <tab> note: a database of this unit is credited at routed only if it is
    listed (the records counted when the gate was written) or has a PASS row in lanes/DIEBAY-READBACK.tsv  db sha256 <tab> PASS <tab> evidence
    (the stage-1 die-bay read-back).  -> ({(die, unit): {allowed shas}}, {passed shas})"""
    lanes = Path(lanes)
    gates = {(f[0], f[1]): set(x for x in f[2].split(",") if x) for f in sidecar(lanes / "DIEBAY-GATE.tsv", 3)}
    passed = {f[0] for f in sidecar(lanes / "DIEBAY-READBACK.tsv", 2) if HEX64.match(f[0]) and f[1].strip() == "PASS"}
    return gates, passed


def drop_diebay_unread(result, gates, passed):
    """COORD 12-09: a NEW record of a unit launched without a die-bay pre-check does not count until its stage-1 die-bay read-back passes.
    THIRD review pass, 12-15: gates on _mandatory_evidence_candidate, not plain routed -- an earlier draft left this on `routed` because
    the reason text it stamps ("... stage-1 die-bay read-back ...") happens to be one of stage1_tally.EXPORT_ONLY_OK's allowed soft
    labels today, so skipping it while pending changed nothing export_only() would decide.  That correctness depended on a separate
    file's current allow-list contents staying what they are -- if EXPORT_ONLY_OK ever drops that string, this would silently
    reintroduce the same flap class the other three gates were just fixed for, with nothing here to catch it.  Uniform now."""
    die = {"s81": "S81", "s81_head": "HEAD", "qwen_compute": "QC", "qwen_kvsys": "KV"}.get(result.get("die"), result.get("die"))
    allowed = gates.get((die, result.get("element") or ""))
    sha = result.get("odb_sha256") or ""
    if allowed is not None and _mandatory_evidence_candidate(result) and sha not in allowed and sha not in passed:
        result.update(routed=False, routed_drc=False, routed_timing=False, routed_evidence=False, routed_drc_evidence=False,
                      routed_timing_evidence=False, tier=SO if result.get("signed_off") else NONE, excluded=True,
                      reason="new record without a passing stage-1 die-bay read-back (lanes/DIEBAY-GATE.tsv, DIEBAY-READBACK.tsv)")


# DECK-MARK 12-15 (OWNER 12-06 stages + four tiers, 12-09 repaired columns count at routed with marks, 11-30 merged DRC governs
# sign-off; REPLICATION.tsv: nothing later gates anything earlier).  A merged-deck FAIL whose markers are ONLY spacing / width /
# via-enclosure rules is a physical-DRC result: a stage-1 MARK (routed stays; routed+DRC and sign-off are withheld).  Everything else
# that is not a PASS holds stage 1 as before: a landing open / short, a LANDING-FAIL row, an OPEN row, any other class or wording.
# ALLOW-LIST, not a word list (independent review of PR 29): a FAIL row is a MARK only when its note is the form merged_drc_record
# writes -- "<N> new markers at hard cores {<class>: <n>, ...}" whose classes are ALL spacing / width / enclosure rules with a numeric
# rule suffix and whose counts sum to N, plus, IN THE SAME ROW (the same deck run), the landing statement with both counts 0 -- and the
# rest of the note is provenance only (no count followed by a word, no defect vocabulary).  Any other row of the database that holds,
# a withdrawn result, or a row that cannot be read that way holds the database.  Background: merged_drc_record used to leave a landing
# open out of a deck FAIL's `why`, and 13 of the 15 spacing-only databases of 12-15 had 1-3 landing opens in their landing.json.
DECK_MARK_CLASS = re.compile(r"^(?:M\d+\.[SW]\.\d+|V\d+\.S\.\d+(?:-\d+)*|V\d+\.M\d+\.(?:AUX|EN|ENC)\.\d+)$")
DECK_CLEAN_LANDING = "landing check: 0 parent shapes on a macro pin of another net; 0 macro pins whose net never reaches the real pin metal"
_DECK_MARKERS = re.compile(r"\b([0-9]+) new markers at hard cores (\{[^{}]*\})")
_DECK_PAIR = re.compile(r"'([A-Za-z0-9.\-]+)': ([0-9]+)")       # the exact repr merged_drc_record writes: ASCII class, ASCII count
_DECK_LANDING_COUNTS = (re.compile(r"(\d+) parent shapes? on a macro pin"), re.compile(r"(\d+) macro pins? whose net never reaches"))
_DECK_DEFECT_WORDS = re.compile(r"short|open|float|connect|resolv|wrong|lvs|mismatch|antenna|missing|error|crash|fail|not run|measured|"
                                r"withdr|violat|gating|marker|\bnets?\b|\bpins?\b", re.I)
_DECK_COUNTED_PHRASE = re.compile(r"\b\d+\s+[A-Za-z]")
# re-review of PR 29: the remaining (provenance) text is an ALLOW-LIST of tokens too, the defect words above are only a second net
_DECK_TOKEN = re.compile(r"[^\s,;:()\[\]{}]+")
_DECK_PROVENANCE_WORDS = frozenset((
    "merged_drc_record.py", "--need-all-cores", "--landing-check", "--rom-only-empty", "run", "rerun", "re-run", "on", "shared", "cache",
    "local-copy", "stage", "new", "row", "rows", "in", "of", "the", "same", "a", "first-run", "batch", "synced", "from", "no", "and",
    "after", "retry", "landing.json", "record.json", "lanes/merged-drc.tsv", "lanes/column-deck.tsv", "merged-drc.tsv", "dry", "scenario", "b"))
_DECK_PROVENANCE_FORMS = (
    re.compile(r"^col_[a-z0-9_]+$"),                                   # the unit
    re.compile(r"^(?:epyc|intel|gold|ot-gold)\d+$"),                   # the host
    re.compile(r"^\d+-master$"),                                       # "(shared 27-master cache)"
    re.compile(r"^\d{1,2}-\d{1,2}$"),                                  # "12-15"
    re.compile(r"^[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+$"),                    # a lane tag: FLEET-OPS-R5, MDRC-CORES
)


def _deck_provenance_only(rest):
    """True when every token of the text left of a FAIL note is a known provenance word or form"""
    for tok in _DECK_TOKEN.findall(rest):
        tok = tok.strip(".'\"")
        if tok and tok.lower() not in _DECK_PROVENANCE_WORDS and not any(rx.match(tok) for rx in _DECK_PROVENANCE_FORMS):
            return False
    return True
_DECK_DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}(?::\d{2})?)?\b")


def deck_markers(note):
    """-> (N, {class: count}) of the one "<N> new markers at hard cores {...}" of a COLUMN-DECK note, or None when the note has none, more
    than one dict, or a dict that does not read as {str: int}"""
    note = str(note or "")
    found = _DECK_MARKERS.findall(note)
    if len(found) != 1 or note.count("{") != 1 or note.count("}") != 1:
        return None
    body = found[0][1][1:-1]
    pairs = _DECK_PAIR.findall(body)
    # the dict must be exactly those pairs (nothing else, no escapes, no repeated class) and every count positive
    if not pairs or ", ".join("'%s': %s" % p for p in pairs) != body.strip() or len({k for k, _ in pairs}) != len(pairs):
        return None
    d = {k: int(v) for k, v in pairs}
    if not all(v > 0 for v in d.values()):
        return None
    return int(found[0][0]), d


# PIN-CUT-PLACES 12-26: the queue's note on the accepted pin cuts (merged_drc_queue.pin_cut_mark).  Exactly ONE well-formed note that says the places are clean, or that the table
# lists none for these cores, is dropped before the grammar; every other form (MARKER, NOT LOOKED AT, no table sha, a second note) stays in the text and so blocks (fail closed).
_PIN_CUT_NOTE = re.compile(r"(?:^|(?<=\s))PIN-CUTS (?:none listed for these cores|[1-9][0-9]* places clean)(?:: (?P<cores>[A-Za-z0-9_$]+ [0-9]+(?:, [A-Za-z0-9_$]+ [0-9]+)*))?"
                           r"(?:; in the direct parent: [A-Za-z0-9_$]+ in [A-Za-z0-9_$]+@[0-9a-f]{12}(?:, [A-Za-z0-9_$]+ in [A-Za-z0-9_$]+@[0-9a-f]{12})*)? \[table [0-9a-f]{12}\](?=\s|$)")


def _drop_pin_cut_note(note):
    return _PIN_CUT_NOTE.sub(" ", note) if note.count("PIN-CUTS") == 1 else note


def deck_mark_text(note):
    """-> the mark text when one COLUMN-DECK FAIL note is spacing / width / enclosure only with a clean landing stated in it, else ''"""
    note = _drop_pin_cut_note(str(note or ""))
    got = deck_markers(note)
    if not got:
        return ""
    total, marks = got
    if total != sum(marks.values()) or not all(DECK_MARK_CLASS.match(k) for k in marks):
        return ""
    if note.count(DECK_CLEAN_LANDING) != 1 or any(len(rx.findall(note)) != 1 for rx in _DECK_LANDING_COUNTS):
        return ""
    rest = _DECK_MARKERS.sub(" ", note).replace(DECK_CLEAN_LANDING, " ")
    rest = _DECK_DATE.sub(" ", rest)
    if _DECK_DEFECT_WORDS.search(rest) or _DECK_COUNTED_PHRASE.search(rest) or not _deck_provenance_only(rest):
        return ""
    return "merged deck FAIL, spacing/width/enclosure only (%s): routed, not routed+DRC, sign-off held" % ", ".join(
        "%s %d" % kv for kv in sorted(marks.items()))


def deck_landing_clean(note):
    """True when a COLUMN-DECK note states the clean landing exactly once and no other landing count"""
    note = str(note or "")
    return note.count(DECK_CLEAN_LANDING) == 1 and all(len(rx.findall(note)) == 1 for rx in _DECK_LANDING_COUNTS)


def deck_row_class(verdict, note, withdrawn=False):
    """one COLUMN-DECK row -> ("HOLD", why) | ("MARK", why) | (None, "").  Unchanged from main: PASS, and the verdicts main ignored
    (UNVERIFIABLE / ERROR / ...), decide nothing; the provisional pinned landing-only OPEN rows decide nothing here (column_deck_classes
    holds a database on one that is newer than its spacing-only deck mark)."""
    v, note = str(verdict or "").strip(), str(note or "")
    if v == "OPEN":
        # PROVISIONAL until reconciled 2026-12-10 (COORD R36; NOT a standing rule): OPEN rows tagged FULL-PINNED / PINNED-BUILDS "landing
        # only" (MDRC-CORES landing + open-pin runs) are marks, not holds, until MDRC-CORES and COL-CREDIT agree on the open-pin numbers.
        if "landing only" in note and (withdrawn or "FULL-PINNED" in note or "PINNED-BUILDS" in note):
            return None, ""
        return "HOLD", "landing check open pin"
    if v == "PASS" or v in ("UNVERIFIABLE", "ERROR", "NA", "STATIC", "NOT-RUN"):        # decide nothing, as on main
        return None, ""
    if v == "LANDING-FAIL":
        return "HOLD", "landing check short / open pin (LANDING-FAIL)"
    if v != "FAIL" or withdrawn:                         # any other spelling ('fail', 'FAILED', 'LANDING_FAIL', 'open', ...) holds
        return "HOLD", "deck result %s" % ("withdrawn" if withdrawn else "with unknown verdict %r" % v)
    text = deck_mark_text(note)
    if text:
        return "MARK", text
    if not deck_markers(note):
        return "HOLD", "deck FAIL, marker classes not read in the merged_drc_record form"
    if not any(rx.search(note) for rx in _DECK_LANDING_COUNTS) and "landing check:" not in note and deck_mark_text(
            note + "; " + DECK_CLEAN_LANDING):
        # spacing-only in the tool's form but written before the landing result was stated: it holds unless another row of the same
        # database states the SAME deck run (identical marker classes and counts) with a clean landing (column_deck_classes)
        return "INCOMPLETE", "deck FAIL, no clean landing stated for this deck run (an open pin is not ruled out)"
    if not deck_landing_clean(note):
        return "HOLD", "deck FAIL, no clean landing stated in this row (an open pin is not ruled out)"
    return "HOLD", "deck FAIL, not spacing / width / enclosure only, or the note names more than the run"


def _deck_run(note):
    """the identity of one deck result in a note: its marker total and sorted (class, count) pairs"""
    got = deck_markers(note)
    return repr((got[0], sorted(got[1].items()))) if got else ""


def column_deck_classes(lanes):
    """lanes/COLUMN-DECK.tsv (MDRC-CORES / merged_drc_record rows) -> (held {db sha256: why}, marked {db sha256: why}).  Any holding row
    of a database holds it; a database is marked only when it has a MARK row and no holding row.  An INCOMPLETE row (the same spacing-only
    deck result written before its landing was stated) holds unless a MARK row of the database carries the identical marker counts.  A
    provisional pinned landing-only OPEN row (not withdrawn) written AFTER a MARK row of the database holds it (rows are append-only, so
    file order is time order)."""
    lanes = Path(lanes)
    withdrawn = {row[0] for row in sidecar(lanes / "COLUMN-DECK-WITHDRAWN.tsv", 1)}
    held, marked, runs, incomplete = {}, {}, defaultdict(set), []
    pending, mark_at, last_open = defaultdict(dict), defaultdict(list), {}   # row indexes (file order = time order)
    for i, f in enumerate(sidecar(lanes / "COLUMN-DECK.tsv", 2)):
        f = [f[0].strip().lower()] + f[1:]
        if not HEX64.match(f[0]):
            continue
        note = "\t".join(f[2:])                              # a tab inside the note keeps its later columns in the note
        cls, why = deck_row_class(f[1], note, f[0] in withdrawn)
        if cls is None and f[0] not in withdrawn and str(f[1]).strip() == "OPEN":
            last_open[f[0]] = i                              # a provisional pinned landing-only OPEN row (the 12-10 carve-out)
        elif cls == "HOLD":
            held.setdefault(f[0], why)
        elif cls == "MARK":
            marked.setdefault(f[0], why)
            runs[f[0]].add(_deck_run(note))
            # a MARK that completes a pending INCOMPLETE row of the same deck run is dated by it and CONSUMES it (review of #39): a later
            # genuine re-run with the same marker counts is dated by itself
            mark_at[f[0]].append(pending[f[0]].pop(_deck_run(note), i))
        elif cls == "INCOMPLETE":
            pending[f[0]].setdefault(_deck_run(note), i)     # the earliest incomplete row since the last mark of the same run
            incomplete.append((f[0], _deck_run(note), why))
    for sha, run, why in incomplete:
        if run not in runs[sha]:
            held.setdefault(sha, why)
    # follow-up to PR 29 (review row d): the provisional OPEN carve-out (COORD R36 12-10) is unchanged for unmarked databases and for rows
    # older than the mark.  A provisional OPEN row NEWER than the newest mark holds: a later landing run found an open pin against the
    # mark's clean landing.  A MARK row that completes a pending INCOMPLETE row of the same deck run is dated by that INCOMPLETE row (it
    # restates the older run) and consumes it; any other MARK row is dated by itself, so a fresh clean landing written after the OPEN row clears it.
    # File order is time order: COLUMN-DECK.tsv is append-only and coord-commit.sh replays a concurrent append on top of upstream.
    for sha in marked:
        newest = max(mark_at[sha])
        if sha in last_open and last_open[sha] > newest:
            held.setdefault(sha, "provisional landing OPEN row newer than the spacing-only deck mark")
    return held, {k: v for k, v in marked.items() if k not in held}


def column_deck_failed(lanes):
    """-> database sha256s whose merged-deck / landing result holds stage 1 (lanes/COLUMN-DECK.tsv, MDRC-CORES): an OPEN row (the
    provisional pinned landing-only rows only when newer than a spacing-only deck mark) or a FAIL row that is not a spacing-only mark
    (column_deck_classes / deck_row_class)"""
    return set(column_deck_classes(lanes)[0])


def column_deck_marked(lanes):
    """-> {database sha256: mark text} of spacing/width/enclosure-only merged-deck FAILs (stage-1 mark, sign-off hold)"""
    return column_deck_classes(lanes)[1]


def drop_deck_failed(result, failed, marked=None):
    """BUGFIX (COUNT-CHANGES flap, 12-15): gate on _mandatory_evidence_candidate, never on routed alone -- same blind spot as
    drop_unswept.  This reason string ("KNOWN-DEFECT[C-ROUTE-DRC-REAL]: merged deck ...") is NOT in stage1_tally.EXPORT_ONLY_OK, so
    skipping this check while the record's own evidence is still pending let a deck-FAIL database slip through export_only() under an
    unrelated allowed soft label.
    DECK-MARK 12-15: a database in `marked` (spacing-only deck FAIL) keeps routed; it loses routed+DRC and sign-off (the merged deck is a
    sign-off obligation, OWNER 11-30) and carries deck_mark.  A database in `failed` (electrical) is held as before."""
    sha = result.get("odb_sha256") or ""
    if sha in failed:
        # review of PR 29: a stage-1 hold drops the signed tier too (main kept SIGNED-OFF on a held database), whatever an earlier gate said
        result["deck_hold"] = True
        if result.get("signed_off"):
            result.update(signed_off=False, deck_signed=True)
        if result.get("tier") == SO:
            result["tier"] = NONE
        if _mandatory_evidence_candidate(result):
            result.update(routed=False, routed_drc=False, routed_timing=False, routed_evidence=False, routed_drc_evidence=False,
                          routed_timing_evidence=False, tier=NONE, excluded=True,
                          reason="KNOWN-DEFECT[C-ROUTE-DRC-REAL]: merged deck / landing check FAIL or open pin (lanes/COLUMN-DECK.tsv)")
    elif marked and sha in marked:
        # whatever an earlier gate said (excluded or not), the sign-off is held and the mark is carried
        result["deck_mark"] = marked[sha]
        if result.get("signed_off"):
            result["deck_signed"] = True
        if result.get("tier_basis") == "SIGNOFF":         # nest() lifted routed / timing on the sign-off alone: that basis is gone
            result.update(routed=bool(result.get("routed_evidence")), routed_timing=bool(result.get("routed_timing_evidence")),
                          tier_basis="EVIDENCE" if result.get("routed_evidence") else "")
        result.update(routed_drc=False, routed_drc_evidence=False, signed_off=False)
        if result.get("routed"):
            result["tier"] = "+".join(["ROUTED"] + (["TIMING"] if result.get("routed_timing") else []))
        else:
            result["tier"] = NONE


def drop_wrong_outline(result, rec, outlines, aliases=None):
    """COORD 12-08: a database that is not the size of its die slot fits no slot (S81 leaf t3 / t11 on stretched outlines).
    THIRD review pass, 12-15: gates on _mandatory_evidence_candidate, not plain routed -- same reasoning as drop_diebay_unread: an
    earlier draft left this on `routed` because the UNREAD reason text happens to be allow-listed in stage1_tally.EXPORT_ONLY_OK
    today, which is a separate file's current contents, not something this function should depend on staying true.  The MISMATCH
    branch never drops routed at all (OWNER 12-13: such a record still counts) -- only which records it's even evaluated for
    changes, not what it does with them.  Stamps excluded=True on the UNREAD demotion so no later gate re-fires on this record."""
    if not _mandatory_evidence_candidate(result):
        return
    element = (aliases or {}).get((result.get("die"), result.get("element")), result.get("element") or "")   # 12-08: judged as the unit it counts for
    said = outline_verdict(outlines, result.get("die") or "", element, result.get("odb_sha256") or "",
                           _scan_outline(rec, result.get("odb_sha256")))
    if said.startswith("MISMATCH"):
        # OWNER 12-13: a type routed at another outline than the current plan slot still counts at stage 1 (the plan change is separate from
        # the routing); the tally marks it (tally_marks.apply: slot_fit + die_obligation "plan row owed") instead of dropping the record.
        result["outline_owed"] = said
        result["reason"] = "%s; OUTLINE %s (plan row owed)" % (result.get("reason") or "", said)      # stage1_tally.pick_record ranks such a record last
        return
    if said:
        result.update(routed=False, routed_drc=False, routed_timing=False, routed_evidence=False, routed_drc_evidence=False,
                      routed_timing_evidence=False, tier=SO if result.get("signed_off") else NONE, excluded=True,
                      reason="outline of this database not read")


COL_REPAIR = "COL-CREDIT/cfg7/"


def column_repair_proven(lanes):
    """-> database sha256s of column clock-repair records whose controls passed: lanes/COLREPAIR-PROVEN.tsv  sha256 <tab> PASS <tab> evidence"""
    return {f[0] for f in sidecar(Path(lanes) / "COLREPAIR-PROVEN.tsv", 2) if HEX64.match(f[0]) and f[1].strip() == "PASS"}


def drop_unproven_repair(result, rec, proven):
    """OWNER 12-09 (Option A): repaired S81 columns COUNT at routed; the controls not passed (COL-CREDIT, REVIEW-R26 C1-C3) are a mark now,
    never a refusal.  A merged-deck OPEN or electrical FAIL still holds; a spacing-only FAIL is a mark (drop_deck_failed).
    AUDITED 12-15 (COUNT-CHANGES flap fix): still gates on routed, but by design this never withholds credit -- it only stamps an
    informational "repair_unproven" mark, never touches routed/reason, so export_only() can never be affected either way. Not this bug."""
    rec = rec if isinstance(rec, dict) else {}
    where = "%s %s" % (result.get("src") or "", (rec.get("inputs") or {}).get("base") or "")
    if result.get("routed") and COL_REPAIR in where and (result.get("odb_sha256") or "") not in proven:
        result["repair_unproven"] = "clock-repair record: controls (fresh check_drc, template hashes) not passed (lanes/COLREPAIR-PROVEN.tsv)"


PC_UNIT = re.compile(r"^kv3_pc($|_)")


def pc_clock_passed(lanes):
    """-> database sha256s whose pcc / pcf clock pins were checked: lanes/PCCLK-CHECK.tsv  db sha <tab> PASS|OPEN|NOT-RUN <tab> note.
    A later OPEN of the same database removes it."""
    out = {}
    for f in sidecar(Path(lanes) / "PCCLK-CHECK.tsv", 2):
        if HEX64.match(f[0]):
            out[f[0]] = out.get(f[0], True) and f[1].strip() == "PASS"
    return {k for k, v in out.items() if v}


def drop_pc_unchecked(result, passed, aliases=None):
    """KV PC 12-08: the PC builds consumed core views with a false clock pin rectangle, and a build writes its own record before the
    clock repair.  A PC record is taken in only when tools/die_plan/pc_clk_check.py passed its database.
    BUGFIX (COUNT-CHANGES flap, 12-15): gate on _mandatory_evidence_candidate, never on routed alone -- see drop_unswept / that
    function's docstring for why; the same blind spot let a kv3_pc* record pending its own router-DRC evidence skip the PCCLK check
    entirely, get export_only-credited, then flip once its evidence landed and routed turned True triggered this gate for the first
    time."""
    if (not _mandatory_evidence_candidate(result)
            or not PC_UNIT.match((aliases or {}).get((result.get("die"), result.get("element")), result.get("element") or ""))
            or (result.get("odb_sha256") or "") in passed):
        return
    result.update(routed=False, routed_drc=False, routed_timing=False, routed_evidence=False, routed_drc_evidence=False,
                  routed_timing_evidence=False, tier=SO if result.get("signed_off") else NONE, excluded=True,
                  reason="KV PC database without a passing pcc / pcf clock pin check (lanes/PCCLK-CHECK.tsv)")


def drop_known_short(result, held, scans):
    """OWNER 12-06: a KNOWN short removes a record from every ROUTED tier (the record is held and listed, never deleted): a shorted-child hold on
    it, or a sidecar scan of its database with a nonzero count (even beside a record that says PASS).
    Runs first in classify_all, before nest() and every other drop_* gate; stamps excluded=True so none of them (checking
    _mandatory_evidence_candidate) can later re-fire on this record and clobber the "known short" diagnosis (found on review of the
    COUNT-CHANGES flap fix, 12-15)."""
    import merged_drc_gate as MG
    rid, db = result.get("record") or "", result.get("odb_sha256") or ""
    try:
        n = int(float(scans[db][1])) if db in scans else 0
    except ValueError:
        n = 0
    if not (n > 0 or MG.id_match(rid, held[0]) or MG.id_match(db, held[1])):
        return
    result.update(routed=False, routed_drc=False, routed_timing=False, tier=SO if result.get("signed_off") else NONE, excluded=True,
                  reason="known short (%s); held, not deleted" % ("sidecar scan %d" % n if n > 0 else "HOLD row: shorted child core, "
                                                                  "layer ceiling or superseded export"))


def verified_body(raw, rid):
    """signoff.json bytes -> dict only when they ARE the record the row names (record id = sha256 of the file)"""
    if hashlib.sha256(raw).hexdigest() != rid:
        return None
    try:
        d = json.loads(raw)
    except ValueError:
        return None
    return d if isinstance(d, dict) else None


def record_bodies(listing, cache_dir=None):
    """{record id: signoff dict} that survives the archive moving the bulk files.  The listing carries record bodies
    (agidock_record_blobs, gzip+base64 of the exact signoff.json); each verified body is kept in cache_dir for good, so a later
    listing without it never turns a routed record into 'no sign-off record' (S1-TALLY 12-06: ~55 records left the tiers so)."""
    cache = Path(cache_dir) if cache_dir else None
    if cache:
        cache.mkdir(parents=True, exist_ok=True)
        for rid, blob in (listing.get("agidock_record_blobs") or {}).items():
            f = cache / (rid + ".json.gz")
            if not HEX64.match(rid) or f.exists():
                continue
            try:
                raw = gzip.decompress(base64.b64decode(blob))
            except (ValueError, OSError, EOFError):
                continue
            if verified_body(raw, rid) is not None:
                tmp = f.with_suffix(".tmp")
                tmp.write_bytes(gzip.compress(raw, 6))
                os.replace(tmp, f)
    out = {}
    for rid, blob in (listing.get("agidock_record_blobs") or {}).items():
        try:
            d = verified_body(gzip.decompress(base64.b64decode(blob)), rid)
        except (ValueError, OSError, EOFError):
            continue
        if d is not None:
            out[rid] = d
    for f in (cache.glob("*.json.gz") if cache else ()):
        rid = f.name[:-8]
        if rid not in out:
            try:
                d = verified_body(gzip.decompress(f.read_bytes()), rid)
            except (OSError, EOFError):
                continue
            if d is not None:
                out[rid] = d
    return out


def index_record_rows(path, rows, bodies):
    """lanes/INDEX-RECORD.tsv  die <tab> element <tab> database sha256 <tab> record sha256 <tab> record body path [<tab> why]
    An archive INDEX row written with an EMPTY record column carries no sign-off record id, so its (archived) record is never read and the unit has no
    routed evidence of its own.  A row here names it: applied only to a record-less INDEX row of exactly that die, element and database, only when the
    body file hashes to the named record id and the record names no other database.  It adds no sign-off: classify_record judges the body as usual."""
    want = {}
    try:
        lines = Path(path).read_text().split("\n")
    except OSError:
        return 0
    for ln in lines:
        f = ln.split("\t")
        if ln.startswith("#") or len(f) < 5 or not (HEX64.match(f[2]) and HEX64.match(f[3])):
            continue
        try:
            body = verified_body(Path(f[4]).read_bytes(), f[3])
        except OSError:
            body = None
        named = ((body or {}).get("inputs") or {}).get("odb_sha256")
        if body is None or named not in (None, "", f[2]):
            print("INDEX-RECORD refused %s/%s: %s" % (f[0], f[1], "body unreadable or not the named record" if body is None else "record names another database"), file=sys.stderr)
            continue
        want[(f[0], f[1], f[2])] = (f[3], body)
    n = 0
    for r in rows:
        hit = want.get((r.get("die"), r.get("element"), r.get("sha256")))
        if hit and not r.get("record"):
            r["record"], bodies[hit[0]] = hit
            n += 1
    return n


def with_bodies(listing, rows, bodies):
    """a copy of the listing whose by-meta record map holds the verified bodies, for the sign-off judge (which looks up by meta path).
    A meta path named by rows of different records gets none: the judge must not read another record's body."""
    owners = defaultdict(set)
    for r in rows:
        owners[r.get("meta")].add(r.get("record"))
    by_meta = dict(listing.get("agidock_count_signoffs") or {})
    for r in rows:
        meta, rid = r.get("meta"), r.get("record")
        if meta and rid in bodies and len(owners[meta]) == 1:
            by_meta[meta] = bodies[rid]
    return dict(listing, agidock_count_signoffs=by_meta)


# evidence that CONTRADICTS a sign-off (as opposed to evidence the record never carried)
CONFLICT = ("known short", "macros not powered (UNPOWERED", "record database sha", "all-layer short scan FAIL",
            "short scan was of another database", "no routed export (status 'SHA-DIFFERS")


def nest(c):
    """Tiers are nested: signed off => routed+drc and routed+timing => routed.  *_evidence keep the strict per-record flags.
    A signed-off record whose evidence is only MISSING is counted in every tier with tier_basis SIGNOFF (counted apart as
    routed_by_signoff); one whose evidence CONTRADICTS the sign-off leaves every tier here and is counted as signed_conflict
    (the headline counter is not changed by this report)."""
    for f in FLAGS[1:]:
        c[f + "_evidence"] = bool(c.get(f))
    c["tier_basis"], c["signed_conflict"] = "EVIDENCE" if c.get("routed") else "", False
    if not c.get("signed_off"):
        return c
    why = c.get("reason") or ""
    if any(k in why for k in CONFLICT):
        c.update(signed_off=False, routed=False, routed_drc=False, routed_timing=False, tier=NONE, signed_conflict=True, tier_basis="CONFLICT")
        return c
    if not (c["routed_evidence"] and c["routed_drc_evidence"] and c["routed_timing_evidence"]):
        c["tier_basis"] = "SIGNOFF"
    c.update(routed=True, routed_drc=True, routed_timing=True)
    return c


def superseded_views(items):
    """two INDEX rows of one record: the row whose database the record names is its export; the other is an older view of the same
    record (hd_spn_end 0868/e515, hd_host_n 9f61/c550), not a sign-off that contradicts its record"""
    good = {(c["die"], c["record"]) for c in items if c.get("source") == "INDEX" and c.get("routed_evidence")}
    for c in items:
        if "record database sha" in (c.get("reason") or "") and (c["die"], c.get("record")) in good:
            c.update(signed_off=False, routed=False, routed_drc=False, routed_timing=False, signed_conflict=False, tier=NONE,
                     tier_basis="SUPERSEDED-VIEW", reason="superseded view: another row of this record exports the database it names")
    return items


def classify_all(index_json, coord, cache_path=None, record_cache=None):
    """read-only census -> list of dicts (one per INDEX row, then one per signed-store record the INDEX does not hold)"""
    import count_hourly as CH
    from count_signoff import index_record
    from merged_drc_gate import load_record_dbs
    a = json.loads(Path(index_json).read_text())
    if a.get("agidock_error") or not a.get("agidock_index_tsv"):       # ARCHIVE-LISTING 12-25: a failed listing is not an empty archive
        raise SystemExit("ARCHIVE LISTING UNUSABLE %s: %s; no tiers written" % (index_json, a.get("agidock_error") or "no agidock_index_tsv"))
    lines = a["agidock_index_tsv"].splitlines()
    head = lines[0].split("\t")
    rows = [dict(zip(head, ln.split("\t"))) for ln in lines[1:]]
    bodies = record_bodies(a, record_cache)
    index_record_rows(hub_coord.lanes(coord) / "INDEX-RECORD.tsv", rows, bodies)
    with tempfile.TemporaryDirectory() as tmpd:
        judged = Path(tmpd) / "index.json"
        judged.write_text(json.dumps(with_bodies(a, rows, bodies)))
        clean = {(r["die"], r["element"], r["record"], r["sha256"]) for r in CH.archived_index_rows(judged)}
    lanes = hub_coord.lanes(coord)
    scans, pwr = load_sidecars(coord)
    held = known_short_ids(coord)
    paths = known_hold_paths(coord)
    swept = pin_sweep(lanes)
    pc_ok = pc_clock_passed(lanes)
    outlines = load_outlines(lanes)
    import count_alias
    aliases = count_alias.aliases(lanes / "COUNT-ALIAS.tsv")
    repaired_ok = column_repair_proven(lanes)
    deck_bad, deck_marked = column_deck_classes(lanes)
    bay_gates, bay_pass = diebay_gates(lanes)
    recdb = load_record_dbs(lanes / "RECORD-DB.tsv")
    stage2 = {fields[0]: fields for fields in sidecar(lanes / "STAGE2-TIMING.tsv", 3)}
    names = {}
    if cache_path and Path(cache_path).exists():
        names = current_plan_names(json.loads(Path(cache_path).read_text()))

    def gates(c, rec):
        """the checks a row passes before it may be cited, the same for an INDEX row and a host-held one"""
        drop_path_held(c, paths)
        drop_unswept(c, rec, swept)
        drop_pc_unchecked(c, pc_ok, aliases)
        drop_wrong_outline(c, rec, outlines, aliases)
        drop_unproven_repair(c, rec, repaired_ok)
        drop_deck_failed(c, deck_bad, deck_marked)
        drop_diebay_unread(c, bay_gates, bay_pass)

    out, seen = [], set()
    for r in rows:
        rec = bodies.get(r["record"]) or index_record(a, r, Path(coord) / "signed-store")
        c = classify_record(rec, r, clean=(r["die"], r["element"], r["record"], r["sha256"]) in clean, scans=scans, pwr=pwr,
                            record_db=recdb, recheck=read_recheck(lanes, r, bodies), merged=merged_column(coord, r["record"], r["sha256"]))
        join_stage2_timing(c, rec, lanes, stage2.get(r["record"]))
        drop_known_short(c, held, scans)
        nest(c)
        c["plan"] = "current" if in_current_plan(r["die"], r["element"], names) else "any"
        c["source"] = "INDEX"
        c["src"] = r.get("src") or ""
        gates(c, rec)
        out.append(c)
        seen.add(r["record"])
    ledger = {}
    try:
        for u in (json.loads(Path(CH.LEDGER).read_text()).get("units") or {}).values():
            if isinstance(u, dict) and u.get("record"):
                ledger[u["record"]] = u
    except (OSError, ValueError):
        pass
    markers = archive_pending.read_rows(hub_coord.lanes(coord) / "ARCHIVE-PENDING.tsv")
    for p in sorted((Path(coord) / "signed-store" / "records").glob("*/*.json.gz")):
        rid = p.name[:-8]
        if rid in seen:
            continue
        try:
            with gzip.open(p, "rt") as fh:
                e = json.load(fh)
            sig = None
            from signed_store import unblob
            sig = unblob(e.get("signoff_json"))
        except Exception:
            sig = None
        u = ledger.get(rid) or {}
        die = u.get("die") or "?"
        row = dict(die=die, element=u.get("element") or e.get("name") or "?", record=rid, sha256=u.get("odb_sha") or "", status="NOT-EXPORTED")
        pending = u.get("state") == "meta" and HEX64.match(u.get("odb_sha") or "")
        marker, marker_warn = None, None
        if not pending and u.get("odb_sha"):     # COORD 12-24: host-held marker lanes/ARCHIVE-PENDING.tsv (two hosts, read back < 72 h)
            marker, marker_warn = archive_pending.for_record(markers, rid, u["odb_sha"], time.time())
        if pending:                               # ledger: the AGIdock copy and metadata are done, rtx-pro has not verified: counts, labelled
            row.update(status="ARCHIVE-PENDING", db="agidock:%s" % u["odb_sha"])
        elif marker:
            row.update(status="ARCHIVE-PENDING", db="hosts:%s" % marker)
        c = classify_record(sig, row, scans=scans, pwr=pwr, record_db=recdb)
        if pending and c.get("routed"):
            c["archive_pending"] = "ARCHIVE-PENDING: AGIdock copy done, rtx-pro verification outstanding (AUTO-EXPORT)"
        elif marker and c.get("routed"):
            c["archive_pending"] = "%s: archive pending, AGIdock has no space%s" % (marker, " (WARNING: marker %s, read back again)" % marker_warn if marker_warn else "")
        drop_known_short(c, held, scans)
        nest(c)
        c["plan"] = "any"
        c["source"] = "STORE"
        if marker and c.get("archive_pending"):
            # 26 Dec 2026: archive_pending.py says a host-held record counts like an INDEX row; so it passes the same gates and stage1_tally cites it (host_held)
            c["plan"] = "current" if in_current_plan(die, row["element"], names) else "any"
            gates(c, sig)
        out.append(c)
    # 26 Dec 2026: a finished stage-1 route held on two hosts (lanes/HOST-HELD-STAGE1.tsv, every file read by host_held_stage1) counts ROUTED, never signed
    held_rows = host_held_stage1.read_rows(lanes / "HOST-HELD-STAGE1.tsv")
    if held_rows:
        held1, refused = host_held_stage1.verify(held_rows)
        for (die, unit), why in sorted(refused.items()):
            print("HOST-HELD-STAGE1 refused %s/%s: %s" % (die, unit, why), file=sys.stderr)
        known = {x.get("record") for x in out if x.get("source") == "INDEX" or x.get("archive_pending")}
        def slot(d):
            return SLOT_DIE.get(str(d).lower(), str(d).upper())  # ledgers name a die "qwen_kvsys", "kv" or "KV"
        # only an INDEX row of the SAME die and unit stands for the database: a row filed elsewhere (die "audit", 12-30 qkd_pv_fin_s8_pin) counts nothing for this unit
        archived = {(slot(r["die"]), r["element"], r["sha256"]) for r in rows}
        for (die, unit), h in sorted(held1.items()):
            if h["record"] in known or (slot(die), unit, h["db"]) in archived:      # an INDEX row (or the record's own store row) takes precedence
                continue
            row = dict(die=die, element=unit, record=h["record"], sha256=h["db"], status="ARCHIVE-PENDING", db="hosts:%s+%s" % h["hosts"])
            c = classify_record(h["rec"], row, scans=scans, pwr=pwr, record_db=recdb)
            drop_known_short(c, held, scans)
            nest(c)
            c["source"] = "STORE"
            c["plan"] = "current" if in_current_plan(die, unit, names) else "any"
            if c.get("routed"):                                  # only a ROUTED row is citable by the tally
                c["archive_pending"] = host_held_stage1.LABEL % h["hosts"]
            else:
                print("HOST-HELD-STAGE1 not routed %s/%s: %s" % (die, unit, c.get("reason")), file=sys.stderr)
            gates(c, h["rec"])
            out.append(c)
    return superseded_views(out)


def per_die(items):
    """{die: {signed_off, routed, routed_drc, routed_timing, records, + @current splits}}: the four counts, never merged"""
    t = defaultdict(Counter)
    for c in items:
        for key in (None, "current") if c.get("plan") == "current" else (None,):
            sfx = "@current" if key else ""
            t[c["die"]]["records" + sfx] += 1
            for f in FLAGS:
                if c.get(f):
                    t[c["die"]][f + sfx] += 1
            if c.get("routed") and c.get("short_basis") == "UNVERIFIED":
                t[c["die"]]["routed_unverified" + sfx] += 1
            if c.get("routed") and c.get("tier_basis") == "SIGNOFF":
                t[c["die"]]["routed_by_signoff" + sfx] += 1
            if c.get("signed_conflict"):
                t[c["die"]]["signed_conflict" + sfx] += 1
    return {d: dict(v) for d, v in sorted(t.items(), key=lambda x: str(x[0]))}


def summary_line(items):
    """the four counts side by side, never added: the headline signed-off count is exactly the first"""
    n = {f: sum(1 for c in items if c.get(f)) for f in FLAGS}
    return "signed-off %(signed_off)d | routed %(routed)d | routed+drc %(routed_drc)d | routed+timing %(routed_timing)d | tiers overlap, not summed" % n


def rate_lines(items, stamp):
    """one lanes/ROUTED-TIER-RATE.tsv line per die: the four counts side by side (records, EXTRACTED), never summed into SIGN-RATE"""
    return ["%s %s records=%d signed_off=%d routed=%d routed_drc=%d routed_timing=%d routed_unverified=%d routed_by_signoff=%d signed_conflict=%d EXTRACTED" % (
        stamp, d, v.get("records", 0), v.get("signed_off", 0), v.get("routed", 0), v.get("routed_drc", 0), v.get("routed_timing", 0),
        v.get("routed_unverified", 0), v.get("routed_by_signoff", 0), v.get("signed_conflict", 0)) for d, v in per_die(items).items()]


COLS = ("tier", "signed_off", "routed", "routed_drc", "routed_timing", "die", "element", "record", "odb_sha256", "plan", "reason",
        "drc_router", "drc_fresh_check", "short_scan", "short_basis", "power", "power_label", "tt_ps", "ff_ps", "timing_label", "merged_drc", "label", "source", "stage2_record", "tier_basis", "signed_conflict",
        "routed_evidence", "routed_drc_evidence", "routed_timing_evidence", "src", "repair_unproven", "archive_pending", "generated", "scan_die_um", "deck_mark", "deck_signed", "deck_hold", "record_drc", "wire_top", "grt_overflow", "receipt_binding", "plan_unjudged")     # appended LAST: positional readers of the older columns keep their index


def to_tsv(items):
    def cell(v):
        return "" if v is None else str(v).replace("\t", " ").replace("\n", " ")
    return "\n".join(["\t".join(COLS)] + ["\t".join(cell(c.get(k)) for k in COLS) for c in items]) + "\n"


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser()
    state = Path.home() / ".local/state/fleet-viz"
    # PUBLISH-PATH-TRUTH 12-16: default=None, or an unpassed flag silently outranks the env var.
    ap.add_argument("--index", default=None)
    ap.add_argument("--cache", default=None, help="counter cache (default: $%s, else %s)" % (hub_coord.CACHE_ENV, state / "release_tree_plan_cache.json"))
    ap.add_argument("--coord", default=None, help="coord tree to read ledgers from and write outputs to (default: $%s, else the hub %s)" % (hub_coord.COORD_ENV, hub_coord.HUB_COORD))
    ap.add_argument("--write-tsv")
    ap.add_argument("--write-json")
    ap.add_argument("--rate-row", metavar="STAMP", help="append the per-die four-count lines to <coord>/lanes/ROUTED-TIER-RATE.tsv (hourly hook)")
    ap.add_argument("--write-unverified", help="list the records counted with short-scan basis UNVERIFIED (signed before the gate)")
    ap.add_argument("--record-cache", help="where verified record bodies are kept (default: tier_record_cache beside --index)")
    ap.add_argument("--no-tally", action="store_true", help="with --rate-row: do not refresh the per-type stage-1 tally")
    a = ap.parse_args(argv)
    coord = hub_coord.resolve(a.coord)                 # raises CoordError off the hub unless asked
    cache = hub_coord.cache_path(a.cache, default=str(state / "release_tree_plan_cache.json"))
    index = Path(a.index or os.environ.get("COUNT_INDEX") or (state / "agidock_archive_index.json"))
    items = classify_all(index, coord, cache, a.record_cache or str(Path(index).parent / "tier_record_cache"))
    if a.write_tsv:
        Path(a.write_tsv).write_text(to_tsv(items))
    if a.rate_row:
        # PUBLISH-PATH-TRUTH 12-16 (reviewer finding 2): gate BEFORE the row is appended.  This
        # append used to run first and stage1_tally.write() refused afterwards, so a 28/1047 collapse
        # produced a ROUTED-TIER-RATE row and only then declined to publish -- WRONG rather than
        # ABSENT, which is the one failure mode this whole change exists to prevent.
        for note in hub_coord.check_ledgers(coord):
            print("routed_tier: %s" % note, file=sys.stderr)
        lines = rate_lines(items, a.rate_row)
        p = hub_coord.lanes(coord) / "ROUTED-TIER-RATE.tsv"
        old = p.read_text() if p.exists() else ""
        if not any(ln.startswith(a.rate_row[:13]) and lines[0].split(" ", 2)[2:] == ln.split(" ", 2)[2:] for ln in old.splitlines()):
            with open(p, "a") as f:
                f.write("\n".join(lines) + "\n")
        if not a.no_tally:
            try:     # S1-TALLY 12-06: the per-type stage-1 tally follows the hourly tier row; reporting only
                import stage1_tally
                stage1_tally.write(items, cache, coord, a.rate_row)
            except hub_coord.CoordError:    # PUBLISH-PATH-TRUTH 12-16: a refusal to publish is not a
                raise                       # thing to swallow as "skipped" -- it must stop the run
            except Exception as e:  # noqa: BLE001
                print("stage1 tally skipped: %s: %s" % (type(e).__name__, e), file=sys.stderr)
    if a.write_unverified:
        Path(a.write_unverified).write_text("\n".join("\t".join(str(c.get(k) or "") for k in ("die", "element", "record", "odb_sha256", "plan"))
                                                     for c in items if c.get("routed") and c.get("short_basis") == "UNVERIFIED") + "\n")
    if a.write_json:
        Path(a.write_json).write_text(json.dumps({"schema": "opentallas.routed_tier.v1", "label": "EXTRACTED", "items": items}))
    print(summary_line(items))
    for die, v in per_die(items).items():
        print("%-14s %s" % (die, " ".join("%s=%d" % kv for kv in sorted(v.items()))))
    reasons = Counter(re.sub(r"\(.*", "", c["reason"]).strip() for c in items if not c["routed"])
    for k, n in reasons.most_common(12):
        print("  not ROUTED %5d  %s" % (n, k))
    return 0


if __name__ == "__main__":
    sys.exit(main())
