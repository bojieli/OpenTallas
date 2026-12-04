"""SIGNOFF-INTEG A 12-03: the sign-off's DRC record must describe the exact database it signs.

The sign-off tests run `signoff.py run` itself with a fake docker: a fake database is a JSON file {def_, lef, tech, drc, ...}; the
fake geometry-digest session runs the real route_digest on it, and the fake check_drc / router sessions write its "drc" / "iter0"
text.  testdata/route_binding holds a window of real OpenROAD write_def / write_lef output (dsfd_node_NNfd) for the geometry rules."""
import datetime
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import time
import types
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
FIX = HERE / "testdata" / "route_binding"
MARK = "violation type: Lef58EolKeepOut\n\tsrcs: net:o[38] net:o[18]\n\tbbox = (32.2380, 0.%d) - (32.2810, 0.4560) on Layer M4\n"
SAME_LINE_END = "violation type: Metal Spacing\n\tsrcs: net:a\n\tbbox = (1.0000, 2.0000) - (1.1000, 2.0000) on Layer M3\n"
CLK_ARTEFACT = "violation type: Metal Spacing\n\tsrcs: net:a net:b\n\tbbox = (0.2800, 0.1350) - (0.9000, 0.2000) on Layer M2\n"
BEFORE, AFTER = "2099-01-01T00:00:00+00:00", "2025-01-01T00:00:00+00:00"     # cutover still to come / already passed
BUNDLES = {}


def bundle(cutover):
    """a copy of the sign-off tools whose one cutover constant is `cutover`"""
    if cutover not in BUNDLES:
        import signoff as S
        d = Path(tempfile.mkdtemp(prefix="rb-bundle-"))
        S.copy_signoff_bundle(d)
        p = d / "route_rule.py"
        text, n = re.subn(r'^CUTOVER_UTC = "[^"]+"', 'CUTOVER_UTC = "%s"' % cutover, p.read_text(), flags=re.M)
        assert n == 1
        p.write_text(text)
        s = d / "signoff.py"
        text, n = re.subn(r'^ROUTE_CUTOVER_FALLBACK = "[^"]+"', 'ROUTE_CUTOVER_FALLBACK = "%s"' % cutover, s.read_text(), flags=re.M)
        assert n == 1
        s.write_text(text)
        BUNDLES[cutover] = d
    return BUNDLES[cutover]

TECH = """LAYER M1
    TYPE ROUTING ;
    WIDTH 0.018 ;
    SPACING 0.018 ;
    PROPERTY LEF58_EOLKEEPOUT "EOLKEEPOUT 0.01825 EXTENSION 0.0 0.0 0.031 ;" ;
END M1
LAYER V1
    TYPE CUT ;
END V1
LAYER M2
    TYPE ROUTING ;
    WIDTH 0.018 ;
    SPACING 0.018 ;
END M2
VIA VIA12 DEFAULT
    LAYER M1 ;
      RECT -0.009 -0.011 0.009 0.011 ;
    LAYER V1 ;
      RECT -0.009 -0.009 0.009 0.009 ;
    LAYER M2 ;
      RECT -0.014 -0.009 0.014 0.009 ;
END VIA12
"""


def macro(name, cls="CORE", pins=("A",), layer="M1", w=0.108, obs=""):
    out = "MACRO %s\n    CLASS %s ;\n    ORIGIN 0 0 ;\n    SIZE %g BY 0.27 ;\n" % (name, cls, w)
    for p, use, y0, y1 in (("VDD", "POWER", 0.261, 0.279), ("VSS", "GROUND", -0.009, 0.009)):
        out += "    PIN %s\n        USE %s ;\n        PORT\n          LAYER %s ;\n            RECT 0 %g %g %g ;\n        END\n    END %s\n" % (
            p, use, layer, y0, w, y1, p)
    if "A" in pins:
        out += ("    PIN A\n        USE SIGNAL ;\n        PORT\n          LAYER M1 ;\n            RECT 0.045 0.07 0.063 0.2 ;\n"
                "        END\n    END A\n")
    if obs:
        out += "    OBS\n      LAYER M1 ;\n        RECT %s ;\n    END\n" % obs
    return out + "END %s\n" % name


LEF = macro("INV_R") + macro("INV_L") + macro("FILL", "CORE SPACER", ())
WIRE_A = ("+ ROUTED M2 ( 54 135 ) VIA12\n  NEW M2 ( 54 135 ) ( 270 * )\n  NEW M2 ( 270 135 ) VIA12")
WIRE_A_REORDERED = ("+ ROUTED M2 ( 270 135 ) VIA12\n  NEW M2 ( 54 135 ) VIA12\n  NEW M2 ( 54 135 ) ( 270 135 )")


def deff(master="INV_R", extra_path="", fillers=0, order=False, nets_extra="", orient="N", filler_at=None, special_extra="",
         wire_a=None, sections="", u1_extra=""):
    comps = ["- u1 %s + PLACED ( 0 0 ) %s ;%s" % (master, orient, u1_extra), "- u2 INV_R + PLACED ( 216 0 ) N ;"]
    spots = filler_at or [(540 + 108 * i, 270, "FS") for i in range(fillers)]
    comps += ["- FILLER_%d FILL + SOURCE DIST + PLACED ( %d %d ) %s ;" % ((i,) + s) for i, s in enumerate(spots)]
    w = wire_a if wire_a is not None else (WIRE_A_REORDERED if order else WIRE_A)
    nets = ["- a ( u1 A ) ( u2 A ) + USE SIGNAL\n  %s %s ;" % (w, extra_path), "- b ( u2 A ) + USE SIGNAL + ROUTED M2 ( 900 100 ) ( 900 200 ) ;"]
    if order:
        comps.reverse()
        nets.reverse()
    special = "- VDD ( * VDD ) + USE POWER + ROUTED M1 18 + SHAPE FOLLOWPIN ( 0 270 ) ( 1080 * ) ;" + special_extra
    return ("VERSION 5.8 ;\nUNITS DISTANCE MICRONS 1000 ;\nDESIGN x ;\nDIEAREA ( 0 0 ) ( 2000 2000 ) ;\n"
            "ROW r0 s 0 0 N DO 20 BY 1 STEP 54 0 ;\nROW r1 s 0 270 FS DO 20 BY 1 STEP 54 0 ;\n%s"
            "COMPONENTS %d ;\n%s\nEND COMPONENTS\nSPECIALNETS %d ;\n%s\nEND SPECIALNETS\nNETS %d ;\n%s\n%s\nEND NETS\nEND DESIGN\n"
            % (sections, len(comps), "\n".join(comps), special.count("- "), special, len(nets), "\n".join(nets), nets_extra))


def odb(path, drc="", ant=0, iter0="", iter0_edit=False, special=(), **kw):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(dict(def_=deff(**kw), lef=LEF, tech=TECH, drc=drc, ant=ant, iter0=iter0, iter0_edit=iter0_edit,
                               special=list(special))))
    return path


FAKE = r'''import json, os, sys
sys.path.insert(0, %(here)r)
a = sys.argv[1:]
mounts, env = {}, {}
for i, x in enumerate(a):
    if x == "--mount":
        m = dict(kv.split("=", 1) for kv in a[i + 1].split(",") if "=" in kv)
        mounts[m["target"]] = m["source"]
    if x == "-e":
        k, v = a[i + 1].split("=", 1)
        env[k] = v
if a and a[0] == "rm":
    sys.exit(0)
script = a[-1]
if not script.startswith("/w/"):
    sys.exit(0)                                   # a timing corner session: nothing to measure here
open(%(calls)r, "a").write(script + " " + a[a.index("--memory") + 1] + " " + a[a.index("--name") + 1] + "\n")
if os.environ.get("FAKE_SLEEP"):
    import time
    time.sleep(float(os.environ["FAKE_SLEEP"]))
if os.environ.get("FAKE_RC"):
    sys.exit(int(os.environ["FAKE_RC"]))
w = mounts["/w"]
def local(p):
    return w + p[2:] if p.startswith("/w/") else mounts[p]
def load(p):
    return json.load(open(local(p)))
if script.endswith("route_digest.py"):
    import route_digest as RD
    s, f = load(env["OT_RD_SEED"]), load(env["OT_RD_FINAL"])
    res = RD.result((s["def_"].split("\n"), s["lef"], s["tech"]), (f["def_"].split("\n"), f["lef"], f["tech"]), env.get("OT_RD_OPENS", "differ"),
                    env.get("OT_RD_METAL") == "1",
                    **(dict(markers=json.load(open(local(env["OT_RD_MARKERS"])))) if "OT_RD_MARKERS" in env else {}))
    json.dump(res, open(local(env["OT_RD_OUT"]), "w"))
    if os.environ.get("FAKE_TOUCH"):
        open(os.environ["FAKE_TOUCH"], "a").write(" ")
elif script.endswith("iter0.tcl"):
    d = load("/in/final.odb")
    open(w + "/iter0.drc.rpt", "w").write(d["iter0"])
    open(w + "/ndr.txt", "w").write("\\n".join(d.get("special") or []))
    print("OT_TOP_LAYER M7")
    if d["iter0_edit"]:
        d["def_"] = d["def_"].replace("( 900 200 )", "( 900 240 )")
    json.dump(d, open(w + "/after.odb", "w"))
    print("OT_ANT_NETS %%d" %% d["ant"])
    print("OT_ITER0_DONE")
else:
    tag = script[3:-4]
    d = load("/in/%%s.odb" %% tag)
    open(w + "/%%s.drc.rpt" %% tag, "w").write(d["drc"])
    if "check_antennas" in open(local(script)).read():
        print("OT_ANT_NETS %%d" %% d["ant"])
    print("OT_CHECK_DRC_DONE")
'''


