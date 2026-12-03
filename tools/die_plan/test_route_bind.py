"""SIGNOFF-INTEG A 12-03: the sign-off's DRC record must describe the exact database it signs.

The sign-off tests run `signoff.py run` itself with a fake docker: a fake database is a JSON file {def, lef, tech, drc}, the fake
geometry-digest session runs the real route_digest.result on it and the fake check_drc session writes its "drc" text.  No OpenROAD."""
import hashlib
import json
import os
import stat
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent

TECH = "LAYER M1\n    TYPE ROUTING ;\nEND M1\nLAYER V1\n    TYPE CUT ;\nEND V1\nLAYER M2\n    TYPE ROUTING ;\nEND M2\n"


def macro(name, cls="CORE", pins=("A", "SIGNAL"), layer="M1"):
    return ("MACRO %s\n    CLASS %s ;\n    ORIGIN 0 0 ;\n    SIZE 0.108 BY 0.27 ;\n    PIN %s\n        USE %s ;\n        PORT\n"
            "            LAYER %s ;\n              RECT  0 0.261 0.108 0.279 ;\n        END\n    END %s\nEND %s\n"
            % (name, cls, pins[0], pins[1], layer, pins[0], name))


LEF = macro("INV_R") + macro("INV_L") + macro("FILL", "CORE SPACER", ("VDD", "POWER"))
MARK = "violation type: Lef58EolKeepOut\n\tsrcs: net:o[38] net:o[18]\n\tbbox = (32.2380, 0.%d) - (32.2810, 0.4560) on Layer M4\n"
SAME_LINE_END = "violation type: Metal Spacing\n\tsrcs: net:a\n\tbbox = (1.0000, 2.0000) - (1.1000, 2.0000) on Layer M3\n"


def deff(master="INV_R", extra_path="", fillers=0, order=False, nets_extra=""):
    comps = ["- u1 %s + PLACED ( 0 0 ) N ;" % master, "- u2 INV_R + PLACED ( 216 0 ) N ;"]
    comps += ["- FILLER_%d FILL + SOURCE DIST + PLACED ( %d 270 ) N ;" % (i, 540 + 108 * i) for i in range(fillers)]
    nets = ["- a ( u1 A ) ( u2 A ) + USE SIGNAL\n  + ROUTED M2 ( 100 100 ) ( * 500 )\n  NEW M2 ( 100 500 ) ( 400 * ) %s ;" % extra_path,
            "- b ( u2 A ) + USE SIGNAL + ROUTED M2 ( 900 100 ) ( 900 200 ) ;"]
    if order:
        comps.reverse()
        nets.reverse()
        nets = [n.replace("- a ( u1 A ) ( u2 A )", "- a ( u2 A ) ( u1 A )").replace(
            "ROUTED M2 ( 100 100 ) ( * 500 )\n  NEW M2 ( 100 500 ) ( 400 * ) ", "ROUTED M2 ( 100 500 ) ( 400 500 )\n  NEW M2 ( 100 100 ) ( 100 500 )") for n in nets]
    special = "- VDD ( * VDD ) + USE POWER + ROUTED M1 18 + SHAPE FOLLOWPIN ( 0 270 ) ( 900 * ) ;"
    return ("VERSION 5.8 ;\nUNITS DISTANCE MICRONS 1000 ;\nDESIGN x ;\nDIEAREA ( 0 0 ) ( 2000 2000 ) ;\n"
            "ROW r s 0 0 N DO 1 BY 1 STEP 54 0 ;\nCOMPONENTS %d ;\n%s\nEND COMPONENTS\nSPECIALNETS 1 ;\n%s\nEND SPECIALNETS\n"
            "NETS %d ;\n%s\n%s\nEND NETS\nEND DESIGN\n" % (len(comps), "\n".join(comps), special, len(nets), "\n".join(nets), nets_extra))


def odb(path, drc="", **kw):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(dict(def_=deff(**kw), lef=LEF, tech=TECH, drc=drc)))
    return path


FAKE = r'''#!/usr/bin/env python3
import json, sys
sys.path.insert(0, %(here)r)
a = sys.argv[1:]
mounts = {}
for i, x in enumerate(a):
    if x == "--mount":
        m = dict(kv.split("=", 1) for kv in a[i + 1].split(",") if "=" in kv)
        mounts[m["target"]] = m["source"]
script = a[-1]
if not script.startswith("/w/"):
    sys.exit(0)                                   # a timing corner session: nothing to measure here
open(%(calls)r, "a").write(script + "\n")
def load(p):
    d = json.load(open(mounts[p]))
    return d
w = mounts["/w"]
if script.endswith("route_digest.py"):
    import route_digest as RD
    s, f = load("/in/seed.odb"), load("/in/final.odb")
    res = RD.result((s["def_"].splitlines(), s["lef"], s["tech"]), (f["def_"].splitlines(), f["lef"], f["tech"]))
    json.dump(res, open(w + "/digest.json", "w"))
else:
    tag = script[3:-4]
    open(w + "/%%s.drc.rpt" %% tag, "w").write(load("/in/%%s.odb" %% tag)["drc"])
    print("OT_CHECK_DRC_DONE")
'''


