"""kv3_hub_Wi host parent: the token lock, exercised on the lines the generator writes (Icarus)."""
import copy
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import kv_hubwi_parent_stations as P  # noqa: E402

WI = ROOT / "physical/die_plan/qwen_kvsys/bind/kv_host_wi"
RTL = ROOT / "rtl/qwen_sys/reset_tree_20261013/qkd_hubwi_token_lock.sv"
SPEC = json.loads((WI / "parent_stations_spec.json").read_text())
LOCK = SPEC["token_lock"]


def gen(spec):
    return P.generate((WI / "parent_src.sv").read_text(), WI / "wrappers_s", spec)[0]


@pytest.fixture(scope="module")
def parent():
    return gen(SPEC)


@pytest.fixture(scope="module")
def unlocked():
    return gen({k: v for k, v in SPEC.items() if k != "token_lock"})


def pins(text):
    _, _, c = P.core_conns(text, P.core_insts(text), LOCK["inst"])
    return {k: m.group(2).strip() for k, m in c.items()}


def bench(tmp, text, old, name):
    """every value of flush, done, fault and cause through the lock line of the parent; the endpoint side is read where its pins are"""
    if not shutil.which("iverilog"):
        pytest.skip("iverilog is not installed")
    line = [ln for ln in text.splitlines() if ln.startswith("  qkd_hubwi_token_lock ")]
    decl = [ln for ln in text.splitlines() if re.match(r"  wire (\[3:0\] )?kvtl_\w+;", ln)]
    new = pins(text)
    ren = {old[LOCK["kv_flush"]]: "fl", old[LOCK["done"]]: "d", old[LOCK["fault"]]: "f", old[LOCK["cause"]]: "c"}

    def tr(x):
        for a, b in ren.items():
            x = x.replace(a + " ", b + " ") if a.startswith("\\") else re.sub(rf"(?<![\w.\\]){re.escape(a)}(?!\w)", b, x)
        return x
    tb = "\n".join(["module tb; reg fl, d, f; reg [3:0] c; integer i, bad = 0;", *decl, *[tr(x) for x in line],
                    f"  wire ed = {tr(new[LOCK['done']] + ' ')}; wire ef = {tr(new[LOCK['fault']] + ' ')}; wire [3:0] ec = {tr(new[LOCK['cause']] + ' ')};",
                    "  initial begin for (i = 0; i < 128; i = i + 1) begin {fl, d, f, c} = i; #1;",
                    "    if (fl ? (ed !== 0 || ef !== 1 || ec !== (f ? c : 4'he)) : (ed !== d || ef !== f || ec !== c)) bad = bad + 1; end",
                    "    if (bad == 0) $display(\"LOCK_OK\"); else $display(\"LOCK_BAD %0d\", bad); $finish; end", "endmodule"])
    f = tmp / f"{name}.sv"
    f.write_text(tb)
    subprocess.run(["iverilog", "-g2012", "-s", "tb", "-o", str(tmp / name), str(f), str(RTL)], check=True, capture_output=True, text=True)
    return subprocess.run(["vvp", "-n", str(tmp / name)], capture_output=True, text=True, timeout=60).stdout


def test_bound_parent_is_current(parent):
    assert parent == (WI / "parent.sv").read_text()


def test_only_three_pins_change(parent, unlocked):
    a, b = pins(unlocked), pins(parent)
    assert {k for k in a if a[k] != b[k]} == {LOCK["done"], LOCK["fault"], LOCK["cause"]} and set(a) == set(b)
    for i in P.core_insts(unlocked):
        if i != LOCK["inst"]:
            assert [m.group(0) for m in P.core_conns(unlocked, P.core_insts(unlocked), i)[2].values()] == \
                   [m.group(0) for m in P.core_conns(parent, P.core_insts(parent), i)[2].values()]


def test_lock(tmp_path, parent, unlocked):
    assert "LOCK_OK" in bench(tmp_path, parent, pins(unlocked), "lock")


def test_control_without_the_lock(tmp_path, unlocked):
    assert "LOCK_BAD" in bench(tmp_path, unlocked, pins(unlocked), "none")


@pytest.mark.parametrize("pat,new", [(r"(u_kvtl \(\.kv_flush\()[^)]*\)", r"\g<1>1'b0)"), (r"\.result_done_o\(kvtl_done\)", ".result_done_o()"),
                                     (r"\.result_fault_o\(kvtl_fault\)", ".result_fault_o()"), (r"\.result_cause_o\(kvtl_cause\)", ".result_cause_o()")])
def test_control_cut_connection_is_seen(tmp_path, parent, unlocked, pat, new):
    text, n = re.subn(pat, new, parent)
    assert n == 1 and "LOCK_BAD" in bench(tmp_path, text, pins(unlocked), "cut")


@pytest.mark.parametrize("key", ["inst", "kv_flush", "done", "fault", "cause"])
def test_refuses_a_wrong_name(key):
    s = copy.deepcopy(SPEC)
    s["token_lock"][key] = "no_such"
    with pytest.raises(P.GenError):
        gen(s)