class Kit:
    """kit/{config.mk,constraint.sdc, run/{results,logs,reports}/asap7/x/base}"""

    def __init__(self, tmp, errors=0, config=""):
        self.kit = tmp / "kit"
        r = self.kit / "run"
        self.base, self.logs, self.reports = (r / x / "asap7/x/base" for x in ("results", "logs", "reports"))
        for d in (self.base, self.logs, self.reports):
            d.mkdir(parents=True)
        (self.kit / "config.mk").write_text("export DESIGN_NAME = x\n" + config)
        (self.kit / "constraint.sdc").write_text("create_clock -name clk -period 833 [get_ports clk]\n")
        (self.logs / "5_2_route.json").write_text(json.dumps({"detailedroute__route__drc_errors": errors,
                                                              "detailedroute__antenna__violating__nets": 0}))
        (self.reports / "5_route_drc.rpt").write_text("")
        self.calls = tmp / "calls.txt"
        self.docker = tmp / "docker.py"
        self.docker.write_text(FAKE % dict(here=str(HERE), calls=str(self.calls)))
        self.n, self.tmp = 0, tmp

    def log(self, p=None, extra="", prehook=None):
        text = "detailed_route -output_drc x\n" + extra
        if prehook:
            text += "OT_PREHOOK_ODB sha1 %s 5_2_route.prehook.odb\n" % hashlib.sha1(prehook.read_bytes()).hexdigest()
        if p:
            text += ("Log                       Ext     Elapsed/s Peak Memory/MB sha1sum result [0:20)\n"
                     "5_2_route                 .odb           83           2642 %s\n" % hashlib.sha1(p.read_bytes()).hexdigest()[:20])
        (self.logs / "5_2_route.log").write_text(text)

    def router(self, extra="", **kw):
        """5_2_route.odb as the router wrote it: its sha1 goes into the route log, as ORFS flow.sh prints it"""
        p = odb(self.base / "5_2_route.odb", **kw)
        self.log(p, extra)
        return p

    def signoff(self, base=None, env=(), cutover=AFTER, tools=None):
        self.n += 1
        out = self.tmp / ("out%d" % self.n)
        e = dict(os.environ, OT_SIGNOFF_PROFILE="minimal", OT_AUTO_EXPORT="0", OT_NOMCAP="0", OT_FLOW_TAG="flow-20261203-a",
                 OT_ROUTE_CACHE="0", OT_RECHECK_MEM_GB="7")
        e.update(env)
        subprocess.run([sys.executable, str(Path(tools or bundle(cutover)) / "signoff.py"), "run", "--base", str(base or self.base), "--kit", str(self.kit),
                        "--out", str(out), "--docker", "%s %s" % (sys.executable, self.docker)], env=e, capture_output=True, text=True, timeout=300)
        rec = json.loads((out / "signoff.json").read_text())
        self.out = out
        return rec, rec["checks"]["drc"]

    def sessions(self):
        return [x.split()[0] for x in self.calls.read_text().splitlines()] if self.calls.exists() else []


def blocked(rec):
    return rec["verdict"] != "SIGNED" and any(r.startswith("drc:") for r in rec["reasons"])


def drc_clear(rec):
    return not any(r.startswith("drc:") for r in rec["reasons"])


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def test_edited_database_with_a_zero_report_is_rechecked_and_the_added_markers_counted(tmp_path):
    k = Kit(tmp_path)
    k.router(drc=SAME_LINE_END)
    odb(k.base / "6_final.odb", drc=SAME_LINE_END + MARK % 1 + MARK % 2 + MARK % 3, ant=2,
        extra_path="NEW M2 ( 270 135 ) RECT ( -23 -9 0 9 )", fillers=2)
    rec, c = k.signoff()
    assert c["verdict"] == "FAIL" and c["count"] == 3 and blocked(rec)
    assert c["binding"] == "RECHECKED added=3" and c["seed"]["sha256"] and c["odb_sha256"] and c["open_nets"] == 0
    assert Path(c["added_markers"]).read_text().count("violation type") == 3
    assert rec["checks"]["antenna"] == dict(verdict="FAIL", count=2, source="check_antennas on the final database")
    assert json.loads((k.logs / "5_2_route.json").read_text())["detailedroute__route__drc_errors"] == 0     # report untouched
    assert k.sessions() == ["/w/route_digest.py", "/w/seed.tcl", "/w/final.tcl"]
    assert all(x.split()[1] == "7g" and x.split()[2].startswith("ot-rb-") for x in k.calls.read_text().splitlines())


def test_a_deleted_wire_adds_no_marker_but_is_an_open(tmp_path):
    k = Kit(tmp_path)
    k.router()
    odb(k.base / "6_final.odb", wire_a="+ ROUTED M2 ( 54 135 ) VIA12\n  NEW M2 ( 54 135 ) ( 150 * )\n  NEW M2 ( 270 135 ) VIA12")
    rec, c = k.signoff()
    assert c["verdict"] == "FAIL" and c["count"] == 1 and c["open_nets"] == 1 and c["added"] == 0 and blocked(rec)


def test_byte_identical_database_passes_without_a_session(tmp_path):
    k = Kit(tmp_path)
    p = k.router()
    (k.base / "6_final.odb").write_bytes(p.read_bytes())
    rec, c = k.signoff()
    assert (c["verdict"], c["count"], c["binding"]) == ("PASS", 0, "BOUND-IDENTICAL") and drc_clear(rec) and not k.sessions()


def test_geometry_equal_database_with_fillers_passes_unchanged(tmp_path):
    k = Kit(tmp_path)
    k.router(drc=SAME_LINE_END)
    odb(k.base / "6_final.odb", fillers=3, order=True, drc=MARK % 1)
    rec, c = k.signoff()
    assert (c["verdict"], c["count"], c["binding"]) == ("PASS", 0, "BOUND-GEOMETRY") and drc_clear(rec)
    assert c["digest"]["added_fillers"] == 3 and c["digest"]["seed_digest"] == c["digest"]["final_digest"]
    assert rec["checks"]["antenna"]["source"] == "5_2_route.json" and k.sessions() == ["/w/route_digest.py"]


def test_master_only_change_triggers_the_recheck(tmp_path):
    k = Kit(tmp_path)
    k.router()
    odb(k.base / "6_final.odb", master="INV_L")
    rec, c = k.signoff()
    assert c["binding"] == "RECHECKED added=0" and c["verdict"] == "PASS" and drc_clear(rec)
    assert "/w/final.tcl" in k.sessions()


def test_no_checkpoint_outside_the_legacy_set_is_not_run_and_blocks(tmp_path):
    k = Kit(tmp_path)
    odb(k.base / "6_final.odb")
    rec, c = k.signoff()
    assert c["verdict"] == "NOT RUN" and c["count"] is None and c["binding"] == "UNBOUND" and blocked(rec)
    assert "not bound to the final database (no route checkpoint, no binding receipt; not in the legacy set)" in c["reason"]
    assert rec["route"]["drc"] is None


def test_replaced_router_checkpoint_is_not_a_seed(tmp_path):
    k = Kit(tmp_path)
    k.router()
    p = odb(k.base / "5_2_route.odb", extra_path="NEW M2 ( 270 135 ) RECT ( -23 -9 0 9 )")      # edited in place, report kept
    (k.base / "6_final.odb").write_bytes(p.read_bytes())
    old = os.path.getmtime(k.logs / "5_2_route.log")
    os.utime(k.logs / "5_2_route.log", (2e9, 2e9))                                              # routed after the cutover
    rec, c = k.signoff()
    assert c["verdict"] == "NOT RUN" and blocked(rec) and "not an anchored router output" in c["reason"] and old


def test_the_router_original_kept_beside_the_edit_is_found(tmp_path):
    k = Kit(tmp_path)
    p = k.router()
    p.rename(k.base / "5_2_route.odb.orig")
    e = odb(k.base / "5_2_route.odb", extra_path="NEW M2 ( 270 135 ) RECT ( -23 -9 0 9 )", drc=MARK % 1)
    (k.base / "6_final.odb").write_bytes(e.read_bytes())
    rec, c = k.signoff()
    assert c["binding"] == "RECHECKED added=1" and c["verdict"] == "FAIL" and c["seed"]["path"].endswith("5_2_route.odb.orig")


# ---- post-route hooks (S1-2) ----------------------------------------------------------------------------------------
def hooked(tmp_path, body, prehook):
    k = Kit(tmp_path, config="export POST_DETAIL_ROUTE_TCL = /work/hook.tcl\n")
    (k.kit / "hook.tcl").write_text(body)
    p = odb(k.base / "5_2_route.odb", drc=MARK % 1)                     # written AFTER the hook edited it
    f = odb(k.base / "6_final.odb", drc=MARK % 1)
    pre = odb(k.base / "5_2_route.prehook.odb", extra_path="NEW M2 ( 270 135 ) RECT ( -1 -9 0 9 )") if prehook else None
    k.log(p, "source /work/hook.tcl\n", pre)
    os.utime(k.logs / "5_2_route.log", (2e9, 2e9))
    return k, p, f


def test_an_editing_post_route_hook_without_a_pre_hook_database_is_not_a_seed(tmp_path):
    k, _, _ = hooked(tmp_path, "set w [odb::dbWire_create $net]\n", False)
    rec, c = k.signoff()
    assert c["verdict"] == "NOT RUN" and "post-route hook hook.tcl may have edited" in c["reason"] and blocked(rec)


def test_the_pre_hook_database_is_the_seed_and_the_hook_edit_is_checked(tmp_path):
    k, _, _ = hooked(tmp_path, "set w [odb::dbWire_create $net]\n", True)
    rec, c = k.signoff()
    assert c["seed"]["path"].endswith("5_2_route.prehook.odb") and c["binding"] == "RECHECKED added=1" and c["verdict"] == "FAIL"


def test_audit_only_hooks_keep_the_log_anchor(tmp_path):
    import route_bind as RB
    import route_rule as R
    (tmp_path / "w.tcl").write_text("# wrapper\nsource /work/a.tcl\n")
    (tmp_path / "a.tcl").write_bytes((HERE / "core_clock_overpass_audit.tcl").read_bytes())
    assert RB.audit_hook("/work/w.tcl", tmp_path) and RB.audit_hook("/work/a.tcl", tmp_path)
    (tmp_path / "e.tcl").write_text("source /work/a.tcl\ncheck_placement\n")
    assert not RB.audit_hook("/work/e.tcl", tmp_path) and not RB.audit_hook("/src/none.tcl", tmp_path)
    for digest, rel in R.AUDIT_HOOKS.items():
        f = HERE.parent.parent / rel
        if f.is_file():
            assert R.sha256_file(f) == digest, rel


