"""apply_cabind_settle_sync.py (KVPVR-SETTLE 12-19): sync ONE field of a live plan of record,
clock.landing_network.count_aligned_bind.root_settle_cycles, to its sidecar's count_aligned.root_settle_cycles.

The fixture has the measured shape of plan_row_KV-AREA-C5 (sha256 8357b39a4765...) vs sidecar_kvdie_row6_1201
(3c1b7044a233...): plan count_aligned_bind {root hub_C, pad 0, root_settle_cycles 763, schema v2}, sidecar 796, the
sidecar's boot_budget.ready_at_glue_max_cycles 763 (where the plan's stale 763 came from), compact on-disk json.
The contract tested is plan_gate_pre CABIND's own verdict before/after, not a snapshot of this tool's output.
"""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
TOOL = HERE / "apply_cabind_settle_sync.py"
sys.path.insert(0, str(HERE))
import apply_cabind_settle_sync as M  # noqa: E402
import plan_gate_pre as G  # noqa: E402

BIND = {"pad": 0, "root": "hub_C", "root_settle_cycles": 763, "schema": "opentallas.count_align_bind.v2"}


def _plan(bind=None, extra=None):
    p = {"budgets": {"x": [1, 2]},
         "clock": {"landing_network": {"data_cycles_per_crossing": "count_aligned", "count_aligned_cycles": {},
                                       "count_aligned_bind": dict(bind or BIND)}},
         "partitions": [], "ports": [],
         # a decoy 763 elsewhere in the plan: it must survive untouched
         "reset": {"release": "wavefront", "ready_bound": 763}}
    if extra:
        p.update(extra)
    return p


def _side(settle=796, release=447, depth=328, budget=True):
    """collector boot model shaped like sidecar_kvdie_row6_1201: ready bound = release 447 + ring train 21 + chain depth
    = 796 (plan_gate_pre.start_settle_bound gives 796 on the real sidecar at its release 447, EXTRACTED 12-18)"""
    bud = {"ready_at_glue_max_cycles": 763, "ring_train_max_cycles": 21, "raw_reset_release_max_cycles": release,
           "local_registered_depths": {"hub_C": depth}}
    return {"collector": ({"root": "hub_C", "edges": [], "boot_budget": bud} if budget else {}),
            "count_aligned": {"schema": "opentallas.count_align_bind.v2", "root": "hub_C", "pad": 0,
                              "root_settle_cycles": settle, "ports": {}}}


def _compact(raw):
    return json.dumps(raw, separators=(",", ":")).encode() + b"\n"


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def _files(tmp_path, plan=None, side=None, plan_bytes=None):
    pp, sp = tmp_path / "plan_row.json", tmp_path / "sidecar.json"
    pp.write_bytes(plan_bytes if plan_bytes is not None else _compact(plan or _plan()))
    sp.write_bytes(_compact(side or _side()))
    return pp, sp


def _cli(pp, sp, *rest, settle=796, psha=None, ssha=None):
    args = [sys.executable, str(TOOL), str(pp), str(sp), *rest, "--settle", str(settle),
            "--expect-plan-sha256", psha or _sha(pp.read_bytes()),
            "--expect-sidecar-sha256", ssha or _sha(sp.read_bytes()), "--why", "test"]
    return subprocess.run(args, capture_output=True, text=True)


def _cabind_fails(pp, sp):
    return [l for l in G.check_cabind(str(pp), str(sp)) if l.startswith("FAIL")]


# ---- the contract: CABIND FAILs on the measured shape before, passes after, and only the one field moves ----------

def test_cabind_fails_before_and_passes_after(tmp_path):
    pp, sp = _files(tmp_path)
    before = _cabind_fails(pp, sp)
    assert before == ["FAIL CABIND count_aligned_bind root_settle_cycles plan 763 != sidecar 796"]
    out = tmp_path / "out.json"
    r = _cli(pp, sp, str(out))
    assert r.returncode == 0, r.stderr
    assert _cabind_fails(out, sp) == []
    rec = json.loads((tmp_path / "out.json.cabind_settle.receipt.json").read_text())
    assert rec["cabind_after"] == []
    assert rec["changed"] == {"path": "clock.landing_network.count_aligned_bind.root_settle_cycles", "from": 763, "to": 796}


