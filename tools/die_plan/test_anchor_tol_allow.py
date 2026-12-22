"""ANCHOR-TOL-ALLOW (COORD ruling A1): the gate honours a raised anchor tol only for a COORD-issued hub line; real kv_leaf__t2 shape."""
import calendar
import copy
import inspect
import json
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import anchor_tol_allow as ATA  # noqa: E402
import landing_remap as LR  # noqa: E402
import reset_anchor as RA  # noqa: E402
import row_normalize as RN  # noqa: E402

TN = "ot_s81sl_kv_leaf__t2"
GAPS = [343.3, 324.4, 421.9, 434.0, 468.125]          # PLAN-GROWTH-2 gate4_relay_t1rs bind_errors_all.json, depth 18
NOW = calendar.timegm(time.strptime("2026-12-22T12:00:00", "%Y-%m-%dT%H:%M:%S"))
SHA = "585324b6bc34"


def _tree(rows):
    return {"relays": [dict(q=q, depth=d, xy=list(xy)) for q, d, xy in rows]}


OLD_T = _tree([(f"rst_rl_{10 + i}", 18, (1000.0 * i, 0.0)) for i in range(5)])
NEW_T = _tree([(f"rst_rl_{20 + i}", 18, (1000.0 * i + g, 0.0)) for i, g in enumerate(GAPS)])


def _plan(tol):
    stages = [dict(xy_um=[10.0 * i, 0.0], raw_reset=f"rst_rl_{10 + i}") for i in range(5)]
    t = {"clock": {"landing_writer_start": {"depth": 5, "branches": {"b_o": {"stages": stages}}}}}
    t["clock"][RA.KEY] = RA.record(t, OLD_T, HERE, tol)
    return {"partition_types": {TN: t, "other": copy.deepcopy(t)}}


def _remap(allow, base_tol=300.0, cand_tol=None):
    old, new = _plan(base_tol), _plan(cand_tol or base_tol)
    LR.remap_plan(old, new, HERE, HERE, {TN}, resets="anchor", tree_fn=lambda raw, tn: OLD_T if raw is old else NEW_T,
                  ported_fn=lambda tree: set(), bound_old=False, tol_allow=allow)
    return new


def _refs(new):
    return sorted({c[k] for c, k in RA.refs(new["partition_types"][TN])})


def test_base_tol_300_refuses_the_five_gaps():
    with pytest.raises(RA.AnchorError, match="> tol 300"):
        _remap(None)
    with pytest.raises(RA.AnchorError, match="> tol 300"):
        _remap({})


def test_allowed_475_passes_and_the_plan_keeps_the_raised_tol():
    new = _remap({TN: 475.0}, cand_tol=475.0)
    assert _refs(new) == [f"rst_rl_{20 + i}" for i in range(5)]
    assert new["partition_types"][TN]["clock"][RA.KEY]["tol_um"] == 475.0     # the bind reads this: gate and bind agree


def test_460_refuses_and_468_125_is_the_boundary():
    with pytest.raises(RA.AnchorError, match=r"468\.1 um > tol 460"):
        _remap({TN: 460.0})
    assert _refs(_remap({TN: 468.125}))[0] == "rst_rl_20"
    with pytest.raises(RA.AnchorError):
        _remap({TN: 468.0})


def test_never_lowers_cap_600_and_other_type():
    with pytest.raises(RA.AnchorError, match="> tol 300"):
        _remap({TN: 250.0})
    with pytest.raises(RA.AnchorError, match="> tol 300"):
        _remap({TN: 601.0})                                # over the cap: ignored in the source too
    with pytest.raises(RA.AnchorError, match="> tol 300"):
        _remap({"other": 475.0})


# ---------------------------------------------------------------- the hub list
def line(tn=TN, tol=475, sha=SHA, exp="2026-12-24T12:00:00Z", ref="COORD-1", by="COORD"):
    return "\t".join(map(str, (tn, tol, ref, sha, by, exp))) + "\n"


def cand(tol=475.0, base=300.0):
    return _plan(base), _plan(tol)


def _allowed(text, base, c, sha=SHA):
    return ATA.allowed_tols(ATA.parse(text, NOW), ATA.candidate_raises(base, c), sha, NOW)


def test_valid_line_allows_exactly_its_type_and_sha():
    assert _allowed(line(), *cand()) == {TN: 475.0}


@pytest.mark.parametrize("kw", [dict(sha="0" * 12), dict(exp="2026-12-22T11:00:00Z"), dict(exp="2026-12-26T12:00:00Z"),
                                dict(tol=601), dict(tol=0), dict(tol="nan"), dict(tn="other_type"), dict(sha="XYZ"),
                                dict(exp="soon"), dict(ref=""), dict(tol=400)])           # tol 400 < the plan's 475
