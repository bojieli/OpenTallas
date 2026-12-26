"""HXWAIT: the wait of the S81 Engram core E for the hash result (dsdv_eng_rr_e, H0 / H1 in their own cores) is a parameter.

fixtures/s81_eng_hash_wait/ = the three source files of main before (366b19dd6c3f).  Both sides are elaborated with yosys and compared
register by register (rtl_cone_eq.py): at the default 12 core E is the netlist of before, with main's defines and with the
defines of the signed core.  Red controls: HXWAIT 13 and the boot
values (BOOT_CFG) must be DIFFERENT.
The behaviour (relay rows, both hash layers, one edge too few) is simulated by tools/s81_dv/eng_rr/bench_hash_wait.sh, a run of
several minutes a case: OT_ENG_BENCH=1 runs it from here.
"""
import gzip
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FX = HERE / "fixtures/s81_eng_hash_wait"
YOSYS = os.environ.get("OT_YOSYS") or next((str(p) for p in [Path.home() / ".local/opentallas-tools/yosys-0.68/bin/yosys"] if p.exists()),
                                           shutil.which("yosys"))
needs_yosys = pytest.mark.skipif(not YOSYS, reason="no yosys")
SPLIT = "rtl/dsrom_sys/s81_dv/eng/dsdv_eng_rr_split.sv"
LKP = "rtl/dsrom_sys/engram/static_lookup_1015/dsfd_engram_lkp_ra640_hx.sv"
XQ = "rtl/dsrom_sys/s81_dv/eng/ot_s81eng_rr_n32.sv"
SRC = json.loads((ROOT / "physical/die_plan/s81/cores/legacy/specs/dsdv_eng_rr_e/spec.json").read_text())["sources"]
MAIN = ["SYNTHESIS", "OT_ENGRAM_CRCMAT", "OT_S81ENG_RR_N32", "OT_S81ENG_RR_MUL_N32"]
SIGNED = MAIN + ["OT_S81ENG_" + x for x in ("HXL", "XQ_OHSEL", "BF_PREDEC", "TMAP_CPRE", "MACRO_F6", "RST_TIMED", "HXW_POS", "SYNC_RST",
                                             "STATE_TIES")]


def before(f):
    return gzip.decompress((FX / (Path(f).name + ".gz")).read_bytes()).decode()


def elaborate(tmp, tag, old, defs):
    rd = []
    for f in SRC:
        p = ROOT / f
        if old and f in (SPLIT, LKP, XQ):
            p = tmp / f"{tag}_{Path(f).name}"
            p.write_text(before(f))
        if f.startswith("physical/"):
            box = tmp / p.name                                # memories stay boxes: the port list only
            box.write_text(p.read_text().split("\n);", 1)[0].replace("parameter string", "parameter") + "\n);\nendmodule\n")
            rd.append(f"read_verilog -lib -sv {box}")
        else:
            rd.append(f"read_verilog -sv -defer {' '.join('-D' + d for d in defs)} {p}")
    out, ys = tmp / f"{tag}.json", tmp / f"{tag}.ys"
    ys.write_text("\n".join(rd) + "\nhierarchy -top dsdv_eng_rr_e\nproc\nsetattr -mod -unset keep_hierarchy *\n"
                  "setattr -unset keep_hierarchy c:*\nflatten\nopt_expr\nopt_clean\nmemory_collect\nmemory_map\nopt_expr\nopt_clean\n"
                  f"write_json {out}\n")
    return subprocess.run([YOSYS, "-q", "-s", str(ys)], capture_output=True, text=True), out


def netlist(*a):
    r, out = elaborate(*a)
    assert r.returncode == 0, r.stderr[-600:]
    return out


def equal(a, b):
    r = subprocess.run([sys.executable, str(HERE / "rtl_cone_eq.py"), str(a), str(b)], capture_output=True, text=True)
    assert r.returncode in (0, 1) and r.stdout.split()[0] in ("EQUAL", "DIFFERENT"), r.stderr[-600:]
    print(r.stdout[:400])
    return r.returncode == 0


