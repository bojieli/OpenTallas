#!/usr/bin/env python3
"""kitless.py -- KITLESS stage-2 first sign-off: build a private kit directory for a routed database whose original kit was swept.

OWNER rule (build tools instead of waiting): the stage-2 closer (stage2_close.py) and signoff.py read a KIT directory next to the routed
database.  When the kit is gone, this module rebuilds the minimum of it from what survives, and never strips or edits an SDC:

  kit/constraint.sdc      golden SDC copied byte for byte from the first donor that has one (signed export dir, archive dir, a surviving
                          kit / retime kit of the same unit); no donor -> KitlessError (nothing is derived, nothing stripped)
  kit/sdc_lint.json       a donor's file when one survives; else written from the archived signoff.json (insertion bound, clock ports,
                          inputs, outputs, policy uncertainty) -- the same context the original kit carried
  kit/config.mk           PLATFORM / DESIGN_NAME and TC_LIB_FILES / BC_LIB_FILES naming the child macro libraries the archived record
                          was timed with (macro_libs of corners tt / ff), plus the ASAP7 threshold families in the routed database
  kit/macros/             the child .lib / .lef files found by name under --macro-root directories
  kit/face_guard.json, land_slots.json, pins.json, straps.json ...   copied from the donors when present
  kit/record.json         {"drc": N} the DRC count of the archived record (route metrics are gone), source named
  kit/base/6_final.odb    hard link (copy across file systems) of the routed database, sha256 checked against --sha
  kit/base/6_final.spef   hard link / zstd decompress when a SPEF survives, else absent (the session extracts)

The kit is private: the exported kit and every donor are only read.  stage2_close.py run --kitless UNIT --odb ODB uses it.
"""
import argparse
import hashlib
import json
import re
import os
import shutil
import subprocess
import sys
from pathlib import Path

CTX_FILES = ("constraint.sdc", "sdc_lint.json", "pins.json", "face_guard.json", "land_slots.json", "straps.json", "dead_inputs.json",
             "spare_out.json", "timed_face.json", "seam_face.json", "ft_ports.json", "ft_stations.txt", "freeze.json",
             "core_latency.txt", "core_taps.txt", "boundary_guard_context.json", "core_taps_ff.sdc")
# RESERVATION-FILES (COORD 12-11, QC-KEEPOUT m9_reservation false stop): the die's own reservation of a kit that routes up to M9 on the 13-layer stack is
# the STACK13 keepout block of its pdn.tcl (stack13.keepout_tcl: PG via-stack sites on the M7 straps + the clock / reset tap pads on M8..M9) with the
# taps of stack13_kit.json and the pins of plan_pins.json.  A donor dir (exact sha, or an explicit donor) that holds all three is copied as it is
SEARCH_DEPTH = 6
RESERVATION_FILES = ("pdn.tcl", "stack13_kit.json", "plan_pins.json")


class KitlessError(Exception):
    pass


def sha256_file(path, block=8 << 20, vt_tags=None):
    """Optionally detect loaded ASAP7 master families during the existing ODB hash pass.
    OpenDB serializes master names, including unused masters. This is a conservative
    library selection, not an instance census. Keep overlap for split names."""
    tags = {b"_ASAP7_75t_L": "LVT", b"_ASAP7_75t_SL": "SLVT"}
    overlap = max(map(len, tags)) - 1
    tail = b""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for data in iter(lambda: f.read(block), b""):
            h.update(data)
            if vt_tags is not None and tags:
                boundary = tail + data[:overlap]
                for marker in list(tags):
                    if marker in data or marker in boundary:
                        vt_tags.add(tags.pop(marker))
                tail = (tail + data[-overlap:])[-overlap:]
    return h.hexdigest()


def timing_vts(tags):
    # The project supports lvt and lvt+slvt. Include LVT for an SLVT-only master table too.
    return ("LVT", "SLVT") if "SLVT" in tags else ("LVT",) if "LVT" in tags else ()


def timing_vt_config(out, vts):
    """Match gen_phys nominal clock loads and multi-VT library selection for a swept kit."""
    if not vts:
        return ""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import multivt
    import nomcap
    lines = nomcap.config_mk_lines() if nomcap.enabled() else []
    lines += multivt.stage(out, vts)
    return "\n".join(lines) + "\n"


def cached_kit(path, sha):
    """A pre-fix kitless configuration can silently time mixed-VT logic as black boxes."""
    tags = set()
    try:
        made = json.loads(Path(path).read_text())
        src = made["sources"]
        if src.get("odb_sha256") != sha:
            raise KitlessError("cached kitless database differs from requested SHA, use a fresh --out")
        # The private database can be a hard link. Verify the current bytes even for a new receipt.
        actual = sha256_file(Path(made["base"]) / "6_final.odb", vt_tags=tags)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        raise KitlessError("unreadable kitless cache %s: %s" % (path, exc)) from exc
    if actual != sha:
        raise KitlessError("cached kitless database bytes differ from requested SHA, use a fresh --out")
    if tags and src.get("timing_vts") != ["RVT", *timing_vts(tags)]:
        raise KitlessError("cached kitless views do not cover mixed VT masters, use a fresh --out")
    return made


def link_or_copy(src, dst):
    src, dst = Path(src), Path(dst)
    if dst.exists() or dst.is_symlink():
        dst.unlink()
    try:
        os.link(src, dst)
    except OSError:
        shutil.copy2(src, dst)


def find_record(unit, sha, export_roots):
    """the archived sign-off record of this unit and database: <root>/<die>/<unit>__ax_<sha10>/signoff.json first, then any dir of the unit
    whose record's inputs name the sha; -> (record dict, its dir) or (None, None)."""
    slug = "%s__ax_%s" % (unit, sha[:10])
    cands = []
    for root in map(Path, export_roots):
        cands += sorted(root.glob("*/" + slug)) + sorted(root.glob(slug)) + sorted(root.glob("*/%s" % unit))
    for d in cands:
        p = d / "signoff.json"
        if p.is_file():
            try:
                r = json.loads(p.read_text())
            except ValueError:
                continue
            if r.get("corners"):
                return r, d
    return None, None


def find_record_any(unit, export_roots):
    """fallback when the exact-sha export dir holds only a stage-1 record (no corners): the newest full record of another database of the
    same unit; only its macro library names, insertion binding and ports are read (never a verdict)"""
    best = None
    for root in map(Path, export_roots):
        for d in sorted(root.glob("*/%s__ax_*" % unit)) + sorted(root.glob("%s__ax_*" % unit)):
            p = d / "signoff.json"
            if p.is_file():
                try:
                    r = json.loads(p.read_text())
                except ValueError:
                    continue
                if r.get("corners") and (best is None or p.stat().st_mtime > best[2]):
                    best = (r, d, p.stat().st_mtime)
    return (best[0], best[1]) if best else (None, None)


