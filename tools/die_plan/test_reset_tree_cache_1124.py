"""RESET-TREE-CACHE-1124: the process-wide reset-tree cache and the prewarm pool give exactly the trees (and errors) an uncached solve
gives, on fresh Plan objects, for pipelined and wavefront plans."""
import copy
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reset_tree as RT  # noqa: E402
import schema  # noqa: E402


def _raw(release):
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    raw.setdefault("reset", {})["release"] = release
    for ty in raw["partition_types"].values():
        ty.pop("contents", None)
    return raw


def _uncached(raw, monkeypatch):
    monkeypatch.setenv("OT_RESET_TREE_CACHE", "0")
    P = schema.Plan(copy.deepcopy(raw))
    out = {}
    for tn in sorted(P.types):
        try:
            out[tn] = ("ok", RT.for_type(P, tn))
        except Exception as e:  # noqa: BLE001
            out[tn] = ("err", type(e).__name__, str(e))
    monkeypatch.delenv("OT_RESET_TREE_CACHE", raising=False)
    return out


def _cached(P):
    out = {}
    for tn in sorted(P.types):
        try:
            out[tn] = ("ok", RT.for_type(P, tn))
        except Exception as e:  # noqa: BLE001
            out[tn] = ("err", type(e).__name__, str(e))
    return out


@pytest.mark.parametrize("release", ["pipelined", "wavefront"])
def test_cached_equals_uncached_across_plan_objects(release, monkeypatch):
    raw = _raw(release)
    ref = _uncached(raw, monkeypatch)
    RT.cache_clear()
    first = _cached(schema.Plan(copy.deepcopy(raw)))
    n_miss = RT.XP_STATS["miss"]
    second = _cached(schema.Plan(copy.deepcopy(raw)))          # another Plan object of the same plan: all hits, no solve
    assert first == ref and second == ref
    assert RT.XP_STATS["miss"] == n_miss and RT.XP_STATS["hit"] >= len(ref)


@pytest.mark.parametrize("release", ["pipelined", "wavefront"])
def test_pool_prewarm_equals_uncached(release, monkeypatch):
    raw = _raw(release)
    ref = _uncached(raw, monkeypatch)
    RT.cache_clear()
    P = schema.Plan(copy.deepcopy(raw))
    info = RT.prewarm(P, sorted(P.types), jobs=2)
    assert info["todo"] == len(ref) and info["jobs"] == 2
    n_miss = RT.XP_STATS["miss"]
    assert _cached(schema.Plan(copy.deepcopy(raw))) == ref
    assert RT.XP_STATS["miss"] == n_miss                          # every type came from the pool


def test_returned_tree_is_a_copy_and_key_follows_the_type_block(monkeypatch):
    raw = _raw("pipelined")
    RT.cache_clear()
    P = schema.Plan(copy.deepcopy(raw))
    tn = sorted(P.types)[0]
    a = RT.for_type(P, tn)
    a["relays"] = "mutated"
    assert RT.for_type(P, tn)["relays"] != "mutated"
    raw2 = copy.deepcopy(raw)
    raw2["partition_types"][tn].setdefault("reset", {})["relay_um"] = 120.0
    assert RT._xp_key(schema.Plan(raw2), tn, None) != RT._xp_key(P, tn, None)
    monkeypatch.setenv("OT_RESET_TREE_CACHE", "0")
    assert RT._xp_key(P, tn, None) is None


def test_pool_size_caps(monkeypatch):
    assert RT.pool_size(3, env={"OT_RESET_POOL_J": "8"}) == 3
    assert RT.pool_size(100, env={"OT_RUN_THREADS": "2"}) <= 2
    assert RT.pool_size(100, env={"OT_RESET_POOL_GB": "100000000"}) == 1


def test_key_follows_the_bound_reset_hop_cap_scope(monkeypatch):
    """gen_phys solves a bound tree inside cbc_rules.bound_reset_hop_cap(receipt cap): an in-process scope, not env or plan.
    A tree cached under the default cap must not be served inside a 405 scope (test_bound_reset_cap refused 405 binds)."""
    import cbc_rules as CBC
    monkeypatch.delenv("OT_RESET_HOP_CAP_UM", raising=False)
    monkeypatch.delenv("OT_RESET_TREE_CACHE", raising=False)
    P = schema.Plan(copy.deepcopy(_raw("pipelined")))
    tn = sorted(P.types)[0]
    k0 = RT._xp_key(P, tn, None)
    with CBC.bound_reset_hop_cap(405):
        k405 = RT._xp_key(P, tn, None)
        with CBC.bound_reset_hop_cap(405):
            assert RT._xp_key(P, tn, None) == k405
    assert k0 is not None and k405 != k0 and RT._xp_key(P, tn, None) == k0


