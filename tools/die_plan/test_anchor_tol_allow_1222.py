"""ANCHOR-TOL-ALLOW 12-22 (COORD ruling A1; PLAN-GROWTH-2 kv_leaf__t2): the gate (landing_remap anchor mode) reads the anchor tol_um from the CANDIDATE plan ONLY for a (type, tol, plan sha12)
triple listed in the COORD-issued lanes/ANCHOR-TOL-ALLOW.tsv.  Fixture: the five anchored relays of ot_s81sl_kv_leaf__t2 at depth 18 with the bind-time gaps measured on epyc13
(bind_errors_all.json): 343.3 / 434.0 / 324.4 / 468.1 / 421.9 um; tol 300 refuses, 460 refuses, 475 passes."""
import copy
import hashlib
import json
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import anchor_tol_allow as AT  # noqa: E402
import landing_remap as LR  # noqa: E402
import reset_anchor as RA  # noqa: E402

TN = "ot_s81sl_kv_leaf__t2"
SHA = "07d2b7afd3c2"
NOW = 1_800_000_000
GAPS = {"rst_rl_1040": 343.3, "rst_rl_1408": 434.0, "rst_rl_357": 324.4, "rst_rl_545": 468.1, "rst_rl_887": 421.9}          # anchored name -> distance to its nearest same-depth relay (um)
NEARBY = {"rst_rl_1040": "rst_rl_521", "rst_rl_1408": "rst_rl_892", "rst_rl_357": "rst_rl_1015", "rst_rl_545": "rst_rl_540", "rst_rl_887": "rst_rl_796"}


def old_tree():
    return {"relays": [dict(q=n, depth=18, xy=[1000.0 * i, 0.0]) for i, n in enumerate(sorted(GAPS))]}


def new_tree():
    """the anchored names are gone (the cut renumbered them); each has ONE same-depth relay at its gap (Manhattan, along x)"""
    rows = []
    for i, n in enumerate(sorted(GAPS)):
        rows.append(dict(q=NEARBY[n], depth=18, xy=[1000.0 * i + GAPS[n], 0.0]))
    return {"relays": rows}


def plan(tol_cand=None, with_anchor=True):
    refs = {f"b{i}": {"stages": [dict(xy_um=[1.0, 1.0], raw_reset=n)]} for i, n in enumerate(sorted(GAPS))}
    t = {"clock": {"tap_mode": "density", "tap_radius_um": 200.0, "landing_reader_start": {"depth": 2, "branches": refs},
                   "landing_contract": {"pins": []}, "taps": []}}
    pl = {"partition_types": {TN: t}}
    if with_anchor:
        t["clock"][RA.KEY] = RA.record(t, old_tree(), HERE, tol_cand or 300.0)
    return pl


def run(allow, cand_tol, sha=SHA):
    old, new = plan(300.0), plan(cand_tol)
    kw = dict(resets="anchor", ported_fn=lambda tree: set(), groups_fn=lambda raw, tn: {}, tol_allow=allow, plan_sha12=sha,
              tree_fn=lambda raw, tn: old_tree() if raw is old else new_tree())
    return old, new, kw


def go(allow, cand_tol, **k):
    old, new, kw = run(allow, cand_tol, **k)
    rec = LR.remap_plan(old, new, HERE, HERE, **kw)
    return old, new, rec


def line(typ=TN, tol=500, ref="OWNER 12-22 growth", sha=SHA, by="COORD", exp=NOW + 3600):
    return "\t".join([typ, str(tol), ref, sha, by, str(exp)]) + "\n"


def rows(*lines, now=NOW):
    return AT.parse([ln for x in lines for ln in x.splitlines(True)], now)


# ---- the fixture itself: the bind-time gaps
def test_the_five_gaps_refuse_at_300_and_460_and_pass_at_475():
    for tol, ok in ((300.0, False), (460.0, False), (468.0, False), (475.0, True), (500.0, True)):
        pl = plan(tol)
        t = pl["partition_types"][TN]
        if ok:
            RA.resolve(TN, copy.deepcopy(t), new_tree(), HERE, lambda tree: set())
        else:
            with pytest.raises(RA.AnchorError, match="nearest same-depth relay"):
                RA.resolve(TN, copy.deepcopy(t), new_tree(), HERE, lambda tree: set())


# ---- the allowlist file
def test_the_list_parses_only_valid_lines():
    good = line()
    assert [r["type"] for r in rows(good)] == [TN]
    bad = [line(tol=601), line(tol=0), line(tol=-5), line(tol="nan"), line(tol="inf"), line(tol="x"), line(ref="lane said so"), line(sha="07d2b7afd3c"), line(sha="07D2B7AFD3C2"), line(sha="g" * 12),
           line(by="ab"), line(exp=NOW - 1), line(exp=NOW), line(exp=NOW + 72 * 3600 + 1), line(exp="soon"), line(exp="nan"), line(typ=""), "# " + good, "a\tb\n"]
    for b in bad:
        assert rows(b) == [], b
    assert [r["tol_um"] for r in rows(line(tol=600))] == [600.0]                              # 600 inclusive
    assert rows(line(exp=NOW + 72 * 3600)) != []                                              # 72 h inclusive
    assert rows(line(exp="2027-01-01T00:00:00Z"), now=1_798_000_000.0) == []                  # an ISO expiry far ahead is a long-lived line: invalid
    assert len(rows(line(sha="aaaaaaaaaaaa") + line(), line(typ="other"))) == 3