def test_only_the_one_field_and_two_digits_change(tmp_path):
    pp, sp = _files(tmp_path)
    old = pp.read_bytes()
    new, was = M.sync(old, _side(), 796)
    assert was == 763
    assert len(new) == len(old)
    assert sum(x != y for x, y in zip(old, new)) == 2                       # "63" -> "96"
    assert M.diff_paths(json.loads(old), json.loads(new)) == [M.KEY_PATH]
    assert json.loads(new)["reset"]["ready_bound"] == 763                  # the decoy 763 is not touched


def test_receipt_shas_and_inputs_untouched(tmp_path):
    pp, sp = _files(tmp_path)
    p0, s0 = pp.read_bytes(), sp.read_bytes()
    out = tmp_path / "out.json"
    assert _cli(pp, sp, str(out)).returncode == 0
    assert pp.read_bytes() == p0 and sp.read_bytes() == s0
    rec = json.loads((tmp_path / "out.json.cabind_settle.receipt.json").read_text())
    assert rec["plan_in_sha256"] == _sha(p0)
    assert rec["sidecar_sha256"] == _sha(s0)
    assert rec["out_sha256"] == _sha(out.read_bytes())
    assert rec["out_canonical_sha256"] == M.canonical_sha(json.loads(out.read_bytes()))
    assert rec["plan_in_canonical_sha256"] != rec["out_canonical_sha256"]


def test_replace_new_inode_keeps_old_bytes_and_other_hardlinks(tmp_path):
    pp, sp = _files(tmp_path)
    old = pp.read_bytes()
    other = tmp_path / "other_lane_tree_copy.json"
    os.link(pp, other)                                                     # another lane's hard link to the same inode
    ino = os.stat(pp).st_ino
    r = _cli(pp, sp, "--replace")
    assert r.returncode == 0, r.stderr
    assert os.stat(pp).st_ino != ino
    assert other.read_bytes() == old                                       # other names keep the old bytes
    kept = tmp_path / f"plan_row.json.pre-cabind-settle.{_sha(old)[:12]}"
    assert kept.read_bytes() == old and os.stat(kept).st_ino == ino       # nothing deleted
    assert json.loads(pp.read_bytes())["clock"]["landing_network"]["count_aligned_bind"]["root_settle_cycles"] == 796
    assert json.loads((tmp_path / "plan_row.json.cabind_settle.receipt.json").read_text())["plan_in_nlink"] == 2
    assert not [p for p in tmp_path.iterdir() if p.name.endswith(".tmp")]


# ---- refusals: each writes nothing -----------------------------------------------------------------------------

def _refuses(tmp_path, r, rc, out=None):
    assert r.returncode == rc, (r.returncode, r.stdout, r.stderr)
    if out is not None:
        assert not out.exists()
    assert not list(tmp_path.glob("*.receipt.json"))


def test_refuses_wrong_plan_sha(tmp_path):
    pp, sp = _files(tmp_path)
    out = tmp_path / "out.json"
    _refuses(tmp_path, _cli(pp, sp, str(out), psha="0" * 64), 2, out)


def test_refuses_wrong_sidecar_sha(tmp_path):
    pp, sp = _files(tmp_path)
    out = tmp_path / "out.json"
    _refuses(tmp_path, _cli(pp, sp, str(out), ssha="0" * 64), 2, out)


def test_refuses_settle_not_the_sidecars(tmp_path):
    pp, sp = _files(tmp_path)
    out = tmp_path / "out.json"
    r = _cli(pp, sp, str(out), settle=800)
    _refuses(tmp_path, r, 1, out)
    assert "the value is the sidecar's" in r.stderr


