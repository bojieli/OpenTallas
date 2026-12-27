#!/usr/bin/env python3
"""route_prehook: keep the router's database before ANY post-detail-route hook edits it (SIGNOFF-INTEG A 12-03).

ORFS writes 5_2_route.odb after POST_DETAIL_ROUTE_TCL, while the DRC count in 5_2_route.json was taken before the hook.  wrap(kit)
points the kit's POST_DETAIL_ROUTE_TCL at one generated wrapper, /work/ot_post_drt_prehook.tcl, which writes the router database as
5_2_route.prehook.odb, prints its sha1 into the route log and then sources the kit's original hook, whatever that hook is.  The
sign-off takes that database as its seed (route_bind.py).  Applied where a kit's config reaches ORFS: gen_phys.py (die-plan kits),
run_abi3_physical.py and hbm_w2_station_hier_physical.py (hier runners), and tools/autopilot/kit_flow_refresh.py before every
autopilot stage job (kits generated earlier, by any generator).  A kit whose route already ran is changed only when it is about to be routed
again (force: a route-stage job, a hier runner).  A build that
reaches route without it (a hand run of an old kit) has no pre-hook database: its sign-off cannot compare with the router's.

Only the value of the existing POST_DETAIL_ROUTE_TCL assignment changes (the original path is written inside the wrapper), so the
kit's stage fingerprint (kit_resume.py) sees a route-stage change and nothing earlier."""
import glob
import json
import os
import re
import sys

NAME = "ot_post_drt_prehook.tcl"
MARK = "# OT_PREHOOK_WRAPPER (SIGNOFF-INTEG A)"
SNIPPET = """# OT_PREHOOK (SIGNOFF-INTEG A): at POST_DETAIL_ROUTE keep the router's database before any hook edits it; the sign-off compares with it
if {![info exists ::ot_prehook_saved] && [info exists ::all_args] && [lsearch -exact $::all_args -output_drc] >= 0} {
  set ::ot_prehook_saved 1
  # S81-LEAF-OVF 12-17: the pad keepouts (pad_keepout.tcl, obstructions with the property OT_PAD_KEEPOUT) are route-time scaffolding the
  # kit removes before 5_2_route.odb is written; take them off before this save too, so seed and final carry the same blockages.
  # Only marked obstructions are destroyed (no wire, via or other obstruction is touched); no marked obstruction -> no-op.
  if {[info commands odb::dbIntProperty_find] ne "" && [catch {
    set ot_pk_n 0
    foreach ot_pk_o [[ord::get_db_block] getObstructions] {
      if {[odb::dbIntProperty_find $ot_pk_o OT_PAD_KEEPOUT] ne "NULL"} { odb::dbObstruction_destroy $ot_pk_o; incr ot_pk_n }
    }
    if {$ot_pk_n} { puts "OT_PREHOOK pad keepouts (OT_PAD_KEEPOUT) removed before the save: $ot_pk_n" }
  } ot_pk_error]} {
    puts "OT_PREHOOK pad keepout removal failed, the save goes on: $ot_pk_error"
  }
  # DRC-FIX 12-27: m1v1_route_rules.tcl raises the M1 / V1 spacing for the router only; a database saved with it gives other supply
  # via arrays later.  Put the PDK's 18 nm back before any save (a kit that loaded the rules at global route carries them here).
  # Only with OT_M1V1_RESTORE=1: route_bind can refuse a database saved at 18 nm (DRT-1231), so the restore is off by default.
  if {[info exists ::env(OT_M1V1_RESTORE)] && $::env(OT_M1V1_RESTORE) eq "1" && [info commands ::ord::get_db_tech] ne "" && [catch {
    set ot_t [ord::get_db_tech]; set ot_d [expr {round(18 * [$ot_t getDbUnitsPerMicron] / 1000.0)}]
    foreach ot_n {M1 V1} {
      set ot_l [$ot_t findLayer $ot_n]; set ot_c 0
      if {[$ot_l getSpacing] > $ot_d} { $ot_l setSpacing $ot_d; incr ot_c }
      foreach ot_r [$ot_l getV54SpacingRules] { if {[$ot_r getSpacing] > $ot_d} { $ot_r setSpacing $ot_d; incr ot_c } }
      if {$ot_c} { puts "OT_PREHOOK $ot_n spacing put back to 18 nm ($ot_c rule(s))" }
    }
  } ot_m1v1_error]} {
    puts "OT_PREHOOK M1/V1 spacing restore failed, the save goes on: $ot_m1v1_error"
  }
  if {[catch {
    write_db $::env(RESULTS_DIR)/5_2_route.prehook.odb
    puts "OT_PREHOOK_ODB sha1 [lindex [exec sha1sum $::env(RESULTS_DIR)/5_2_route.prehook.odb] 0] 5_2_route.prehook.odb"
  } ot_prehook_error]} {
    puts "OT_PREHOOK_FAILED: router database not saved, the route goes on and its sign-off cannot bind to it: $ot_prehook_error"
    catch {file delete $::env(RESULTS_DIR)/5_2_route.prehook.odb}
  }
}
"""
DECL = re.compile(r"^([ \t]*(?:override[ \t]+)?(?:export[ \t]+)?POST_DETAIL_ROUTE_TCL[ \t]*([:+?]?=)[ \t]*)([^\n]*?)[ \t]*$", re.M)