def test_the_first_valid_line_of_a_type_and_plan_wins():
    r = rows(line(tol=400) + line(tol=600))
    assert [x["tol_um"] for x in r] == [400.0]


def test_a_missing_hub_file_allows_nothing(tmp_path):
    assert AT.load_hub(NOW, str(tmp_path / "absent.tsv")) == []
    p = tmp_path / "a.tsv"
    p.write_text(line())
    assert [r["type"] for r in AT.load_hub(NOW, str(p))] == [TN]
    assert AT.HUB_ALLOW.startswith("/srv/opentallas-scratch2/claude/hub-coord/lanes/")


# ---- effective_tol
@pytest.mark.parametrize("kw,expect", [
    (dict(tn=TN, base=300.0, cand=475.0, sha=SHA), 475.0),
    (dict(tn=TN, base=300.0, cand=500.0, sha=SHA), 500.0),
    (dict(tn=TN, base=300.0, cand=501.0, sha=SHA), 300.0),                                     # above the line's tol
    (dict(tn="other_type", base=300.0, cand=475.0, sha=SHA), 300.0),                           # another type
    (dict(tn=TN, base=300.0, cand=475.0, sha="aaaaaaaaaaaa"), 300.0),                          # another plan
    (dict(tn=TN, base=300.0, cand=475.0, sha=None), 300.0),
    (dict(tn=TN, base=300.0, cand=250.0, sha=SHA), 300.0),                                     # never lowers
    (dict(tn=TN, base=300.0, cand=300.0, sha=SHA), 300.0),
    (dict(tn=TN, base=300.0, cand=None, sha=SHA), 300.0),
    (dict(tn=TN, base=300.0, cand="x", sha=SHA), 300.0),
    (dict(tn=TN, base=300.0, cand=float("nan"), sha=SHA), 300.0),
    (dict(tn=TN, base=300.0, cand=float("inf"), sha=SHA), 300.0),
    (dict(tn=TN, base=300.0, cand=601.0, sha=SHA), 300.0)])
def test_effective_tol_table(kw, expect):
    allow = rows(line(tol=500))
    assert AT.effective_tol(kw["tn"], kw["base"], kw["cand"], kw["sha"], allow)[0] == expect


def test_a_line_above_the_cap_never_raises_and_600_is_the_ceiling():
    assert AT.effective_tol(TN, 300.0, 601.0, SHA, rows(line(tol=600)))[0] == 300.0
    assert AT.effective_tol(TN, 300.0, 600.0, SHA, rows(line(tol=600)))[0] == 600.0
    assert AT.effective_tol(TN, 300.0, 475.0, SHA, [])[0] == 300.0 and AT.effective_tol(TN, 300.0, 475.0, SHA, None)[0] == 300.0


# ---- landing_remap (the gate's step)
def test_an_allowlisted_pair_uses_the_raised_tol_and_the_anchor_is_re_picked():
    old, new, rec = go(rows(line(tol=500)), 475.0)
    assert rec["anchor_tol_allow"] == [dict(type=TN, was=300.0, now=475.0, note=rec["anchor_tol_allow"][0]["note"])] and "ANCHOR-TOL-ALLOW" in rec["anchor_tol_allow"][0]["note"]
    raws = {s["raw_reset"] for b in new["partition_types"][TN]["clock"]["landing_reader_start"]["branches"].values() for s in b["stages"]}
    assert raws == set(NEARBY.values())                                                       # every anchored reference re-picked onto the nearest relay
    a = new["partition_types"][TN]["clock"][RA.KEY]
    assert a["tol_um"] == 475.0                                                               # the candidate keeps the tolerance the bind will read: gate and bind agree
    RA.resolve(TN, new["partition_types"][TN], new_tree(), HERE, lambda tree: set())          # the bind's own check accepts it


def test_without_the_allowlist_the_base_tol_stands_and_the_gate_refuses():
    for allow in (None, [], rows(line(typ="other")), rows(line(sha="aaaaaaaaaaaa")), rows(line(exp=NOW - 5)), rows(line(tol=601)), rows(line(tol=400))):
        with pytest.raises((RA.AnchorError, LR.RemapError), match="nearest same-depth relay|tol|tolerance"):
            go(allow, 475.0)


def test_a_candidate_that_asks_for_less_than_the_line_allows_gets_what_it_asked_for():
    with pytest.raises((RA.AnchorError, LR.RemapError)):
        go(rows(line(tol=600)), 460.0)                                                        # the gaps need 468.1: 460 refuses even with a 600 line
    old, new, rec = go(rows(line(tol=600)), 475.0)
    assert new["partition_types"][TN]["clock"][RA.KEY]["tol_um"] == 475.0                      # not 600


