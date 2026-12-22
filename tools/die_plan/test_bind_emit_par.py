"""bind_emit_par: forked per-type emit == the serial loop (state, files, output order), unsafe forms fall back (FABLE-PIPELINE-R1)."""
import copy
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_emit_par as EP  # noqa: E402


class Err(Exception):
    pass


class Rec:
    def __init__(self, d):
        self.d = d


class PlanRec:
    """schema.Plan as clock_landings._physical_clock_plan memoises it: plain attributes + a per-type cache it fills lazily"""

    def __init__(self, raw):
        self.raw = raw
        self.W = 100.0
        self._reset_tree_cache = {}

    def taps(self, tn):
        return self._reset_tree_cache.setdefault(("sites", tn), [len(tn), self.W])


class Glue:
    """an object that does not pickle (holds a lambda) with nested state the type passes mutate in place (Binder.pc.efs_rec)"""

    def __init__(self):
        self.files = []
        self.rec = {"types": {}}
        self.fn = lambda x: x
        self.B = None                                  # back reference to the Binder (Binder.pc.B)
        self.memo = None
        self._plan = None


class Fake:
    """the shapes Binder.emit's per-type body uses: dict-of-type receipts, shared error list (aliased), nested io maps, an object
    with a growing list, a large read-only netlist"""

    def __init__(self, n=7, big=False):
        self.by_type = {f"t{i}": [f"p{i}a", f"p{i}b"] for i in range(n)}
        self.members = {f"p{i}a": list(range(i)) for i in range(n)}
        self.errors = []
        self.alias = self.errors                       # Graph(F, rules, errors) keeps the same list
        self.pnames = {}
        self.io_used = {}
        self.seen = set()
        self.glue = Glue()
        self.glue.B = self
        self.F = {"cells": {i: {"x": i} for i in range(200000 if big else 10)}}
        self.fail = None
        self._memo = None
        self.stats = {"cells_emitted": 5, "name": "x"}
        self.level = None

    def _emit_one(self, tn, ps, out, files):
        print(f"emit {tn}")
        if self.fail == tn:
            raise Err(f"gap in {tn}")
        f = Path(out) / f"{tn}.sv"
        f.write_text(f"module {tn}; // {len(self.members.get(ps[0], []))}\nendmodule\n")
        self.pnames[tn] = {"clk": ps[0]}
        for p in ps:
            self.io_used.setdefault(p, {})[tn] = [1, 2]
        self.seen.add(tn)
        self.stats["cells_emitted"] += len(ps) + int(tn[1:])
        self.stats["wires_emitted"] = self.stats.get("wires_emitted", 0) + 3       # a count the first type creates
        if self._memo is None:                         # a lazily computed die-wide value (Binder.bump_pins): the same in every worker
            self._memo = {"ports": {"S": ["link", "far"]}}
        if getattr(self, "_memo2", None) is None:
            self._memo2 = ["a", "b"]
        self.glue.files.append(str(f) + ".glue")
        self.glue.rec["types"][tn] = len(ps)
        if self.glue.memo is None:                     # lazily built record object without __eq__, the same in every worker
            self.glue.memo = Rec({"taps": [1, 2, 3]})
        if self.glue._plan is None:                    # a lazily built schema.Plan each worker fills with its own type's cache entries
            self.glue._plan = PlanRec({"die": "x"})
        self.glue._plan.taps(tn)
        self.__dict__.setdefault("_receipts", {})[tn] = dict(n=len(ps))
        if tn.endswith(("1", "4")):
            self.errors.append(f"WARN {tn}")
        self.F["cells"][0]["x"] == 0                    # read-only use of the big netlist
        if self.level is not None:
            self.level += 1
        files.append(f)


def serial(B, out):
    files = []
    for tn, ps in sorted(B.by_type.items()):
        B._emit_one(tn, ps, out, files)
    return files


def state(B):
    d = {k: v for k, v in B.__dict__.items() if k not in ("F", "glue", "alias")}
    d["glue_rec"] = B.glue.rec
    d["glue_memo"] = B.glue.memo.d if B.glue.memo else None
    d["glue_plan"] = (B.glue._plan.raw, B.glue._plan.W, B.glue._plan._reset_tree_cache) if B.glue._plan else None
    d["glue_files"] = [Path(x).name for x in B.glue.files]
    d["alias_is_errors"] = B.alias is B.errors
    return copy.deepcopy(d)