def test_wrap_points_any_post_route_hook_behind_the_router_database_save(tmp_path):
    import route_prehook as RP
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\nexport POST_DETAIL_ROUTE_TCL = /src/physical/x/post_drt_pinko.tcl\n")
    (tmp_path / ".kw_inputs.json").write_text(json.dumps(dict(files=["config.mk"])))
    got = RP.wrap(tmp_path)
    assert got == dict(status="wrapped", original="/src/physical/x/post_drt_pinko.tcl")
    assert "export POST_DETAIL_ROUTE_TCL = /work/ot_post_drt_prehook.tcl" in (tmp_path / "config.mk").read_text()
    w = (tmp_path / RP.NAME).read_text()
    assert w.index("OT_PREHOOK_ODB sha1") < w.index("source /src/physical/x/post_drt_pinko.tcl")
    assert RP.NAME in json.loads((tmp_path / ".kw_inputs.json").read_text())["files"]
    before = (tmp_path / "config.mk").read_text()
    assert RP.wrap(tmp_path)["status"] == "already" and (tmp_path / "config.mk").read_text() == before


def test_wrap_leaves_routed_kits_hookless_kits_and_unreadable_values(tmp_path):
    import route_prehook as RP
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    assert RP.wrap(tmp_path) is None
    (tmp_path / "config.mk").write_text("export POST_DETAIL_ROUTE_TCL = $(HOOKS)/a.tcl\n")
    assert RP.wrap(tmp_path)["status"] == "unwrappable" and not (tmp_path / RP.NAME).exists()
    (tmp_path / "config.mk").write_text("export POST_DETAIL_ROUTE_TCL = /work/a.tcl\n")
    d = tmp_path / "run/results/asap7/x/base"
    d.mkdir(parents=True)
    (d / "5_2_route.odb").write_text("x")
    assert RP.wrap(tmp_path)["status"] == "routed" and "/work/a.tcl" in (tmp_path / "config.mk").read_text()


def test_flow_refresh_wraps_an_earlier_generated_kit_and_resume_sees_only_a_route_change(tmp_path):
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import kit_flow_refresh as KFR
    import kit_resume as KR
    cfg = "export DESIGN_NAME = x\nexport PRE_CTS_TCL = /work/pre_cts_hook.tcl\nexport POST_DETAIL_ROUTE_TCL = /work/post_drt_pinko.tcl\n"
    (tmp_path / "config.mk").write_text(cfg)
    for n in ("pre_cts_hook.tcl", "post_drt_pinko.tcl"):
        (tmp_path / n).write_text("puts %s\n" % n)
    rec = dict(replaced=[])
    assert KFR.patch_post_drt(str(tmp_path), str(HERE.parent.parent), rec) and rec["replaced"][0]["new"] == "ot_post_drt_prehook.tcl"
    names = ["config.mk", "pre_cts_hook.tcl", "post_drt_pinko.tcl", "ot_post_drt_prehook.tcl"]
    texts = {n: (tmp_path / n).read_text() for n in names}
    stages = KR.classify(texts, names, KR.parse_config(texts["config.mk"]))
    stages = stages[0] if isinstance(stages, tuple) else stages
    assert stages["ot_post_drt_prehook.tcl"] == "route" and stages["post_drt_pinko.tcl"] == "route" and stages["pre_cts_hook.tcl"] == "cts"
    old, new = KR.parse_config(cfg), KR.parse_config(texts["config.mk"])
    assert [k for k in set(old) | set(new) if old.get(k) != new.get(k)] == ["POST_DETAIL_ROUTE_TCL"]


def test_every_place_where_a_hook_reaches_orfs_wraps_it():
    for f, needle in (("gen_phys.py", "route_prehook.wrap_new_kit(k)"), ("../run_abi3_physical.py", "wrap_post_route_hook(case)"),
                      ("../hbm_w2_station_hier_physical.py", "route_prehook.wrap_new_kit(work, force=True)"),
                      ("../autopilot/kit_flow_refresh.py", "patch_post_drt(kit, os.path.realpath(rt), rec, dry, dict(src or {}), stage)")):
        assert needle in (HERE / f).read_text(), f


# ---- receipts (S1-6, S1-7) ------------------------------------------------------------------------------------------
def test_receipt_for_these_bytes_binds_only_while_its_evidence_verifies(tmp_path):
    import route_bind as RB
    k = Kit(tmp_path)
    p = odb(k.base / "6_final.odb")
    (tmp_path / "r.rpt").write_text("")
    (tmp_path / "r.log").write_text("routed\n")
    RB.router_receipt(p, tmp_path / "r.rpt", "t", tmp_path / "r.log", antenna=0)
    rec, c = k.signoff()
    assert (c["verdict"], c["binding"]) == ("PASS", "BOUND-RECEIPT") and drc_clear(rec)
    rpt = next(k.base.glob("route_binding.*.drc.rpt"))
    rpt.write_text(MARK % 1)                                               # the report no longer is the one named
    (tmp_path / "out1" / "signoff.json").unlink()
    rec, c = k.signoff()
    assert c["verdict"] == "NOT RUN" and blocked(rec)


def test_a_receipt_without_evidence_or_for_other_bytes_is_not_run(tmp_path):
    k = Kit(tmp_path)
    p = odb(k.base / "6_final.odb")
    (k.base / "route_binding.json").write_text(json.dumps(dict(schema="opentallas.route_binding.v1", entries=[
        dict(kind="router", odb_sha256=sha(p), drc=0, tool="t"), dict(kind="signoff", state="RECHECKED", odb_sha256="0" * 64, drc=0)])))
    rec, c = k.signoff()
    assert c["verdict"] == "NOT RUN" and blocked(rec)


def test_router_receipt_refuses_a_count_its_report_does_not_hold(tmp_path):
    import route_bind as RB
    p = odb(tmp_path / "x.odb")
    (tmp_path / "r.rpt").write_text(MARK % 1)
    (tmp_path / "r.log").write_text("x")
    with pytest.raises(ValueError):
        RB.router_receipt(p, tmp_path / "r.rpt", "t", tmp_path / "r.log", drc=0)


def test_an_unreadable_receipt_file_is_not_overwritten(tmp_path):
    import route_bind as RB
    (tmp_path / "route_binding.json").write_text("{broken")
    with pytest.raises(ValueError):
        RB.add_receipt(tmp_path, dict(kind="router", odb_sha256="a" * 64, drc=0))
    assert (tmp_path / "route_binding.json").read_text() == "{broken"


def test_resign_after_the_checkpoint_is_gone_uses_the_previous_record_of_the_same_bytes(tmp_path):
    k = Kit(tmp_path)
    p = k.router()
    f = odb(k.base / "6_final.odb", fillers=1)
    k.signoff()
    first = k.kit / "signoff"
    first.mkdir()
    for x in k.out.glob("*"):
        if x.is_file():
            (first / x.name).write_bytes(x.read_bytes())
    p.unlink()
    for x in k.base.glob("route_binding*"):
        x.unlink()                                                         # the record (and its evidence) alone is enough
    rec, c = k.signoff()
    assert (c["verdict"], c["binding"]) == ("PASS", "BOUND-RECEIPT") and drc_clear(rec)
    odb(f, fillers=1, master="INV_L")                                      # other bytes: the old record no longer counts
    for x in k.base.glob("route_binding*"):
        x.unlink()
    os.utime(k.logs / "5_2_route.log", (2e9, 2e9))
    rec, c = k.signoff()
    assert c["verdict"] == "NOT RUN" and blocked(rec)


def test_a_record_copy_is_never_written_beside_its_database(tmp_path):
    import route_bind as RB
    assert RB.receipt_dir(tmp_path) is None
    k = Kit(tmp_path)
    k.log()
    assert RB.receipt_dir(k.base) == k.base.resolve()
    d = tmp_path / "signed-export-1114/kit/run/results/asap7/x/base"
    d.mkdir(parents=True)
    (tmp_path / "signed-export-1114/kit/run/logs/asap7/x/base").mkdir(parents=True)
    (tmp_path / "signed-export-1114/kit/run/logs/asap7/x/base/5_2_route.log").write_text("x")
    assert RB.receipt_dir(d) is None


def test_post_edit_receipt_needs_the_seeds_own_run_and_a_recorded_count(tmp_path, capsys):
    import post_edit_drc as P
    k = Kit(tmp_path)
    seed = k.router()
    edited = odb(tmp_path / "e" / "5_2_route.odb", extra_path="NEW M2 ( 270 135 ) RECT ( -23 -9 0 9 )")
    run = k.kit / "run"
    (k.logs / "5_2_route.json").write_text("{}")
    assert P.receipt(str(seed), str(edited), run, 0) is None and "no DRC count" in capsys.readouterr().out
    (k.logs / "5_2_route.json").write_text(json.dumps({"detailedroute__route__drc_errors": 0}))
    other = Kit(tmp_path / "o")
    other.log()
    assert P.receipt(str(seed), str(edited), other.kit / "run", 0) is None and "not this seed's run" in capsys.readouterr().out
    assert P.receipt(str(seed), str(edited), run, 0).name == "route_binding.json"


def test_keep_routed_carries_the_anchored_checkpoint_or_says_it_cannot(tmp_path):
    import route_bind as RB
    k = Kit(tmp_path)
    p = k.router()
    dst = tmp_path / "iter/run/results/asap7/x/base"
    dst.mkdir(parents=True)
    got = RB.keep_routed(k.base, dst, k.kit)
    assert got.read_bytes() == p.read_bytes()
    odb(p, master="INV_L")                                                  # source checkpoint no longer the router's
    assert RB.keep_routed(k.base, tmp_path, k.kit) is None
    m4 = (HERE / "m4_tip_repair.py").read_text()
    assert re.search(r"if RB\.keep_routed\(B, B, K\) is None:.*\n\s+raise SystemExit", m4)
    assert m4.index("RB.keep_routed") < m4.index('(B / "5_2_route.odb").unlink()')


