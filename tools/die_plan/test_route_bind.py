"""SIGNOFF-INTEG A 12-03: a database edited after route gets its DRC measured again; nothing blocks on a missing record.

The sign-off tests run `signoff.py run` itself with a fake docker: a fake database is a JSON file {def_, lef, tech, drc, ...}; the
fake geometry-digest session runs the real route_digest on it, and the fake check_drc / router sessions write its "drc" / "iter0"
text.  testdata/route_binding holds a window of real OpenROAD write_def / write_lef output (dsfd_node_NNfd) for the geometry rules."""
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
if script.endswith("rcx_layers.tcl"):              # signoff.db_routing_layers (419376d1e11): an ordinary nine-layer database
    [print("OT_RCX_LAYER M%%d" %% i) for i in range(1, 10)]
    sys.exit(0)
if not script.startswith("/w/"):
    sys.exit(0)                                   # a timing corner session: nothing to measure here
open(%(calls)r, "a").write(script + " " + a[a.index("--memory") + 1] + " " + a[a.index("--name") + 1] + "\n")
if os.environ.get("FAKE_SLEEP"):
    import time
    time.sleep(float(os.environ["FAKE_SLEEP"]))
if os.environ.get("FAKE_RC_GAPS") and any("added_digest" in x for x in a):
    sys.exit(int(os.environ["FAKE_RC_GAPS"]))
if os.environ.get("FAKE_RC") or (os.environ.get("FAKE_RC_AFTER") and not script.endswith("route_digest.py")):
    sys.exit(int(os.environ.get("FAKE_RC") or os.environ["FAKE_RC_AFTER"]))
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
    if "ndr.txt" in open(local(script)).read():
        open(w + "/%%s.ndr.txt" %% tag, "w").write("\\n".join(d.get("special") or []))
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

    def signoff(self, base=None, env=(), tools=None):
        self.n += 1
        out = self.tmp / ("out%d" % self.n)
        e = dict(os.environ, OT_SIGNOFF_PROFILE="minimal", OT_AUTO_EXPORT="0", OT_NOMCAP="0", OT_FLOW_TAG="flow-20261203-a",
                 OT_ROUTE_CACHE="0", OT_RECHECK_MEM_GB="7", OT_ROUTE_BIND_ITER0="1")
        e.update(env)
        subprocess.run([sys.executable, str(Path(tools or HERE) / "signoff.py"), "run", "--base", str(base or self.base), "--kit", str(self.kit),
                        "--out", str(out), "--docker", "%s %s" % (sys.executable, self.docker)], env=e, capture_output=True, text=True, timeout=300)
        rec = json.loads((out / "signoff.json").read_text())
        self.out = out
        return rec, rec["checks"]["drc"]

    def sessions(self):
        return [x.split()[0] for x in self.calls.read_text().splitlines()] if self.calls.exists() else []


def unmeasured(rec, c, count=0, why=""):
    """not re-measured: the DRC verdict is exactly what the router's record gives (as without any binding), and the record says so"""
    b = rec["route"]["binding"]
    want = "edited after route, DRC not re-measured" if b.get("edited") else "route binding not established (%s)" % " ".join((b.get("why") or b["reason"]).split())[:200]
    assert (c["binding"], c["count"], c["warn"]) == ("UNBOUND", count, want), c
    assert c["verdict"] == ("NOT RUN" if count is None else "PASS" if count == 0 else "FAIL") and why in c["reason"], c
    assert blocked(rec) == (c["verdict"] != "PASS") and "recheck_need_gb" not in rec
    assert not any("bound" in r or "re-check" in r or "re-measured" in r for r in rec["reasons"]), rec["reasons"]
    return True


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
    assert rec["checks"]["antenna"]["source"] == "5_2_route.json" and c["antenna_measured"] == 2 and "warn" not in c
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


def test_without_a_router_checkpoint_one_router_iteration_measures_the_database(tmp_path):
    k = Kit(tmp_path)
    odb(k.base / "6_final.odb", iter0=MARK % 1 + MARK % 2 + MARK % 3)
    rec, c = k.signoff()
    assert (c["verdict"], c["count"], c["binding"]) == ("PASS", 0, "RECHECKED-ROUTER-ITER0") and drc_clear(rec)      # report only
    assert c["iter0"]["bad"] == 3 and "3 findings, REPORT ONLY" in c["note"]
    rec, c = k.signoff(env=dict(OT_ROUTE_BIND_ITER0=""))                       # the default: not even run
    assert unmeasured(rec, c, 0, "router iteration 0 runs on request only") and "/w/iter0.tcl" not in k.sessions()[2:]
    k = Kit(tmp_path / "b")
    odb(k.base / "6_final.odb")
    rec, c = k.signoff()
    assert (c["verdict"], c["count"], c["binding"]) == ("PASS", 0, "RECHECKED-ROUTER-ITER0") and drc_clear(rec) and "warn" not in c


