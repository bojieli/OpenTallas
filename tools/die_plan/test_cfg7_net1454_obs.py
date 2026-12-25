"""CFG7-NET1454 12-16 (S81-NOMOVER): the kit view of ot_s81_cfg7_seq_bfp must obstruct M5 over the signed child's own net1454
segment (x 4.476, y 30.204 .. 30.876 um), whatever happened to its clk[0] port.

pv291547b4 shorted M5 on net1454 and three more col_h9_r2 routes started on the same abstract (sha c480e4ed3a22: one clk[0] stub
port, 445 M5 OBS rects, none over the window).  clock_pin_reconcile (Rule A) could not have saved them: it emits that OBS only for
a port it removes or cuts back, and only where the plan carries the key, and the kit view has no false port left to strip --
view_lef.repair_cfg7_clock_port deletes it when the macro LEF is staged (verified on the real files: repair(117d2223) == c480e4ed,
repair(4af60998) == 6e0fd4d7, the two published copies with no M5 over net1454).  Rule C runs unconditionally instead.
"""
import copy
import hashlib
import json
from pathlib import Path

import pytest

import clock_pin_access as C
import gen_phys
import kit_gen_lint as GL
import rows_s81_col_bftgeneric as R
import schema
from test_g2 import PAIR

MASTER = C.NET1454["master"]
PINS = Path(__file__).resolve().parents[2] / R.PINS[MASTER]
STUB = "        RECT  15.108 30 15.156 30.48 ;\n"            # the real 0.048 x 0.480 clk[0] port of the signed child
FALSE = "        RECT  4.464 29.365 15.96 30.899 ;\n"        # the port the signed child does not have (4af60998 style)
# the real c480e4ed / 6e0fd4d7 M5 obstruction nearest the window: it stops at y 29.365, right below it
BELOW = "    LAYER M5 ;\n      RECT 4.464 28.453 15.48 29.365 ;\n"
COVER = "    LAYER M5 ;\n      RECT %s ;\n" % C.NET1454["rect_um"]


def lef(ports, obs=BELOW, macro=MASTER):
    body = "".join("    PORT\n      LAYER M5 ;\n%s    END\n" % p for p in ports)
    return ("MACRO %s\n  SIZE 30.24 BY 60.48 ;\n  PIN clk[0]\n    DIRECTION INPUT ;\n    USE SIGNAL ;\n%s  END clk[0]\n"
            "  OBS\n    LAYER M4 ;\n      RECT 0 0 1 1 ;\n%s  END\nEND %s\n" % (macro, body, obs, macro))


def stage(tmp_path, text, name=MASTER + ".lef"):
    kd = tmp_path / "kit"
    (kd / "macros").mkdir(parents=True, exist_ok=True)
    (kd / "macros" / name).write_text(text)
    return kd, kd / "macros" / name


def obs_count(text):
    return text.count(C.NET1454["rect_um"])


def test_the_counted_rect_really_covers_the_window():
    x0, y0, x1, y1 = (round(float(v) * 1000) for v in C.NET1454["rect_um"].split())
    assert x0 <= C.NET1454["x_nm"] <= x1 and y0 <= C.NET1454["y0_nm"] and C.NET1454["y1_nm"] <= y1
    assert C.net1454_covered(lef([STUB], obs=COVER)) is True
    assert C.net1454_covered(lef([STUB])) is False
    assert C.net1454_covered(lef([STUB], macro="other_m")) is None     # another macro's file: not this rule's business


