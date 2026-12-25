"""C-LEGACY-VIEW-EOL (S81-COL-EOL 11-26): porous_views never applies the measured-stall porous rows (the preflight rule itself: test_view_eol_rule.py)."""
import gzip
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import porous_views as PV

def test_every_listed_stall_sha_is_a_porous_row_and_select_skips_it(tmp_path, monkeypatch):
    rows = {r["sha256"][:8]: n for n, r in PV.rows().items()}
    for sha8, mod in PV.EOL_STALL_SHA8.items():
        assert rows.get(sha8, "").startswith(mod), (sha8, mod)
    name = "dsfd_qbank_N.lef"
    row = PV.rows()[name]
    plan = tmp_path / name
    plan.write_text("base")
    monkeypatch.setitem(row, "base_sha256", hashlib.sha256(b"base").hexdigest())
    monkeypatch.setenv(PV.ENV, "all")
    monkeypatch.delenv(PV.ALLOW_EOL_ENV, raising=False)
    PV.SKIPPED.clear()
    logs = []
    assert PV.select(str(plan), lambda p: p, log=logs.append) == str(plan)
    assert PV.SKIPPED[name]["reason"].startswith("C-LEGACY-VIEW-EOL")


def _free_lef(n, obs_extra=""):
    pins = "".join(f"  PIN p{i}\n    USE SIGNAL ;\n    PORT\n      LAYER M4 ;\n        RECT 0 {i}.0 0.084 {i}.024 ;\n    END\n  END p{i}\n" for i in range(n))
    stubs = "".join(f"      RECT 0.084 {i}.0 0.179 {i}.024 ;\n" for i in range(n))
    return f"MACRO m\n  SIZE 10 BY 100 ;\n{pins}  OBS\n    LAYER M4 ;\n{stubs}{obs_extra}  END\nEND m\n"