def test_a_replaced_router_checkpoint_is_not_a_seed(tmp_path):
    k = Kit(tmp_path)
    k.router()
    p = odb(k.base / "5_2_route.odb", extra_path="NEW M2 ( 270 135 ) RECT ( -23 -9 0 9 )", iter0=MARK % 1)     # edited in place
    (k.base / "6_final.odb").write_bytes(p.read_bytes())
    rec, c = k.signoff()
    assert (c["verdict"], c["count"], c["binding"]) == ("PASS", 0, "RECHECKED-ROUTER-ITER0") and c["iter0"]["bad"] == 1
    assert "not an anchored router output" in rec["route"]["binding"]["iter0"]["why_no_seed"]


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
    f = odb(k.base / "6_final.odb", drc=MARK % 1, iter0=MARK % 1)
    pre = odb(k.base / "5_2_route.prehook.odb", extra_path="NEW M2 ( 270 135 ) RECT ( -1 -9 0 9 )") if prehook else None
    k.log(p, "source /work/hook.tcl\n", pre)
    return k, p, f


def test_an_editing_post_route_hook_without_a_pre_hook_database_is_not_a_seed(tmp_path):
    k, _, _ = hooked(tmp_path, "set w [odb::dbWire_create $net]\n", False)
    rec, c = k.signoff()
    assert (c["verdict"], c["count"], c["binding"]) == ("PASS", 0, "RECHECKED-ROUTER-ITER0") and c["iter0"]["bad"] == 1
    assert "post-route hook hook.tcl may have edited" in rec["route"]["binding"]["iter0"]["why_no_seed"]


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
    (tmp_path / "r.log").write_text("routed\n[INFO DRT-0199]   Number of violations = 0\n")
    RB.router_receipt(p, tmp_path / "r.rpt", "t", tmp_path / "r.log", antenna=0, obstructions=0)
    rec, c = k.signoff()
    assert (c["verdict"], c["binding"]) == ("PASS", "BOUND-RECEIPT") and drc_clear(rec)
    rpt = next(k.base.glob("route_binding.*.drc.rpt"))
    rpt.write_text(MARK % 1)                                               # the report no longer is the one named
    (tmp_path / "out1" / "signoff.json").unlink()
    rec, c = k.signoff()
    assert c["binding"] == "RECHECKED-ROUTER-ITER0"                        # not believed: measured instead


def test_a_receipt_without_evidence_or_for_other_bytes_is_not_believed(tmp_path):
    k = Kit(tmp_path)
    p = odb(k.base / "6_final.odb", iter0=MARK % 1)
    (k.base / "route_binding.json").write_text(json.dumps(dict(schema="opentallas.route_binding.v1", entries=[
        dict(kind="router", odb_sha256=sha(p), drc=0, tool="t"), dict(kind="signoff", state="RECHECKED", odb_sha256="0" * 64, drc=0)])))
    rec, c = k.signoff()
    assert (c["verdict"], c["count"], c["binding"]) == ("PASS", 0, "RECHECKED-ROUTER-ITER0") and c["iter0"]["bad"] == 1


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
    odb(f, fillers=1, master="INV_L", iter0=MARK % 1)                      # other bytes: the old record no longer counts
    for x in k.base.glob("route_binding*"):
        x.unlink()
    rec, c = k.signoff()
    assert (c["verdict"], c["count"], c["binding"]) == ("PASS", 0, "RECHECKED-ROUTER-ITER0") and c["iter0"]["bad"] == 1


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
    assert "SystemExit" not in m4[m4.index("RB.keep_routed"):m4.index('(B / "5_2_route.odb").unlink()')]              # it only warns


def test_eco2_refresh_writes_a_router_receipt_with_its_report_and_log(tmp_path, monkeypatch):
    sys.path.insert(0, str(HERE / "eco2"))
    import eco2
    import route_bind as RB
    probed = []
    monkeypatch.setattr(RB, "obstruction_count", lambda odb, image, **kw: probed.append((Path(odb).name, image, kw.get("docker"))) or 3)   # a container
    b = tmp_path / "run/results/asap7/x/base"
    b.mkdir(parents=True)
    odb(b / "5_2_route.odb")
    (b / "eco2_result.json").write_text(json.dumps(dict(routed=True, drvs=0, antenna_nets=0)))
    (b / "eco2_drc.rpt").write_text("")
    (tmp_path / "eco2.log").write_text("OT_ECO2 DRT violations 0\n")
    eco2.refresh_route_record(tmp_path, "KITIMG", "sudo docker")
    assert probed == [("5_2_route.odb", "KITIMG", "sudo docker")]              # the receipted file, in the kit image, with the host docker
    e = RB.receipts(b)[0]
    assert e["kind"] == "router" and e["antenna"] == 0 and RB.verified_entry(b, e) and e["obstructions"] == 3 and isinstance(e["obstructions"], int)
    for tool in ("capskew_eco_run.py", "hold_eco_internal_run.py"):
        assert re.search(r'RB\.router_receipt\(b2 / "6_final\.odb".*\n?.*route\.log.*(\n\s*)?.*obstructions=obs_out\)', (HERE / tool).read_text()), tool