def test_the_false_clk_port_is_the_rect_rule_c_adds():
    """the CFG7-CLOCK-OPEN rectangle and the Rule C OBS rectangle are the same geometry: view_lef deletes it as a PORT, Rule C
    puts it back as an OBS.  One object, two defects -- an open while it is a port, a short once it is bare metal."""
    import view_lef
    assert FALSE.strip().rstrip(";").split() == ["RECT"] + C.NET1454["rect_um"].split()
    assert view_lef.repair_cfg7_clock_port.__doc__                      # the deleting side, for the reader
    assert C.false_clk_port(lef([STUB, FALSE])) is True
    assert C.false_clk_port(lef([STUB])) is False                       # already repaired
    assert C.false_clk_port(lef([STUB], macro="other_m")) is None        # another macro's file
    # an OBS over the window does not make a view with the false port safe
    assert C.net1454_covered(lef([STUB, FALSE], obs=COVER)) is True and C.false_clk_port(lef([STUB, FALSE], obs=COVER)) is True


def test_the_receipt_names_the_source_bytes_not_the_staged_ones(tmp_path):
    """blocker 2 of the 12-16 review: lef_sha256_before is the POST-REPAIR staged sha, identical in every tree under the one
    repo-relative path, so only the resolved source's sha says which bytes the kit took."""
    src = tmp_path / "tree" / "ot_s81_cfg7_seq_bfp.lef"
    src.parent.mkdir(parents=True)
    src.write_text(lef([STUB, FALSE]))                                  # the source still carries the false port
    kd, f = stage(tmp_path, lef([STUB]))                                # the staged copy is already repaired
    row = C.stage_kit_cfg7_obs(kd, {MASTER: f}, {MASTER: src})[0]
    assert row["source_sha256"] == hashlib.sha256(src.read_bytes()).hexdigest()
    assert row["source_sha256"] != row["lef_sha256_before"] != row["lef_sha256_after"]
    assert row["source_lef"] == str(src)
    # a second tree whose staged copy is byte-identical is told apart only by source_sha256
    kd2, f2 = stage(tmp_path / "two", lef([STUB]))
    src2 = tmp_path / "tree2" / "ot_s81_cfg7_seq_bfp.lef"
    src2.parent.mkdir(parents=True)
    src2.write_text(lef([STUB, FALSE]) + "# a different tree, same path\n")
    row2 = C.stage_kit_cfg7_obs(kd2, {MASTER: f2}, {MASTER: src2})[0]
    assert row2["lef_sha256_before"] == row["lef_sha256_before"]
    assert row2["source_sha256"] != row["source_sha256"]


def test_the_receipt_source_sha_is_none_when_the_source_is_gone(tmp_path):
    kd, f = stage(tmp_path, lef([STUB]))
    row = C.stage_kit_cfg7_obs(kd, {MASTER: f}, {MASTER: tmp_path / "deleted_tree" / "x.lef"})[0]
    assert row["source_sha256"] is None and row["source_lef"].endswith("x.lef")


def test_a_view_with_no_false_port_still_gets_the_obs(tmp_path):
    """c480e4ed style: the strip already happened, so Rule A has nothing to cut and emits no OBS."""
    kd, f = stage(tmp_path, lef([STUB]))
    assert C.stage_kit(kd, {MASTER: PINS})[0]["pins"]["clk[0]"] == dict(kept=1, cut=0, removed=0)
    assert C.net1454_covered(f.read_text()) is False                   # Rule A alone leaves the window open

    rows = C.stage_kit_cfg7_obs(kd, {MASTER: f})
    assert rows[0]["covered_before"] is False and rows[0]["added"] is True and rows[0]["covered_after"] is True
    assert rows[0]["lef_sha256_before"] != rows[0]["lef_sha256_after"]
    assert rows[0]["lef_sha256_after"] == hashlib.sha256(f.read_bytes()).hexdigest()
    new = f.read_text()
    assert C.net1454_covered(new) is True and obs_count(new) == 1
    assert COVER in new and "15.108 30 15.156 30.48" in new           # the real clk[0] port is untouched
    assert new.index(C.NET1454["rect_um"]) > new.index("  OBS\n")     # it is an obstruction, not a port

    rec = json.loads((kd / C.RECEIPT).read_text())                     # Rule A rows and Rule C rows live side by side
    assert rec["schema"] == C.SCHEMA and rec["rows"][0]["master"] == MASTER
    assert rec["net1454_obs"] == rows