# ---- EPYC13-MEM 12-22: the fork workers are sized and admitted by the memory they really take ----
GB = 2 ** 30


def test_pool_size_charges_the_parent_heap(monkeypatch):
    """epyc13 12-22 11:20Z and 14:12Z: a 40.8 GB bind with 350 GB free got 65-96 workers at a flat 4 GB each and the pools took
    545-680 GB.  The charge follows the parent heap (measured 10-17 % of it per worker, charged 25 %)."""
    import bind_emit_par as BEP
    monkeypatch.setattr(BEP, "_rss_bytes", lambda: int(40.8 * GB))
    monkeypatch.setattr(BEP, "_mem_limit_bytes", lambda: int(390.8 * GB))
    monkeypatch.setattr(BEP, "allocated_cpus", lambda env=None: 96)
    monkeypatch.setattr(BEP, "has_own_memory_limit", lambda env=None: True)
    n = RT.pool_size(218, env={})
    assert 1 <= n and n * 7.03 * GB <= 350 * GB, n                 # 7.03 GB: Private_Dirty of a worker measured 15:08Z on epyc13
    assert n == 34
    assert RT.pool_size(218, env={"OT_RESET_POOL_COW_FRAC": "1"}) == 8
    monkeypatch.setattr(BEP, "_rss_bytes", lambda: 2 * GB)        # a small parent keeps the flat 4 GB charge
    monkeypatch.setattr(BEP, "_mem_limit_bytes", lambda: 102 * GB)
    assert RT.pool_size(218, env={}) == 25


def test_pool_without_a_memory_limit_of_its_own_is_small(monkeypatch):
    """the binds that took epyc13 ran outside ot-run: no $OT_HEAVY_MEM_GB, no cgroup limit, so the pool was sized on the whole
    host's MemAvailable (65, 75, 96 workers).  Such a process gets UNRESERVED_JOBS workers unless $OT_RESET_POOL_MAX says more."""
    import bind_emit_par as BEP
    monkeypatch.setattr(BEP, "_rss_bytes", lambda: int(40.8 * GB))
    monkeypatch.setattr(BEP, "_mem_limit_bytes", lambda: int(390.8 * GB))
    monkeypatch.setattr(BEP, "allocated_cpus", lambda env=None: 96)
    monkeypatch.setattr(BEP, "has_own_memory_limit", lambda env=None: BEP.positive_int((env or {}).get("OT_HEAVY_MEM_GB")) is not None)
    assert RT.pool_size(218, env={}) == BEP.UNRESERVED_JOBS == 4
    assert RT.pool_size(218, env={"OT_RESET_POOL_MAX": "20"}) == 20
    assert RT.pool_size(218, env={"OT_RESET_POOL_MAX": "90"}) == 34            # the memory charge still holds
    assert RT.pool_size(218, env={"OT_HEAVY_MEM_GB": "64"}) == 2               # (64 - 40.8) / 10.2: the reservation decides
    assert RT.pool_size(218, env={"OT_HEAVY_MEM_GB": "400"}) == 34
    monkeypatch.undo()
    assert BEP.has_own_memory_limit({"OT_HEAVY_MEM_GB": "64"}) is True
    monkeypatch.setattr(BEP, "allocated_cpus", lambda env=None: 96)
    monkeypatch.setattr(BEP, "mem_jobs", lambda: 60)
    monkeypatch.setattr(BEP, "has_own_memory_limit", lambda env=None: False)
    monkeypatch.setenv("OT_BIND_EMIT_J", "auto")
    monkeypatch.delenv("OT_BIND_EMIT_JMAX", raising=False)
    assert BEP.jobs() == 4 and BEP.jobs(scoped=True) == 4
    monkeypatch.setenv("OT_BIND_EMIT_J", "32")
    assert BEP.jobs(bounded=True) == 4 and BEP.jobs() == 32                    # an explicit unbounded count stays the caller's word
    monkeypatch.setenv("OT_BIND_EMIT_JMAX", "16")
    assert BEP.jobs(bounded=True) == 16
    monkeypatch.setattr(BEP, "has_own_memory_limit", lambda env=None: True)
    monkeypatch.delenv("OT_BIND_EMIT_JMAX")
    assert BEP.jobs(bounded=True) == 32
    monkeypatch.setenv("OT_BIND_EMIT_J", "auto")
    assert BEP.jobs() == 60 and BEP.jobs(scoped=True) == 8


def _governed(monkeypatch, raw, free, private, jobs=3):
    monkeypatch.setattr(RT, "_pool_free_bytes", lambda: free)
    monkeypatch.setattr(RT, "_private_bytes", lambda pid="self": private)
    monkeypatch.setattr(RT, "worker_charge_bytes", lambda env=None, rss=None: 4 * GB)
    RT.cache_clear()
    P = schema.Plan(copy.deepcopy(raw))
    return RT.prewarm(P, sorted(P.types), jobs=jobs)