def test_eco2_refresh_writes_a_router_receipt_with_its_report_and_log(tmp_path):
    sys.path.insert(0, str(HERE / "eco2"))
    import eco2
    import route_bind as RB
    b = tmp_path / "run/results/asap7/x/base"
    b.mkdir(parents=True)
    odb(b / "5_2_route.odb")
    (b / "eco2_result.json").write_text(json.dumps(dict(routed=True, drvs=0, antenna_nets=0)))
    (b / "eco2_drc.rpt").write_text("")
    (tmp_path / "eco2.log").write_text("OT_ECO2 DRT violations 0\n")
    eco2.refresh_route_record(tmp_path)
    e = RB.receipts(b)[0]
    assert e["kind"] == "router" and RB.verified_entry(b, e) and e["antenna"] == 0
    for tool in ("capskew_eco_run.py", "hold_eco_internal_run.py"):
        assert re.search(r'RB\.router_receipt\(b2 / "6_final\.odb".*\n?.*route\.log', (HERE / tool).read_text()), tool


# ---- failures (S1-10, S3) -------------------------------------------------------------------------------------------
def test_a_database_that_changes_during_the_signoff_is_not_bound(tmp_path):
    k = Kit(tmp_path)
    k.router()
    f = odb(k.base / "6_final.odb", fillers=1)
    rec, c = k.signoff(env=dict(FAKE_TOUCH=str(f)))
    assert c["verdict"] == "NOT RUN" and "changed during the sign-off" in c["reason"]


def test_out_of_memory_is_reported_as_such(tmp_path):
    k = Kit(tmp_path)
    k.router()
    odb(k.base / "6_final.odb", fillers=1)
    rec, c = k.signoff(env=dict(FAKE_RC="137"))
    assert c["verdict"] == "NOT RUN" and "re-check needs 14 GB: re-check OOM at 7 GB" in c["reason"] and blocked(rec)
    assert rec["recheck_need_gb"] == 14


def test_a_session_that_cannot_fit_is_not_started_and_says_what_it_needs(tmp_path):
    k = Kit(tmp_path)
    k.router()
    odb(k.base / "6_final.odb", fillers=1)
    rec, c = k.signoff(env=dict(OT_RECHECK_MEM_GB="1"))
    assert c["verdict"] == "NOT RUN" and "re-check needs 2 GB" in c["reason"] and rec["recheck_need_gb"] == 2 and not k.sessions()


def test_need_table_grows_with_the_database():
    import route_bind as RB
    assert RB.need_gb("digest", 4_500_000) == 2 and RB.need_gb("check_drc", 214_000_000) == 28
    assert RB.need_gb("iter0", 957_000_000) == 64 and RB.need_gb("check_drc", 3_600_000_000) > 64


def test_signoff_chain_asks_for_the_size_and_then_runs_the_signoff_alone(tmp_path):
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import signoff_chain as SC
    base = tmp_path / "run/results/asap7/x/base"
    base.mkdir(parents=True)
    (base / "6_final.odb").write_text("x")
    (tmp_path / "flow_tag").write_text("flow-20261203-a\n")
    assert SC.recheck_need(dict(recheck_need_gb=64)) == 64 and SC.recheck_need({}) == 0
    (tmp_path / SC.RECHECK_FILE).write_text(json.dumps(dict(need_gb=64, base=str(base))))
    assert SC.recheck_command(tmp_path, 32) is None
    cmd = SC.recheck_command(tmp_path, 64)
    assert "run" in cmd and str(base) in cmd and cmd[-1] == "flow-20261203-a" and not (tmp_path / SC.RECHECK_FILE).exists()


def recheck_need_of():
    src = (HERE.parent / "autopilot" / "autopilot.py").read_text()
    ns = dict(re=re)
    exec(src[src.index("MAX_RECHECK_RESUBMITS = 2"):src.index("def is_earlyoom_kill(")], ns)
    return ns["recheck_need_of"]


def test_autopilot_and_auto_resign_read_the_size_asked_for():
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import auto_resign as AR
    need = recheck_need_of()
    assert need(dict(verdict="RECHECK_MEM", need_gb=64, started=100), None, 100) == 64
    assert need({}, dict(recheck_need_gb=32), 0) == 32 and need({}, dict(reasons=["drc: FAIL 3"]), 0) == 0
    assert AR.recheck_need(dict(signoff=dict(recheck_need_gb=64))) == 64
    # reason text asks for nothing: only the record field does, and signoff.py writes it only when the binding is enforced
    text = ["drc: FAIL 3 (route DRC record not bound to the final database (re-check needs 64 GB: x))"]
    assert need({}, dict(reasons=text), 0) == 0 and AR.recheck_need(dict(signoff=dict(reasons=text))) == 0
    for tool, field in (("autopilot.py", '"recheck_need_gb": d.get("recheck_need_gb")'), ("auto_resign.py", 'recheck_need_gb=so.get("recheck_need_gb")')):
        assert field in (HERE.parent / "autopilot" / tool).read_text(), tool
    assert "re-check needs --mem" in (HERE.parent / "autopilot" / "auto_resign.py").read_text()
    assert 'KW_CHAIN_RETRY attempt {attempt + 1}: sign-off route re-check needs' in (HERE.parent / "autopilot" / "kit_wave.py").read_text()


def test_a_failed_recheck_is_not_run(tmp_path):
    k = Kit(tmp_path)
    k.router()
    (k.base / "6_final.odb").write_text("not a database")
    rec, c = k.signoff()
    assert c["verdict"] == "NOT RUN" and "re-check failed" in c["reason"] and blocked(rec)


def test_a_reported_violation_still_fails_when_unbound(tmp_path):
    k = Kit(tmp_path, errors=4)
    odb(k.base / "6_final.odb")
    rec, c = k.signoff()
    assert (c["verdict"], c["count"]) == ("FAIL", 4) and blocked(rec)


def test_records_written_before_the_binding_evaluate_as_before():
    import signoff as S
    assert S.drc_check(dict(drc=0, drc_source="5_2_route.json")) == ("PASS", dict(count=0, source="5_2_route.json"))


# ---- the legacy state (S2) ------------------------------------------------------------------------------------------
def legacy(tmp_path, when=1.7e9, **kw):
    k = Kit(tmp_path)
    kw.setdefault("special", ("a",))
    f = odb(k.base / "6_final.odb", **kw)
    k.log()
    for n in ("5_2_route.log", "5_2_route.json"):
        os.utime(k.logs / n, (when, when))
    return k, f


def test_legacy_database_passes_on_a_clean_router_iteration_that_changes_nothing(tmp_path):
    k, f = legacy(tmp_path, iter0=CLK_ARTEFACT)
    rec, c = k.signoff()
    assert (c["verdict"], c["count"], c["binding"]) == ("PASS", 0, "RECHECKED-ROUTER-ITER0") and drc_clear(rec)
    assert c["legacy"]["markers_exempt"] == 1 and c["legacy"]["exempt_nets"] == ["a", "b"] and c["legacy"]["image"]
    assert c["legacy"]["top_layer"] == "M7" and rec["checks"]["antenna"]["verdict"] == "PASS"
    assert not list(k.base.glob("route_binding*"))                          # never a receipt
    shutil.copytree(k.out, k.kit / "signoff_1")
    n = len(k.sessions())
    rec, c = k.signoff()
    assert c["binding"] == "RECHECKED-ROUTER-ITER0" and c["verdict"] == "PASS"   # never a receipt, but the same bytes are not re-run
    assert len(k.sessions()) == n and c["legacy"]["reused_from"].endswith("signoff_1/signoff.json")


def test_legacy_markers_fail_and_a_silent_repair_is_not_run(tmp_path):
    k, f = legacy(tmp_path, iter0=MARK % 1 + MARK % 2 + MARK % 3, iter0_edit=True)
    rec, c = k.signoff()
    assert (c["verdict"], c["count"]) == ("FAIL", 3)
    k, f = legacy(tmp_path / "b", iter0_edit=True)
    rec, c = k.signoff()
    assert c["verdict"] == "NOT RUN" and "changed the geometry" in c["reason"]


def test_a_build_routed_after_the_cutover_never_gets_the_legacy_state(tmp_path):
    import route_rule as R
    k, f = legacy(tmp_path, when=2e9)
    rec, c = k.signoff()
    assert c["verdict"] == "NOT RUN" and not k.sessions()
    listed = next(iter(R.legacy_index()))
    assert R.eligible(listed, None) and R.eligible(listed, 2e9) is None and R.eligible("0" * 64, None) is None


def record(state, s, when="2027-01-01T00:00:00+00:00", verdict="PASS", **legacy_):
    b = dict(schema="opentallas.route_binding.v1", state=state, odb_sha256=s, legacy=legacy_ or None)
    return dict(generated=when, route=dict(binding=b), checks=dict(drc=dict(verdict=verdict)))