def test_bad_line_has_no_effect(kw):
    assert _allowed(line(**kw), *cand()) == {}


def test_cap_600_and_72h_are_inclusive():
    assert _allowed(line(tol=600, exp="2026-12-25T12:00:00Z"), *cand(600.0)) == {TN: 600.0}


def test_malformed_garbage_and_short_lines_have_no_effect():
    assert ATA.parse("garbage\n# c\n\n" + line().rsplit("\t", 1)[0] + "\n\x00\xff", NOW) == []


def test_plan_edited_after_issue_changes_sha12(tmp_path):
    base, c = cand()
    p = tmp_path / "plan.json"
    p.write_text(json.dumps(c))
    sha = ATA.sha12_file(p)
    ok, _ = ATA.for_plan(base, c, p, text=line(sha=sha), now=NOW)
    assert ok == {TN: 475.0}
    c["partition_types"]["other"]["note"] = "edited"
    p.write_text(json.dumps(c))
    ok, why = ATA.for_plan(base, c, p, text=line(sha=sha), now=NOW)
    assert ok == {} and TN in why


def test_no_raise_never_reads_the_hub():
    base = _plan(300.0)
    assert ATA.for_plan(base, copy.deepcopy(base), None, fetch_fn=lambda: pytest.fail("hub read")) == ({}, {})


# ---------------------------------------------------------------- authority: only the hub's file
def test_lane_writable_paths_are_never_read(tmp_path, monkeypatch):
    forged = tmp_path / "lanes"
    forged.mkdir()
    (forged / "ANCHOR-TOL-ALLOW.tsv").write_text(line())
    monkeypatch.setenv("OT_COORD_DIR", str(tmp_path))
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.chdir(tmp_path)
    calls = []

    def run(cmd, **kw):
        calls.append(cmd)
        return type("R", (), dict(returncode=1, stdout=""))()
    assert ATA._fetch("hub1", ("hub1",), "builder7", None, run) is None            # a build host: ssh to the hub only, local copies ignored
    assert calls and calls[0][-2] == "hub1" and calls[0][-1].endswith("lanes/ANCHOR-TOL-ALLOW.tsv")
    base, c = cand()
    ok, _ = ATA.for_plan(base, c, None, fetch_fn=lambda: ATA._fetch("hub1", ("hub1",), "builder7", None, run), now=NOW)
    assert ok == {}


def test_hub_reads_its_own_regular_file_not_a_symlink(tmp_path):
    (tmp_path / "lanes").mkdir()
    real = tmp_path / "real.tsv"
    real.write_text(line())
    link = tmp_path / "lanes" / "ANCHOR-TOL-ALLOW.tsv"
    link.symlink_to(real)
    assert ATA._fetch("h", ("h",), "h", str(tmp_path), None) is None
    link.unlink()
    link.write_text(line())
    assert ATA._fetch("h", ("h",), "h", str(tmp_path), None) == line()


@pytest.mark.parametrize("var", ["OT_ROW_GATE_HUB", "OT_HUB", "OT_COORD_DIR", "OT_COORD", "COORD_DIR", "OT_ANCHOR_TOL_ALLOW", "OT_ROW_GATE_KW_JSON"])
def test_lane_cannot_make_itself_the_authority_by_environment(tmp_path, monkeypatch, var):
    """a lane on a build host sets the hub variable (and every similar one) to its own host name and plants a valid line in its own ~/coord:
    the reader must still ssh to the fixed hub and must never read the local file."""
    import importlib
    import socket
    (tmp_path / "coord" / "lanes").mkdir(parents=True)
    (tmp_path / "coord" / "lanes" / "ANCHOR-TOL-ALLOW.tsv").write_text(line())
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv(var, "builder7" if var.endswith("HUB") else str(tmp_path / "coord"))
    monkeypatch.setattr(socket, "gethostname", lambda: "builder7")
    mod = importlib.reload(ATA)
    try:
        calls = []

        def run(cmd, **kw):
            calls.append(cmd)
            return type("R", (), dict(returncode=1, stdout=""))()
        monkeypatch.setattr(mod.subprocess, "run", run)
        assert mod.fetch() is None                                   # refused: the local file was not read
        assert calls and calls[0][-2] == "intel2"                   # ... the fixed hub was asked instead
        base, c = cand()
        ok, why = mod.for_plan(base, c, None, now=NOW)
        assert ok == {} and why
        assert mod.HUB == "intel2"
    finally:
        monkeypatch.undo()
        importlib.reload(ATA)


