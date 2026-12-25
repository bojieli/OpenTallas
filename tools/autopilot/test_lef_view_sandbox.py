"""LEF-VIEW-STOP 12-25 (S81-SLICE / S81-LEAF, COORD): the generation runs in the action cache's sandbox, which hid the store of the corrected child LEFs; the kit took the
uncorrected view and the wrong result was stored.  These tests run lef_override.select through the command kit_wave.ota_wrap really builds."""
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from test_kit_wave import KW

DP = Path(KW.__file__).resolve().parents[1] / "die_plan"
sys.path.insert(0, str(DP))
import lef_view_check as LVC  # noqa: E402

BWRAP = shutil.which("bwrap") and subprocess.run(["bwrap", "--unshare-user", "--ro-bind", "/", "/", "true"], capture_output=True).returncode == 0
BASE, NEW = "OLD VIEW\n", "CORRECTED VIEW\n"
GEN = '''import json, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import lef_override as L
import shutil
kit = Path(sys.argv[2]); (kit / "macros").mkdir(parents=True)
f = L.select(sys.argv[1] + "/m.lef", Path)
shutil.copyfile(f, kit / "macros/m.lef")
L.write_receipt(kit, [("i", "m", f, None, 0, 0, "R0")])
print("KIT DONE")
'''


def sha(t):
    return hashlib.sha256(t.encode()).hexdigest()


@pytest.fixture
def world(tmp_path, monkeypatch):
    if not BWRAP:
        pytest.skip("bwrap cannot run here")
    root = tmp_path                       # below /tmp, which the sandbox replaces by an empty one: only declared folders are visible (~/.cache always is)
    b, d = KW.ota_bundle()
    monkeypatch.setattr(KW, "OTA_TOOL_ROOT", str(root / "tools"))
    assert subprocess.run(KW.ota_install_argv("localhost", "localhost", b, d)).returncode == 0
    src, store = root / "src", root / "store"
    (src / "lef_overrides").mkdir(parents=True)
    shutil.copy(DP / "lef_override.py", src)
    (src / "gen.py").write_text(GEN)
    (src / "m.lef").write_text(BASE)
    (src / "lef_overrides/map.json").write_text(json.dumps({"m.lef": {"base_sha256": sha(BASE), "sha256": sha(NEW), "md5": hashlib.md5(NEW.encode()).hexdigest(), "external": True}}))
    (store / sha(NEW)).mkdir(parents=True)
    (store / sha(NEW) / "m.lef").write_text(NEW)
    env = dict(os.environ, OT_STORE=str(root / "cas"), OT_ACTION_SANDBOX="auto", OT_LEF_VIEW_STORE=str(store))
    env.pop("OT_LEF_STRICT", None)

    def gen(name, declare=True, **extra):
        W = root / "runs" / name
        (W / "logs").mkdir(parents=True)
        sp = {"src": str(src), "action_mode": "declared", "gen_env": {"OT_LEF_VIEW_STORE": str(store)}}
        line = KW.ota_wrap(sp, "gen", str(W), f"python3 -I {src}/gen.py {src} {W}/kit", str(src), b)
        if not declare:
            assert line.count(f" --input {store}") == 1
            line = line.replace(f" --input {store}", "")
        p = subprocess.run(["bash", "-c", line], capture_output=True, text=True, env=dict(env, **extra))
        return p, W / "kit"
    return gen, src, store, json.loads((src / "lef_overrides/map.json").read_text())


def test_the_kit_takes_the_corrected_view_inside_the_sandbox(world):
    gen, src, store, rows = world
    p, kit = gen("a1")
    assert p.returncode == 0 and "KIT DONE" in p.stdout, p.stderr
    assert "sandbox on" in p.stderr and "OT-ACTION STORED gen" in p.stderr, p.stderr             # really the declared sandbox, not a plain re-run
    assert (kit / "macros/m.lef").read_text() == NEW
    assert [x[1] for x in LVC.check(kit, rows)] == ["OK"]
    p, kit = gen("a2")
    assert "OT-ACTION HIT gen" in p.stderr and (kit / "macros/m.lef").read_text() == NEW