def test_export_and_count_predicate():
    import route_rule as R
    s, listed = "a" * 64, next(iter(R.legacy_index()))
    assert R.refusal(record("BOUND-GEOMETRY", s), s) == "" and "no route binding" in R.refusal(dict(route={}), s)
    assert "another database" in R.refusal(record("BOUND-GEOMETRY", s), "b" * 64)
    assert R.refusal(record("UNBOUND", s), s) and R.refusal(record("RECHECKED", s, verdict="FAIL"), s)
    assert R.refusal(record("RECHECKED-ROUTER-ITER0", s), s)
    assert R.refusal(record("RECHECKED-ROUTER-ITER0", listed), listed) == ""
    assert R.refusal(record("RECHECKED-ROUTER-ITER0", s, route_log_utc="2026-11-01T00:00:00+00:00"), s) == ""
    assert R.refusal(record("RECHECKED-ROUTER-ITER0", listed, route_log_utc="2027-01-01T00:00:00+00:00"), listed)
    # one predicate, both sides of the cutover (auto_export and count_hourly): earlier records need no binding
    assert R.CUTOVER_UTC == "2026-12-07T00:00:00+00:00"
    assert R.gate(dict(generated="2026-12-06T15:59:00-08:00", route={}), s) == ""              # 23:59 UTC the day before
    assert "no route binding" in R.gate(dict(generated="2026-12-06T16:00:00-08:00", route={}), s)
    for bad in (dict(route={}), dict(generated="yesterday"), dict(generated="2026-12-01T00:00:00"), {}, None):
        assert R.gate(bad, s), bad
    assert R.gate(record("BOUND-GEOMETRY", s), s) == ""
    assert R.gate(dict(generated="2027-01-01T00:00:00Z", schema="opentallas.hard_ip_view.v1"), s) == ""
    for tool, needle in (("auto_export.py", "RR.gate("), ("count_hourly.py", "route_rule.gate(")):
        assert needle in (HERE.parent / "autopilot" / tool).read_text(), tool


def test_export_unit_carries_binding_files_and_the_drain_asks_the_predicate(tmp_path):
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import auto_export as AE
    src = (HERE.parent / "autopilot" / "auto_export.py").read_text()
    assert "RR.gate(u.get('route_record') or {}, osha)" in src
    kit = tmp_path / "claude/k"
    base = kit / "run/results/asap7/x/base"
    base.mkdir(parents=True)
    (kit / "signoff").mkdir()
    (base / "6_final.odb").write_bytes(b"0" * (2 << 20))
    for f in (base / "route_binding.json", base / "route_binding.ab.drc.rpt", kit / "signoff/route_binding.cd.router.log"):
        f.write_text("{}")
    b = dict(schema="opentallas.route_binding.v1", state="BOUND-GEOMETRY", odb_sha256="a" * 64)
    so = kit / "signoff/signoff.json"
    so.write_text(json.dumps(dict(profile="minimal", verdict="SIGNED", name="x", host=os.uname().nodename,
                                  inputs=dict(odb=str(base / "6_final.odb"), base=str(base), kit=str(kit)), route=dict(drc=0, binding=b),
                                  checks=dict(drc=dict(verdict="PASS", count=0), setup_tt=dict(wns_ps=1), hold_ff=dict(wns_ps=1)))))
    out = subprocess.run([sys.executable, "-I", "-", "counted", json.dumps(dict(paths=[str(so)]))], input=AE.PROBE, text=True,
                         capture_output=True, check=True).stdout
    u = json.loads(out.splitlines()[-1])
    names = {f for _, f in u["files"]}
    assert {"route_binding.json", "route_binding.ab.drc.rpt", "route_binding.cd.router.log"} <= names
    assert u["route_record"]["route"]["binding"]["state"] == "BOUND-GEOMETRY"


# ---- the digest itself ----------------------------------------------------------------------------------------------
def result(a, b, lef=LEF, tech=TECH, **kw):
    import route_digest as RD
    return RD.result((a.split("\n"), lef, tech), (b.split("\n"), lef, tech), **kw)


def test_digest_ignores_object_and_path_order():
    r = result(deff(), deff(order=True))
    assert r["equal"] and r["seed_digest"] == r["final_digest"]


PINS = "PINS 1 ;\n- p + NET b + DIRECTION INPUT + USE SIGNAL + LAYER M2 ( 0 0 ) ( 10 10 ) + PLACED ( 5 5 ) N ;\nEND PINS\n"


@pytest.mark.parametrize("change,category", [
    (dict(master="INV_L"), "instances"), (dict(orient="FS"), "instances"),
    (dict(extra_path="NEW M2 ( 270 135 ) RECT ( -23 -9 0 9 )"), "nets"), (dict(extra_path="NEW M2 ( 270 135 ) VIA12"), "nets"),
    (dict(nets_extra="- c ( u1 A ) + USE SIGNAL ;"), "nets"), (dict(extra_path="+ NONDEFAULTRULE wide"), "nets"),
    (dict(special_extra="- VSS ( * VSS ) + USE GROUND + ROUTED M1 18 ( 0 0 ) ( 100 * ) ;"), "specialnets"),
    (dict(sections=PINS), "pins"), (dict(sections="BLOCKAGES 1 ;\n- LAYER M2 RECT ( 0 0 ) ( 10 10 ) ;\nEND BLOCKAGES\n"), "blockages"),
    (dict(sections="FILLS 1 ;\n- LAYER M2 RECT ( 0 0 ) ( 10 10 ) ;\nEND FILLS\n"), "fills"),
    (dict(sections="NONDEFAULTRULES 1 ;\n- wide + LAYER M2 WIDTH 36 ;\nEND NONDEFAULTRULES\n"), "nondefaultrules")])
def test_digest_sees_every_geometry_or_master_change(change, category):
    r = result(deff(), deff(**change))
    assert not r["equal"] and category in r["difference"]


def test_digest_sees_a_master_body_change():
    import route_digest as RD
    r = RD.result((deff().split("\n"), LEF, TECH), (deff().split("\n"), LEF.replace("RECT 0.045 0.07", "RECT 0.045 0.08"), TECH))
    assert not r["equal"] and list(r["difference"]) == ["masters"]


@pytest.mark.parametrize("spot,why", [
    ((0, 0, "N"), "overlaps instance u1"), ((540, 370, "FS"), "off the row"), ((540, 270, "N"), "off the row")])
def test_filler_must_stand_on_a_free_row_site(spot, why):
    r = result(deff(), deff(filler_at=[spot]))
    assert not r["equal"] and r["added_fillers"] == 0 and why in " ".join(r["rejected_why"]), r["rejected_why"]


@pytest.mark.parametrize("change", [
    dict(special_extra="- sclk ( u1 A ) + USE CLOCK + ROUTED M1 18 + SHAPE STRIPE ( 540 270 ) ( 700 * ) ;"),     # signal special wire
    dict(special_extra="- VSS ( * VSS ) + USE GROUND + ROUTED M1 18 + SHAPE STRIPE ( 540 295 ) ( 700 * ) ;"),    # opposite supply, 4 nm off
    dict(extra_path="NEW M1 ( 545 297 ) ( 600 297 )"),                                                         # signal wire inside spacing
    dict(extra_path="NEW M1 ( 668 270 ) ( 700 270 )"),                                                         # inside the end-of-line room
    dict(sections="PINS 1 ;\n- p + NET b + USE SIGNAL + LAYER M1 ( 0 0 ) ( 10 10 ) + PLACED ( 560 285 ) N ;\nEND PINS\n")])
def test_filler_rail_keeps_clear_of_foreign_lowest_layer_metal(change):
    r = result(deff(**change), deff(fillers=1, **change))
    assert not r["equal"] and r["added_fillers"] == 0 and r["rejected"] == 1, r


def test_filler_with_room_is_benign():
    change = dict(extra_path="NEW M1 ( 545 340 ) ( 600 340 )")
    r = result(deff(**change), deff(fillers=1, **change))
    assert r["equal"] and r["added_fillers"] == 1 and r["halo"] == dict(layer="M1", spacing=18, eol=31)


def test_digest_never_drops_a_removed_instance_or_a_filler_with_high_metal():
    assert not result(deff(fillers=1), deff())["equal"]
    r = result(deff(), deff(fillers=1), lef=macro("INV_R") + macro("FILL", "CORE SPACER", (), layer="M2"))
    assert not r["equal"] and r["added_fillers"] == 0


def test_metal_that_write_def_does_not_serialise_is_never_passed():
    """measured 12-03: a dbSWire on a net not flagged special is in neither write_def output nor check_drc"""
    import route_bind as RB
    import route_digest as RD
    a = RD.Side(lambda: iter(deff().split("\n")), LEF, TECH)
    b = RD.Side(lambda: iter(deff().split("\n")), LEF, TECH, unserialised=["a M2 0 0 900 18"])
    r = RD.sides_result(RD.seed_half(a), b, a)
    assert not r["equal"] and r["unserialised"]["n"] == 1 and "neither the router" in RB.hidden_metal(r)
    assert RB.hidden_metal(RD.sides_result(RD.seed_half(a), a, a)) == ""


# ---- real OpenROAD output -------------------------------------------------------------------------------------------
def real(final=None, seed=None):
    import route_digest as RD
    lef, tech = (FIX / "cells.lef").read_text(), (FIX / "tech.lef").read_text()
    return RD.result(((seed or (FIX / "seed.def").read_text()).split("\n"), lef, tech),
                     ((final or (FIX / "final.def").read_text()).split("\n"), lef, tech), "always")


def test_real_def_clean_fillers_are_benign_and_every_net_is_connected():
    r = real()
    assert r["equal"] and r["added_fillers"] == 72 and r["rejected"] == 0
    assert r["opens"] == dict(checked=8, open=0, unresolved=0, first=[])


def test_real_def_the_three_filler_loopholes():
    final = (FIX / "final.def").read_text()
    line = re.search(r"- (FILLER_0_100) (\S+) \+ SOURCE DIST \+ PLACED \( (\d+) (\d+) \) (\S+) ;", final)
    cell = re.search(r"- (?!FILLER)\S+ (?!TAPCELL|FILLER|DECAP)\S+ (?:\+ SOURCE \S+ )?\+ PLACED \( (\d+) (\d+) \) (\S+) ;", final)
    move = lambda x, y, o: final.replace(line.group(0), "- FILLER_0_100 %s + SOURCE DIST + PLACED ( %s %s ) %s ;" % (line.group(2), x, y, o))
    on_cell = real(move(*cell.groups()))
    off_row = real(move(line.group(3), int(line.group(4)) + 100, line.group(5)))
    wire = final.replace("END SPECIALNETS", "    - sclk ( PIN sclk ) + USE CLOCK + ROUTED M1 18 + SHAPE STRIPE ( %s %s ) ( %d * ) ;\n"
                         "END SPECIALNETS" % (line.group(3), line.group(4), int(line.group(3)) + 40))
    on_wire = real(wire, (FIX / "seed.def").read_text().replace("END SPECIALNETS", wire[wire.index("    - sclk"):wire.index("END SPECIALNETS") + 15]))
    for r in (on_cell, off_row, on_wire):
        assert not r["equal"] and r["rejected"] >= 1 and "FILLER_0_100" in " ".join(r["rejected_why"]), r["rejected_why"]