# ---- failures (S1-10, S3) -------------------------------------------------------------------------------------------
CAUSES = dict(
    changed=(dict(), lambda f: dict(FAKE_TOUCH=str(f)), "changed during the sign-off"),
    oom=(dict(), lambda f: dict(FAKE_RC="137"), "re-check needs 14 GB: re-check OOM at 7 GB"),
    memory=(dict(), lambda f: dict(OT_RECHECK_MEM_GB="1"), "re-check needs 2 GB"),
    budget=(dict(), lambda f: dict(FAKE_SLEEP="30", OT_ROUTE_BIND_BUDGET_S="2"), "budget"),
    off=(dict(), lambda f: dict(OT_ROUTE_BIND="off"), "off: OT_ROUTE_BIND=off"),
    tool_failure=(dict(), lambda f: dict(FAKE_RC="1"), "re-check failed"),
    no_seed_tool_failure=(dict(seed=False), lambda f: dict(FAKE_RC="1"), "re-check failed"),
    no_seed_silent_repair=(dict(seed=False, iter0_edit=True), lambda f: {}, "no silent repair"),
    not_a_database=(dict(text="not a database"), lambda f: {}, "re-check failed"))


@pytest.mark.parametrize("errors", [0, 2, None])
@pytest.mark.parametrize("cause", sorted(CAUSES))
def test_whatever_cannot_be_measured_keeps_the_router_verdict_and_says_so(tmp_path, cause, errors):
    how, env, why = CAUSES[cause]
    k = Kit(tmp_path, errors=errors or 0)
    if errors is None:
        (k.logs / "5_2_route.json").write_text("{}")                  # no router count at all: NOT RUN, as without the binding
        (k.reports / "5_route_drc.rpt").unlink()
    elif errors:
        (k.reports / "5_route_drc.rpt").write_text("".join(MARK % i for i in range(errors)))
    if how.get("seed", True):
        k.router()
    f = odb(k.base / "6_final.odb", fillers=1, iter0_edit=how.get("iter0_edit", False))
    if "text" in how:
        f.write_text(how["text"])
    t = time.time()
    rec, c = k.signoff(env=env(f))
    assert unmeasured(rec, c, errors, why) and time.time() - t < 28


def test_a_session_that_cannot_fit_is_not_started(tmp_path):
    k = Kit(tmp_path)
    k.router()
    odb(k.base / "6_final.odb", fillers=1)
    rec, c = k.signoff(env=dict(OT_RECHECK_MEM_GB="1"))
    assert unmeasured(rec, c, 0, "re-check needs 2 GB") and rec["route"]["binding"]["need_gb"] == 2 and not k.sessions()


def test_one_wall_time_budget_covers_the_measurement_and_a_larger_one_finishes_it(tmp_path):
    k = Kit(tmp_path)
    k.router()
    odb(k.base / "6_final.odb", master="INV_L", drc=MARK % 1)
    slow = dict(FAKE_SLEEP="2", OT_ROUTE_BIND_BUDGET_S="3")             # three sessions of 2 s each
    rec, c = k.signoff(env=slow)
    assert unmeasured(rec, c, 0, "budget")
    rec, c = k.signoff(env=dict(slow, OT_ROUTE_BIND_BUDGET_S="60"))
    assert (c["verdict"], c["count"], c["binding"]) == ("FAIL", 1, "RECHECKED added=1")
    import eco_loop as E
    import route_bind as RB
    with pytest.MonkeyPatch.context() as m:
        m.delenv("OT_ROUTE_BIND_BUDGET_S", raising=False)
        with E.eco_signoff_budget():
            assert int(os.environ["OT_ROUTE_BIND_BUDGET_S"]) == RB.ECO_BUDGET_S > RB.BUDGET_S
        assert "OT_ROUTE_BIND_BUDGET_S" not in os.environ
        m.setenv("OT_ROUTE_BIND_BUDGET_S", "5")
        with E.eco_signoff_budget():
            assert os.environ["OT_ROUTE_BIND_BUDGET_S"] == "5"
        assert os.environ["OT_ROUTE_BIND_BUDGET_S"] == "5"
    src = (HERE / "eco_loop.py").read_text() + (HERE / "eco2/eco2.py").read_text()
    assert src.count("with eco_signoff_budget():") + src.count("with EL.eco_signoff_budget():") == 4
    for f in ("capskew_eco_run.py", "hold_eco_internal_run.py", "m4_tip_repair.py"):
        assert 'os.environ.setdefault("OT_ROUTE_BIND_BUDGET_S", "10800")' in (HERE / f).read_text(), f


def test_added_markers_measured_after_route_fail_and_stay_failed_from_the_receipt(tmp_path):
    """673d5d49: edited after route, router report 0, three Lef58EolKeepOut added"""
    k = Kit(tmp_path)
    k.router()
    odb(k.base / "6_final.odb", drc=MARK % 1 + MARK % 2 + MARK % 3, extra_path="NEW M2 ( 270 135 ) RECT ( -23 -9 0 9 )")
    for want in ("RECHECKED added=3", "BOUND-RECEIPT"):
        rec, c = k.signoff()
        assert (c["verdict"], c["count"], c["binding"]) == ("FAIL", 3, want) and blocked(rec) and "warn" not in c
    k = Kit(tmp_path / "noreport")
    (k.logs / "5_2_route.json").write_text("{}")
    k.router()
    odb(k.base / "6_final.odb", drc=MARK % 1, extra_path="NEW M2 ( 270 135 ) RECT ( -23 -9 0 9 )")
    rec, c = k.signoff()
    assert (c["verdict"], c["count"]) == ("FAIL", 1)