def test_refuses_already_synced(tmp_path):
    pp, sp = _files(tmp_path, plan=_plan(bind=dict(BIND, root_settle_cycles=796)))
    out = tmp_path / "out.json"
    r = _cli(pp, sp, str(out))
    _refuses(tmp_path, r, 1, out)
    assert "already 796" in r.stderr


def test_refuses_when_another_bind_key_also_differs(tmp_path):
    pp, sp = _files(tmp_path, plan=_plan(bind=dict(BIND, pad=2)))
    out = tmp_path / "out.json"
    r = _cli(pp, sp, str(out))
    _refuses(tmp_path, r, 1, out)
    assert "beyond root_settle_cycles" in r.stderr


def test_refuses_non_compact_plan(tmp_path):
    pp, sp = _files(tmp_path, plan_bytes=(json.dumps(_plan(), indent=1) + "\n").encode())
    out = tmp_path / "out.json"
    r = _cli(pp, sp, str(out))
    _refuses(tmp_path, r, 1, out)
    assert "compact on-disk form" in r.stderr


def test_refuses_when_the_token_is_ambiguous(tmp_path):
    """a second '"root_settle_cycles":763' elsewhere: the byte change can't be proven to be the one field"""
    pp, sp = _files(tmp_path, plan=_plan(extra={"history": {"root_settle_cycles": 763}}))
    out = tmp_path / "out.json"
    r = _cli(pp, sp, str(out))
    _refuses(tmp_path, r, 1, out)
    assert "occurs 2 times" in r.stderr


def test_refuses_missing_bind(tmp_path):
    p = _plan()
    del p["clock"]["landing_network"]["count_aligned_bind"]
    pp, sp = _files(tmp_path, plan=p)
    out = tmp_path / "out.json"
    r = _cli(pp, sp, str(out))
    _refuses(tmp_path, r, 1, out)
    assert "has no clock.landing_network.count_aligned_bind" in r.stderr


def _main_args(pp, sp, *rest):
    return [str(pp), str(sp), *rest, "--settle", "796", "--expect-plan-sha256", _sha(pp.read_bytes()),
            "--expect-sidecar-sha256", _sha(sp.read_bytes()), "--why", "test"]


def test_replace_refuses_when_the_plan_moves_during_the_run(tmp_path, monkeypatch):
    pp, sp = _files(tmp_path)
    args = _main_args(pp, sp, "--replace")
    real = M.sync
    moved = _compact(_plan(extra={"another_lane": 1}))

    def racing(*a, **k):
        res = real(*a, **k)
        pp.write_bytes(moved)                                              # another writer lands meanwhile
        return res
    monkeypatch.setattr(M, "sync", racing)
    assert M.main(args) == 2
    assert pp.read_bytes() == moved                                        # theirs is left alone
    assert not list(tmp_path.glob("*.pre-cabind-settle.*")) and not list(tmp_path.glob("*.tmp"))


def test_refuses_when_the_sidecar_moves_during_the_run(tmp_path, monkeypatch):
    pp, sp = _files(tmp_path)
    out = tmp_path / "out.json"
    args = _main_args(pp, sp, str(out))
    real = M.sync

    def racing(*a, **k):
        res = real(*a, **k)
        sp.write_bytes(_compact(_side(settle=821)))
        return res
    monkeypatch.setattr(M, "sync", racing)
    assert M.main(args) == 1
    assert not out.exists() and not list(tmp_path.glob("*.tmp"))
    assert not list(tmp_path.glob("*.receipt.json"))


def test_refuses_to_clobber_out(tmp_path):
    pp, sp = _files(tmp_path)
    out = tmp_path / "out.json"
    out.write_text("{}")
    r = _cli(pp, sp, str(out))
    assert r.returncode == 2 and out.read_text() == "{}"


@pytest.mark.parametrize("both", [True, False])
def test_needs_exactly_one_of_out_or_replace(tmp_path, both):
    pp, sp = _files(tmp_path)
    p0 = pp.read_bytes()
    rest = [str(tmp_path / "out.json"), "--replace"] if both else []
    r = _cli(pp, sp, *rest)
    assert r.returncode == 2 and pp.read_bytes() == p0