def test_around_a_router_iteration_only_the_taper_flag_may_differ():
    """measured on 4bcf0ec3 / 8b35d3fe: iteration 0 writes the clock access paths back without TAPER; the metal is the same where
    the rule has the default width, and not where it is wider"""
    import route_digest as RD
    rule = "NONDEFAULTRULES 1 ;\n- r + LAYER M2 WIDTH %d SPACING 36 ;\nEND NONDEFAULTRULES\n"
    for width, same in ((18, True), (24, False)):
        a = deff(sections=rule % width, wire_a=WIRE_A.replace("NEW M2 ( 54 135 ) ( 270 * )", "NEW M2 TAPER ( 54 135 ) ( 270 * )"),
                 extra_path="+ NONDEFAULTRULE r")
        b = deff(sections=rule % width, extra_path="+ NONDEFAULTRULE r")
        sides = ((a.split("\n"), LEF, TECH), (b.split("\n"), LEF, TECH))
        assert not RD.result(*sides)["equal"]                   # a seed-vs-final comparison always sees it
        assert RD.result(*sides, metal=True)["equal"] is same


def test_real_def_removed_wire_segment_is_an_open():
    final = (FIX / "final.def").read_text()
    seg = re.search(r"\n      NEW M5 \( 12540 4860 \) \( \* 6300 \)", final)
    r = real(final.replace(seg.group(0), ""))
    assert not r["equal"] and r["opens"]["open"] == 1 and "_00910_" in r["opens"]["first"][0]


def test_tool_bundle_carries_the_binding_files(tmp_path):
    import signoff as S
    names = S.copy_signoff_bundle(tmp_path / "b")
    assert {"route_bind.py", "route_digest.py", "route_geom.py", "route_rule.py", "route_legacy_index.txt", "post_edit_drc.py", "route_prehook.py"} <= set(names)


# ---- re-review of a886be00 (A-REVIEW2) ------------------------------------------------------------------------------
@pytest.mark.parametrize("wire,benign", [("NEW M1 ( 545 360 ) ( 640 360 )", False), ("NEW M2 ( 545 360 ) ( 640 360 )", True)])
def test_a_decap_on_foreign_lowest_layer_metal_is_not_benign(wire, benign):
    lef = macro("INV_R") + macro("FILL", "CORE SPACER", (), obs="0.01 0.045 0.098 0.2")
    change = dict(extra_path=wire)
    r = result(deff(**change), deff(fillers=1, **change), lef=lef)
    assert (r["equal"], r["added_fillers"]) == (benign, int(benign)), r["rejected_why"]


def marker(srcs, box, layer="M2"):
    return "violation type: Metal Spacing\n\tsrcs: %s\n\tbbox = (%.4f, %.4f) - (%.4f, %.4f) on Layer %s\n" % ((srcs,) + box + (layer,))


CLOSE = "- c + USE SIGNAL + ROUTED M2 ( 54 156 ) ( 270 156 ) ;"        # 3 nm above net a's M2 wire


@pytest.mark.parametrize("mark,special,kw,count", [
    (marker("net:a net:c", (0.1, 0.144, 0.2, 0.147)), ("a",), dict(nets_extra=CLOSE), 1),     # special net, real sub-spacing gap
    (marker("net:a net:c", (0.1, 0.144, 0.2, 0.147)), (), dict(nets_extra=CLOSE), 1),
    (CLK_ARTEFACT.replace("net:a net:b", "net:clk_en net:b"), (), {}, 1),                      # a name proves nothing
    (marker("net:a", (0.1, 0.144, 0.2, 0.147)), ("a",), dict(extra_path="NEW M2 ( 54 156 ) ( 270 156 )"), 1),     # same-net slot
    (marker("net:a", (0.1, 0.126, 0.2, 0.144)), ("a",), {}, 0),                                # solid metal of the clock net
    (CLK_ARTEFACT, ("a",), {}, 0)])
def test_the_legacy_exemption_needs_database_attributes_and_a_measured_legal_gap(tmp_path, mark, special, kw, count):
    k, f = legacy(tmp_path, iter0=mark, special=special, **kw)
    rec, c = k.signoff()
    assert c["count"] == count and c["verdict"] == ("FAIL" if count else "PASS"), c


def test_a_log_that_does_not_name_its_checkpoint_cannot_date_a_newer_database(tmp_path):
    k, f = legacy(tmp_path)
    odb(k.base / "5_2_route.odb", extra_path="NEW M2 ( 270 135 ) ( 300 * )")        # routed again, old log kept beside it
    rec, c = k.signoff()
    assert c["verdict"] == "NOT RUN" and "not in the legacy set" in c["reason"] and not k.sessions()
    for p in (k.base / "5_2_route.odb", k.logs / "5_2_route.json"):
        os.utime(p, (1.7e9, 1.7e9))
    rec, c = k.signoff()
    assert (c["verdict"], c["legacy"]["dated_by"]) == ("PASS", "newest of 5_2_route.odb / 5_2_route.json")


def test_an_index_row_without_a_measured_record_counts_after_the_cutover_only_when_listed(tmp_path, monkeypatch):
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import count_hourly as CH
    import route_rule as R
    listed = next(iter(R.legacy_index()))
    head = "die\telement\tkind\trecord\tsha256\tstatus"
    rows = ["%s\te%d\tk\tr%d\t%s\tARCHIVED-BOTH" % (CH.INDEX_DIES[0] if isinstance(CH.INDEX_DIES, (list, tuple)) else sorted(CH.INDEX_DIES)[0],
                                                  i, i, s) for i, s in enumerate((listed, "0" * 64))]
    (tmp_path / "i.json").write_text(json.dumps(dict(agidock_index_tsv="\n".join([head] + rows))))
    monkeypatch.setattr(CH, "COORD", tmp_path)
    monkeypatch.setattr(CH, "index_record", lambda a, row: None)
    monkeypatch.setattr(CH, "index_record_counts", lambda a, row: True)
    monkeypatch.setattr(CH.merged_drc_gate, "mgd_needed", lambda rec: False)
    got = lambda: [r["sha256"] for r in CH.archived_index_rows(tmp_path / "i.json", honour_holds=False)]
    monkeypatch.setattr(CH.route_rule, "CUTOVER_UTC", BEFORE)
    assert got() == [listed, "0" * 64]
    monkeypatch.setattr(CH.route_rule, "CUTOVER_UTC", AFTER)
    assert got() == [listed]


def sealed(cmd, kit):
    """the sealed job's docker front end (fleet/ot-job-docker) on a job that declares only the kit"""
    import importlib.machinery
    import importlib.util
    ld = importlib.machinery.SourceFileLoader("ojd_rb", str(HERE.parent / "fleet" / "ot-job-docker"))
    mod = importlib.util.module_from_spec(importlib.util.spec_from_loader("ojd_rb", ld))
    ld.exec_module(mod)
    job = str(kit.parent / "job")
    maps = [dict(at=str(kit), real=job + "/work/k", ro=False)]
    try:
        mod.check(cmd[1:], dict(job=job, maps=maps, allow_ro=[]), maps)
        return 0
    except mod.Refused:
        return 97


@pytest.mark.parametrize("cache", [None, "outside"])
def test_the_digest_session_runs_inside_a_sealed_job(tmp_path, monkeypatch, cache):
    import route_bind as RB
    kit = tmp_path / "kit"
    (kit / "base").mkdir(parents=True)
    (kit / "out").mkdir()
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.delenv("OT_ROUTE_CACHE", raising=False)
    if cache:
        monkeypatch.setenv("OT_ROUTE_CACHE", str(tmp_path / cache))
    seed, final = kit / "base/5_2_route.odb", kit / "base/6_final.odb"
    for p in (seed, final):
        p.write_text("x")
    seen = []

    def runner(cmd, log):
        rc = sealed(cmd, kit)
        seen.append(rc)
        log.write_text("")
        if not rc:
            (kit / "out/digest.json").write_text(json.dumps(dict(schema="opentallas.route_digest.v2", equal=True)))
        return rc
    d = RB.Session(kit / "out", "img", "docker", runner, 8).digest(seed, final, "a" * 64)
    assert d["equal"] and seen[-1] == 0 and (cache or seen == [0])


def resume_kit(K, upto):
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import kit_resume as KR
    K.mkdir()
    (K / "config.mk").write_text("export DESIGN_NAME = x\nexport PLATFORM = asap7\nexport PRE_CTS_TCL = /work/pre_cts_hook.tcl\n"
                                 "export POST_DETAIL_ROUTE_TCL = /work/post_drt_pinko.tcl\n")
    for n in ("pre_cts_hook.tcl", "post_drt_pinko.tcl"):
        (K / n).write_text("puts %s\n" % n)
    (K / ".kw_inputs.json").write_text(json.dumps(dict(files=["config.mk", "pre_cts_hook.tcl", "post_drt_pinko.tcl"])))
    B, L = K / "run/results/asap7/x/base", K / "run/logs/asap7/x/base"
    B.mkdir(parents=True)
    L.mkdir(parents=True)
    t = time.time() - 5000
    for s in KR.STEPS[:-1]:
        for d, names, text in ((B, KR.STEP_OUT[s], "data "), (L, KR.STEP_LOGS[s], "ok ")):
            for n in names:
                (d / n).write_text(text + n)
                os.utime(d / n, (t, t))
        t += 100
        if s == upto:
            break
    for n in ("config.mk", "pre_cts_hook.tcl", "post_drt_pinko.tcl", ".kw_inputs.json"):
        os.utime(K / n, (time.time() - 9000,) * 2)
    return KR