@pytest.mark.parametrize("j,big", [(2, False), (4, False), (3, True)])
def test_parallel_equals_serial(tmp_path, capfd, j, big, monkeypatch):
    monkeypatch.setenv("TMPDIR", str(tmp_path))
    a, b = Fake(big=big), Fake(big=big)
    monkeypatch.setattr(EP, "DEEP_MAX", 1 << 20)
    (tmp_path / "s" / "rtl").mkdir(parents=True)
    (tmp_path / "p" / "rtl").mkdir(parents=True)
    fs = serial(a, tmp_path / "s" / "rtl")
    out_s = capfd.readouterr().out
    fp = []
    rec = EP.run(b, tmp_path / "p" / "rtl", fp, j)
    out_p = capfd.readouterr().out
    assert state(a) == state(b)
    assert [f.name for f in fs] == [f.name for f in fp]
    assert [ln for ln in out_p.splitlines() if ln.startswith("emit ")] == out_s.splitlines()
    for f in fs:
        assert (tmp_path / "p" / "rtl" / f.name).read_text() == f.read_text()
    assert rec["types"] == 7 and (tmp_path / "p" / "bind_emit_par.json").is_file()
    assert b.errors == ["WARN t1", "WARN t4"] and b.alias == b.errors      # aliased list extended once, in type order
    if big:
        assert "F" in rec["shallow_attrs"]


def test_first_failing_type_raises_with_state_up_to_it(tmp_path, monkeypatch):
    monkeypatch.setenv("TMPDIR", str(tmp_path))
    a, b = Fake(), Fake()
    a.fail = b.fail = "t3"
    with pytest.raises(Err):
        serial(a, tmp_path)
    files = []
    with pytest.raises(Err, match="gap in t3"):
        EP.run(b, tmp_path, files, 3)
    assert state(a) == state(b) and [f.name for f in files] == ["t0.sv", "t1.sv", "t2.sv"]


@pytest.mark.parametrize("gate_rc", [0, 2])
def test_parallel_emit_leaves_plan_gate_status_for_its_owner(tmp_path, gate_rc):
    gate_pid = os.fork()
    if gate_pid == 0:
        os._exit(gate_rc)
    try:
        # Make the gate waitable before any worker is started, without reaping it.
        os.waitid(os.P_PID, gate_pid, os.WEXITED | os.WNOWAIT)
        EP.run(Fake(n=2), tmp_path, [], 2)
        pid, status = os.waitpid(gate_pid, 0)
        assert pid == gate_pid
        assert os.waitstatus_to_exitcode(status) == gate_rc
    finally:
        try:
            os.waitpid(gate_pid, 0)
        except ChildProcessError:
            pass


def test_cross_type_counter_is_unsafe_and_leaves_state(tmp_path, monkeypatch):
    monkeypatch.setenv("TMPDIR", str(tmp_path))
    b = Fake()
    b.level = 0
    before = state(b)
    files = []
    with pytest.raises(EP.ParUnsafe, match="level"):
        EP.run(b, tmp_path, files, 3)
    assert state(b) == before and files == []


def test_merge_set_rules():
    assert EP.merge_set({"a": [1]}, {"b": [2]}, ()) == {"a": [1], "b": [2]}
    assert EP.merge_set({"a": [1]}, {"a": [1]}, ()) == {"a": [1]}
    assert EP.merge_set(True, True, ()) is True and EP.merge_set("x", "x", ()) == "x"
    assert EP.merge_set(2, 3, (("k", "stats"), ("k", "x"))) == 5
    for a, b in ((1, 1), ([1], [2]), ("x", "y"), ({"a": [1]}, {"a": [1, 1]}), (1, True)):
        with pytest.raises(EP.ParUnsafe):
            EP.merge_set(a, b, (("k", "v"),))