def test_need_table_grows_with_the_database():
    import route_bind as RB
    assert RB.need_gb("digest", 4_500_000) == 2 and RB.need_gb("check_drc", 214_000_000) == 28
    assert RB.need_gb("iter0", 957_000_000) == 34 and RB.need_gb("check_drc", 3_600_000_000) > 64


def test_need_table_grows_with_the_database():
    import route_bind as RB
    assert RB.need_gb("digest", 4_500_000) == 2 and RB.need_gb("check_drc", 214_000_000) == 28
    assert RB.need_gb("iter0", 957_000_000) == 34 and RB.need_gb("check_drc", 3_600_000_000) > 64


def test_a_reported_violation_still_fails_when_unbound(tmp_path):
    k = Kit(tmp_path, errors=4)
    odb(k.base / "6_final.odb")
    rec, c = k.signoff(env=dict(OT_ROUTE_BIND="off"))
    assert (c["verdict"], c["count"]) == ("FAIL", 4) and blocked(rec)


def test_records_written_before_the_binding_evaluate_as_before():
    import signoff as S
    assert S.drc_check(dict(drc=0, drc_source="5_2_route.json")) == ("PASS", dict(count=0, source="5_2_route.json"))


# ---- the legacy state (S2) ------------------------------------------------------------------------------------------
def noseed(tmp_path, **kw):
    k = Kit(tmp_path)
    kw.setdefault("special", ("a",))
    f = odb(k.base / "6_final.odb", **kw)
    k.log()
    return k, f


def test_a_clean_router_iteration_that_changes_nothing_measures_zero_and_is_reused(tmp_path):
    k, f = noseed(tmp_path, iter0=CLK_ARTEFACT)
    rec, c = k.signoff()
    assert (c["verdict"], c["count"], c["binding"]) == ("PASS", 0, "RECHECKED-ROUTER-ITER0") and drc_clear(rec)
    assert c["iter0"]["markers_exempt"] == 1 and c["iter0"]["exempt_nets"] == ["a", "b"] and c["iter0"]["image"]
    assert c["iter0"]["top_layer"] == "M7" and rec["checks"]["antenna"]["verdict"] == "PASS"
    assert not list(k.base.glob("route_binding*"))                          # never a receipt
    shutil.copytree(k.out, k.kit / "signoff_1")
    n = len(k.sessions())
    rec, c = k.signoff()
    assert (c["binding"], c["verdict"]) == ("RECHECKED-ROUTER-ITER0", "PASS")    # the same bytes are not routed again
    assert len(k.sessions()) == n and c["iter0"]["reused_from"].endswith("signoff_1/signoff.json")


def test_router_iteration_markers_are_reported_even_when_the_iteration_edits(tmp_path):
    k, f = noseed(tmp_path, iter0=MARK % 1 + MARK % 2 + MARK % 3, iter0_edit=True)
    rec, c = k.signoff()
    assert (c["verdict"], c["count"], c["iter0"]["bad"]) == ("PASS", 0, 3)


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
    assert {"route_bind.py", "route_digest.py", "route_geom.py", "route_rule.py", "post_edit_drc.py", "route_prehook.py"} <= set(names)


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
def test_the_exemption_needs_database_attributes_and_a_measured_legal_gap(tmp_path, mark, special, kw, count):
    k, f = noseed(tmp_path, iter0=mark, special=special, **kw)
    rec, c = k.signoff()
    assert c["iter0"]["bad"] == count and (c["verdict"], c["count"]) == ("PASS", 0), c


def test_an_added_clock_artefact_marker_is_set_aside_and_a_real_added_marker_still_counts(tmp_path):
    """a false FAIL: an edit at a clock / NDR net makes check_drc add its phantom M1/M2 spacing marker (legal measured gap)"""
    k = Kit(tmp_path)
    k.router()
    odb(k.base / "6_final.odb", drc=CLK_ARTEFACT, master="INV_L", special=("a",))
    rec, c = k.signoff()
    assert (c["verdict"], c["count"], c["binding"]) == ("PASS", 0, "RECHECKED added=0") and drc_clear(rec), c
    assert c["added_exempt"] == 1 and "set aside" in c["note"] and "/w/route_digest.py" == k.sessions()[-1]
    k = Kit(tmp_path / "b")
    k.router()
    odb(k.base / "6_final.odb", drc=CLK_ARTEFACT + MARK % 1, master="INV_L")          # not a clock net: both count
    rec, c = k.signoff()
    assert (c["verdict"], c["count"], c["binding"]) == ("FAIL", 2, "RECHECKED added=2") and "added_exempt" not in c


def test_a_failed_exemption_measurement_keeps_the_other_added_markers(tmp_path):
    """the gap session of the clock-artefact exemption fails: a real added marker beside the artefact still FAILs the sign-off;
    an artefact alone stays as unmeasured (router record plus warning)"""
    k = Kit(tmp_path)
    k.router()
    odb(k.base / "6_final.odb", drc=CLK_ARTEFACT + MARK % 1, master="INV_L", special=("a",))
    rec, c = k.signoff(env=dict(FAKE_RC_GAPS="1"))
    assert (c["verdict"], c["count"], c["binding"]) == ("FAIL", 2, "RECHECKED added=2") and "added_exempt" not in c
    k = Kit(tmp_path / "b")
    k.router()
    odb(k.base / "6_final.odb", drc=CLK_ARTEFACT, master="INV_L", special=("a",))
    rec, c = k.signoff(env=dict(FAKE_RC_GAPS="1"))
    unmeasured(rec, c, 0, "geometry digest did not run")


