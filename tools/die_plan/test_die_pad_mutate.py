"""DIEPAD mutate guards: break one condition in a COPY of the source, run the named tests, they must go red.
An inert guard (tests stay green) fails this suite.  bind.py mutants need the real-binder tests (python >= 3.11 + Yosys)."""
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

H = Path(__file__).resolve().parent

# (id, file, old, new, test file, why it must go red)
MUTANTS = [
    ("M1-refusal", "die_pad.py", "if die_pad and not is_selected:", "if False:", "test_die_pad.py",
     "a die_pad without land_pad_at_die must be refused, never padded inside the counted unit"),
    ("M2-range", "die_pad.py", "if die_pad < 0 or die_pad > member_pad:", "if False:", "test_die_pad.py", "die_pad above pad or negative"),
    ("M3-selected-true", "die_pad.py", "if patterns is True:\n        return True", "if patterns is True:\n        return False", "test_die_pad.py",
     "land_pad_at_die = true selects every member"),
    ("M4-hop-limit", "die_pad.py", "if any(h > max_hop + 1e-9 for h in hops):", "if False:", "test_die_pad.py", "405 um hop limit"),
    ("M5-one-station", "die_pad.py", "n = max(1, min(add, math.ceil(dist / max_hop) - 1)) if dist > max_hop else 1", "n = 1", "test_die_pad.py",
     "a far unit needs spread stations"),
    ("M6-concat-order", "die_pad.py", "for j in reversed(bits)", "for j in bits", "test_die_pad.py", "concat is MSB first"),
    ("M7-pad-all-bits", "die_pad.py", "assigns.get(j, f'{nm}[{j}]')", "assigns.get(j, f'{nm}[0]')", "test_die_pad.py",
     "unpadded bits and the epoch pass through unchanged"),
    ("M8-stage-sum", "die_pad.py", "if sum(s[\"D\"] for s in st) != add:", "if False:", "test_die_pad.py", "stations must carry exactly the owed stages"),
    ("M9-keep-inside", "die_pad_table.py", "m[\"die_pad\"] = 0 if inside else add", "m[\"die_pad\"] = add", "test_die_pad.py",
     "rebuilt-anyway sink types keep their pad inside"),
    ("B1-module-keeps-all", "bind.py", "ot_dp_dly #(.W(1), .D({d[7] - die_add})) u_{nm}", "ot_dp_dly #(.W(1), .D({d[7]})) u_{nm}",
     "test_bind_die_pad.py", "the unit keeps only its built stages"),
    ("B5-consumer-consistency", "bind.py", "if owed is not None and owed[0] != got and len(self.die_mismatch) < 30:", "if False:",
     "test_bind_die_pad.py", "every consumer of a die-fed lane bit owes the same die stages, 0 included"),
    ("B6-expected-applied", "bind.py", "if self.die_expected[\"expected\"] != self.die_expected[\"applied\"]:", "if False:",
     "test_bind_die_pad.py", "expected die stages must equal applied"),
    ("B7-skip-reason-excluded", "bind.py", "die_why[(ci, pn, i)] = \"land_align_exclude\"", "pass", "test_bind_die_pad.py",
     "a skipped member is listed with its reason"),
    ("B8-tail-trunk", "bind.py", "ts_trunk(L['iname'], j, d[7] - die_add - kd)", "ts_trunk(L['iname'], j, d[7] - kd)",
     "test_bind_die_pad.py", "tail split: die stages come off the trunk"),
    ("B9-tail-depths", "bind.py", "tda = min(tdas)", "tda = 0", "test_bind_die_pad.py", "tail split: trunk rows shifted by the die stages"),
    ("M10-table-pad-fallback", "die_pad_table.py", "add = int(m.get(\"fixsolve_pad\", 0))", "add = int(m.get(\"fixsolve_pad\", m.get(\"pad\", 0)))",
     "test_die_pad.py", "a member with a pad and no fixsolve_pad keeps its pad inside"),
    ("B2-station-unwired", "bind.py", "conn[dp].append((db, nm_dp))", "conn[dp].append((db, nm))", "test_bind_die_pad.py",
     "the sink must be driven through the station"),
    ("B3-selection-ignored", "bind.py", "DP.selected(self.ab.get(\"land_pad_at_die\"), f\"{path}.{pn}\")", "True", "test_bind_die_pad.py",
     "without land_pad_at_die the member must be refused"),
]


def _sandbox(tmp, fname):
    """a private copy of tools/die_plan: every file is a symlink to the real one, except the mutated file and the test files,
    which are real copies (a test resolves its own directory, so it then imports the mutated sibling from here).  The tree
    under test is never written."""
    for f in H.iterdir():
        if f.name in ("__pycache__", ".pytest_cache"):
            continue
        dst = tmp / f.name
        if f.name == fname or (f.name.startswith("test_") and f.suffix == ".py"):
            shutil.copy2(f, dst)
        else:
            dst.symlink_to(f)
    return tmp


def _run(cwd, test):
    return subprocess.run([sys.executable, "-m", "pytest", "-q", "-x", test, "-p", "no:cacheprovider"], cwd=cwd,
                          capture_output=True, text=True, timeout=900)


@pytest.mark.parametrize("mid,fname,old,new,test,why", [m for m in MUTANTS if m[5]], ids=[m[0] for m in MUTANTS if m[5]])
def test_mutant_goes_red(tmp_path, mid, fname, old, new, test, why):
    """the mutation is made in a COPY in a temporary directory; the real file is never touched (a killed run cannot leave a
    broken bind.py behind)"""
    if fname == "bind.py" and (not hasattr(hashlib, "file_digest") or shutil.which("docker") is None):
        pytest.skip("real-binder mutants need python >= 3.11 and Yosys")
    real = (H / fname).read_bytes()
    box = _sandbox(tmp_path, fname)
    src = (box / fname).read_text()
    assert src.count(old) == 1, f"{mid}: mutation anchor must match exactly once"
    green = _run(box, test)
    assert green.returncode == 0, f"{mid}: tests are not green before the mutation:\n{green.stdout[-600:]}"
    (box / fname).write_text(src.replace(old, new))
    red = _run(box, test)
    assert (H / fname).read_bytes() == real, "the real file must be untouched"
    assert red.returncode != 0, f"{mid} INERT: {why} (tests stayed green with the condition broken)"