def test_the_old_wiring_made_the_wrong_kit_and_its_stored_result_is_not_served_again(world):
    """the fault as it was: store not declared, absent view = advisory.  The poisoned entry stays in the cache; the repaired command has another key"""
    gen, src, store, rows = world
    p, kit = gen("old", declare=False, OT_LEF_STRICT="0")
    assert p.returncode == 0 and "OT-ACTION STORED gen" in p.stderr and (kit / "macros/m.lef").read_text() == BASE
    assert [x[1] for x in LVC.check(kit, rows)] == ["WRONG"]
    p, kit = gen("undeclared", declare=False)                       # not declared but strict: the run stops, the path it names is learned, a plain re-run sees the store
    assert kit.joinpath("macros/m.lef").read_text() == NEW if p.returncode == 0 else not (kit / "macros/m.lef").exists()
    p, kit = gen("new")
    assert p.returncode == 0 and "OT-ACTION HIT" not in p.stderr and (kit / "macros/m.lef").read_text() == NEW


def test_an_absent_or_changed_view_stops_the_generation(world):
    gen, src, store, rows = world
    f = store / sha(NEW) / "m.lef"
    assert gen("ok")[0].returncode == 0
    f.write_text("ANOTHER VIEW\n")                                  # the key covers the content of the store: no hit on the good result
    p, kit = gen("changed")
    assert p.returncode != 0 and "pinned sha256" in p.stderr + p.stdout and not (kit / "macros/m.lef").exists()
    f.unlink()
    p, kit = gen("absent")
    assert p.returncode != 0 and "OT_LEF_STRICT" in p.stderr + p.stdout and not (kit / "macros/m.lef").exists()


def test_every_sandboxed_stage_declares_the_store():
    import shlex
    sp = {"src": "/srv/x/t", "action_mode": "declared"}
    assert {"gen", "kit_topology", "kit_rtl"} <= KW.OTA_STAGES
    for stage in sorted(KW.OTA_STAGES):
        a = shlex.split(KW.ota_wrap(sp, stage, "/srv/x/w", "true", "/srv/x/L", "b" * 16))
        assert a[a.index("/srv/opentallas-scratch2/claude/lef_view_store") - 1] == "--input", stage


def test_checker_verdicts_and_exit_codes(tmp_path, capsys):
    rows = {"m.lef": {"base_sha256": sha(BASE), "sha256": sha(NEW)}}
    (tmp_path / "map.json").write_text(json.dumps(rows))

    def kit(name, text, receipt=None):
        k = tmp_path / name
        (k / "macros").mkdir(parents=True)
        (k / "config.mk").write_text("")
        (k / "macros/m.lef").write_text(text)
        (k / "macros/ot_sram_1r1w_8x8_m1.lef").write_text("x")
        if receipt:
            (k / "lef_override.json").write_text(json.dumps(receipt))
        return str(k)
    app = {"rows": [{"lef": "m.lef", "sha256": sha(NEW)}]}
    old = {"rows": [{"lef": "m.lef", "sha256": "0" * 64}]}
    fell = {"rows": [], "fallbacks": [{"lef": "m.lef"}]}
    cases = {"good": (NEW, None, "OK", 0), "bad": (BASE, None, "WRONG", 1), "bad_receipt_lies": (BASE, app, "WRONG", 1), "pruned": ("P", app, "OK", 0),
             "pruned_old_map": ("P", old, "UNKNOWN", 1), "pruned_fell": ("P", fell, "WRONG", 1), "repaired": (NEW, fell, "OK", 0), "unknown": ("P", None, "UNKNOWN", 1)}
    for n, (text, rec, verdict, rc) in cases.items():
        assert LVC.main([kit(n, text, rec), "--map", str(tmp_path / "map.json")]) == rc, n
        assert capsys.readouterr().out.startswith(verdict + " m.lef"), n
    (tmp_path / "empty/macros").mkdir(parents=True)
    assert LVC.main([str(tmp_path / "empty"), "--map", str(tmp_path / "map.json")]) == 2
    assert LVC.main(["--scan", str(tmp_path), "--since", "2020-01-01", "--map", str(tmp_path / "map.json")]) == 1
    out = capsys.readouterr().out
    assert out.count("\nWRONG\t") + out.startswith("WRONG\t") == 3 and "END kits 8 views 8 bad 5" in out