@needs_yosys
@pytest.mark.parametrize("defs", [MAIN, SIGNED], ids=["main", "signed"])
def test_default_is_the_netlist_of_before(tmp_path, defs):
    assert {SPLIT, LKP, XQ} <= set(SRC)
    old = netlist(tmp_path, "old", True, defs)
    assert equal(old, netlist(tmp_path, "new", False, defs))
    assert equal(old, netlist(tmp_path, "w12", False, defs + ["OT_S81ENG_HXWAIT=12"]))
    assert not equal(old, netlist(tmp_path, "boot", False, defs + ["OT_S81ENG_BOOT_CFG"]))
    assert not equal(old, netlist(tmp_path, "w13", False, defs + ["OT_S81ENG_HXWAIT=13"]))


@needs_yosys
def test_range(tmp_path):
    n = {}
    for w in (12, 16, 20):
        d = json.loads(netlist(tmp_path, f"w{w}", False, SIGNED + [f"OT_S81ENG_HXWAIT={w}"]).read_text())
        n[w] = len(d["modules"]["dsdv_eng_rr_e"]["netnames"]["u_lkp.u_e.lastl"]["bits"])
    assert n == {12: 12, 16: 16, 20: 20}
    for w in (11, 64):                                        # refused, and by the check of HXWAIT itself
        r, _ = elaborate(tmp_path, f"w{w}", False, SIGNED + [f"OT_S81ENG_HXWAIT={w}"])
        at = re.search(rf"{re.escape(Path(LKP).name)}:(\d+): ERROR: FATAL", r.stderr + r.stdout)     # yosys drops the text
        assert r.returncode != 0 and at, (r.stderr + r.stdout)[-600:]
        assert "HXWAIT" in (ROOT / LKP).read_text().splitlines()[int(at.group(1)) - 1]


@needs_yosys
def test_boot_values(tmp_path):
    boot = SIGNED + ["OT_S81ENG_BOOT_CFG", "OT_S81ENG_HXWAIT=16"]
    a = json.loads(netlist(tmp_path, "b", False, boot).read_text())["modules"]["dsdv_eng_rr_e"]
    b = json.loads(netlist(tmp_path, "c", False, SIGNED + ["OT_S81ENG_HXWAIT=16"]).read_text())["modules"]["dsdv_eng_rr_e"]
    assert {k: (v["direction"], len(v["bits"])) for k, v in a["ports"].items()} == \
           {k: (v["direction"], len(v["bits"])) for k, v in b["ports"].items()}      # no pin is added

    def bits(m):
        return sum(len(c["connections"]["Q"]) for c in m["cells"].values() if "dff" in c["type"])
    print("state bits", bits(a), bits(b))
    assert 60 < bits(a) - bits(b) < 250
    # the value after reset is the compiled one
    src = (ROOT / SPLIT).read_text()
    assert "age <= AGE0[13:0]; hxw <= HXW0[5:0];" in src and ".AGE0(RETURN_AGE), .HXW0(HXWAIT)" in src


def test_hash_cores_are_unchanged():
    new = (ROOT / SPLIT).read_text()
    for m in ("dsdv_eng_rr_h0", "dsdv_eng_rr_h1"):
        a, b = (re.search(rf"^module {m} .*?^endmodule", t, re.S | re.M).group(0) for t in (before(SPLIT), new))
        assert a == b


@pytest.mark.skipif(os.environ.get("OT_ENG_BENCH") != "1", reason="several minutes a case; OT_ENG_BENCH=1 runs it")
def test_bench(tmp_path):
    r = subprocess.run(["bash", "tools/s81_dv/eng_rr/bench_hash_wait.sh", str(tmp_path)], cwd=ROOT, capture_output=True, text=True)
    print(r.stdout)
    assert r.returncode == 0 and "HASH_WAIT PASS" in r.stdout