def test_hub_local_read_ignores_home_env(tmp_path, monkeypatch):
    """on the hub the file comes from the password-database home, not $HOME"""
    (tmp_path / "coord" / "lanes").mkdir(parents=True)
    (tmp_path / "coord" / "lanes" / "ANCHOR-TOL-ALLOW.tsv").write_text(line())
    monkeypatch.setenv("HOME", str(tmp_path))
    import pwd
    real = pwd.getpwuid(ATA.os.getuid()).pw_dir
    assert real != str(tmp_path)
    assert str(tmp_path) not in inspect.getsource(ATA._read_hub_local)
    assert "expanduser" not in inspect.getsource(ATA._read_hub_local) and "HOME" not in inspect.getsource(ATA._read_hub_local)


def test_production_fetch_has_no_caller_chosen_source():
    assert not inspect.signature(ATA.fetch).parameters
    assert "OT_ROW_GATE_HUB" not in inspect.getsource(ATA)


def test_production_reader_takes_no_source_from_env_or_plan():
    assert "environ" not in inspect.getsource(ATA.fetch) and "environ" not in inspect.getsource(ATA.for_plan)


# ---------------------------------------------------------------- normalize wiring
def _normalize(tmp_path, text_of_sha, monkeypatch):
    base, c = _plan(300.0), _plan(475.0)
    p = tmp_path / "plan.json"
    p.write_text(json.dumps(c))
    seen = {}

    def fake(braw, raw, tree, plan_path, types, tol_allow=None):
        seen["a"] = tol_allow
        return {}, {}
    monkeypatch.setattr(RN, "step_landremap", fake)
    monkeypatch.setattr(RN, "tap_readers", lambda *a, **k: (None, None))
    monkeypatch.setattr(RN, "tapset_changed", lambda *a, **k: [])
    hooks = dict(resite=lambda b, t, r: None, base_count=lambda tn: 0, legal_for=lambda tn: (lambda x, y: True, []),
                 tol_allow_text=text_of_sha(ATA.sha12_file(p)))
    rep = RN.normalize_plan(base, c, None, None, p, skip=("reprice", "legal", "tapname", "retap"), hooks=hooks)
    return rep, seen


def _future(sha):
    return line(sha=sha, exp=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() + 3600)))


def test_normalize_hands_only_an_issued_tol_to_landremap(tmp_path, monkeypatch):
    rep, seen = _normalize(tmp_path, _future, monkeypatch)
    assert seen["a"] == {TN: 475.0} and rep["anchor_tol_allowed"] == {TN: 475.0}
    rep, seen = _normalize(tmp_path, lambda sha: _future("0" * 12), monkeypatch)
    assert seen["a"] == {} and TN in rep["anchor_tol_refused"]
    rep, seen = _normalize(tmp_path, lambda sha: "", monkeypatch)
    assert seen["a"] == {} and TN in rep["anchor_tol_refused"]


# ---------------------------------------------------------------- each layer on its own (parse and allowed_tols both fail closed)
@pytest.mark.parametrize("kw", [dict(tol=601), dict(tol=0), dict(tol=-5), dict(tol="nan"), dict(tol="inf"), dict(exp="2026-12-22T11:00:00Z"),
                                dict(exp="2026-12-25T12:00:01Z"), dict(sha="XYZ"), dict(sha="ABCDEF123456"), dict(sha="0" * 13)])
def test_parse_alone_drops_the_line(kw):
    assert ATA.parse(line(**kw), NOW) == []


def _d(**kw):
    return dict(ATA.parse(line(), NOW)[0], **kw)


@pytest.mark.parametrize("kw", [dict(tol_um=601.0), dict(expires_utc="2026-12-22T11:00:00Z"), dict(expires_utc="2026-12-26T12:00:00Z"),
                                dict(plan_sha12="0" * 12), dict(type="other")])
def test_allowed_tols_alone_refuses_a_hand_made_line(kw):
    assert ATA.allowed_tols([_d(**kw)], {TN: 475.0}, SHA, NOW) == {}
    assert ATA.allowed_tols([_d()], {TN: 475.0}, SHA, NOW) == {TN: 475.0}
    assert ATA.allowed_tols([_d()], {TN: 475.0}, None, NOW) == {}


def test_hub_file_of_another_owner_is_refused(tmp_path, monkeypatch):
    (tmp_path / "lanes").mkdir()
    (tmp_path / "lanes" / "ANCHOR-TOL-ALLOW.tsv").write_text(line())
    assert ATA._fetch("h", ("h",), "h", str(tmp_path), None) == line()
    me = ATA.os.getuid()
    monkeypatch.setattr(ATA.os, "getuid", lambda: me + 1)
    assert ATA._fetch("h", ("h",), "h", str(tmp_path), None) is None