def donor_dirs(unit, sha, export_roots, extra):
    """directories whose context files may be copied: the exact export dir, other export dirs of the unit, then the given donors"""
    out = []
    for root in map(Path, export_roots):
        out += sorted(root.glob("*/%s__ax_%s" % (unit, sha[:10]))) + sorted(root.glob("*/%s__ax_*" % unit)) + sorted(root.glob("*/%s" % unit))
    out += [Path(d) for d in extra]
    seen, res = set(), []
    for d in out:
        if d.is_dir() and d.resolve() not in seen:
            seen.add(d.resolve())
            res.append(d)
    return res


def sha_dir_ok(path, sha):
    """EXACT-SHA-SDC (QC-MINKIT 12-11): a path that goes through an export dir <unit>__ax_<sha10> is acceptable only when that sha10 is the
    database's own; paths with no __ax_ component (explicitly given donor / kit dirs) are not sha-named and pass"""
    return all(("__ax_" not in part) or part.endswith("__ax_" + sha[:10]) for part in Path(path).parts)


def find_named(name, roots, depth=SEARCH_DEPTH, ok=None):
    """first file called `name` under any root (bounded depth, deterministic order); ok(dir) = False skips a directory and its subtree"""
    for root in map(Path, roots):
        if not root.is_dir():
            continue
        top = len(root.parts)
        for dirpath, dirs, files in os.walk(root):
            if ok is not None and not ok(dirpath):
                dirs[:] = []
                continue
            if len(Path(dirpath).parts) - top >= depth:
                dirs[:] = []
            dirs.sort()
            if name in files:
                return Path(dirpath) / name
    return None


def capsule_donors(unit, sha, export_roots, dirs, dest):
    """stage2_kit.tar.gz (signoff.stage2_kit_capsule) beside an export record carries the kit's context files: unpack CTX_FILES of every
    capsule of this unit (exact-sha dir first) into DEST/<dir> and return those dirs as donors (a capsule of another sha is named by its dir)"""
    import tarfile
    caps = []
    for d in list(dirs):
        if (Path(d) / "stage2_kit.tar.gz").is_file():
            caps.append(Path(d))
    for root in map(Path, export_roots):
        for d in sorted(root.glob("*/%s__ax_*" % unit)) + sorted(root.glob("%s__ax_*" % unit)):
            if (d / "stage2_kit.tar.gz").is_file() and d not in caps:
                caps.append(d)
    caps.sort(key=lambda d: sha[:10] not in d.name)
    out = []
    for d in caps:
        target = Path(dest) / d.name
        target.mkdir(parents=True, exist_ok=True)
        try:
            with tarfile.open(d / "stage2_kit.tar.gz") as t:
                for m in t.getmembers():
                    if m.isfile() and os.path.basename(m.name) in CTX_FILES + RESERVATION_FILES and m.name.count("/") <= 1:
                        f = t.extractfile(m)
                        (target / os.path.basename(m.name)).write_bytes(f.read())
        except (tarfile.TarError, OSError):
            continue
        out.append(target)
    return out


def spef_binding(unit, sha, spef, manifest, design, out, block_names=()):
    """bind the SPEF to the database: the MANIFEST.json of the archive dir (keyed by the odb sha) names the SPEF sha256; the downloaded file must
    match it, the dir must be keyed by the odb being timed, and the SPEF header design name must be the block's.  Writes out/SPEF.json."""
    m = json.loads(Path(manifest).read_text())
    if m.get("odb_sha256") != sha:
        raise KitlessError("SPEF manifest %s is keyed by odb %s, not the odb timed (%s): SPEF not used" % (manifest, str(m.get("odb_sha256"))[:12], sha[:12]))
    want = (m.get("files") or {}).get("6_final.spef")
    got = sha256_file(spef)
    if want != got:
        raise KitlessError("SPEF sha256 %s differs from the manifest's %s" % (got[:12], str(want)[:12]))
    head = ""
    with open(spef, "r", errors="replace") as f:
        for _ in range(60):
            head += f.readline()
    import re as _re
    mm = _re.search(r'\*DESIGN\s+"?([^"\s]+)"?', head)
    name = mm.group(1) if mm else None
    if name is not None and name not in [n for n in (design, design.replace("dp_", "", 1), unit, *block_names) if n]:
        raise KitlessError("SPEF header design %s is not %s" % (name, design))
    (Path(out) / "SPEF.json").write_text(json.dumps({
        "spef_sha256": got, "manifest": str(manifest), "manifest_keyed_by_odb_sha256": m.get("odb_sha256"), "odb_timed_sha256": sha,
        "odb_is_the_units_own": True, "spef_header_design": name, "block_design": design, "record_block_names": [n for n in block_names if n], "unit": unit}, indent=1) + "\n")


_HOLD_OVERLAY_RE = re.compile(r"in_min\s+(-?[0-9.]+)\s+out_min\s+(-?[0-9.]+)")


def record_hold_overlay(rec):
    """-> (hold_in_min_ps, hold_out_min_ps) the archived record's STA session applied ('applied vclk in_min X out_min Y' in
    corners.<tt|ff>.overlay), or None when the record logs none (older records: legacy overlay).  The two corners must agree."""
    seen = {}
    for c in ("tt", "ff"):
        o = (rec.get("corners", {}).get(c) or {}).get("overlay")
        m = _HOLD_OVERLAY_RE.search(o) if isinstance(o, str) else None
        if m:
            seen[c] = (float(m.group(1)), float(m.group(2)))
    if not seen:
        return None
    if len(set(seen.values())) > 1:
        raise KitlessError("archived record applied different hold overlays per corner %s: no single sdc_lint hold contract" % seen)
    return next(iter(seen.values()))


def check_lint_keeps_hold(rec, lint):
    """STACK-TOOLS 12-12 (SIGN-HQ: sle_cland_w517_n_200 re-signed at -20.48 ps against the record's +18.68): a record that lists its hold
    overlay must give the re-sign the same min input / output delays; fails loudly when the lint lacks them or differs."""
    want = record_hold_overlay(rec)
    if want is None:
        return
    got = (lint.get("hold_in_min_ps"), lint.get("hold_out_min_ps"))
    if lint.get("hold_out_min_applied_ps") is not None:
        got = (lint.get("hold_in_min_ps"), lint.get("hold_out_min_applied_ps"))
    if got != want:
        raise KitlessError("record applied hold overlay in_min %g out_min %g but the synthesised sdc_lint carries %s: the re-sign would use the legacy overlay" % (want + (got,)))