def test_a_view_that_still_has_the_false_port_gets_it_once(tmp_path):
    """4af60998 style: Rule A cuts the port back and emits the OBS; Rule C must then add nothing."""
    kd, f = stage(tmp_path, lef([STUB, FALSE]))
    assert C.stage_kit(kd, {MASTER: PINS})[0]["pins"]["clk[0]"] == dict(kept=1, cut=1, removed=0)
    after_a = f.read_text()
    assert C.net1454_covered(after_a) is True and obs_count(after_a) == 1

    rows = C.stage_kit_cfg7_obs(kd, {MASTER: f})
    assert rows[0] == dict(master=MASTER, lef=f.name, source_lef="", source_sha256=None, layer="M5", rect_um=C.NET1454["rect_um"],
                           window_nm=[C.NET1454["x_nm"], C.NET1454["y0_nm"], C.NET1454["y1_nm"]],
                           lef_sha256_before=rows[0]["lef_sha256_before"], lef_sha256_after=rows[0]["lef_sha256_before"],
                           covered_before=True, added=False, covered_after=True)
    assert f.read_text() == after_a and obs_count(after_a) == 1


def test_the_obs_step_is_idempotent_on_its_own(tmp_path):
    kd, f = stage(tmp_path, lef([STUB]))
    first = C.stage_kit_cfg7_obs(kd, {MASTER: f})
    text = f.read_text()
    again = C.stage_kit_cfg7_obs(kd, {MASTER: f})
    assert f.read_text() == text and obs_count(text) == 1
    assert again[0]["covered_before"] is True and again[0]["added"] is False
    assert again[0]["lef_sha256_before"] == again[0]["lef_sha256_after"] == first[0]["lef_sha256_after"]


def test_other_masters_are_ignored_and_a_missing_staged_view_is_refused(tmp_path):
    kd, f = stage(tmp_path, lef([STUB], macro="ot_v41_bf_col3_c"), name="ot_v41_bf_col3_c.lef")
    before = f.read_bytes()
    assert C.stage_kit_cfg7_obs(kd, {"ot_v41_bf_col3_c": f}) == []
    assert f.read_bytes() == before and not (kd / C.RECEIPT).exists()
    with pytest.raises(ValueError, match="no staged view"):
        C.stage_kit_cfg7_obs(kd, {MASTER: kd / "macros" / (MASTER + ".lef")})
    with pytest.raises(ValueError, match="no MACRO"):                  # the staged file holds a different macro
        C.stage_kit_cfg7_obs(kd, {MASTER: f})


def test_an_obs_block_with_several_layer_runs_is_read_whole(tmp_path):
    """the real views put M5 rects in many LAYER runs; coverage may be pieced together across them"""
    split = ("    LAYER M5 ;\n      RECT 4.464 29.365 15.96 30.5 ;\n    LAYER M4 ;\n      RECT 0 0 1 1 ;\n"
             "    LAYER M5 ;\n      RECT 4.464 30.4 15.96 30.899 ;\n")
    assert C.net1454_covered(lef([STUB], obs=split)) is True
    gap = split.replace("30.4 15.96", "30.6 15.96")                    # 30.5 .. 30.6 open: not covered
    assert C.net1454_covered(lef([STUB], obs=gap)) is False


def _gen_kit(tmp_path, monkeypatch, lef_text, reconcile=False):
    """a real write_type_kit run that binds the master, with no clock_pin_reconcile key unless asked"""
    tmp_path.mkdir(parents=True, exist_ok=True)
    f = tmp_path / "ot_s81_cfg7_seq_bfp.lef"
    f.write_text(lef_text)
    lib = tmp_path / "ot_s81_cfg7_seq_bfp_tt.lib"
    lib.write_text("library (cfg7_tt) {\n  cell (%s) {\n    area : 200 ;\n  }\n}\n" % MASTER)
    (tmp_path / "ot_s81_cfg7_seq_bfp_ff.lib").write_text(lib.read_text().replace("cfg7_tt", "cfg7_ff"))
    P = schema.Plan(copy.deepcopy(PAIR))
    if reconcile:
        P.types["fa"]["clock_pin_reconcile"] = {MASTER: str(PINS)}
    monkeypatch.setattr(gen_phys, "type_macros",
                        lambda P_, tn, root=None: [("u_r0.u_s1", MASTER, str(f), str(lib), 10.0, 20.0, "R0")])
    return gen_phys.write_type_kit(P, "fa", tmp_path / "out", [], root=tmp_path)