def test_merge_set_record_objects():
    a, b = PlanRec({"die": 1}), PlanRec({"die": 1})
    a.taps("t0"), b.taps("t1"), b.taps("t0")
    m = EP.merge_set(a, b, (("k", "_plan"),))
    assert type(m) is PlanRec and m.W == 100.0 and set(m._reset_tree_cache) == {("sites", "t0"), ("sites", "t1")}
    c = PlanRec({"die": 1})
    c._reset_tree_cache[("sites", "t0")] = [9]
    with pytest.raises(EP.ParUnsafe):
        EP.merge_set(a, c, (("k", "_plan"),))
    d = PlanRec({"die": 2})
    with pytest.raises(EP.ParUnsafe):
        EP.merge_set(a, d, (("k", "_plan"),))


def test_change_under_a_path_another_type_set_is_unsafe():
    st = {"d": {"x": [0]}}
    ops = [("t0", [("set", (("k", "d"), ("k", "x")), [9])]), ("t1", [("extend", (("k", "d"), ("k", "x")), [1])])]
    with pytest.raises(EP.ParUnsafe, match="under"):
        EP.apply(st, ops)
    assert st == {"d": {"x": [0]}}


def test_removed_key_is_unsafe(tmp_path, monkeypatch):
    monkeypatch.setenv("TMPDIR", str(tmp_path))
    b = Fake()
    b.pnames["old"] = 1
    orig = b._emit_one

    def bad(tn, ps, out, files):
        b.pnames.pop("old", None)
        orig(tn, ps, out, files)
    b._emit_one = bad
    with pytest.raises(EP.ParUnsafe, match="removed"):
        EP.run(b, tmp_path, [], 2)


def test_jobs_env(monkeypatch):
    monkeypatch.delenv("OT_BIND_EMIT_J", raising=False)
    monkeypatch.setattr(EP, "mem_jobs", lambda: 3)
    monkeypatch.setattr(EP, "allocated_cpus", lambda: 48)
    monkeypatch.delenv("OT_BIND_EMIT_JMAX", raising=False)
    assert EP.jobs() == 3  # default auto, capped by memory
    monkeypatch.setenv("OT_BIND_EMIT_J", "1")
    assert EP.jobs() == 1
    monkeypatch.setenv("OT_BIND_EMIT_J", "6")
    assert EP.jobs() == 6
    assert EP.jobs(bounded=True) == 3
    monkeypatch.setattr(EP, "allocated_cpus", lambda: 2)
    assert EP.jobs(bounded=True) == 2
    monkeypatch.setenv("OT_BIND_EMIT_J", "auto")
    assert 1 <= EP.jobs() <= 8
    monkeypatch.setenv("OT_BIND_EMIT_J", "x")
    assert EP.jobs() == 1


def test_jobs_auto_cap_env_bounded_by_memory_and_cpus(monkeypatch):
    monkeypatch.delenv("OT_BIND_EMIT_J", raising=False)
    monkeypatch.delenv("OT_BIND_EMIT_JMAX", raising=False)
    monkeypatch.setattr(EP, "allocated_cpus", lambda: 48)
    monkeypatch.setattr(EP, "mem_jobs", lambda: 60)
    monkeypatch.setattr(EP, "has_own_memory_limit", lambda env=None: True)   # inside an ot-run reservation (EPYC13-MEM 12-22: outside one, 4)
    assert EP.jobs() == 48
    assert EP.jobs(scoped=True) == 8
    monkeypatch.setenv("OT_BIND_EMIT_JMAX", "16")
    assert EP.jobs() == 16
    monkeypatch.setattr(EP, "mem_jobs", lambda: 11)
    assert EP.jobs() == 11


def test_allocated_cpus_respects_fleet_lease(monkeypatch):
    monkeypatch.setattr(EP.os, "sched_getaffinity", lambda _: set(range(64)))
    assert EP.allocated_cpus({"OT_HEAVY_THREADS": "3", "OT_RUN_THREADS": "4"}) <= 3
    assert EP.allocated_cpus({"OT_HEAVY_THREADS": "junk", "OT_RUN_THREADS": "2"}) <= 2