def test_pool_starts_a_worker_only_while_the_memory_fits(monkeypatch):
    raw = _raw("pipelined")
    ref = _uncached(raw, monkeypatch)
    monkeypatch.delenv("OT_RESET_TREE_CACHE", raising=False)
    assert len(ref) >= 3
    info = _governed(monkeypatch, raw, free=100 * GB, private=1 * GB)
    assert info["peak_jobs"] == 3 and info["jobs"] == 3 and info["worker_gb"] == 1.0
    assert _cached(schema.Plan(copy.deepcopy(raw))) == ref
    info = _governed(monkeypatch, raw, free=5 * GB, private=1 * GB)          # 4 GB charge: the second worker does not fit
    assert info["peak_jobs"] == 1 and info["todo"] == len(ref)
    n_miss = RT.XP_STATS["miss"]
    assert _cached(schema.Plan(copy.deepcopy(raw))) == ref                   # ... and every type was still solved by a worker
    assert RT.XP_STATS["miss"] == n_miss
    info = _governed(monkeypatch, raw, free=0, private=1 * GB)               # no memory at all: one worker still runs (no wait)
    assert info["peak_jobs"] == 1 and RT.XP_STATS["pool"] >= len(ref)


def test_measured_worker_memory_replaces_the_charge(monkeypatch, tmp_path):
    """a worker measured at 40 GB makes the next one cost 1.25 x 40 GB: 60 GB free then holds two, not three.  No timing: a
    worker ends only after the parent measured it."""
    import os
    import time
    monkeypatch.setattr(RT, "_POOL_TICK_S", 0.02)

    def run(todo, private):
        def measured(pid="self"):
            if pid != "self":
                (tmp_path / str(pid)).write_text("")
            return private

        def one(tn):
            while not (tmp_path / str(os.getpid())).exists():
                time.sleep(0.005)
            return tn, ("ok", tn)
        monkeypatch.setattr(RT, "_pool_free_bytes", lambda: 60 * GB)
        monkeypatch.setattr(RT, "_private_bytes", measured)
        monkeypatch.setattr(RT, "_pool_one", one)
        stats = {}
        return dict(RT._pool_run(todo, 3, stats, charge=4 * GB)), stats

    out, stats = run(list("abcdefghi"), 1 * GB)
    assert out == {k: ("ok", k) for k in "abcdefghi"} and stats["peak_jobs"] == 3 and stats["peak_jobs_measured"] == 3
    out, stats = run(list("abcdefghi"), 40 * GB)                             # est 50 GB; two running hold 40 each: 60 - 2 x 10 < 50
    assert out == {k: ("ok", k) for k in "abcdefghi"} and stats["worker_gb"] == 40.0
    assert stats["peak_jobs"] == 3 and stats["peak_jobs_measured"] == 2, stats


def test_killed_worker_is_not_a_hang(monkeypatch):
    """a worker killed at a memory limit: multiprocessing.Pool waited for its result for ever"""
    import os
    import signal
    monkeypatch.setattr(RT, "_pool_one", lambda tn: os.kill(os.getpid(), signal.SIGKILL) if tn == "b" else (tn, ("ok", tn)))
    stats = {}
    assert dict(RT._pool_run(["a", "b", "c"], 2, stats, charge=1)) == {"a": ("ok", "a"), "b": None, "c": ("ok", "c")}
    assert stats["died"] == 1 and RT.prewarm_note(stats).endswith(", died=1)")      # the prewarm log line says so
    assert RT.prewarm_note({"todo": 3, "jobs": 1, "seconds": 0.1}) == ""           # serial solve: no workers, no note


def test_bind_prewarm_line_prints_died(monkeypatch, capsys):
    """a real pool with one worker killed: the EMIT-HEAD line of bind says died=1"""
    import os
    import signal
    import bind
    raw = _raw("wavefront")
    monkeypatch.delenv("OT_RESET_TREE_CACHE", raising=False)
    monkeypatch.setenv("OT_RESET_POOL_J", "2")
    RT.cache_clear()
    P = schema.Plan(copy.deepcopy(raw), HERE / "examples/die_plan.json")
    victim = sorted(P.types)[0]
    one = RT._pool_one
    monkeypatch.setattr(RT, "_pool_one", lambda tn: os.kill(os.getpid(), signal.SIGKILL) if tn == victim else one(tn))
    bind._wf_prewarm(P)
    out = capsys.readouterr().out
    assert "EMIT-HEAD reset prewarm" in out and "died=1)" in out, out
