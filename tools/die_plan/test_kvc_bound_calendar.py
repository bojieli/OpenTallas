"""Fail-closed qualification for the private C5 R17 overlay."""

import json
import re
from pathlib import Path
import shutil
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kvc_bound_calendar as cal  # noqa: E402
import kvc_wide_parent as wide  # noqa: E402


def bundle(tmp_path, monkeypatch, mutate=None):
    programme = b'{"schema":"synthetic"}'
    report = dict(
        programme_sha256=wide.digest(programme),
        boot_bundle_sha256=wide.digest(b"{}"),
        profile=cal.PROFILE.copy(),
        attention=cal.ATTENTION.copy(),
    )
    boot = dict(
        ages=dict(
            attn=dict(D_QK=5, D_RL=288, F_DLY=55, PV_LEAD=38), pv={"0": 308, "1": 308}
        ),
        error=None,
    )
    pair = dict(
        schema="opentallas.kv.pair_regen.v1",
        verdict="PASS",
        pad=296,
        F=5,
        H=1467195,
        values=cal.SEAMS.copy(),
        verify=dict(link_check=dict(verdict="PASS", findings=[], T=293439)),
    )
    if mutate:
        mutate(report, boot, pair)
    files = {
        cal.PROGRAMME: programme,
        cal.REPORT: json.dumps(report).encode(),
        cal.BOOT: json.dumps(boot).encode(),
        cal.AGES: b"{}",
        cal.BUNDLE: b"{}",
        cal.PAIR: json.dumps(pair).encode(),
    }
    for name, data in files.items():
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    monkeypatch.setattr(cal, "PINS", {k: wide.digest(v) for k, v in files.items()})


@pytest.mark.parametrize("artifact", list(cal.PINS))
def test_stale_programme_artifact(tmp_path, monkeypatch, artifact):
    bundle(tmp_path, monkeypatch)
    cal.check_bundle(tmp_path)
    (tmp_path / artifact).write_bytes(b"{}\n")
    with pytest.raises(ValueError, match="stale C5 artifact"):
        cal.check_bundle(tmp_path)


@pytest.mark.parametrize(
    "mutation",
    [
        lambda r, b, p: r.update(programme_sha256="0" * 64),
        lambda r, b, p: r["profile"].update(pv_floor=False),
        lambda r, b, p: r["profile"].update(f_dly=1),
        lambda r, b, p: r["attention"].update(service_end=1901),
        lambda r, b, p: b["ages"]["attn"].update(D_RL=32),
        lambda r, b, p: b["ages"]["pv"].update({"0": 52}),
        lambda r, b, p: b.update(error="invalid"),
        lambda r, b, p: p.update(verdict="FAIL"),
        lambda r, b, p: p["values"].update(ZB_ADD=0),
        lambda r, b, p: p["verify"]["link_check"].update(findings=["stale"]),
    ],
)
def test_inconsistent_artifacts(tmp_path, monkeypatch, mutation):
    bundle(tmp_path, monkeypatch, mutation)
    with pytest.raises(ValueError):
        cal.check_bundle(tmp_path)


def test_all_contexts_and_single_gap_mutation():
    if not shutil.which("iverilog") or not shutil.which("vvp"):
        pytest.skip("Icarus required to execute RTL")
    attn = cal.ROOT / "rtl/qwen_sys/kv_bootage_20261019" / wide.ATTN
    assert wide.digest(attn.read_bytes()) == wide.PARENT[wide.ATTN]
    candidate = cal.specialize(wide.widen(wide.ATTN, attn.read_text()))
    assert not re.search(r"\d+'d\d+\?", candidate)
    cal.simulate(candidate)
    with pytest.raises(ValueError, match="RTL calendar"):
        cal.simulate(cal.replace_once(candidate, "14'd3000", "14'd3001"))
    with pytest.raises(ValueError):
        cal.specialize(candidate)
