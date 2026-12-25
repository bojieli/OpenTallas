"""PROOF-LIBS 12-25: the generation runs in the action cache's sandbox and sees declared inputs only (the class of #1235): the store of the proven child
libraries is declared, a library that comes later is a new action, and neither the check nor its receipt forces a rebuild of a relaunch."""
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import kit_resume as KR
from test_kit_wave import KW

DP = Path(KW.__file__).resolve().parents[1] / "die_plan"
BWRAP = shutil.which("bwrap") and subprocess.run(["bwrap", "--unshare-user", "--ro-bind", "/", "/", "true"], capture_output=True).returncode == 0
LEF = "MACRO core\n PIN a\n  USE SIGNAL ;\n END a\nEND core\n"
OLD, NEW = ("cell (core) {\n pin (a) {\n }\n}\n/* %s */\n" % x for x in ("old", "new"))
GEN = '''import shutil, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import proof_libs
kit = Path(sys.argv[2]); (kit / "macros").mkdir(parents=True)
for n in ("core.lef", "core_tt.lib", "core_ff.lib"):
    shutil.copyfile(sys.argv[1] + "/" + n, kit / "macros" / n)
proof_libs.stage_kit(kit)
'''


def sha(t):
    return hashlib.sha256(t.encode()).hexdigest()


def fill(store, new):
    (store / sha(new)).mkdir(parents=True)
    for c in ("tt", "ff"):
        (store / sha(new) / f"core_{c}.lib").write_text(new)
    (store / "proof.tsv").write_text(f"core\tcounted_db_sha256\tff_sha256\ttt_sha256\thost_path\tnote\ncore\t{'d' * 64}\t{sha(new)}\t{sha(new)}\t\t\n")
    (store / "views.tsv").write_text(f"core.lef\t{sha(LEF)}\t\t{'d' * 64}\n")


def test_the_generation_sees_the_store_and_a_later_library_is_a_new_action(tmp_path, monkeypatch):
    if not BWRAP:
        pytest.skip("bwrap cannot run here")
    b, d = KW.ota_bundle()
    monkeypatch.setattr(KW, "OTA_TOOL_ROOT", str(tmp_path / "tools"))
    assert subprocess.run(KW.ota_install_argv("localhost", "localhost", b, d)).returncode == 0
    src, store = tmp_path / "src", tmp_path / "store"
    src.mkdir()
    for n in ("proof_libs.py", "merged_drc_record.py", "view_sources.py"):
        shutil.copy(DP / n, src)
    for n, t in (("gen.py", GEN), ("core.lef", LEF), ("core_tt.lib", OLD), ("core_ff.lib", OLD)):
        (src / n).write_text(t)
    fill(store, NEW)
    env = dict(os.environ, OT_STORE=str(tmp_path / "cas"), OT_ACTION_SANDBOX="auto", OT_PROOF_LIB_STORE=str(store))

    def gen(name):
        W = tmp_path / "runs" / name
        (W / "logs").mkdir(parents=True)
        sp = {"src": str(src), "action_mode": "declared", "gen_env": {"OT_PROOF_LIB_STORE": str(store)}}
        p = subprocess.run(["bash", "-c", KW.ota_wrap(sp, "gen", str(W), f"python3 -I {src}/gen.py {src} {W}/kit", str(src), b)], capture_output=True, text=True, env=env)
        assert p.returncode == 0 and "NOSANDBOX" not in p.stderr, p.stdout + p.stderr
        return p, (W / "kit/macros/core_tt.lib").read_text()
    p, got = gen("one")
    assert got == NEW, p.stdout
    p, got = gen("two")
    assert got == NEW and "OT-ACTION HIT" in p.stdout + p.stderr
    later = NEW.replace("new", "later")
    fill(store, later)
    assert gen("three")[1] == later


def test_the_default_store_is_the_one_the_tool_reads(monkeypatch):
    monkeypatch.delenv("OT_PROOF_LIB_STORE", raising=False)
    monkeypatch.syspath_prepend(str(DP))
    import proof_libs
    assert KW.proof_lib_store({}) == proof_libs.STORE_DEFAULT == str(proof_libs.store_dir())


def test_the_check_and_its_receipt_never_force_a_rebuild():
    stage = KR.classify({"proof_libs.py": "x", "proof_libs.json": "{}"}, ["proof_libs.py", "proof_libs.json"], {})
    assert set(stage.values()) == {KR.GATE}


def test_the_receipts_are_records_but_the_check_before_global_route_is_an_input():
    """an exchange is seen by the changed library itself; its record alone rebuilds nothing"""
    import kit_resume as KR
    assert {"proof_libs.py", "proof_libs.json", "LIB_EXCHANGE.json"} <= KR.GATE_ROOTS and "macro_ff_pre_grt.tcl" not in KR.GATE_ROOTS