def test_the_lane_typed_line_in_a_lane_writable_path_does_nothing(tmp_path, monkeypatch):
    p = tmp_path / "plan_dir" / "lanes"
    p.mkdir(parents=True)
    (p / "ANCHOR-TOL-ALLOW.tsv").write_text(line())
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("OT_ANCHOR_TOL_ALLOW", str(p / "ANCHOR-TOL-ALLOW.tsv"))
    monkeypatch.setenv("OT_COORD", str(tmp_path / "plan_dir"))
    monkeypatch.setattr(AT, "HUB_ALLOW", str(tmp_path / "no_hub" / "ANCHOR-TOL-ALLOW.tsv"))
    assert AT.load_hub(NOW) == []                                                              # only the fixed hub path is read: no env var, no cwd, no plan dir
    with pytest.raises((RA.AnchorError, LR.RemapError)):
        go(AT.load_hub(NOW), 475.0)
    lr, at = (HERE / "landing_remap.py").read_text(), (HERE / "anchor_tol_allow.py").read_text().split('"""', 2)[2]
    assert "--tol-allow" not in lr and "ANCHOR_TOL" not in lr and "os.environ" not in at and "getenv" not in at          # no flag and no environment variable names a list


def test_the_cli_reads_the_allowlist_only_from_the_hub_path_and_the_plan_file_sha(tmp_path, monkeypatch, capsys):
    old, new = plan(300.0), plan(475.0)
    for n, p in (("old.json", old), ("new.json", new)):
        (tmp_path / n).write_text(json.dumps(p))
    sha = hashlib.sha256((tmp_path / "new.json").read_bytes()).hexdigest()[:12]
    hub = tmp_path / "hub.tsv"
    hub.write_text(line(sha=sha, exp=int(time.time()) + 3600))
    monkeypatch.setattr(AT, "HUB_ALLOW", str(hub))
    got = LR.cli_tol_allow(str(tmp_path / "new.json"))
    assert got[1] == sha and [r["type"] for r in got[0]] == [TN]
    monkeypatch.setattr(AT, "HUB_ALLOW", str(tmp_path / "gone.tsv"))
    assert LR.cli_tol_allow(str(tmp_path / "new.json"))[0] == []


def test_other_types_in_the_same_run_keep_the_base_tol():
    old, new = plan(300.0), plan(475.0)
    other = copy.deepcopy(new["partition_types"][TN])
    new["partition_types"]["other_type"] = other
    old["partition_types"]["other_type"] = copy.deepcopy(old["partition_types"][TN])
    kw = dict(resets="anchor", ported_fn=lambda tree: set(), groups_fn=lambda raw, tn: {}, tol_allow=rows(line(tol=500)), plan_sha12=SHA,
              tree_fn=lambda raw, tn: old_tree() if raw is old else new_tree(), types=["other_type"])
    with pytest.raises((RA.AnchorError, LR.RemapError)):
        LR.remap_plan(old, new, HERE, HERE, **kw)                                              # the allowlisted type is TN: other_type is refused at 300


def test_the_cli_main_hands_the_hub_rows_and_the_candidate_sha_to_the_remap(tmp_path, monkeypatch):
    for n, p in (("old.json", plan(300.0)), ("new.json", plan(475.0))):
        (tmp_path / n).write_text(json.dumps(p))
    sha = hashlib.sha256((tmp_path / "new.json").read_bytes()).hexdigest()[:12]
    hub = tmp_path / "hub.tsv"
    hub.write_text(line(sha=sha, exp=int(time.time()) + 3600))
    monkeypatch.setattr(AT, "HUB_ALLOW", str(hub))
    seen = {}

    def fake_remap(old, new, root, plan_dir, types, *a, **kw):
        seen.update(kw)
        return {"resets": [], "taps": [], "adopted": {}, "skipped": [], "anchors": []}
    monkeypatch.setattr(LR, "remap_plan", fake_remap)
    LR.main(["landing_remap.py", str(tmp_path / "old.json"), str(tmp_path / "new.json"), str(tmp_path / "out.json"), "--resets", "anchor", "--root", str(HERE.parents[1])])
    assert seen["plan_sha12"] == sha and [r["type"] for r in seen["tol_allow"]] == [TN]


def test_a_non_allowlisted_run_restores_the_base_anchor_untouched():
    """a caller-supplied tol_um (here 50) judges the run but never replaces the base anchor on the output (only an allowlisted raise is kept)"""
    old, new = plan(300.0), plan(300.0)
    small = {"relays": [dict(q=n, depth=18, xy=[1000.0 * i + 10.0, 0.0]) for i, n in enumerate(sorted(GAPS))]}
    kw = dict(resets="anchor", ported_fn=lambda tree: set(), groups_fn=lambda raw, tn: {}, tol_um=50.0, tree_fn=lambda raw, tn: old_tree() if raw is old else small)
    LR.remap_plan(old, new, HERE, HERE, **kw)
    assert new["partition_types"][TN]["clock"][RA.KEY]["tol_um"] == 300.0