def declared_straps(rec, sdc_text):
    """STACK-TOOLS 12-12 (QC-SWEEP-FIX: unconstrained N == static_strap_endpoints N): the strap buses of a re-signed unit.  The archived record
    carries only the endpoints it observed (corners.tt.static_strap_endpoints), not the declaration, so a bus is declared when (a) the record
    observed static strap endpoints and (b) the SDC false-paths its strap_<id> port bits.  -> sorted bus names, [] when either is missing."""
    if not ((rec.get("corners", {}).get("tt") or {}).get("static_strap_endpoints")):
        return []
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import face_guard
    ports = face_guard.sdc_false_path_ports(sdc_text)
    roots = {re.sub(r"\[[0-9]+\]$", "", n) for n in ports}
    return sorted(r for r in roots if face_guard.STRAP_RE.match(r))


VCLK_SOURCE_LATENCY_RE = re.compile(r"set_clock_latency\s+-source\s+([0-9.]+)\s+\[get_clocks\s+\{?(\w+)\}?\]")


def sdc_vclk_latencies(sdc_text):
    """distinct set_clock_latency -source values of the clock named vclk (the virtual IO clock); a latency on any other clock is not the IO bound.  No vclk latency -> []"""
    return sorted({float(m.group(1)) for m in VCLK_SOURCE_LATENCY_RE.finditer(sdc_text or "") if m.group(2) == "vclk"})


def stated_insertion_bound(rec, sdc_text=None, notes=None, src=None):
    """SIGN-HEAD 12-23 (COORD): the insertion bound the archived record STATES, by name, TT and FF separately; never guessed.
    policy.insertion_bound {tt, ff, tol} when present (unchanged contract); a record signed on the FF bound (ff_vclk bound-ff) carries
    insertion_bound null and states the FF value as policy.ff_vclk_bound_ps (SIGN-S81 idx: 592.8 ps).  The TT bound is then not in the
    record; the only place that states it is the golden SDC's own vclk source latency (the identity signoff.py enforces: OT_VCLK_TT ==
    constraint.sdc vclk == sdc_lint insertion_ps), so it is read from there when the SDC has exactly one such value, else refused.
    -> (tt, ff, tol); tt or ff None when the record does not state it; KitlessError when it states neither."""
    pol = rec.get("policy") or {}
    ib = pol.get("insertion_bound") or {}
    tt, ff = ib.get("tt"), ib.get("ff")
    tol = float(ib["tol"]) if ib.get("tol") is not None else float(pol.get("insertion_tol_ps", 40.0))
    if ff is None and pol.get("ff_vclk") == "bound-ff" and pol.get("ff_vclk_bound_ps") is not None:
        ff = pol["ff_vclk_bound_ps"]
        if notes is not None:
            notes.append("insertion_ff_ps %g from the record's policy.ff_vclk_bound_ps (ff_vclk bound-ff)" % float(ff))
    if tt is None and ff is None:
        raise KitlessError("archived record has no insertion binding / ports: no sdc_lint context can be written")
    if tt is None and ff is not None:
        lat = sdc_vclk_latencies(sdc_text)
        if len(lat) != 1:
            raise KitlessError("archived record states only the FF insertion bound %g ps and the golden SDC does not carry exactly one vclk "
                               "source latency (found %s): the TT bound is not stated anywhere, refusing to guess" % (float(ff), lat))
        tt = lat[0]
        if src is not None:
            src.append("sdc")
        if notes is not None:
            notes.append("insertion_ps %g READ FROM SDC: the SDC's vclk set_clock_latency -source (the record states no TT bound; the lint TT latency check is then not independent)" % tt)
    if ff is None:
        raise KitlessError("archived record states the TT insertion bound %g ps but no FF bound: refusing (FF hold would be timed against the TT clock "
                           "silently); give the kit's own sdc_lint.json through --donor DIR" % float(tt))
    return (None if tt is None else float(tt)), (None if ff is None else float(ff)), tol


def record_signoff_flags(rec):
    """SIGN-HEAD 12-23 (lep_pair control 3, SIGN-S81 idx): a record signed on the declared FF insertion (policy.ff_vclk bound-ff) must be re-signed with the same
    FF reference; the auto mode picks the measured pin-flop mean (idx 562.34 vs the record's 592.8) and the std minima differ.  -> {} or
    {ff_vclk: bound-ff, ff_bound_ps}.  A record that also states tt_vclk rebind carries it (signoff.py --tt-vclk rebind)."""
    pol = rec.get("policy") or {}
    if pol.get("ff_vclk") == "bound-ff" and pol.get("ff_vclk_bound_ps") is not None:
        out = {"ff_vclk": "bound-ff", "ff_bound_ps": float(pol["ff_vclk_bound_ps"])}
        if pol.get("tt_vclk") == "rebind":       # the record's TT side: routed TT pin-register mean (lep_pair: 108 ps in TT std min)
            out["tt_vclk"] = "rebind"
        return out
    return {}


def plan_seam(plan, unit):
    """-> (seam_ps, basis) the die plan's declared seam hold contract for `unit` (gen_phys.seam_hold on the plan's clock block: clock.seam_hold
    seam_ps / per_type_ps[unit], else the legacy basis insertion_tol_ps - 0), or None when no plan is given"""
    if not plan:
        return None
    from types import SimpleNamespace
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import gen_phys
    import schema
    raw = json.loads(Path(plan).read_text())
    sh = gen_phys.seam_hold(SimpleNamespace(clock=dict(schema.DEFAULT_CLOCK, **raw.get("clock", {}))), unit)
    return float(sh["seam_ps"]), sh["basis"]


def derive_ring_tags(sdc_text, src):
    """the forwarded-ring comment lines of a post-route SDC (ring_tags.tag_lines); an SDC they cannot be read from refuses"""
    sys.path.insert(0, str(Path(__file__).resolve().parent))        # python3 -I drops the script directory from sys.path
    import ring_tags
    try:
        return ring_tags.tag_lines(sdc_text)
    except ring_tags.RingTagsError as e:
        raise KitlessError("post-route SDC %s: forwarded-ring tags cannot be derived: %s" % (src, e))


def plan_in_min(plan, unit):
    """-> (in_min_ps, basis) the die plan's declared seam min input delay for `unit`, or None when no plan is given"""
    if not plan:
        return None
    from types import SimpleNamespace
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import gen_phys
    import schema
    raw = json.loads(Path(plan).read_text())
    sh = gen_phys.seam_hold(SimpleNamespace(clock=dict(schema.DEFAULT_CLOCK, **raw.get("clock", {}))), unit)
    return float(sh["in_min_ps"]), sh["basis"]