@pytest.mark.parametrize("reconcile", [False, True])
def test_generation_obstructs_the_window_with_and_without_the_reconcile_key(tmp_path, monkeypatch, capsys, reconcile):
    """the kit the generator writes carries the OBS once: without the plan key (Rule A never runs) and with it."""
    kd = _gen_kit(tmp_path, monkeypatch, lef([STUB]), reconcile)
    staged = (kd / "macros" / "ot_s81_cfg7_seq_bfp.lef").read_text()
    assert C.net1454_covered(staged) is True and obs_count(staged) == 1
    rec = json.loads((kd / C.RECEIPT).read_text())
    row, = rec["net1454_obs"]
    assert row["master"] == MASTER and row["added"] is True and row["covered_after"] is True
    assert row["source_lef"] == str(tmp_path / "ot_s81_cfg7_seq_bfp.lef")   # which bytes this kit staged
    assert row["lef_sha256_before"] == hashlib.sha256(lef([STUB]).encode()).hexdigest()
    assert row["lef_sha256_after"] == hashlib.sha256((kd / "macros" / "ot_s81_cfg7_seq_bfp.lef").read_bytes()).hexdigest()
    assert ("rows" in rec) is reconcile
    assert "OT_CFG7_NET1454_OBS type fa" in capsys.readouterr().out
    assert GL.cfg7_net1454_obs(kd) == ([], True)
    import core_view_db as CVD
    row, = json.loads((kd / CVD.RECEIPT).read_text())["rows"]                      # the generator rewrote it: reported, no stop
    assert row["status"] == "rewritten" and row["source_sha256"] == hashlib.sha256(lef([STUB]).encode()).hexdigest()


def test_generation_strips_the_false_port_and_obstructs_it_once(tmp_path, monkeypatch):
    """4af60998 style through the generator: view_lef removes the false clk[0] port when staging, and Rule C puts the
    obstruction back -- exactly one rectangle, and the real stub port stays."""
    kd = _gen_kit(tmp_path, monkeypatch, lef([STUB, FALSE]))
    staged = (kd / "macros" / "ot_s81_cfg7_seq_bfp.lef").read_text()
    pins, obs = staged.split("  OBS\n", 1)
    assert "29.365" not in pins and "15.108 30 15.156 30.48" in pins   # the false port is gone, the real one is not
    assert C.net1454_covered(staged) is True and obs_count(staged) == 1 and C.NET1454["rect_um"] in obs
    assert GL.cfg7_net1454_obs(kd) == ([], True)


def test_generation_is_idempotent_over_a_regeneration(tmp_path, monkeypatch):
    kd = _gen_kit(tmp_path, monkeypatch, lef([STUB]))
    first = (kd / "macros" / "ot_s81_cfg7_seq_bfp.lef").read_bytes()
    again = (kd / "macros" / "ot_s81_cfg7_seq_bfp.lef").read_text()
    with pytest.raises(ValueError, match="CORE-VIEW-UNPROVEN ot_s81_cfg7_seq_bfp.lef"):       # nothing left to rewrite: a made-up view of a listed core stops
        _gen_kit(tmp_path / "stops", monkeypatch, again)
    monkeypatch.setenv("OT_CORE_VIEW_UNPROVEN", "ot_s81_cfg7_seq_bfp.lef:" + hashlib.sha256(again.encode()).hexdigest())
    kd2 = _gen_kit(tmp_path / "again", monkeypatch, again)
    assert (kd2 / "macros" / "ot_s81_cfg7_seq_bfp.lef").read_bytes() == first
    assert json.loads((kd2 / C.RECEIPT).read_text())["net1454_obs"][0]["added"] is False