class Kit:
    """kit/{config.mk,constraint.sdc, run/{results,logs,reports}/asap7/x/base}"""

    def __init__(self, tmp, errors=0):
        self.kit = tmp / "kit"
        r = self.kit / "run"
        self.base, self.logs = r / "results/asap7/x/base", r / "logs/asap7/x/base"
        self.base.mkdir(parents=True)
        self.logs.mkdir(parents=True)
        (self.kit / "config.mk").write_text("export DESIGN_NAME = x\n")
        (self.kit / "constraint.sdc").write_text("create_clock -name clk -period 833 [get_ports clk]\n")
        (self.logs / "5_2_route.json").write_text(json.dumps({"detailedroute__route__drc_errors": errors,
                                                              "detailedroute__antenna__violating__nets": 0}))
        self.calls = tmp / "calls.txt"
        self.docker = tmp / "docker.py"
        self.docker.write_text(FAKE % dict(here=str(HERE), calls=str(self.calls)))
        self.docker.chmod(self.docker.stat().st_mode | stat.S_IXUSR)
        self.n = 0
        self.tmp = tmp

    def router(self, **kw):
        """5_2_route.odb as the router wrote it: its sha1 goes into the route log, as ORFS flow.sh prints it"""
        p = odb(self.base / "5_2_route.odb", **kw)
        h = hashlib.sha1(p.read_bytes()).hexdigest()[:20]
        (self.logs / "5_2_route.log").write_text("Log                       Ext     Elapsed/s Peak Memory/MB sha1sum result [0:20)\n"
                                                 "5_2_route                 .odb           83           2642 %s\n" % h)
        return p

    def signoff(self):
        self.n += 1
        out = self.tmp / ("out%d" % self.n)
        env = dict(os.environ, OT_SIGNOFF_PROFILE="minimal", OT_AUTO_EXPORT="0", OT_NOMCAP="0", OT_FLOW_TAG="flow-20261203-a")
        subprocess.run([sys.executable, str(HERE / "signoff.py"), "run", "--base", str(self.base), "--kit", str(self.kit), "--out", str(out),
                        "--docker", "%s %s" % (sys.executable, self.docker)], env=env, capture_output=True, text=True, timeout=300)
        rec = json.loads((out / "signoff.json").read_text())
        return rec, rec["checks"]["drc"]

    def sessions(self):
        return self.calls.read_text().split() if self.calls.exists() else []


def blocked(rec):
    return rec["verdict"] != "SIGNED" and any(r.startswith("drc:") for r in rec["reasons"])


def drc_clear(rec):
    return not any(r.startswith("drc:") for r in rec["reasons"])


def test_edited_database_with_a_zero_report_is_rechecked_and_the_added_markers_counted(tmp_path):
    k = Kit(tmp_path)
    k.router(drc=SAME_LINE_END)
    odb(k.base / "6_final.odb", drc=SAME_LINE_END + MARK % 1 + MARK % 2 + MARK % 3, extra_path="NEW M2 ( 400 500 ) RECT ( -23 -9 0 9 )", fillers=2)
    rec, c = k.signoff()
    assert c["verdict"] == "FAIL" and c["count"] == 3 and blocked(rec)
    assert c["binding"] == "RECHECKED added=3" and c["seed"]["sha256"] and c["odb_sha256"]
    assert Path(c["added_markers"]).read_text().count("violation type") == 3
    assert json.loads((k.logs / "5_2_route.json").read_text())["detailedroute__route__drc_errors"] == 0     # report untouched
    assert k.sessions() == ["/w/route_digest.py", "/w/seed.tcl", "/w/final.tcl"]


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
    assert k.sessions() == ["/w/route_digest.py"]


def test_master_only_change_triggers_the_recheck(tmp_path):
    k = Kit(tmp_path)
    k.router()
    odb(k.base / "6_final.odb", master="INV_L")
    rec, c = k.signoff()
    assert c["binding"] == "RECHECKED added=0" and c["verdict"] == "PASS" and drc_clear(rec)
    assert "/w/final.tcl" in k.sessions()


def test_no_checkpoint_and_no_receipt_is_not_run_and_blocks(tmp_path):
    k = Kit(tmp_path)
    odb(k.base / "6_final.odb")
    rec, c = k.signoff()
    assert c["verdict"] == "NOT RUN" and c["count"] is None and c["binding"] == "UNBOUND" and blocked(rec)
    assert "not bound to the final database (no route checkpoint, no binding receipt)" in c["reason"]
    assert rec["route"]["drc"] is None