def test_checker_knows_the_views_with_cut_blockages(tmp_path, capsys):
    """COORD 12-25: a coarse view with the cuts blocked is OK although map.json calls its base uncorrected; without the cuts it is not; other cores are named"""
    import core_view_db as C
    k = tmp_path / "kit"
    (k / "macros").mkdir(parents=True)
    (k / "config.mk").write_text("")
    sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
    plan, exact, proven = b"plan view", b"exact view", b"plan view with cuts"
    (tmp_path / "map.json").write_text(json.dumps({"a.lef": dict(base_sha256=sha(plan), sha256=sha(exact), md5="0" * 32)}))
    (tmp_path / "core_cuts.tsv").write_text("\t".join(("a.lef", sha(plan), sha(proven), "d" * 64)) + "\n" + "\t".join(("b.lef", sha(b"b"), sha(b"b2"), "d" * 64)) + "\n")
    run = lambda: LVC.main([str(k), "--map", str(tmp_path / "map.json"), "--cuts", str(tmp_path / "core_cuts.tsv")])  # noqa: E731
    (k / "macros/ot_rom_4096x72_m8.lef").write_bytes(b"z")
    (k / "macros/a.lef").write_bytes(proven)
    assert run() == 0
    out = capsys.readouterr().out
    assert "OK a.lef" in out and "NOT CHECKED (memory macros): ot_rom_4096x72_m8" in out and "NOT COVERED" not in out
    (k / "macros/z.lef").write_bytes(b"z")                      # a core nobody compared: named, and the exit code says so
    assert run() == 3 and "NOT COVERED z:" in capsys.readouterr().out
    assert LVC.main(["--scan", str(tmp_path), "--since", "2020-01-01", "--map", str(tmp_path / "map.json"), "--cuts", str(tmp_path / "core_cuts.tsv")]) == 3
    out = capsys.readouterr().out
    assert out.startswith("NOT COVERED\t") and "\tz~\t" in out and "not covered 1" in out
    (k / "macros/a.lef").unlink()                               # also a kit whose only core nobody compared
    assert LVC.main(["--scan", str(tmp_path), "--since", "2020-01-01", "--map", str(tmp_path / "map.json"), "--cuts", str(tmp_path / "core_cuts.tsv")]) == 3
    assert capsys.readouterr().out.startswith("NOT COVERED\t")
    (k / "macros/z.lef").unlink()
    (k / "macros/a.lef").write_bytes(plan)
    assert run() == 1 and "NO-CUTS a.lef" in capsys.readouterr().out
    (k / "macros/a.lef").write_bytes(proven)
    (k / "macros/b.lef").write_bytes(b"third")
    assert run() == 1 and "UNKNOWN b.lef" in capsys.readouterr().out
    assert C.table(tmp_path / "core_cuts.tsv")


def test_checker_calls_a_view_of_another_core_version_wrong(tmp_path, capsys):
    """dsdv_svc_sx_hrow 935fc6b5f6e0 12-25: drawn from the database with 16 heads; it has a row in core_cuts.tsv, so it only read NO-CUTS"""
    sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
    k = tmp_path / "kit"
    (k / "macros").mkdir(parents=True)
    (k / "config.mk").write_text("")
    (tmp_path / "map.json").write_text("{}")
    cuts = tmp_path / "core_cuts.tsv"
    cuts.write_text("\t".join(("a.lef", sha(b"16 heads"), sha(b"right"), "d" * 64, "database not counted yet")) + "\n")
    wrong = tmp_path / "wrong_views.tsv"
    wrong.write_text("".join("\t".join((n, sha(b), "e" * 64, "drawn from another version")) + "\n" for n, b in (("a.lef", b"16 heads"), ("c.lef", b"c"))))
    run = lambda: LVC.main([str(k), "--map", str(tmp_path / "map.json"), "--cuts", str(cuts), "--wrong", str(wrong)])  # noqa: E731
    (k / "macros/a.lef").write_bytes(b"16 heads")
    assert run() == 1 and "WRONG a.lef staged" in (out := capsys.readouterr().out) and "drawn from another version" in out
    (k / "macros/a.lef").write_bytes(b"right")
    assert run() == 0 and "note: database not counted yet" in capsys.readouterr().out
    (k / "macros/c.lef").write_bytes(b"c")                      # no row in core_cuts.tsv
    assert run() == 1 and "WRONG c.lef" in capsys.readouterr().out


def test_checker_reads_the_committed_wrong_views(tmp_path, monkeypatch):
    (tmp_path / "macros").mkdir()
    (tmp_path / "macros/dsdv_svc_sx_hrow.lef").write_bytes(b"x")
    bad = "935fc6b5f6e02c68e03da20e74e2f40489cbe4acab2f7268eff9c6a47101b997"
    monkeypatch.setattr(LVC, "sha256", lambda _p: bad)
    r = LVC.check(tmp_path, LVC.load_map(), LVC.load_cuts(), LVC.load_wrong())
    assert [(x[0], x[1]) for x in r] == [("dsdv_svc_sx_hrow.lef", "WRONG")] and "18c4522527f3" in r[0][4] and r[0][3].startswith("980a60c7d4b0")