def synth_sdc_lint(rec, sdc_text=None, notes=None, sdc_kind="post-route SDC", plan=None, unit=None):
    """the sdc_lint context of the archived record: its per-corner insertion binding and the ports its STA session found"""
    tt = (rec["corners"].get("tt") or {})
    tsrc = []
    ins_tt, ins_ff, ins_tol = stated_insertion_bound(rec, sdc_text, notes, tsrc)
    if not tt.get("clock_ports"):
        raise KitlessError("archived record has no insertion binding / ports: no sdc_lint context can be written")
    out = {"period_ps": float((rec.get("policy") or {}).get("period_ps") or 833.0),
           "insertion_ps": ins_tt, "insertion_tol_ps": ins_tol,
           "clock_ports": tt["clock_ports"], "inputs": tt.get("inputs") or [], "outputs": tt.get("outputs") or [],
           "unc_setup_ps": float((rec.get("policy") or {}).get("uncertainty_setup_ps", 0.0)),
           "unc_hold_ps": float((rec.get("policy") or {}).get("uncertainty_hold_ps", 25.0)), "time_unit_ps": 1.0}
    out["insertion_ff_ps"] = ins_ff
    out["insertion_ps_source"] = sdc_kind if tsrc else "record"      # "record" or the SDC kind the TT latency was read from (not independent)
    h = record_hold_overlay(rec)
    if h is not None:                  # the record's own min input / output delays (signoff.session_tcl hold_in_min / hold_out_min)
        if h[1] > 0:
            # SIGN-HQ 12-12: a positive logged out_min is hold_out_min_ps (plan contract, <= 0) PLUS the plan's tap window, which also shifts the
            # input max delays (gen_phys.tap_window_io_shift); the record logs only the sum.  COORD 12-23: a like-for-like re-sign does not need the split:
            # write the applied values (hold_out_min_applied_ps), the contract half as 0 for the seam (seam = -in_min), and let sdc_lint check the
            # constraint's min output delays against the applied value.  A --plan that contradicts the record's in_min refuses.
            pin = plan_in_min(plan, unit)
            if pin is not None and abs(pin[0] - h[0]) > 1e-6:
                raise KitlessError("archived record applied in_min %g but the die plan %s declares in_min %g (%s): refusing" % (h[0], plan, pin[0], pin[1]))
            declared = plan_seam(plan, unit)
            out_c, seam = 0.0, round(-h[0], 6)
            if declared is not None:          # the plan's own halves: contract out_min = -(seam + in_min) = -sender (the plan forbids a negative sender, and in_min was checked equal above)
                out_c, seam = round(-declared[0] - h[0], 6), declared[0]
            out["hold_in_min_ps"], out["hold_out_min_ps"], out["hold_out_min_applied_ps"] = h[0], out_c, h[1]
            out["seam_hold_ps"] = seam
            out["hold_out_min_source"] = out["seam_hold_source"] = (
                "record overlay, out_min split unknown (applied in_min %g out_min %g; seam %g ps %s)%s" % (
                    h[0], h[1], seam, "= -in_min" if declared is None else "= the plan's, contract out_min %g" % out_c,
                    ("; in_min equal to the plan's" if pin is not None else "; NOT cross-checked: no --plan given")
                    + ("; DIFFERENCE: seam from the record's in_min alone would be %g ps, the plan declares %g ps" % (-h[0], declared[0])
                       if declared is not None and abs(declared[0] + h[0]) > 1e-6 else "")))
            check_lint_keeps_hold(rec, out)
            return finish_plan_context(out, plan, unit, h, sdc_text)
        out["hold_in_min_ps"], out["hold_out_min_ps"] = h
        # SEAM-HOLD (TOOLFIX 12-23, COORD): the lint compares the contract's sender + receiver halves with seam_hold_ps; without the key the check reported
        # 'seam None ps' on every kitless lint.  Both halves come from the RECORD's overlay (never from the SDC under test: the lint still compares the
        # SDC's own min delays with them).  A number derived from the same two halves proves nothing alone, so it must equal the die plan's declared
        # seam contract where a plan is given (--plan); a difference refuses.  The context says where the value came from.
        seam = round(-h[1] - h[0], 6)
        declared = plan_seam(plan, unit)
        if declared is not None and abs(declared[0] - seam) > 1e-6:
            raise KitlessError("archived record's hold overlay in_min %g out_min %g gives seam %g ps but the die plan %s declares %g ps (%s): "
                               "refusing to write a lint context that disagrees with the plan" % (h[0], h[1], seam, plan, declared[0], declared[1]))
        out["seam_hold_ps"] = seam
        out["seam_hold_source"] = ("record overlay (in_min %g out_min %g), equal to the plan seam %g ps [%s]" % (h[0], h[1], declared[0], declared[1])
                                   if declared is not None else "record overlay (in_min %g out_min %g); NOT cross-checked: no --plan given" % h)
    check_lint_keeps_hold(rec, out)
    return finish_plan_context(out, plan, unit, h, sdc_text)


GENERATED_CLOCK_PORT = re.compile(r"create_generated_clock\b[^\n]*?\[\s*get_ports\s+\{?\s*([^\s\]\}]+)\s*\}?\s*\]\s*$", re.M)


def split_forwarded_ports(out, sdc_text):
    """TOOLFIX 12-23 (HEAD-REBUILD hd_host_n: 37 false landing errors; QC-MARKS-SLE): the record's STA session lists a forwarded clock output among its
    clock / output ports, and the plan then names it in forwarded_clock_outputs: sdc_lint reads that as 'also listed as data / clock ports'.  A port moves
    out of clock_ports / inputs / outputs ONLY when the plan names it a forwarded clock output AND the SDC under test has a create_generated_clock on it.
    A named port without that generated clock stays listed, so the lint still refuses it.  Without the SDC text nothing moves.  Returns the moved names."""
    fwd = list(out.get("forwarded_clock_outputs") or [])
    if not fwd or not sdc_text:
        return []
    gen = set(GENERATED_CLOCK_PORT.findall(sdc_text))
    moved = [p for p in fwd if p in gen]
    for k in ("clock_ports", "inputs", "outputs"):
        if out.get(k):
            out[k] = [x for x in out[k] if x not in moved]
    return moved