def test_replaced_router_checkpoint_is_not_a_seed(tmp_path):
    k = Kit(tmp_path)
    k.router()
    p = odb(k.base / "5_2_route.odb", extra_path="NEW M2 ( 400 500 ) RECT ( -23 -9 0 9 )")      # edited in place, report kept
    (k.base / "6_final.odb").write_bytes(p.read_bytes())
    rec, c = k.signoff()
    assert c["verdict"] == "NOT RUN" and blocked(rec) and "not the router's own output" in c["reason"]


def test_the_router_original_kept_beside_the_edit_is_found(tmp_path):
    k = Kit(tmp_path)
    p = k.router()
    p.rename(k.base / "5_2_route.odb.orig")
    e = odb(k.base / "5_2_route.odb", extra_path="NEW M2 ( 400 500 ) RECT ( -23 -9 0 9 )", drc=MARK % 1)
    (k.base / "6_final.odb").write_bytes(e.read_bytes())
    rec, c = k.signoff()
    assert c["binding"] == "RECHECKED added=1" and c["verdict"] == "FAIL" and c["seed"]["path"].endswith("5_2_route.odb.orig")


def receipt(k, sha, **kw):
    (k.base / "route_binding.json").write_text(json.dumps(dict(schema="opentallas.route_binding.v1", entries=[
        dict(dict(kind="router", odb_sha256=sha, drc=0, tool="t"), **kw)])))


def test_receipt_for_other_bytes_is_not_run(tmp_path):
    k = Kit(tmp_path)
    odb(k.base / "6_final.odb")
    receipt(k, "0" * 64)
    rec, c = k.signoff()
    assert c["verdict"] == "NOT RUN" and blocked(rec)


def test_receipt_for_these_bytes_binds(tmp_path):
    k = Kit(tmp_path)
    p = odb(k.base / "6_final.odb")
    receipt(k, hashlib.sha256(p.read_bytes()).hexdigest())
    rec, c = k.signoff()
    assert (c["verdict"], c["binding"]) == ("PASS", "BOUND-RECEIPT") and drc_clear(rec)


def test_resign_after_the_checkpoint_is_gone_uses_the_previous_record_of_the_same_bytes(tmp_path):
    k = Kit(tmp_path)
    p = k.router()
    f = odb(k.base / "6_final.odb", fillers=1)
    rec, _ = k.signoff()
    first = k.kit / "signoff"
    first.mkdir()
    (first / "signoff.json").write_text(json.dumps(rec))
    p.unlink()
    (k.base / "route_binding.json").unlink()                    # the record alone is enough
    rec, c = k.signoff()
    assert (c["verdict"], c["binding"]) == ("PASS", "BOUND-RECEIPT") and drc_clear(rec)
    odb(f, fillers=1, master="INV_L")                            # other bytes: the old record no longer counts
    (k.base / "route_binding.json").unlink(missing_ok=True)
    rec, c = k.signoff()
    assert c["verdict"] == "NOT RUN" and blocked(rec)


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


# ---- the digest itself ----------------------------------------------------------------------------------------------
def result(a, b, **kw):
    import route_digest as RD
    return RD.result((a.splitlines(), LEF, TECH), (b.splitlines(), LEF, TECH), **kw)


def test_digest_ignores_object_and_path_order():
    r = result(deff(), deff(order=True))
    assert r["equal"] and r["seed_digest"] == r["final_digest"]


@pytest.mark.parametrize("change,category", [
    (dict(master="INV_L"), "instances"),
    (dict(extra_path="NEW M2 ( 400 500 ) RECT ( -23 -9 0 9 )"), "nets"),
    (dict(extra_path="NEW M2 ( 400 500 ) VIA23"), "nets"),
    (dict(nets_extra="- c ( u1 A ) + USE SIGNAL ;"), "nets")])
def test_digest_sees_every_geometry_or_master_change(change, category):
    r = result(deff(), deff(**change))
    assert not r["equal"] and category in r["difference"]


def test_digest_counts_benign_fillers_and_keeps_any_filler_that_touches_signal_metal():
    r = result(deff(), deff(fillers=2))
    assert r["equal"] and r["added_fillers"] == 2
    r = result(deff(), deff(fillers=2), low_signal=[(560, 531, 580, 549)])      # M1 signal metal on the first filler's rail
    assert not r["equal"] and r["added_fillers"] == 1 and "instances" in r["difference"]


def test_digest_never_drops_a_removed_instance_or_a_filler_with_high_metal():
    r = result(deff(fillers=1), deff())
    assert not r["equal"]
    import route_digest as RD
    lef = macro("INV_R") + macro("FILL", "CORE SPACER", ("VDD", "POWER"), layer="M2")
    r = RD.result((deff().splitlines(), lef, TECH), (deff(fillers=1).splitlines(), lef, TECH))
    assert not r["equal"] and r["added_fillers"] == 0


def test_tool_bundle_carries_the_binding_files(tmp_path):
    import signoff as S
    names = S.copy_signoff_bundle(tmp_path / "b")
    assert {"route_bind.py", "route_digest.py", "post_edit_drc.py"} <= set(names)