def test_mem_jobs(monkeypatch):
    G = 1 << 30
    monkeypatch.setenv("OT_BIND_EMIT_DELTA_SLOTS", "0")        # the old model; the slot model is tested in test_bind_emit_slots.py
    assert EP.mem_jobs(rss=8 * G, limit=110 * G) == 15                 # KV: 8 GB parent, ot-run --mem 110
    assert EP.mem_jobs(rss=8 * G, limit=24 * G) == 2
    assert EP.mem_jobs(rss=8 * G, limit=9 * G) == 1
    assert EP.mem_jobs(rss=0, limit=None) == 8
    assert EP._mem_limit_bytes() is None or EP._mem_limit_bytes() > 0

def test_all_gaps_from_separate_types_remain_parallel(tmp_path, capfd, monkeypatch):
    import bind

    monkeypatch.setenv("OT_BIND_EMIT_J", "2")
    monkeypatch.delenv("OT_BIND_ONLY_TYPES", raising=False)
    monkeypatch.setattr(bind.Binder, "wavefront_plan", lambda self: None)

    def reject_type(self, name, parts, out, files):
        self._gap(f"unresolved input in {name}")

    monkeypatch.setattr(bind.Binder, "_emit_one", reject_type)
    b = bind.Binder.__new__(bind.Binder)
    b.plan = {}
    b.ab = {}
    b.collect_gaps = True
    b.by_type = {"first": ["p0"], "second": ["p1"]}
    b.types = {"first": {}, "second": {}}
    b.emit(tmp_path)

    assert b.emit_gaps == ["unresolved input in first", "unresolved input in second"]
    assert "emit parallel fell back" not in capfd.readouterr().out
    assert (tmp_path / "bind_emit_par.json").is_file()


@pytest.mark.parametrize("priority,workers", [("plan", "1"), ("plan", "2"), (None, "auto")])
def test_production_whole_bind_cannot_drop_into_serial(tmp_path, monkeypatch, priority, workers):
    import bind

    if priority:
        monkeypatch.setenv("OT_HEAVY_PRIO", priority)
    else:
        monkeypatch.delenv("OT_HEAVY_PRIO", raising=False)
    monkeypatch.setattr(EP, "allocated_cpus", lambda: 2)
    monkeypatch.setattr(EP, "mem_jobs", lambda: 2)
    monkeypatch.setenv("OT_BIND_EMIT_J", workers)
    monkeypatch.delenv("OT_BIND_ONLY_TYPES", raising=False)
    monkeypatch.setattr(bind.Binder, "wavefront_plan", lambda self: None)

    def unsafe_parallel(*a, **kw):
        raise EP.ParUnsafe("cross-type fixture")

    monkeypatch.setattr(EP, "run", unsafe_parallel)
    b = bind.Binder.__new__(bind.Binder)
    b.plan = {}
    b.ab = {}
    b.by_type = {"first": ["p0"], "second": ["p1"]}
    b.types = {"first": {}, "second": {}}
    b.strict_types = True
    with pytest.raises(bind.BindError, match="BIND_PARALLEL_REQUIRED"):
        b.emit(tmp_path)


# BIND-SPEED-1124: one parent snapshot + consecutive-type chunks per worker
@pytest.mark.parametrize("n,j,per_job", [(12, 2, 3), (12, 3, 1), (12, 2, 0), (5, 4, 3)])
def test_chunked_parallel_equals_serial(tmp_path, capfd, monkeypatch, n, j, per_job):
    monkeypatch.setenv("TMPDIR", str(tmp_path))
    monkeypatch.setenv("OT_BIND_EMIT_CHUNKS", str(per_job))
    monkeypatch.setattr(EP, "hist_load", lambda out: {})
    a, b = Fake(n=n), Fake(n=n)
    (tmp_path / "s").mkdir()
    (tmp_path / "p").mkdir()
    fs = serial(a, tmp_path / "s")
    out_s = capfd.readouterr().out
    fp = []
    rec = EP.run(b, tmp_path / "p", fp, j)
    out_p = capfd.readouterr().out
    assert state(a) == state(b)
    assert [f.name for f in fs] == [f.name for f in fp]
    assert [ln for ln in out_p.splitlines() if ln.startswith("emit ")] == out_s.splitlines()
    assert rec["types"] == n and len(rec["per_type"]) == n
    assert rec["chunks"] == (n if per_job == 0 or n <= j else min(n, j * per_job))


