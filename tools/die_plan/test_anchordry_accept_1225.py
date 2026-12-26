"""ANCHORDRY-ACCEPT 12-25: reset depth changes COORD accepted by name ($OT_ANCHORDRY_ALLOW).  Everything that is not exactly the entry stays FAIL; an entry that decides nothing is an error."""
import hashlib
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plan_gate_pre as G  # noqa: E402
from test_anchor_dry import NEW, _plan, _type  # noqa: E402

REF = "COORD 2026-12-25"
ARR = "arrival unchanged, source hub x.tsv"


@pytest.fixture
def gate(tmp_path, monkeypatch):
    """two types at another depth than the base: S 1/2 (one relay), R 1/2 and 3/2 (two relays)"""
    base = _plan(S=_type("rst_rl_1", "rst_rl_3"), R=_type("rst_rl_1", "rst_rl_2"), Q=_type("rst_rl_1"))
    row = _plan(S=_type("rst_rl_1", "rst_rl_4", tree=NEW), R=_type("rst_rl_1", "rst_rl_4", tree=NEW), Q=_type("rst_rl_2", tree=NEW))
    b, p, f = tmp_path / "base.json", tmp_path / "plan.json", tmp_path / "accept.tsv"
    b.write_text(json.dumps(base)); p.write_text(json.dumps(row))
    monkeypatch.delenv("OT_ANCHORDRY_ALLOW", raising=False)
    monkeypatch.delenv("OT_ANCHORDRY_SOLVE", raising=False)
    sha = hashlib.sha256(p.read_bytes()).hexdigest()

    def run(*rows):
        if rows:
            f.write_text("# comment\n" + "".join("\t".join(r) + "\n" for r in rows)); monkeypatch.setenv("OT_ANCHORDRY_ALLOW", str(f))
        return G.check_anchordry(None, str(p), base=str(b))
    run.sha, run.file, run.plan, run.base = sha, f, p, b
    return run


def entry(g, tn="S", pairs="1/2", sha=None, cls="ANCHORDRY", arr=ARR, ref=REF):
    return (sha or g.sha, tn, cls, pairs, arr, ref)


def fails(lines, cls):
    return [x for x in lines if x.startswith(f"FAIL {cls} ")]


def test_without_a_file_nothing_changes(gate):
    out = gate()
    assert [x.split()[2] for x in fails(out, "ANCHORDRY")] == ["R:", "S:"] and not any("ACCEPT" in x for x in out)


def test_right_entries_accept_exactly_their_findings(gate):
    out = gate(entry(gate), entry(gate, "R", "3/2,1/2"))
    assert [x for x in out if x.startswith("FAIL")] == []
    acc = [x for x in out if x.startswith("WARN ANCHORDRY-ACCEPTED ")]
    assert len(acc) == 2 and all(REF in x and ARR in x for x in acc)


def test_one_right_entry_leaves_the_other_type_failing(gate):
    out = gate(entry(gate))
    assert [x.split()[2] for x in fails(out, "ANCHORDRY")] == ["R:"] and not fails(out, "ANCHORDRY-ACCEPT")


@pytest.mark.parametrize("kw,still", [
    (dict(pairs="2/1"), "S:"), (dict(pairs="1/3"), "S:"), (dict(pairs="1/2,3/2"), "S:"),        # wrong depth, swapped, one pair too many
    (dict(tn="R"), "S:"),                                                                       # R has a second pair the entry leaves out
    (dict(tn="Q"), "S:"), (dict(tn="NOPE"), "S:"),                                              # a type without a finding, a type that does not exist
    (dict(sha="0" * 64), "S:"), (dict(sha="short"), "S:"),                                      # another plan
    (dict(cls="TAPREBIND"), "S:"), (dict(cls="anchordry"), "S:"),                               # another class
    (dict(arr=" "), "S:"), (dict(ref=""), "S:"), (dict(pairs="12"), "S:"),                      # not complete
])
def test_everything_else_stays_red_and_is_an_error(gate, kw, still):
    out = gate(entry(gate, **kw))
    assert still in [x.split()[2] for x in fails(out, "ANCHORDRY")] and "R:" in [x.split()[2] for x in fails(out, "ANCHORDRY")]
    assert len(fails(out, "ANCHORDRY-ACCEPT")) == 1 and not any("ACCEPTED" in x for x in out)


def test_two_entries_for_one_type_and_a_missing_file(gate, monkeypatch):
    assert "two entries" in fails(gate(entry(gate), entry(gate, pairs="1/3")), "ANCHORDRY-ACCEPT")[0]
    monkeypatch.setenv("OT_ANCHORDRY_ALLOW", str(gate.file) + ".none")
    assert "not readable" in fails(G.check_anchordry(None, str(gate.plan), base=str(gate.base)), "ANCHORDRY-ACCEPT")[0]


def test_entries_are_errors_when_the_depths_cannot_be_compared(gate):
    gate(entry(gate))
    assert fails(G.check_anchordry(None, str(gate.plan), base=str(gate.base) + ".none"), "ANCHORDRY-ACCEPT")
    bare = json.loads(gate.plan.read_text())
    for t in bare["partition_types"].values():
        t["clock"].pop("reset_tree_anchor")
    gate.plan.write_text(json.dumps(bare))
    gate.file.write_text("\t".join(entry(gate, sha=hashlib.sha256(gate.plan.read_bytes()).hexdigest())) + "\n")
    assert fails(G.check_anchordry(None, str(gate.plan), base=str(gate.base)), "ANCHORDRY-ACCEPT")


def test_the_error_survives_scope_and_a_base_run(gate):
    ln = fails(gate(entry(gate, tn="Q")), "ANCHORDRY-ACCEPT")[0]
    assert G.scope_lines([ln], {"S"}, {"S", "Q", "R"}) == [ln]
    d = G.pending_never_inherited(dict(inherited=[ln, "FAIL GEOM x"], new=[]))
    assert d["new"] == [ln] and d["inherited"] == ["FAIL GEOM x"]


def test_a_result_made_with_the_file_does_not_count_without_it(gate, monkeypatch):
    plain = G.gate_levels_sig()
    gate(entry(gate)); one = G.gate_levels_sig()
    gate(entry(gate, pairs="1/3")); two = G.gate_levels_sig()
    monkeypatch.delenv("OT_ANCHORDRY_ALLOW")
    assert len({plain, one, two}) == 3 and G.gate_levels_sig() == plain