@pytest.mark.parametrize("upto,stage", [("grt", "route"), ("floorplan", "place"), ("cts", "grt")])
def test_a_flow_refresh_wraps_the_hook_and_keeps_the_resume_plan(tmp_path, upto, stage):
    K = tmp_path / "k"
    KR = resume_kit(K, upto)
    import kit_flow_refresh as KFR
    before = KR.auto_plan(str(K), "route")
    assert before
    KFR.refresh(str(K), stage, rt=str(HERE.parent.parent))
    assert "/work/ot_post_drt_prehook.tcl" in (K / "config.mk").read_text() and (K / "ot_post_drt_prehook.tcl").is_file()
    after = KR.auto_plan(str(K), "route")
    assert after and after["start"] == before["start"], after
    os.utime(K / "config.mk")                                    # a copy that reorders file times: the content baseline holds
    assert KR.auto_plan(str(K), "route")["start"] == before["start"]


def test_a_routed_kit_is_wrapped_again_only_for_a_route_job_and_keeps_its_audit_anchor(tmp_path):
    import route_bind as RB
    import route_prehook as RP
    k = Kit(tmp_path, config="export POST_DETAIL_ROUTE_TCL = /work/a.tcl\n")
    (k.kit / "a.tcl").write_bytes((HERE / "core_clock_overpass_audit.tcl").read_bytes())
    k.router(extra="source /work/a.tcl\n")
    assert RP.wrap(k.kit)["status"] == "routed" and RP.wrap(k.kit, force=True)["status"] == "wrapped"
    assert RB.find_seed(k.base, k.kit)[0]


def test_a_new_kit_whose_hook_cannot_be_wrapped_fails_generation(tmp_path):
    import route_prehook as RP
    (tmp_path / "config.mk").write_text("export POST_DETAIL_ROUTE_TCL = $(HOOKS)/a.tcl\n")
    with pytest.raises(ValueError):
        RP.wrap_new_kit(tmp_path)
    src = (HERE.parent / "run_abi3_physical.py").read_text()
    assert re.search(r"\n    wrap_post_route_hook\(case\)", src)                     # not only under floorplan step hooks


@pytest.mark.parametrize("prehook", [True, False])
def test_a_late_eco_pass_leaves_a_router_receipt_the_signoff_verifies(tmp_path, prehook):
    import eco_loop as E
    import route_bind as RB
    k = Kit(tmp_path, config="export POST_DETAIL_ROUTE_TCL = /work/edit.tcl\n")
    (k.kit / "edit.tcl").write_text("set x 1\n")
    p = odb(k.base / "5_2_route.odb", extra_path="NEW M2 ( 270 135 ) RECT ( -23 -9 0 9 )")     # as the hook left it
    if prehook:
        q = odb(k.base / "5_2_route.prehook.odb")
        k.log(p, prehook=q)
    else:
        k.log(p)
    got = E.pass_route_receipt(k.kit)
    if not prehook:
        assert "edits and no pre-hook" in got["skipped"]
        return
    assert got["odb"].endswith("5_2_route.prehook.odb") and got["drc"] == 0
    f = odb(k.base / "6_final.odb", fillers=1)
    rec, c = k.signoff()
    assert (c["verdict"], c["binding"]) == ("PASS", "BOUND-GEOMETRY") and drc_clear(rec)
    seed = RB.find_seed(k.base, k.kit)[0]
    assert seed and seed["path"].endswith("prehook.odb")
    src = (HERE / "eco_loop.py").read_text()
    assert src.index("wrap_pass_hook(pd)\n        with GrtWatch") < src.index('it.setdefault("route_receipt", {})[v] = pass_route_receipt(pd)')


def test_a_late_eco_recheck_request_reaches_the_chain_with_its_image_and_tag(tmp_path):
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import signoff_chain as C
    base = tmp_path / "eco/i1/run/results/asap7/x/base"
    base.mkdir(parents=True)
    (base / "6_final.odb").write_text("x")
    (tmp_path / C.RECHECK_FILE).write_text(json.dumps(dict(need_gb=40, base=str(base), kit=str(tmp_path / "eco/i1"), image="img:1",
                                                           flow_tag="flow-20261203-a")))
    cmd = C.recheck_command(tmp_path, 64)
    assert cmd[cmd.index("--image") + 1] == "img:1" and cmd[cmd.index("--kit") + 1] == str(tmp_path / "eco/i1")
    assert "OT_FLOW_TAG=flow-20261203-a" in cmd and cmd[cmd.index("--out") + 1].startswith(str(tmp_path / "signoff_recheck_"))


# ---- rollout: report-only before the cutover (planner decision) -----------------------------------------------------
def test_before_the_cutover_an_unbound_record_keeps_the_router_verdict(tmp_path):
    k = Kit(tmp_path)
    odb(k.base / "6_final.odb")
    k.log()
    os.utime(k.logs / "5_2_route.log", (4.2e9, 4.2e9))
    rec, c = k.signoff(cutover=BEFORE)
    assert (c["verdict"], c["count"], c["binding"], c["report_only"]) == ("PASS", 0, "UNBOUND", True) and drc_clear(rec)
    assert "not bound" in c["reason"] and "recheck_need_gb" not in rec
    rec, c = k.signoff(cutover=AFTER)
    assert c["verdict"] == "NOT RUN" and blocked(rec)


def test_before_the_cutover_a_clean_kit_passes_and_added_markers_fail_at_once(tmp_path):
    k = Kit(tmp_path)
    k.router()
    odb(k.base / "6_final.odb", fillers=1)
    rec, c = k.signoff(cutover=BEFORE)
    assert (c["verdict"], c["binding"]) == ("PASS", "BOUND-GEOMETRY") and drc_clear(rec)
    for x in k.base.glob("route_binding*"):
        x.unlink()
    odb(k.base / "6_final.odb", drc=MARK % 1 + MARK % 2 + MARK % 3, extra_path="NEW M2 ( 270 135 ) RECT ( -23 -9 0 9 )")
    rec, c = k.signoff(cutover=BEFORE)
    assert (c["verdict"], c["count"], c["report_only"]) == ("FAIL", 3, False) and blocked(rec)
    rec, c = k.signoff(cutover=BEFORE)                                   # and again through the remembered receipt
    assert (c["verdict"], c["count"]) == ("FAIL", 3)


def test_a_held_export_burns_no_try_and_is_queued_for_a_resign(tmp_path, monkeypatch):
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import auto_export as AE
    import auto_resign as AR
    q = tmp_path / "q.tsv"
    monkeypatch.setattr(AE, "infer", lambda u, rows: ("s81", "el", "kind", "how"))
    L = dict(units={"h:/o": dict(state="err", tries=2, record="r1" * 32)})
    u = dict(signoff="/k/signoff/signoff.json", record="r1" * 32, name="el", host="h", odb="/o")
    for _ in range(3):
        AE.hold_for_binding(L, "h:/o", u, "a" * 64, "no route binding", [], queue=str(q))
    assert L["units"]["h:/o"]["tries"] == 2 and L["units"]["h:/o"]["state"] == AE.BINDING_HOLD
    assert len(q.read_text().splitlines()) == 1
    again = dict(u, record="r2" * 32)
    assert AE.new_record_after_hold(L["units"]["h:/o"], again) and not AE.new_record_after_hold(L["units"]["h:/o"], u)
    AE.hold_for_binding(L, "h:/o", again, "a" * 64, "no route binding", [], queue=str(q))
    assert L["units"]["h:/o"]["tries"] == 0
    row = AR.parse_registry(q.read_text())[0]
    assert (row["die"], row["name"], row["host"], row["path"], row["build_commit"]) == ("s81", "el", "h", "/k/signoff", "")
    monkeypatch.setattr(AR, "BINDING_QUEUE", str(q))

    class AP:
        load_state = staticmethod(lambda: {})
        read_coord = staticmethod(lambda rel: "")
    assert [c["path"] for c in AR.candidates(AP, tmp_path) if c.get("resign_held")] == ["/k/signoff"] * 2


# ---- cheap items ----------------------------------------------------------------------------------------------------
def test_a_post_edit_receipt_alone_does_not_bind(tmp_path):
    import post_edit_drc as P
    k = Kit(tmp_path)
    seed = k.router()
    f = odb(k.base / "6_final.odb", extra_path="NEW M2 ( 270 135 ) RECT ( -23 -9 0 9 )", drc="")
    assert P.receipt(str(seed), str(f), k.kit / "run", 0)
    rec, c = k.signoff()
    assert c["binding"].startswith("RECHECKED added="), c


def test_a_regular_wire_on_a_special_net_is_not_judged():
    import route_digest as RD

    class Net:
        def __init__(self, special, wire):
            self.isSpecial, self.getWire, self.getSWires, self.getName = lambda: special, lambda: wire, lambda: [], lambda: "n"

    class Block:
        getNets = staticmethod(lambda: [Net(True, None), Net(False, object()), Net(True, object())])
    assert RD.unserialised_metal(Block()) == ["n regular-wire-on-special-net"]


def test_filler_rows_come_from_the_router_database():
    final = deff(filler_at=[(540, 540, "N")]).replace("COMPONENTS", "ROW rx s 0 540 N DO 20 BY 1 STEP 54 0 ;\nCOMPONENTS", 1)
    r = result(deff(), final)
    assert not r["equal"] and "off the row" in " ".join(r["rejected_why"])


def test_the_untaper_count_is_in_the_record_and_the_top_layer_comes_from_the_database(tmp_path):
    import route_bind as RB
    k, f = legacy(tmp_path, iter0=CLK_ARTEFACT)
    rec, c = k.signoff()
    assert set(c["untapered"]) == {"final_nets", "final_segments"}
    tcl = (k.out / "route_binding/iter0.tcl").read_text()
    assert "write_def /w/top.def" in tcl and "set top auto" in tcl and RB.timeout_s(10 ** 6) < RB.timeout_s(10 ** 9) <= 6 * 3600