def test_make_chunks_consecutive_and_isolates_big_types():
    order = [(f"t{i:02d}", [f"p{i}"]) for i in range(20)]
    cost = {tn: (100.0 if tn == "t05" else 1.0) for tn, _ in order}
    ch = EP.make_chunks(order, 2, cost.get, per_job=3)
    assert [kv for c in ch for kv in c] == order                   # consecutive, sorted, complete
    assert [("t05", ["p5"])] in ch                                 # a type costing more than a chunk runs alone
    assert EP.make_chunks(order, 2, cost.get, per_job=0) == [[kv] for kv in order]
    assert EP.make_chunks(order[:2], 4, cost.get, per_job=3) == [[order[0]], [order[1]]]


def test_failing_type_inside_a_chunk_stops_there(tmp_path, monkeypatch):
    monkeypatch.setenv("TMPDIR", str(tmp_path))
    monkeypatch.setenv("OT_BIND_EMIT_CHUNKS", "1")
    monkeypatch.setattr(EP, "hist_load", lambda out: {})
    a, b = Fake(n=12), Fake(n=12)
    a.fail = b.fail = "t3"
    with pytest.raises(Err):
        serial(a, tmp_path)
    files = []
    with pytest.raises(Err, match="gap in t3"):
        EP.run(b, tmp_path, files, 2)                  # chunks t0 t1 t10 t11 t2 t3 / t4..t9 (sorted names): t3 ends chunk 1
    assert state(a) == state(b) and [f.name for f in files] == ["t0.sv", "t1.sv", "t10.sv", "t11.sv", "t2.sv"]


def test_chunk_sees_its_earlier_types_like_the_serial_loop(tmp_path, monkeypatch):
    """a type that reads what an earlier type of ITS chunk wrote sees it, as in the serial loop (a per-type fork sees none)"""
    monkeypatch.setenv("TMPDIR", str(tmp_path))
    monkeypatch.setattr(EP, "hist_load", lambda out: {})
    monkeypatch.setenv("OT_BIND_EMIT_CHUNKS", "1")

    class Dep(Fake):
        def _emit_one(self, tn, ps, out, files):
            Fake._emit_one(self, tn, ps, out, files)
            self.pnames[tn]["n_before"] = len(self.pnames)

    b = Dep(n=4)
    EP.run(b, tmp_path, [], 2)                         # chunks t0 t1 / t2 t3
    assert [b.pnames[t]["n_before"] for t in ("t0", "t1", "t2", "t3")] == [1, 2, 1, 2]


class _Obj:
    pass


def _shallow_ref(v):
    """the pre-BIND-SPEED-1124 dict fingerprint ({key: id}): the reference the list form must agree with"""
    return ("dict", {k: id(x) for k, x in v.items()})


@pytest.mark.parametrize("change", ["none", "reorder", "new_key", "replace", "remove"])
def test_shallow_dict_list_form_gives_the_dict_form_delta(change):
    vals = [_Obj() for _ in range(6)]
    big = {f"k{i}": v for i, v in enumerate(vals)}
    snap_new = {"big": ("shallow", EP._shallow(big), big)}
    snap_ref = {"big": ("shallow", _shallow_ref(big), big)}
    if change == "reorder":
        x = big.pop("k0")
        big["k0"] = x
    elif change == "new_key":
        big["k9"] = _Obj()
    elif change == "replace":
        big["k3"] = _Obj()
    elif change == "remove":
        del big["k2"]
    state = {"big": big}
    if change == "remove":
        for s in (snap_new, snap_ref):
            with pytest.raises(EP.ParUnsafe):
                EP.delta(s, state)
        return
    got, ref = EP.delta(snap_new, state), EP.delta(snap_ref, state)
    assert got == ref
    assert (got == []) == (change in ("none", "reorder"))


def test_delta_per_key_profile_is_the_same_ops():
    st = {"a": [1, 2], "b": {"x": 1}, "c": _Obj()}
    snap = EP.snapshot(st)
    st["a"].append(3)
    st["b"]["y"] = 2
    st["d"] = 5
    prof = {}
    assert EP.delta(snap, st, (), prof) == EP.delta(snap, st)
    assert set(prof) == {"a", "b", "c", "d"}