class TestLint:
    def test_fails_on_an_uncovered_view(self, tmp_path):
        kd, _ = stage(tmp_path, lef([STUB]))
        errs, applies = GL.cfg7_net1454_obs(kd)
        assert applies and len(errs) == 1
        assert "net1454" in errs[0] and C.NET1454["rect_um"] in errs[0] and MASTER + ".lef" in errs[0]

    def test_passes_once_the_obs_is_there(self, tmp_path):
        kd, f = stage(tmp_path, lef([STUB]))
        C.stage_kit_cfg7_obs(kd, {MASTER: f})
        assert GL.cfg7_net1454_obs(kd) == ([], True)

    def test_is_na_for_a_kit_that_does_not_bind_the_master(self, tmp_path):
        kd, _ = stage(tmp_path, lef([STUB], macro="ot_v41_bf_col3_c"), name="ot_v41_bf_col3_c.lef")
        assert GL.cfg7_net1454_obs(kd) == ([], False)

    def test_finds_the_view_under_the_plan_file_name(self, tmp_path):
        """a view staged under a name that does not contain the master is found through kit_plan.json"""
        kd, f = stage(tmp_path, lef([STUB]), name="detail_view.lef")
        assert GL.cfg7_net1454_obs(kd) == ([], False)                  # nothing names it yet
        (kd / "kit_plan.json").write_text(json.dumps(dict(partition_types=dict(
            col_x=dict(hard_cores=[dict(inst="u_r0.u_s1", module=MASTER, lef="physical/die_plan/s81/v/detail_view.lef")])))))
        errs, applies = GL.cfg7_net1454_obs(kd)
        assert applies and len(errs) == 1 and "detail_view.lef" in errs[0]

    def test_fails_when_the_staged_view_holds_no_such_macro(self, tmp_path):
        """blocker 1 of the 12-16 review: kit_plan names the file for this master but it holds no such MACRO (truncated, renamed
        or the wrong view).  net1454_covered -> None, which must never read as PASS -- stage_kit_cfg7_obs raises in this state,
        so a kit that reaches the lint this way was never run through the step."""
        kd, _ = stage(tmp_path, lef([STUB], macro="something_else"))    # staged under the master's own file name
        errs, applies = GL.cfg7_net1454_obs(kd)
        assert applies and len(errs) == 1
        assert "no MACRO %s" % MASTER in errs[0] and MASTER + ".lef" in errs[0]
        with pytest.raises(ValueError):
            C.stage_kit_cfg7_obs(kd, {MASTER: kd / "macros" / (MASTER + ".lef")})

    def test_fails_while_the_false_clk_port_is_still_there(self, tmp_path):
        """CFG7-CLOCK-OPEN: the OBS check alone would pass a view that still advertises the blanket rect as a clk PORT, because
        net1454_covered reads only OBS rects.  An OBS does not stop a router targeting a PIN, so that view is still open."""
        kd, f = stage(tmp_path, lef([STUB, FALSE]))
        C.stage_kit_cfg7_obs(kd, {MASTER: f})                          # Rule C is satisfied ...
        assert C.net1454_covered(f.read_text()) is True
        errs, applies = GL.cfg7_net1454_obs(kd)                        # ... and the view is still held-class open
        assert applies and len(errs) == 1 and "CFG7-CLOCK-OPEN" in errs[0] and "clk[0]" in errs[0]

    def test_is_in_the_lint_verdicts(self, tmp_path):
        kd, _ = stage(tmp_path, lef([STUB]))
        rec = GL.lint(kd, yosys=False)
        assert rec["checks"]["cfg7_net1454_obs"]["verdict"] == "FAIL"
        assert any("net1454" in i for i in rec["issues"])