def test_the_warning_says_edited_only_when_an_edit_is_known(tmp_path):
    import route_sweep as RS
    k = Kit(tmp_path)
    odb(k.base / "6_final.odb")
    rec, c = k.signoff(env=dict(OT_ROUTE_BIND="off"))
    assert c["warn"].startswith("route binding not established (off") and RS.row("p", rec, True) is None
    k.router()
    odb(k.base / "6_final.odb", master="INV_L")
    rec, c = k.signoff(env=dict(FAKE_RC_AFTER="1"))                        # the digest differs, then check_drc fails
    assert c["warn"] == "edited after route, DRC not re-measured" and RS.row("p", rec, True)


def test_the_flows_own_output_is_not_digested(tmp_path):
    """the ordinary sign-off: router database anchored, fill checkpoint as logged, 6_final.odb from the report step -> no container"""
    k = Kit(tmp_path, errors=2)
    k.router()
    fill = odb(k.base / "6_1_fill.odb", fillers=2)
    (k.logs / "6_1_fill.log").write_text("6_1_fill                  .odb           31           1519 %s\n" % hashlib.sha1(fill.read_bytes()).hexdigest()[:20])
    f = odb(k.base / "6_final.odb", fillers=2, drc=MARK % 1)
    (k.logs / "6_report.log").write_text("6_report                                 40            405                  N/A\n")
    rec, c = k.signoff()
    assert (c["verdict"], c["count"], c["binding"]) == ("FAIL", 2, "FLOW-UNEDITED") and "warn" not in c and not k.sessions()
    assert "no sign of an edit" in c["note"] and not list(k.base.glob("route_binding*"))
    os.utime(f, (time.time() + 60,) * 2)                                   # written after the flow's report step: compared as before
    rec, c = k.signoff()
    assert c["binding"] == "BOUND-GEOMETRY" and k.sessions() == ["/w/route_digest.py"]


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
            (kit / "out/digest.json").write_text(json.dumps(dict(schema="opentallas.route_digest.v2", equal=True, wire_form=form)))
        return rc
    form = dict(seed={"nets": {}}, final={"nets": {}})
    d = RB.Session(kit / "out", "img", "docker", runner, 8).digest(seed, final, "a" * 64)
    assert d["equal"] and seen[-1] == 0 and (cache or seen == [0])
    form = dict(seed={"nets": {}}, final=None)                # a digest that did not look at both databases is no digest
    with pytest.raises(RuntimeError, match="wire form"):
        RB.Session(kit / "out", "img", "docker", runner, 8).digest(seed, final, "a" * 64)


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


def test_a_new_kit_whose_hook_cannot_be_wrapped_is_reported_and_still_generated(tmp_path, capsys):
    import route_prehook as RP
    (tmp_path / "config.mk").write_text("export POST_DETAIL_ROUTE_TCL = $(HOOKS)/a.tcl\n")
    assert RP.wrap_new_kit(tmp_path)["status"] == "unwrappable" and "OT_PREHOOK unwrappable" in capsys.readouterr().out
    src = (HERE.parent / "run_abi3_physical.py").read_text()
    assert re.search(r"\n    wrap_post_route_hook\(case\)", src)                     # not only under floorplan step hooks


@pytest.mark.parametrize("prehook", [True, False])
def test_a_late_eco_pass_leaves_a_router_receipt_the_signoff_verifies(tmp_path, prehook, monkeypatch):
    import eco_loop as E
    import route_bind as RB
    probed = []
    monkeypatch.setattr(RB, "obstruction_count", lambda odb, image, **kw: probed.append((Path(odb).name, image, kw.get("docker"))) or 0)
    monkeypatch.setattr(E, "docker", lambda: "DK")
    k = Kit(tmp_path, config="export POST_DETAIL_ROUTE_TCL = /work/edit.tcl\n")
    (k.kit / "edit.tcl").write_text("set x 1\n")
    p = odb(k.base / "5_2_route.odb", extra_path="NEW M2 ( 270 135 ) RECT ( -23 -9 0 9 )")     # as the hook left it
    if prehook:
        q = odb(k.base / "5_2_route.prehook.odb")
        k.log(p, "[INFO DRT-0199]   Number of violations = 0.\n", prehook=q)
    else:
        k.log(p)
    got = E.pass_route_receipt(k.kit)
    if not prehook:
        assert "edits and no pre-hook" in got["skipped"]
        return
    assert got["odb"].endswith("5_2_route.prehook.odb") and got["drc"] == 0
    assert probed == [("5_2_route.prehook.odb", E.kit_image(k.kit, E.IMAGE), "DK")]       # `odb` (the receipted file), not 5_2_route.odb
    e = RB.receipts(k.base)[0]
    assert e["obstructions"] == 0 and RB.verified_entry(k.base, e)                         # eco_loop measures the count it passes
    f = odb(k.base / "6_final.odb", fillers=1)
    rec, c = k.signoff()
    assert (c["verdict"], c["binding"]) == ("PASS", "BOUND-GEOMETRY") and drc_clear(rec)
    seed = RB.find_seed(k.base, k.kit)[0]
    assert seed and seed["path"].endswith("prehook.odb")
    src = (HERE / "eco_loop.py").read_text()
    assert src.index("wrap_pass_hook(pd)\n        with GrtWatch") < src.index('it.setdefault("route_receipt", {})[v] = pass_route_receipt(pd)')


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
    k, f = noseed(tmp_path, iter0=CLK_ARTEFACT)
    rec, c = k.signoff()
    assert set(c["untapered"]) == {"final_nets", "final_segments"}
    tcl = (k.out / "route_binding/iter0.tcl").read_text()
    assert "write_def /w/top.def" in tcl and "set top auto" in tcl and RB.timeout_s(10 ** 6) < RB.timeout_s(10 ** 9) <= 24 * 3600