def wrapper_text(original):
    return "%s: the router database is saved, then the kit's own post-route hook runs\n# original: %s\n%ssource %s\n" % (
        MARK, original, SNIPPET, original)


def routed(kit):
    return any(glob.glob(os.path.join(glob.escape(str(kit)), pat, "5_2_route.odb"))
               for pat in ("run/results/*/*/*", "results/*/*/*"))


def _write(path, data):
    tmp = "%s.tmp%d" % (path, os.getpid())
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, path)


def _read(path):
    with open(path, "rb") as f:
        return f.read()


INPUTS = ".kw_inputs.json"                    # kit_resume.INPUTS_FILE: the kit's recorded input list


SOURCES = re.compile(r"^[ \t]*source[ \t]+(?:-\S+[ \t]+)*(\S+)", re.M)


def sources_wrapper(kit, path, read=_read, seen=()):
    """does this hook (a /work or /src path), directly or through what it sources, source the wrapper?"""
    local = {"/work/": "", "/src/": "src/"}
    hit = next((k for k in local if path.startswith(k)), None)
    if hit is None or path in seen or len(seen) > 8:
        return False
    try:
        text = read(os.path.join(str(kit), local[hit] + path[len(hit):])).decode(errors="replace")
    except OSError:
        return False
    for target in SOURCES.findall(text):
        target = target.strip('"{}')
        if os.path.basename(target) == NAME or sources_wrapper(kit, target, read, seen + (path,)):
            return True
    return False


def wrap(kit, config="config.mk", write=_write, force=False, read=_read):
    """-> None (no post-route hook), or dict(status=wrapped|already|routed|unwrappable, original=...).  read / write let a
    caller with a transaction (kit_flow_refresh) see and stage its own pending bytes."""
    cfg = os.path.join(str(kit), config)
    try:
        text = read(cfg).decode()
    except OSError:
        return None
    decls = list(DECL.finditer(text))
    if not decls or not decls[-1].group(3):
        return None
    last = decls[-1]
    value = last.group(3)
    if os.path.basename(value) == NAME or sources_wrapper(kit, value, read):
        return dict(status="already", original=None)         # wrapping a chain that sources the wrapper would never end
    if not force and routed(kit):
        return dict(status="routed", original=value)
    if last.group(2) == "+=" or not re.fullmatch(r"/[A-Za-z0-9_.+/-]+", value):
        return dict(status="unwrappable", original=value)
    write(os.path.join(str(kit), NAME), wrapper_text(value).encode())
    write(cfg, (text[:last.start(3)] + "/work/" + NAME + text[last.end(3):]).encode())
    try:                                     # a recorded input list must name the wrapper, or the original hook looks unnamed
        rec = os.path.join(str(kit), INPUTS)
        d = json.loads(read(rec).decode())
        if NAME not in d["files"]:
            d["files"] = sorted(d["files"] + [NAME])
            write(rec, (json.dumps(d, indent=1) + "\n").encode())
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return dict(status="wrapped", original=value)


def original_of(kit):
    """the hook the kit's wrapper sources, else None"""
    try:
        m = re.search(r"^# original: (\S+)$", _read(os.path.join(str(kit), NAME)).decode(errors="replace"), re.M)
    except OSError:
        return None
    return m.group(1) if m else None


def wrap_new_kit(kit, force=False):
    """wrap a kit being generated.  Never fails the generation: a hook that cannot be wrapped is reported (its sign-off then keeps
    the router's count and says the database was not re-measured)"""
    try:
        return announce(kit, wrap(kit, force=force))
    except Exception as e:  # noqa: BLE001 - protective only
        print("OT_PREHOOK not applied: %s: %s (%s)" % (type(e).__name__, e, kit), flush=True)
        return None


def announce(kit, info):
    if info:
        print("OT_PREHOOK %s: post-route hook %s (%s)" % (info["status"], info["original"] or NAME, kit), flush=True)
    return info


if __name__ == "__main__":
    for k in sys.argv[1:]:
        i = announce(k, wrap(k))
        if i and i["status"] == "unwrappable":
            sys.exit(1)