def scalarize_clock_bits(out):
    """TOOLFIX 12-26 (KV-SIGN kv3_io_cor, 352 false lint errors): the database lists a one-bit vector clock port as X[0], the plan and the
    SDC name it X.  In the port lists X[0] becomes X only when the plan names X a landed or forwarded clock port and X[0] is its only bit."""
    named = set(out.get("landed_clock_inputs") or []) | set(out.get("forwarded_clock_outputs") or [])
    every = {x for k in ("clock_ports", "inputs", "outputs") for x in (out.get(k) or [])}
    one = {x + "[0]" for x in named if x + "[0]" in every and not any(y.startswith(x + "[") and y != x + "[0]" for y in every)}
    for k in ("clock_ports", "inputs", "outputs"):
        if out.get(k):
            out[k] = list(dict.fromkeys(x[:-3] if x in one else x for x in out[k]))


def finish_plan_context(out, plan, unit, h, sdc_text=None):
    ctx = plan_kit_context(plan, unit)
    if ctx:
        ph = ctx.pop("_plan_hold")
        out.update(ctx)
        scalarize_clock_bits(out)
        moved = split_forwarded_ports(out, sdc_text)
        if moved:
            out["forwarded_clock_split"] = moved       # record ports that are forwarded clock outputs of the plan (generated clock in the SDC): taken out of the port lists
        diffs = []                  # the plan's own hold numbers against the values derived from the record: a difference is reported, never silent
        if out.get("hold_out_min_applied_ps") is not None:
            if ph.get("hold_out_min_ps") is not None and abs(ph["hold_out_min_ps"] - out["hold_out_min_ps"]) > 1e-6:
                diffs.append("plan hold_out_min_ps %g vs derived %g" % (ph["hold_out_min_ps"], out["hold_out_min_ps"]))
            if ph.get("seam_hold_ps") is not None and abs(ph["seam_hold_ps"] - out["seam_hold_ps"]) > 1e-6:
                diffs.append("plan seam_hold_ps %g vs derived %g" % (ph["seam_hold_ps"], out["seam_hold_ps"]))
            want_tw = out["hold_out_min_applied_ps"] - out["hold_out_min_ps"]
            if abs((ph.get("tap_window_ps") or 0.0) - want_tw) > 1e-6:
                diffs.append("plan tap_window_ps %s vs applied out_min minus contract out_min %g" % (ph.get("tap_window_ps"), want_tw))
        if diffs:
            out["kit_context_source"] += "; DIFFERENCE: " + "; ".join(diffs)
    absent = [k for k in PLAN_CONTEXT_KEYS if k not in out]
    if absent and (ctx or h is not None):
        out["kit_context_absent"] = absent          # the plan-derived checks of sdc_lint run only for a key that is present: say which are not
    return out


PLAN_CONTEXT_KEYS = ("forwarded_clock_outputs", "hold_in_min_ports_ps", "io_floor_ps", "landed_clock_inputs", "port_latency_ps", "port_period_mult",
                     "ring_clock_ports", "straps", "tap_window_ps")


def plan_kit_context(plan, unit):
    """KIT-CONTEXT 12-23 (HEAD-REBUILD hd_host_n): with --plan the lint context also carries the plan row's own checks (the nine keys of sdc_lint.kit_context
    that the record does not hold: per-port hold limits, IO budget, tap window, landed / forwarded clock ports, port latency / period, ring writer clocks,
    straps).  They come from the die plan, never from the SDC under test; without --plan those checks stay skipped and the context says so.  {} when no plan."""
    if not plan:
        return {}
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import schema
    import sdc_lint
    raw = json.loads(Path(plan).read_text())
    if not raw.get("partition_types"):
        return {}                   # a clock-only plan (seam cross-check): there is no type row to build a context from
    try:
        P = schema.Plan(raw)
        if unit not in P.types:
            raise KitlessError("die plan %s has no type %r: no plan kit_context" % (plan, unit))
        full = sdc_lint.kit_context(P, unit)
    except KitlessError:
        raise
    except Exception as e:        # a plan that does not build is a refusal, never a silently thinner context
        raise KitlessError("die plan %s: kit_context of %s cannot be built: %r%s" % (plan, unit, e, " (missing file: %s; the plan's kit_context reads prep assets of its own tree: run kitless from a tree that carries them)" % e.filename if isinstance(e, FileNotFoundError) and e.filename else ""))
    # every plan key the record does not already give (record-owned: period, insertion, ports, uncertainty, hold overlay); nothing is dropped silently
    got = {k: v for k, v in full.items() if k not in RECORD_CONTEXT_KEYS}
    got["kit_context_source"] = "die plan %s row %s (keys taken from the plan context: %s)" % (plan, unit, ", ".join(sorted(got)) or "none")
    got["kit_context_not_copied"] = sorted(k for k in RECORD_CONTEXT_KEYS if full.get(k) not in (None, "", [], {}, ()))   # record-owned: the record's value is used, listed here
    got["_plan_hold"] = {k: full.get(k) for k in ("hold_in_min_ps", "hold_out_min_ps", "seam_hold_ps", "tap_window_ps")}
    return got


RECORD_CONTEXT_KEYS = {"period_ps", "insertion_ps", "insertion_ff_ps", "insertion_tol_ps", "clock_ports", "inputs", "outputs", "unc_setup_ps", "unc_hold_ps",
                       "time_unit_ps", "hold_in_min_ps", "hold_out_min_ps", "seam_hold_ps", "hold_in_min_ps", "insertion_ps_source", "seam_hold_source"}


def regen_core_taps_ff(unit, plan, tools=None):
    """the FF clock-tap overlay of one plan row (the generator the kit was built with: gen_phys.core_tap_ff_sdc).
    KITLESS-PLANROOT-1219: a relative sink_bins_file is repository-relative ('physical/die_plan/<die>/...'); joining it to the
    plan file's directory doubled physical/die_plan/<die>/plan_of_record/.  It resolves through taps.input_path, the one plan
    input resolution order (plan folder, then the plan's tree roots = its ancestors, the tool tree last)"""
    sys.path.insert(0, str(tools or Path(__file__).resolve().parent))
    import gen_phys
    import schema
    import taps
    plan = Path(plan)
    raw = json.loads(plan.read_text())
    row = (raw.get("partition_types") or {}).get(unit)
    if row is None:
        raise KitlessError("plan %s has no partition type %s" % (plan, unit))
    for tn, r in raw["partition_types"].items():
        f = ((r.get("clock") or {}).get("sink_bins_file"))
        if f and not os.path.isabs(f):
            # KITLESS-DOTDOT-1219: a relative plan input that still climbs out after normalisation could bind a file above the tree
            if os.path.normpath(f).split(os.sep)[0] == os.pardir:
                raise KitlessError("plan %s row %s: clock.sink_bins_file %s leaves the plan tree ('..'): refused" % (plan, tn, f))
            r["clock"]["sink_bins_file"] = str(taps.input_path(f, plan.resolve().parent))
    P = schema.Plan(raw, path=plan)
    text = gen_phys.core_tap_ff_sdc(P, unit)
    if not text.strip():
        raise KitlessError("plan row %s generates no FF clock-tap overlay" % unit)
    return text