# ---- a refreshed signoff.py and its new modules ---------------------------------------------------------------------
NEW_FILES = ("route_bind.py", "route_bind_need.py", "route_digest.py", "route_geom.py", "route_rule.py", "route_prehook.py", "post_edit_drc.py")


def old_kit_tools(tmp_path):
    """the sign-off tools of a kit generated before the binding, after the index pass replaced its signoff.py alone"""
    import signoff as S
    d = tmp_path / "tools"
    S.copy_signoff_bundle(d)
    for n in NEW_FILES:
        (d / n).unlink()
    shutil.rmtree(d / "__pycache__", ignore_errors=True)
    return d


@pytest.mark.parametrize("errors", [0, 2])
def test_a_signoff_without_its_binding_modules_keeps_the_router_verdict_and_says_so(tmp_path, errors):
    import signoff as S
    import route_rule as R
    k = Kit(tmp_path, errors=errors)
    k.router()
    odb(k.base / "6_final.odb")
    tools = old_kit_tools(tmp_path)
    rec, c = k.signoff(tools=tools)
    assert unmeasured(rec, c, errors, "No module named 'route_bind'")
    assert S.ROUTE_WARN == R.WARN and set(S.ROUTE_BINDING_BUNDLE) == set(NEW_FILES)
    with pytest.raises(ValueError, match="route_bind.py"):                   # a bundle COPY from such a tree stays refused
        S.copy_signoff_bundle(tmp_path / "copy", source=tools)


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
def test_nothing_enforces_a_binding_outside_the_drc_measurement():
    """no cutover, no export hold, no count gate, no re-sign queue, no resubmit for memory"""
    ap = HERE.parent / "autopilot"
    for f in ("auto_export.py", "count_hourly.py", "auto_resign.py", "autopilot.py", "kit_wave.py", "signoff_chain.py"):
        text = (ap / f).read_text()
        assert not re.search(r"route_rule|recheck_need|RECHECK_MEM|binding_hold", text), f
    for f in HERE.glob("route_*.py"):
        assert not re.search(r"CUTOVER|def gate\(|def refusal\(|enforced", f.read_text()), f.name


def test_the_sweep_lists_signed_records_that_were_not_re_measured(tmp_path):
    def rec(d, verdict, warn):
        d.mkdir(parents=True)
        drc = dict(verdict="PASS", count=0, binding="UNBOUND", reason="why", odb_sha256="a" * 64, **({"warn": "edited after route, DRC not re-measured"} if warn else {}))
        (d / "signoff.json").write_text(json.dumps(dict(name=d.name, verdict=verdict, generated="2026-12-04T00:00:00-08:00", checks=dict(drc=drc))))
    rec(tmp_path / "k/a/signoff", "SIGNED", True)
    rec(tmp_path / "k/b/signoff", "SIGNED", False)
    rec(tmp_path / "k/c/signoff", "NOT SIGNED", True)
    (tmp_path / "k/d").mkdir()
    (tmp_path / "k/d/signoff.json").write_text("{broken")
    (tmp_path / "INDEX.tsv").write_text("die\tmeta\ns81\t%s\n" % (tmp_path / "k/a/signoff/signoff.json"))
    before = {p: p.stat().st_mtime_ns for p in tmp_path.rglob("*")}
    run = lambda *a: subprocess.run([sys.executable, "-I", str(HERE / "route_sweep.py"), *map(str, a)], capture_output=True, text=True, check=True)
    r = run(tmp_path / "k")
    rows = [x.split("\t") for x in r.stdout.splitlines()[1:]]
    assert [x[1] for x in rows] == ["signoff"] and rows[0][0].endswith("a/signoff/signoff.json") and "1 unreadable" in r.stderr
    assert len(run("--all", tmp_path / "k").stdout.splitlines()) == 3
    assert len(run("--index", tmp_path / "INDEX.tsv").stdout.splitlines()) == 2
    assert {p: p.stat().st_mtime_ns for p in tmp_path.rglob("*")} == before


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