def test_sync_refuses_a_change_touching_more_than_the_field(monkeypatch):
    """the post-write proofs are guards of their own: a serialiser that also drops a key must be refused"""
    real = M.serialise
    calls = []

    def leaky(raw):
        calls.append(1)
        if len(calls) > 1:                                                 # the rewrite, not the form check
            raw = dict(raw)
            raw.pop("budgets")
        return real(raw)
    monkeypatch.setattr(M, "serialise", leaky)
    with pytest.raises(M.SyncError, match="not exactly"):
        M.sync(_compact(_plan()), _side(), 796)


def test_sync_refuses_a_rewrite_with_other_byte_changes(monkeypatch):
    """same parsed content but different bytes elsewhere (here a space after a key): the byte proof must refuse"""
    real = M.serialise
    calls = []

    def spaced(raw):
        calls.append(1)
        b = real(raw)
        return b.replace(b'"budgets":', b'"budgets" :') if len(calls) > 1 else b
    monkeypatch.setattr(M, "serialise", spaced)
    with pytest.raises(M.SyncError, match="more than the one"):
        M.sync(_compact(_plan()), _side(), 796)


# ---- review follow-up: ready-bound guard, symlink and is-file refusals ----------------------------------------------

def test_fixture_bound_is_the_gates_bound():
    assert G.start_settle_bound(_side(), 447) == 796
    assert M.ready_bound(_side()) == (796, 447)


def test_refuses_settle_below_the_ready_bound(tmp_path):
    """the sidecar's own settle (790) is below its ready bound (796): syncing it would carry the START race into the plan"""
    pp, sp = _files(tmp_path, side=_side(settle=790))
    out = tmp_path / "out.json"
    r = _cli(pp, sp, str(out), settle=790)
    _refuses(tmp_path, r, 1, out)
    assert "< the collector ready bound 796" in r.stderr


def test_settle_equal_to_the_bound_passes(tmp_path):
    pp, sp = _files(tmp_path, side=_side(settle=796, depth=328))
    out = tmp_path / "out.json"
    assert _cli(pp, sp, str(out)).returncode == 0


@pytest.mark.parametrize("side,msg", [(lambda: _side(budget=False), "raw_reset_release_max_cycles"),
                                      (lambda: _side(release="447"), "raw_reset_release_max_cycles"),
                                      (lambda: dict(_side(), collector={"boot_budget": {"raw_reset_release_max_cycles": 447}}),
                                       "local_registered_depths")])
def test_refuses_without_a_boot_budget_to_check(tmp_path, side, msg):
    pp, sp = _files(tmp_path, side=side())
    out = tmp_path / "out.json"
    r = _cli(pp, sp, str(out))
    _refuses(tmp_path, r, 1, out)
    assert msg in r.stderr


def test_replace_refuses_a_symlinked_plan(tmp_path):
    pp, sp = _files(tmp_path)
    real = tmp_path / "real_plan.json"
    pp.rename(real)
    pp.symlink_to(real)
    r0 = real.read_bytes()
    r = _cli(pp, sp, "--replace", psha=_sha(r0))
    assert r.returncode == 2 and "is a symlink" in r.stderr
    assert pp.is_symlink() and real.read_bytes() == r0
    assert not list(tmp_path.glob("*.pre-cabind-settle.*")) and not list(tmp_path.glob("*.receipt.json"))


@pytest.mark.parametrize("which", ["plan", "sidecar"])
def test_refuses_when_an_input_is_not_a_file(tmp_path, which):
    pp, sp = _files(tmp_path)
    psha, ssha = _sha(pp.read_bytes()), _sha(sp.read_bytes())
    gone = pp if which == "plan" else sp
    gone.unlink()
    gone.mkdir()                                                           # exists, but is a directory
    out = tmp_path / "out.json"
    r = _cli(pp, sp, str(out), psha=psha, ssha=ssha)
    assert r.returncode == 2 and "is not a file" in r.stderr and not out.exists()