def record_drc(rec):
    n = ((rec.get("checks") or {}).get("drc") or {}).get("count")
    return int(n) if isinstance(n, (int, float)) else None


def lib_names(rec):
    """{'tt': [lib file names], 'ff': [...]} the macro libraries the archived record was timed with"""
    out = {}
    for c in ("tt", "ff"):
        out[c] = [Path(p).name for p in (rec["corners"].get(c) or {}).get("macro_libs") or []]
    return out


def config_mk(design, libs):
    return ("export PLATFORM = asap7\nexport DESIGN_NAME = %s\n"
            "export TC_LIB_FILES = $(TC_NLDM_LIB_FILES) %s\nexport BC_LIB_FILES = $(BC_NLDM_LIB_FILES) %s\n"
            % (design, " ".join("/work/macros/" + n for n in libs["tt"]), " ".join("/work/macros/" + n for n in libs["ff"])))


def stack13_config(out):
    """STACK-TOOLS 12-11 (QC-KEEPOUT: a kitless config.mk had no MAX_ROUTING_LAYER, DRT defaulted to M7 and died on an M8 guide): copy the stack13 platform
    files and the RC calibration into the kit and return the config.mk lines of a real 13-layer kit (ATTEND/slectl_plan2 sle_ctl: MIN/MAX_ROUTING_LAYER M2/M9,
    SET_RC_TCL / LAYER_PARASITICS_FILE = /work/setRC_rcx.tcl, RCX_RULES override, OT_DRT_TOP_WRONGWAY=1 for the patched detailed router)."""
    here = Path(__file__).resolve().parent
    files = here.parent.parent / "physical" / "common_flow" / "stack13"
    sys.path.insert(0, str(here))
    import stack13 as S13
    for n in ("stack13.lef", "stack13.lyt", "stack13.lydrc", "stack13.rcx.rules"):
        shutil.copyfile(files / n, Path(out) / n)
    (Path(out) / "setRC_rcx.tcl").write_text((here / "setRC_rcx_asap7.tcl").read_text() + S13.rc_lines())
    return ("\nexport MIN_ROUTING_LAYER = M2\nexport MAX_ROUTING_LAYER = M9\n"
            "export LAYER_PARASITICS_FILE = /work/setRC_rcx.tcl\nexport SET_RC_TCL = /work/setRC_rcx.tcl\n"
            "export OT_DRT_TOP_WRONGWAY = 1\n"
            "# STACK13 BEGIN %s: ASAP7 + 4 added layers (kitless: routing / RC environment only)\n"
            "override export TECH_LEF = /work/stack13.lef\noverride export KLAYOUT_TECH_FILE = /work/stack13.lyt\n"
            "override export KLAYOUT_DRC_FILE = /work/stack13.lydrc\noverride export RCX_RULES = /work/stack13.rcx.rules\n# STACK13 END\n" % S13.VERSION)