def test_the_router_receipt_carries_the_open_and_checked_net_counts(tmp_path):
    """R84: a repair that lost wires passes every marker count; the receipt now carries the open-net check's numbers (None when not measured)"""
    import route_bind as RB
    k = Kit(tmp_path)
    p = odb(k.base / "6_final.odb")
    (tmp_path / "r.rpt").write_text("")
    (tmp_path / "r.log").write_text("routed\n[INFO DRT-0199]   Number of violations = 0\n")
    RB.router_receipt(p, tmp_path / "r.rpt", "t", tmp_path / "r.log", antenna=0, obstructions=0, open_nets=0, nets_checked=1234)
    e = json.loads((k.base / "route_binding.json").read_text())["entries"][-1]
    assert (e["open_nets"], e["nets_checked"]) == (0, 1234)
    RB.router_receipt(p, tmp_path / "r.rpt", "t2", tmp_path / "r.log", antenna=0, obstructions=0)                 # not measured: None, never 0
    e = json.loads((k.base / "route_binding.json").read_text())["entries"][-1]
    assert (e["open_nets"], e["nets_checked"]) == (None, None)
    import re
    src = (HERE / "route_bind.py").read_text()
    assert re.search(r'open_nets=o\["open"\], nets_checked=o\.get\("checked"\)[,)]', src)                       # check_only passes the open check's numbers



# ---- 12-22 memory floor follows the measurement (COORD urgent): (database MB, peak GB) of finished `route_bind.py check` jobs, rc 0 / 1 / 3
MEASURED_CHECK_PEAKS = [(107, 14.43), (110, 8.28), (113, 9.04), (132, 10.24), (132, 10.55), (189, 17.56), (493, 26.52), (674, 18.09), (674, 18.12), (829, 27.38), (829, 28.74), (829, 28.87), (848, 24.3), (848, 25.14), (848, 25.21), (849, 24.45), (867, 28.08), (867, 29.26), (933, 28.57), (949, 28.89), (987, 20.15), (987, 22.01), (992, 25.37), (997, 28.96), (998, 28.5), (1002, 25.93), (1003, 25.93), (1027, 27.81), (1049, 26.4), (1049, 28.27), (1053, 26.18), (1094, 27.25), (1169, 22.25), (1169, 22.65), (1169, 22.72), (1326, 29.63), (1326, 29.64), (1326, 31.38), (1326, 32.33), (1425, 35.31), (1567, 29.37), (1706, 35.29), (1789, 24.16), (1853, 39.45), (1902, 39.05), (1902, 39.68), (1913, 41.95), (1913, 42.97), (1943, 41.03), (1943, 41.19), (1943, 42.81), (2007, 38.51), (2082, 42.41), (2111, 43.55), (2315, 38.74)]


def test_the_floor_has_a_clear_margin_over_every_measured_peak_and_is_not_inflated():
    import route_bind as RB
    for mb, peak in MEASURED_CHECK_PEAKS:
        need = max(RB.need_gb(k, mb * 10 ** 6) for k in ("digest", "check_drc", "iter0"))
        assert need >= 1.15 * peak, (mb, peak, need)         # 12-24 (COORD): headroom 15 % over the measured peak, no more
        assert need <= 3.0 * peak or mb < 300, (mb, peak, need)    # and not the old 4-5x (64 / 128 GB for a 27 GB peak)


def test_a_1094_mb_database_fits_a_72_gb_job_and_a_huge_one_still_asks_for_a_lot():
    import route_bind as RB
    for kind in ("digest", "check_drc", "iter0"):
        assert RB.need_gb(kind, 1094 * 10 ** 6) <= 72
    assert RB.need_gb("iter0", 2112 * 10 ** 6) <= 72 and RB.need_gb("iter0", 5_000_000_000) >= 128    # scaled by size above 2 GB


def test_the_floor_never_falls_with_the_size():
    import route_bind as RB
    for kind in ("digest", "check_drc", "iter0"):
        v = [RB.need_gb(kind, mb * 10 ** 6) for mb in range(1, 6000, 7)]
        assert v == sorted(v), kind


def test_recheck_timeout_is_a_state_not_a_verdict(monkeypatch, tmp_path, capsys):
    # a re-check killed by its wall-time limit must end as TIMEOUT (exit 4, no OK line, no receipt), never as router-failed / a verdict
    import route_bind as RB
    def boom(cmd, **kw):
        raise subprocess.TimeoutExpired(cmd, kw.get("timeout"))
    monkeypatch.setattr(RB.subprocess, "call", boom)
    s = RB.Session(tmp_path, "img", "docker", RB.run_logged, 8)
    with pytest.raises(RB.RecheckTimeout) as e:
        s.run("check", [], [])
    assert str(e.value).startswith("TIMEOUT:") and "not a verdict" in str(e.value)
    odb = tmp_path / "x.odb"
    odb.write_bytes(b"x")

    def to(*a, **k):
        raise RB.RecheckTimeout("TIMEOUT: the check session was killed after its 7 s limit")
    monkeypatch.setattr(RB, "check_only", to)
    rc = RB.run_check(types.SimpleNamespace(odb=str(odb), image="i", docker="d", base_odb=None, base_sha256=None))
    out = capsys.readouterr().out
    assert rc == 4 and out.startswith("ROUTE_BIND TIMEOUT ") and "ROUTE_BIND OK" not in out and "REFUSED" not in out