# ---- a refreshed signoff.py and its new modules ---------------------------------------------------------------------
NEW_FILES = ("route_bind.py", "route_digest.py", "route_geom.py", "route_rule.py", "route_prehook.py", "route_legacy_index.txt",
             "post_edit_drc.py")


def old_kit_tools(tmp_path, cutover):
    """the sign-off tools of a kit generated before the binding, after the index pass replaced its signoff.py alone"""
    d = tmp_path / "tools"
    shutil.copytree(bundle(cutover), d)
    for n in NEW_FILES:
        (d / n).unlink()
    shutil.rmtree(d / "__pycache__", ignore_errors=True)
    return d


@pytest.mark.parametrize("cutover,verdict", [(BEFORE, "PASS"), (AFTER, "NOT RUN")])
def test_a_signoff_without_its_binding_modules_reports_it_and_never_crashes(tmp_path, cutover, verdict):
    k = Kit(tmp_path)
    k.router()
    odb(k.base / "6_final.odb")
    rec, c = k.signoff(tools=old_kit_tools(tmp_path, cutover))
    assert (c["verdict"], c["binding"]) == (verdict, "UNBOUND") and "No module named 'route_bind'" in c["reason"], c
    assert blocked(rec) == (verdict != "PASS") and "recheck_need_gb" not in rec
    import route_rule as R
    import signoff as S
    assert S.ROUTE_CUTOVER_FALLBACK == R.CUTOVER_UTC and "no route binding" in R.refusal(rec, sha(k.base / "6_final.odb"))
    assert set(S.ROUTE_BINDING_BUNDLE) == set(NEW_FILES)
    with pytest.raises(ValueError, match="route_bind.py"):                   # a bundle COPY from such a tree stays refused
        S.copy_signoff_bundle(tmp_path / "copy", source=tmp_path / "tools")


def test_a_flow_refresh_adds_the_signoff_bundle_files_a_kit_lacks(tmp_path):
    K = tmp_path / "k"
    KR = resume_kit(K, "cts")
    shutil.copyfile(HERE / "signoff.py", K / "signoff.py")
    os.utime(K / "signoff.py", (time.time() - 9000,) * 2)
    import kit_flow_refresh as KFR
    import signoff as S
    before = KR.auto_plan(str(K), "route")
    rec = KFR.refresh(str(K), "grt", rt=str(HERE.parent.parent))
    missing = [n for n in S.SIGNOFF_BUNDLE if not (K / n).is_file()]
    assert not missing, missing
    assert set(NEW_FILES) <= {r["file"] for r in rec["replaced"] if r.get("from") == "bundle-add"}
    assert os.path.getmtime(K / "route_bind.py") < time.time() - 8000
    assert KR.auto_plan(str(K), "route")["start"] == before["start"]
    assert not [r for r in KFR.refresh(str(K), "grt", rt=str(HERE.parent.parent))["replaced"] if r.get("from") == "bundle-add"]


def test_a_run_bound_to_older_tools_is_not_wrapped_and_gets_no_new_files(tmp_path):
    K = tmp_path / "k"
    resume_kit(K, "cts")
    import kit_flow_refresh as KFR
    rt = tmp_path / "rt"
    (rt / "tools/die_plan").mkdir(parents=True)                              # an older release: no binding modules
    (rt / "tools/die_plan/signoff.py").write_text('SIGNOFF_BUNDLE = ("signoff.py",)\n')
    (K / "signoff.py").write_text('SIGNOFF_BUNDLE = ("signoff.py",)\n')
    before = (K / "config.mk").read_text()
    KFR.refresh(str(K), "grt", rt=str(rt))
    assert (K / "config.mk").read_text() == before and not list(K.glob("route_*"))


# ---- delta review of 91ec1931730f -----------------------------------------------------------------------------------
def test_before_the_cutover_a_memory_refusal_asks_for_no_larger_job(tmp_path):
    k = Kit(tmp_path, errors=2)
    k.router()
    odb(k.base / "6_final.odb", fillers=1)
    (k.reports / "5_route_drc.rpt").write_text(MARK % 1 + MARK % 2)
    rec, c = k.signoff(cutover=BEFORE, env=dict(OT_RECHECK_MEM_GB="1"))
    assert (c["verdict"], c["count"], c["binding"]) == ("FAIL", 2, "UNBOUND") and "recheck_need_gb" not in rec
    assert "did not fit" in c["reason"] and not any("re-check needs" in r for r in rec["reasons"]), rec["reasons"]
    assert recheck_need_of()({}, rec, 0) == 0
    rec, c = k.signoff(cutover=AFTER, env=dict(OT_RECHECK_MEM_GB="1"))
    assert rec["recheck_need_gb"] == 2 and recheck_need_of()({}, rec, 0) == 2


def test_the_report_only_binding_has_one_wall_time_budget(tmp_path):
    k = Kit(tmp_path)
    k.router()
    odb(k.base / "6_final.odb", fillers=1)
    slow = dict(FAKE_SLEEP="30", OT_ROUTE_BIND_BUDGET_S="2")
    t = time.time()
    rec, c = k.signoff(cutover=BEFORE, env=slow)
    assert (c["verdict"], c["binding"], c["report_only"]) == ("PASS", "UNBOUND", True) and "budget" in c["reason"] and drc_clear(rec)
    assert time.time() - t < 28 and "recheck_need_gb" not in rec
    rec, c = k.signoff(cutover=AFTER, env=dict(OT_ROUTE_BIND_BUDGET_S="0.001"))      # from the cutover on there is no such cap
    assert (c["verdict"], c["binding"]) == ("PASS", "BOUND-GEOMETRY")


def test_before_the_cutover_the_legacy_iteration_is_tried_once(tmp_path):
    k, f = legacy(tmp_path)
    rec, c = k.signoff(cutover=BEFORE, env=dict(FAKE_RC="1"))
    assert c["verdict"] == "PASS" and c["report_only"] and k.sessions() == ["/w/iter0.tcl"], k.sessions()
    k, f = legacy(tmp_path / "b")
    rec, c = k.signoff(env=dict(FAKE_RC="1"))
    assert c["verdict"] == "NOT RUN" and len(k.sessions()) > 1


@pytest.mark.parametrize("cutover,verdict", [(BEFORE, "PASS"), (AFTER, "NOT RUN")])
def test_the_binding_switched_off_asks_for_nothing_and_never_passes_after_the_cutover(tmp_path, cutover, verdict):
    k = Kit(tmp_path)
    k.router()
    odb(k.base / "6_final.odb")
    rec, c = k.signoff(cutover=cutover, env=dict(OT_ROUTE_BIND="off", OT_RECHECK_MEM_GB="1"))
    assert (c["verdict"], c["binding"]) == (verdict, "UNBOUND") and "off: OT_ROUTE_BIND=off" in c["reason"] and not k.sessions()
    assert "recheck_need_gb" not in rec and not any("re-check needs" in r for r in rec["reasons"])


def test_a_hook_chain_that_sources_the_wrapper_is_not_wrapped_again(tmp_path):
    import route_prehook as RP
    (tmp_path / "config.mk").write_text("export POST_DETAIL_ROUTE_TCL = /work/outer.tcl\n")
    (tmp_path / "outer.tcl").write_text("source /work/inner.tcl\n")
    (tmp_path / "inner.tcl").write_text("puts x\nsource /work/%s\n" % RP.NAME)
    assert RP.wrap(tmp_path, force=True)["status"] == "already" and not (tmp_path / RP.NAME).exists()


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_a_router_database_that_cannot_be_saved_never_fails_the_route(tmp_path):
    import route_prehook as RP
    script = ("proc write_db {f} {error {No space left on device}}\nset ::env(RESULTS_DIR) %s\nset ::all_args {-output_drc x}\n"
              % tmp_path) + RP.SNIPPET + "puts ROUTE_GOES_ON\n"
    r = subprocess.run(["tclsh"], input=script, capture_output=True, text=True)
    assert r.returncode == 0 and "OT_PREHOOK_FAILED" in r.stdout and "ROUTE_GOES_ON" in r.stdout and "OT_PREHOOK_ODB" not in r.stdout


def test_a_corner_to_corner_same_net_gap_is_not_exempt():
    import route_geom as G
    assert not G.notch_clear((100, 18, 110, 28), [(0, 0, 100, 18), (110, 28, 200, 46)], 18)      # 14 nm across the corner
    assert G.notch_clear((100, 18, 130, 40), [(0, 0, 100, 18), (130, 40, 200, 58)], 18)           # far enough
    assert G.notch_clear((100, 18, 110, 28), [(0, 0, 100, 18), (110, 28, 200, 46), (90, 10, 120, 36)], 18)      # filled: no gap


def test_the_legacy_snapshot_is_regenerated_by_one_command_before_the_cutover_only(tmp_path):
    import route_rule as R
    (tmp_path / R.LEGACY_INDEX).write_text("# head\n%s\n" % ("a" * 64))
    tsv = "die\tsha256\tstatus\ns81\t%s\tARCHIVED" % ("b" * 64)
    (tmp_path / "INDEX.tsv").write_text(tsv)
    (tmp_path / "agi.json").write_text(json.dumps(dict(agidock_index_tsv=tsv.replace("b" * 64, "c" * 64))))
    before = datetime.datetime(2026, 12, 1, tzinfo=datetime.timezone.utc)
    assert R.regenerate_legacy_index([tmp_path / "INDEX.tsv", tmp_path / "agi.json"], here=tmp_path, now=before) == (1, 3)
    assert R.legacy_index(tmp_path) == {"a" * 64, "b" * 64, "c" * 64}
    assert (tmp_path / R.LEGACY_INDEX).read_text().startswith("# head\n# regenerated ")
    with pytest.raises(ValueError):
        R.regenerate_legacy_index([tmp_path / "INDEX.tsv"], here=tmp_path, now=datetime.datetime(2027, 1, 1, tzinfo=datetime.timezone.utc))