def build_kit(unit, odb, sha, out, export_roots=(), donors=(), macro_roots=(), spef=None, design=None, record=None, plan=None, tools=None, allow_missing_overlay=False, spef_manifest=None, no_sdc=False, stack13_cfg=None, postroute_sdc=False):
    """build the private kit at OUT (must not hold a kit already); -> dict(kit, base, design, sources).  Raises KitlessError.
    no_sdc (STACK-TOOLS 12-11, QC keepout units with no capsule): no golden SDC is looked for, none is written and nothing about timing is claimed:
    config.mk, the macro libs / lef, record.json and the base db only (what eco_reroute --kit needs); NO_SDC.json marks the kit and the stage-2 sign-off
    command refuses it (the timing gate stays with a kit that has the real SDC)."""
    odb, out = Path(odb), Path(out)
    if not odb.is_file():
        raise KitlessError("routed database missing: %s" % odb)
    vt_tags = set()
    got = sha256_file(odb, vt_tags=vt_tags)
    if got != sha:
        raise KitlessError("database sha256 %s is not the requested %s" % (got, sha))
    rec, recdir = (record, None) if record else find_record(unit, sha, export_roots)
    if rec is None and not record:
        rec, recdir = find_record_any(unit, export_roots)
    if rec is None:
        raise KitlessError("no archived signoff.json of %s / %s under %s" % (unit, sha[:10], list(map(str, export_roots))))
    design = design or rec.get("name") or "dp_" + unit
    if (out / "config.mk").exists():
        raise KitlessError("%s already holds a kit" % out)
    out.mkdir(parents=True, exist_ok=True)
    src = {"record": str(recdir / "signoff.json") if recdir else "given", "odb": str(odb), "odb_sha256": sha}
    dd = donor_dirs(unit, sha, export_roots, donors) + ([recdir] if recdir else [])
    dd += capsule_donors(unit, sha, export_roots, dd, out / ".capsule")
    for name in CTX_FILES:
        if no_sdc and name in ("constraint.sdc", "sdc_lint.json", "core_taps_ff.sdc", "timed_face.json", "boundary_guard_context.json"):
            continue
        f = find_named(name, dd, depth=3) if name != "constraint.sdc" else None
        postroute = False
        if name == "constraint.sdc":
            # EXACT-SHA-SDC (QC-MINKIT 12-11): the golden SDC of THIS database only: an export / capsule dir of another sha is never a donor
            # (fail closed below, as a missing SDC); explicit donor dirs without a __ax_ component are the caller's choice
            sha_ok = lambda d: sha_dir_ok(d, sha)       # noqa: E731
            for d in dd:
                if (d / name).is_file() and sha_ok(d):
                    f = d / name
                    break
            if f is None:       # surviving kits (kit-wave attempt dirs, retime kits): the byte-identical SDC of the kit that was routed
                f = find_named(name, [Path(d) for d in donors], depth=SEARCH_DEPTH, ok=sha_ok)
            if f is None and postroute_sdc:
                # POSTROUTE-SDC (QC-KEEPOUT 12-11): no constraint.sdc donor survives, but a routed db's own post-route SDC sits in the exact-sha
                # export dir (6_final.sdc) or the kit's run/results tree (5_1_grt.sdc, 6_final.sdc): valid for a routing-only ECO re-check on
                # THIS db (no cell/port change), never for a from-scratch rebuild (it is NOT the golden pre-route SDC: gated behind the flag).
                for pat in ("6_final.sdc", "5_1_grt.sdc"):
                    f = find_named(pat, dd, depth=SEARCH_DEPTH, ok=sha_ok)
                    if f is not None:
                        postroute = True
                        break
        if f is not None:
            shutil.copyfile(f, out / name)
            src[name] = str(f) + (" (POST-ROUTE SDC: routing-only ECO on this db, not a from-scratch rebuild)" if postroute else "")
            if postroute:
                # RING-TAGS (TOOLFIX 12-23, COORD): the STA-written SDC has no '# OT_FWD_RING_INPUTS' comment lines, so sign-off timed every forwarded ring
                # input against vclk (forwarded_excluded 8 instead of 16399).  The set is derived from the SDC's own clock definitions (ring_tags.py);
                # comment lines only, the SDC's semantics are unchanged.
                added = derive_ring_tags((out / name).read_text(errors="replace"), f)
                if added:
                    with open(out / name, "a") as fh:
                        fh.write(("" if (out / name).read_text(errors="replace").endswith("\n") else "\n") + "\n".join(added) + "\n")
                (out / "POSTROUTE_SDC.json").write_text(json.dumps({"constraint.sdc": str(f),
                    "warning": "post-route SDC (6_final.sdc / 5_1_grt.sdc), not the golden pre-route constraint.sdc: valid for a routing-only "
                               "ECO re-check of this exact odb, never for a from-scratch rebuild",
                    "ring_tags_appended": added}, indent=1) + "\n")
    # the die M9 reservation of a kit that routes M9 (stack13 config): taken from ONE donor dir that carries pdn.tcl with the STACK13 block, stack13_kit.json
    # and plan_pins.json; nothing is derived, so a kit with no such donor carries none and signoff's m9_reservation check keeps failing it
    if (no_sdc if stack13_cfg is None else stack13_cfg):
        for d in dd:
            if not sha_dir_ok(d, sha) or not all((Path(d) / f).is_file() for f in RESERVATION_FILES):
                continue
            if "# STACK13 BEGIN" not in (Path(d) / "pdn.tcl").read_text(errors="replace"):
                continue
            for f in RESERVATION_FILES:
                shutil.copyfile(Path(d) / f, out / f)
            src["m9_reservation"] = "copied pdn.tcl + stack13_kit.json + plan_pins.json from %s" % d
            break
        else:
            src["m9_reservation"] = "ABSENT: no exact-sha donor dir carries pdn.tcl (STACK13 block) + stack13_kit.json + plan_pins.json; the m9_reservation check will fail this kit"
    if not no_sdc and not (out / "constraint.sdc").is_file():
        raise KitlessError("no golden constraint.sdc survives for %s (looked in %d donor dirs); nothing is derived and no SDC is stripped"
                           % (unit, len(dd)))
    marked = (not no_sdc) and "OT_CORE_TAP_CORNER_FILE" in (out / "constraint.sdc").read_text(errors="replace")
    if marked and not (out / "core_taps_ff.sdc").is_file():
        # the golden SDC names its FF clock-tap overlay and no donor kept it: regenerate it from the plan row (gen_phys.core_tap_ff_sdc, deterministic)
        try:
            if not plan:
                raise KitlessError("golden SDC marks core_taps_ff.sdc, no donor has it and no --plan was given")
            (out / "core_taps_ff.sdc").write_text(regen_core_taps_ff(unit, plan, tools))
            src["core_taps_ff.sdc"] = "regenerated from plan row %s of %s" % (unit, plan)
        except KitlessError as e:
            if not allow_missing_overlay:
                raise
            # the FF clock-tap overlay is read for the FF (hold) corner only; without it FF hold is DIAGNOSTIC, TT setup is unaffected
            (out / "core_taps_ff.sdc").write_text("# kitless: overlay ABSENT (%s); FF hold diagnostic only\n" % e)
            src["core_taps_ff.sdc"] = "ABSENT: %s" % e
    if not no_sdc and not (out / "sdc_lint.json").is_file():
        sdc_txt = (out / "constraint.sdc").read_text(errors="replace")
        bnotes = []
        lint = synth_sdc_lint(rec, sdc_txt, bnotes, "post-route SDC" if (out / "POSTROUTE_SDC.json").is_file() else "golden SDC", plan=plan, unit=unit)
        st = declared_straps(rec, sdc_txt)
        if st:
            lint["straps"] = st
        if (out / "POSTROUTE_SDC.json").is_file() and json.loads((out / "POSTROUTE_SDC.json").read_text()).get("ring_tags_appended"):
            lint["fwd_ring_source"] = "DERIVED from the post-route SDC's create_clock / set_input_delay lines (ring_tags.py), not read from a golden SDC"
        if lint.get("seam_hold_source"):
            src["seam_hold_ps"] = lint["seam_hold_source"]       # KITLESS.json says where the value came from, and whether the plan agreed
        (out / "sdc_lint.json").write_text(json.dumps(lint, indent=1) + "\n")
        flags = record_signoff_flags(rec)
        if flags:
            (out / "signoff_flags.json").write_text(json.dumps(flags, indent=1) + "\n")
            bnotes.append("signoff_flags.json: the record's FF reference mode %s %g ps (a control without it picks pin_flop_mean and differs in the std minima)" % (flags["ff_vclk"], flags["ff_bound_ps"]))
        src["sdc_lint.json"] = "synthesized from the archived signoff.json (insertion bound, ports" + (", straps %s" % st if st else "") + ")" + \
            ("; " + "; ".join(bnotes) if bnotes else "")
    libs = lib_names(rec)
    (out / "macros").mkdir(exist_ok=True)
    missing = []
    for n in sorted(set(libs["tt"]) | set(libs["ff"])):
        stems = [n, n.rsplit("_", 1)[0] + ".lef"]
        for s in stems:
            f = find_named(s, macro_roots, depth=SEARCH_DEPTH) or (find_named(s, [d / "display" / "macros" for d in dd], depth=2))
            if f is not None:
                if not (out / "macros" / s).exists():
                    shutil.copyfile(f, out / "macros" / s)
            elif s == n:
                missing.append(n)
    if missing and not no_sdc:
        raise KitlessError("macro libraries not found under --macro-root: %s" % " ".join(missing))
    if missing:        # --no-sdc: no timing is run from this kit (eco_reroute reads libs only with an SDC): the gap is recorded, not fatal
        src["missing_macro_libs"] = sorted(missing)
    cfg_text = config_mk(design, libs)
    if not no_sdc:
        vts = timing_vts(vt_tags)
        cfg_text += timing_vt_config(out, vts)
        src["timing_vts"] = ["RVT", *vts]
    if (no_sdc if stack13_cfg is None else stack13_cfg):
        cfg_text += stack13_config(out)          # the 13-layer routing/RC environment of a real stack13 kit (eco_reroute without MAX_ROUTING_LAYER routes to M7 and dies)
        src["stack13_config"] = "MIN/MAX_ROUTING_LAYER M2/M9, setRC_rcx.tcl, stack13.rcx.rules, OT_DRT_TOP_WRONGWAY=1"
    (out / "config.mk").write_text(cfg_text)
    if no_sdc:
        (out / "NO_SDC.json").write_text(json.dumps({"timing": "NOT MEASURED: this kit has no constraint.sdc; no setup / hold / insertion claim may be made from it",
                                                      "use": "eco_reroute --kit (config.mk + libs + image) and other physical-only steps"}, indent=1) + "\n")
        src["constraint.sdc"] = "ABSENT by --no-sdc (timing not measured)"
    unverified = str(src.get("core_taps_ff.sdc", "")).startswith("ABSENT")
    if unverified:
        (out / "RECORD_NOTE.txt").write_text("FF HOLD UNVERIFIED (core_taps_ff.sdc overlay missing)\nkitless kit of %s: TT setup is judged, FF hold is diagnostic only; "
                                             "never replaces or upgrades a counted record.\n" % unit)
    if recdir is not None and sha[:10] not in recdir.name:
        (out / "BORROWED.json").write_text(json.dumps({
            "borrowed_record": str(recdir / "signoff.json"), "borrowed_from_sha_dir": recdir.name, "unit": unit, "timed_odb_sha256": sha,
            "used_for": "macro library names, insertion binding, clock/IO ports only (never a verdict); the database timed is this unit's own",
            "macro_libs": lib_names(rec)}, indent=1) + "\n")
        src["borrowed"] = str(recdir.name)
    n = record_drc(rec)
    (out / "record.json").write_text(json.dumps({"drc": n, "source": src["record"]}) + "\n")
    base = out / "base"
    base.mkdir(exist_ok=True)
    link_or_copy(odb, base / "6_final.odb")
    sp = Path(spef) if spef else None
    if sp is None:
        for d in [odb.parent] + dd:
            for nm in ("6_final.spef", "6_final.spef.zst"):
                if (d / nm).is_file():
                    sp = d / nm
                    break
            if sp:
                break
    if sp is not None:
        if sp.suffix == ".zst":
            with open(base / "6_final.spef", "wb") as o:
                subprocess.run(["zstd", "-d", "-c", str(sp)], stdout=o, check=True)
        else:
            link_or_copy(sp, base / "6_final.spef")
        src["spef"] = str(sp)
    if spef_manifest and (base / "6_final.spef").is_file():
        spef_binding(unit, sha, base / "6_final.spef", spef_manifest, design, out, [(rec["corners"].get(c) or {}).get("design") for c in ("tt", "ff")])
        src["spef_binding"] = "SPEF.json"
    res = dict(kit=str(out), base=str(base), design=design, sources=src, ff_hold_unverified=unverified, no_sdc=bool(no_sdc),
               timing="NOT MEASURED (no SDC)" if no_sdc else "judged by the closer with the golden SDC")
    (out / "KITLESS.json").write_text(json.dumps(dict(res, unit=unit, schema="opentallas.kitless.v1"), indent=1) + "\n")
    return res