def test_recheck_timeout_env_replaces_the_formula(monkeypatch):
    import route_bind as RB
    monkeypatch.setenv("OT_RECHECK_TIMEOUT_S", "123")
    assert RB.timeout_s(10 ** 12) == 123.0
    monkeypatch.delenv("OT_RECHECK_TIMEOUT_S")
    assert RB.timeout_s(10 ** 12) == 24 * 3600


def test_demand_is_115_percent_of_the_measured_peaks_not_the_old_150_percent():
    """12-24 COORD cases: a 1,800 MB database asked 64 and a 1,348 MB one 54 against peaks of 35-40 GB; FLEET-FIX's fleet-wide max of 45 GB is covered with 15 %"""
    import route_bind as RB
    d = lambda mb: max(RB.need_gb(k, mb * 10 ** 6) for k in ("digest", "check_drc", "iter0"))      # noqa: E731
    assert d(1348) == 42 and d(1800) == 52 and d(2000) == 52 and d(1000) == 34
    assert d(1348) >= 1.15 * 35.0 and d(1800) >= 1.15 * 45.0 and d(1000) >= 1.15 * 29.0 and d(2100) >= 1.15 * 43.6
    assert d(1800) <= 1.15 * 45.0 + 1 and d(1348) <= 1.15 * 36.5 + 1                                   # and not more than that (the old 54 / 64 would fail here)
    assert d(2100) > d(2000) and RB.need_gb("iter0", 3_600_000_000) == 94


def twin(tmp_path, drc=0, final="", extra_path="NEW M2 ( 270 135 ) RECT ( -23 -9 0 9 )", tech=True, **kw):
    """a base with no router report at all: the signed database beside its routed twin and the twin's router receipt.  The signed
    database differs from the twin in its technology (a spacing value), as after the QC lane cores' spacing restore (12-27)."""
    import route_bind as RB
    k = Kit(tmp_path)
    (k.logs / "5_2_route.json").unlink()
    (k.reports / "5_route_drc.rpt").unlink()
    seed = odb(k.base / "5_2_route.odb.routed", **kw)
    text = "".join(MARK % i for i in range(1, drc + 1))
    (tmp_path / "r.rpt").write_text(text)
    (tmp_path / "r.log").write_text("routed\n[INFO DRT-0199]   Number of violations = %d\n" % drc)
    RB.router_receipt(seed, tmp_path / "r.rpt", "t", tmp_path / "r.log", antenna=0, obstructions=0)
    p = odb(k.base / "6_final.odb", drc=final, **kw)
    if tech:
        d = json.loads(p.read_text())
        d["tech"] = d["tech"].replace("SPACING 0.018", "SPACING 0.025", 1)
        p.write_text(json.dumps(d))
    return k


NO_ITER0 = dict(OT_ROUTE_BIND_ITER0="0")


def test_without_a_report_the_seed_receipt_count_is_the_base_of_the_recheck(tmp_path):
    k = twin(tmp_path)
    rec, c = k.signoff(env=NO_ITER0)
    assert (c["verdict"], c["count"], c["binding"]) == ("PASS", 0, "RECHECKED added=0") and drc_clear(rec), c
    assert rec["route"]["binding"]["report_source"] == "seed receipt" and c["seed"]["sha256"] != c["odb_sha256"]


def test_the_seed_receipt_count_is_counted_and_not_read_as_zero(tmp_path):
    rec, c = twin(tmp_path, drc=2).signoff(env=NO_ITER0)
    assert (c["verdict"], c["count"]) == ("FAIL", 2) and blocked(rec), c


def test_seed_receipt_red_controls_added_marker_and_open_net(tmp_path):
    rec, c = twin(tmp_path / "marker", final=MARK % 1).signoff(env=NO_ITER0)
    assert (c["verdict"], c["count"], c["added"]) == ("FAIL", 1, 1) and blocked(rec), c
    k = twin(tmp_path / "open")
    odb(k.base / "6_final.odb", wire_a="+ ROUTED M2 ( 54 135 ) VIA12\n  NEW M2 ( 54 135 ) ( 150 * )\n  NEW M2 ( 270 135 ) VIA12")
    rec, c = k.signoff(env=NO_ITER0)
    assert (c["verdict"], c["count"], c["open_nets"]) == ("FAIL", 1, 1) and blocked(rec), c


@pytest.mark.parametrize("what", ["report", "count", "field", "other_db"])
def test_seed_receipt_refused_stays_not_run(tmp_path, what):
    k = twin(tmp_path)
    f = k.base / "route_binding.json"
    d = json.loads(f.read_text())
    if what == "report":                                    # the report is no longer the one the receipt names
        next(k.base.glob("route_binding.*.drc.rpt")).write_text(MARK % 1)
    elif what == "count":
        d["entries"][0]["drc"] = 1
    elif what == "field":
        del d["entries"][0]["obstructions"]
    else:                                                   # the twin on disk is not the database the receipt describes
        odb(k.base / "5_2_route.odb.routed", master="INV_L")
    f.write_text(json.dumps(d))
    rec, c = k.signoff(env=NO_ITER0)
    assert c["verdict"] == "NOT RUN" and c["count"] is None and blocked(rec), c