def stack13_cfg_for_layers(layers, flag=None):
    """TOOLFIX-RCX 12-24 (QC-SLW-PROOF 6c64414cf9d0: a kitless kit of a 13-layer database had no stack13 files, sign-off then crashed OpenRCX): the
    kit's stack is the DATABASE's.  layers = its routing layer names -> True (13 layers: stack13 config + rules + setRC, stack13_kit.json from a donor) /
    False (10-layer).  An explicit flag that contradicts the database, a stack14 database and an unknown stack are refused (KitlessError)."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import signoff as SO
    try:
        want = SO.rcx_stack_for_layers(layers)
    except SO.RcxStackMismatch as e:
        raise KitlessError(str(e))
    if want == "stack14":
        raise KitlessError("the database is on the 14-layer stack: kitless builds no stack14 kit (use the stack14 kit of the unit)")
    on = want == "stack13"
    if flag is not None and bool(flag) != on:
        raise KitlessError(f"--{'' if flag else 'no-'}stack13-config contradicts the database ({want} routing layers): refused")
    return on


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--unit", required=True)
    ap.add_argument("--odb", required=True)
    ap.add_argument("--sha", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--export-root", action="append", default=[], help="signed-export root holding <die>/<unit>__ax_<sha10>/signoff.json")
    ap.add_argument("--donor", action="append", default=[], help="directory searched for the golden constraint.sdc and kit context files")
    ap.add_argument("--macro-root", action="append", default=[], help="directory searched for child .lib / .lef files")
    ap.add_argument("--spef")
    ap.add_argument("--allow-missing-overlay", action="store_true", help="no donor / plan overlay: write an empty overlay, FF hold diagnostic only")
    ap.add_argument("--spef-manifest", help="MANIFEST.json of the archive dir the SPEF came from (binds the SPEF sha256 to the odb sha)")
    ap.add_argument("--no-sdc", action="store_true", help="physical-only kit (config.mk, libs, base db) without a golden SDC: timing is NOT MEASURED and the stage-2 sign-off refuses it")
    ap.add_argument("--allow-postroute-sdc", action="store_true", help="no constraint.sdc donor survives: fall back to the exact-sha export dir own post-route SDC (6_final.sdc / 5_1_grt.sdc), marked in POSTROUTE_SDC.json; valid only for a routing-only ECO re-check of this odb, never a from-scratch rebuild")
    ap.add_argument("--stack13-config", dest="s13", action="store_true", default=None, help="write the 13-layer routing/RC environment into config.mk (default: from the database's own routing layers; a flag that contradicts them is refused)")
    ap.add_argument("--no-stack13-config", dest="s13", action="store_false")
    ap.add_argument("--plan", help="plan JSON with the unit's partition_types row (FF clock-tap overlay regeneration)")
    a = ap.parse_args(argv)
    try:
        import tempfile
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import signoff as SO
        with tempfile.TemporaryDirectory(prefix="kitless_layers_") as tmp:
            s13 = stack13_cfg_for_layers(SO.db_routing_layers(Path(a.odb).resolve().parent, Path(a.odb).name, tmp), a.s13)
        print(json.dumps(build_kit(a.unit, a.odb, a.sha, a.out, a.export_root, a.donor, a.macro_root, a.spef, plan=a.plan, allow_missing_overlay=a.allow_missing_overlay, spef_manifest=a.spef_manifest, no_sdc=a.no_sdc, stack13_cfg=s13, postroute_sdc=a.allow_postroute_sdc), indent=1))
    except KitlessError as e:
        print("KITLESS FAILED-INPUT: %s" % e, file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
