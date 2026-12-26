"""split_reference_carry: a frozen lane reference follows another netlist set only when its payload is proven unchanged."""
import copy
import hashlib
import json
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import split_bind_routes as SBR
import split_reference_carry as C
import split_source_guard as SSG


class Cell:
    def __init__(self, path, module, ports, dirs, params=None):
        self.path, self.module, self.ports, self.dirs, self.params = path, module, ports, dirs, params or {}


def die(tmp_path, extra=False, prefer=("a.sv",), swap=False, params=None, stages=0, tap=None):
    """a drives two bits to b and c; with extra=True a new cell h reads and drives nets of its own"""
    for name, mod in (("a.sv", "ma"), ("b.sv", "mb"), ("h.sv", "mh")):
        (tmp_path / name).write_text(f"module {mod}(input i, output o);\nendmodule\n")
    q = [2, 1] if swap else [1, 2]
    cells = [Cell("a", "ma", {"q": q, "i": [9]}, {"q": "output", "i": "input"}, params),
             Cell("b", "mb", {"d": [1]}, {"d": "input"}), Cell("c", "mb", {"d": [2]}, {"d": "input"})]
    part = {0: "p0", 1: "p1", 2: "p2"}
    if extra:
        cells.append(Cell("h", "mh", {"d": [9], "q": [7]}, {"d": "input", "q": "output"}))
        part[3] = "p1"
        if tap:                                    # h also reads bit 0 of the driver, inside partition `tap`
            cells[3].ports["d"], part[3] = [1], tap
    at = {n: (ci, pn, k) for ci, c in enumerate(cells) for pn, v in c.ports.items() if c.dirs[pn] == "output" for k, n in enumerate(v)}
    source = lambda n: ("pin", *at[n], stages) if n in at else ("top", "rst", 0, 0)
    ab = dict(prefer=list(prefer), files=["a.sv", "b.sv"], rtl_roots=[])
    return NS(F=NS(cells=cells, top_ports={}), G=NS(source=source, kind=["leaf"] * len(cells)), cpart=part, ab=ab, base=str(tmp_path), extra_lib=[])


def frozen(b):
    lanes = [dict(id="L1", src="p0", dst="p1", drivers=[["a", "q", 0]]), dict(id="L2", src="p0", dst="p2", drivers=[["a", "q", 1]])]
    import bind_elab as E
    body = E.module_body(Path(b.base) / "a.sv", "ma")
    return dict(schema=SBR.SCHEMA, part_groups={p: [p] for p in ("p0", "p1", "p2")}, lanes=lanes, payload_sha256=SBR.payload_sha256(lanes),
                cells={"a": dict(fingerprint=SBR.cell_fingerprint(b.F.cells[0]), part="p0")},
                source_rules_sha256=SSG.source_rules_fingerprint(b), source_graph_sha256=SSG.logical_graph_fingerprint(b),
                rtl_sources=[dict(kind="module", module="ma", file="a.sv", sha256=hashlib.sha256(body.encode()).hexdigest())])


def pair(tmp_path, **new):
    old = die(tmp_path)
    ref = frozen(old)
    new = die(tmp_path, **dict(dict(extra=True, prefer=("a.sv", "h.sv")), **new))
    return ref, C.snapshot(ref, old, "plan"), C.snapshot(ref, new, "plan"), new


ADDED = {"prefer": ["h.sv"]}


def test_a_set_with_a_new_part_is_carried_and_then_passes_the_unchanged_guard(tmp_path):
    ref, old, new, b = pair(tmp_path)
    assert old["guard"] == "PASS" and "source_rules_sha256 mismatch" in new["guard"]
    for n, v in (("r", ref), ("o", old), ("n", new)):
        (tmp_path / f"{n}.json").write_text(json.dumps(v))
    out = tmp_path / "out.json"
    argv = ["carry", *(str(tmp_path / f"{n}.json") for n in "ron"), str(out)]
    assert C.main(argv + ["--added", "prefer=b.sv"]) == 3 and not out.exists()
    assert C.main(argv + ["--added", "prefer=h.sv"]) == 0
    got = json.loads(out.read_text())
    SSG.validate_guard(got, b)
    assert {k for k in ref if ref[k] != got[k]} == {"source_rules_sha256", "source_graph_sha256"}
    record = json.loads((tmp_path / "out.json.carry.json").read_text())
    assert list(record["cells_added"]) == ["h"] and record["output_sha256"] == hashlib.sha256(out.read_bytes()).hexdigest()
    assert C.main(argv + ["--added", "prefer=h.sv"]) == 3          # never in place


@pytest.mark.parametrize("new,reason", [
    (dict(params={"W": 2}), "driver cell a"),
    (dict(swap=True), "lanes whose bits have other readers"),
    (dict(stages=1), "lanes whose bits have other readers"),
    (dict(prefer=("h.sv", "a.sv", "b.sv")), "adds"),
    (dict(prefer=("h.sv",)), "removed, repeated or reordered"),
])
def test_a_real_difference_refuses(tmp_path, new, reason):
    ref, old, snap, _ = pair(tmp_path, **new)
    with pytest.raises(C.CarryRefused, match=reason):
        C.compare(ref, old, snap, ADDED)


def test_a_moved_driver_partition_or_an_unnamed_rule_refuses(tmp_path):
    ref, old, new, _ = pair(tmp_path)
    bad = copy.deepcopy(new)
    bad["cells"]["a"][1] = "p2"
    with pytest.raises(C.CarryRefused, match="driver cell a"):
        C.compare(ref, old, bad, ADDED)
    with pytest.raises(C.CarryRefused, match="rule fields differ"):
        C.compare(ref, old, new, {})
    b = die(tmp_path, extra=True, prefer=("a.sv", "h.sv"))
    b.ab["defines"] = ["X"]
    with pytest.raises(C.CarryRefused, match="rule fields differ"):
        C.compare(ref, old, C.snapshot(ref, b, "plan"), ADDED)


def test_an_added_file_that_takes_over_an_old_module_must_be_named(tmp_path):
    ref, old, _new, _ = pair(tmp_path)
    (tmp_path / "b2.sv").write_text("module mb(input i, output o);\nwire x;\nendmodule\n")
    snap = C.snapshot(ref, die(tmp_path, prefer=("a.sv", "b2.sv")), "plan")
    with pytest.raises(C.CarryRefused, match="modules read from another file \\['mb'\\]"):
        C.compare(ref, old, snap, {"prefer": ["b2.sv"]})
    C.compare(ref, old, snap, {"prefer": ["b2.sv"]}, redirected=["mb"])


def test_changed_lanes_pass_only_by_name_and_unneeded_names_refuse(tmp_path):
    ref, old, new, _ = pair(tmp_path, tap="p0")
    assert set(C.compare(ref, old, new, ADDED, changed_lanes=["L1"])["changed_lanes"]) == {"L1"}
    for named in ([], ["L2"], ["L1", "L2"]):
        with pytest.raises(C.CarryRefused, match="other readers"):
            C.compare(ref, old, new, ADDED, changed_lanes=named)
    ref, old, new, _ = pair(tmp_path)
    with pytest.raises(C.CarryRefused, match="other readers"):
        C.compare(ref, old, new, ADDED, changed_lanes=["L1"])


@pytest.mark.parametrize("new", [dict(tap="p2"), dict(swap=True), dict(stages=1)])
def test_a_named_lane_may_only_gain_readers_beside_its_driver(tmp_path, new):
    ref, old, snap, _ = pair(tmp_path, **new)
    with pytest.raises(C.CarryRefused, match="may only gain readers in p0"):
        C.compare(ref, old, snap, ADDED, changed_lanes=["L1", "L2"])


def test_a_changed_driver_cell_passes_only_by_name_with_the_same_outputs(tmp_path):
    ref, old, new, b = pair(tmp_path, params={"W": 2})
    for n, v in (("r", ref), ("o", old), ("n", new)):
        (tmp_path / f"{n}.json").write_text(json.dumps(v))
    out = tmp_path / "out.json"
    argv = ["carry", *(str(tmp_path / f"{n}.json") for n in "ron"), str(out), "--added", "prefer=h.sv"]
    assert C.main(argv) == 3 and C.main(argv + ["--changed-cell", "b"]) == 3 and not out.exists()
    assert C.main(argv + ["--changed-cell", "a"]) == 0
    got = json.loads(out.read_text())
    SSG.validate_guard(got, b)
    assert got["cells"]["a"]["fingerprint"] == SBR.cell_fingerprint(b.F.cells[0]) != ref["cells"]["a"]["fingerprint"]
    for change in (lambda s: s["outputs"]["a"].update(q=3), lambda s: s["outputs"]["a"].pop("q"), lambda s: s["cells"]["a"].__setitem__(1, "p2")):
        bad = copy.deepcopy(new)
        change(bad)
        with pytest.raises(C.CarryRefused, match="driver cell a"):
            C.compare(ref, old, bad, ADDED, changed_cells=["a"])
    ref, old, new, _ = pair(tmp_path)
    with pytest.raises(C.CarryRefused, match="driver cells changed \\[\\], named"):
        C.compare(ref, old, new, ADDED, changed_cells=["a"])


def test_a_driver_moved_behind_a_new_cell_is_carried_only_with_the_same_readers(tmp_path):
    ref, old, _new, _ = pair(tmp_path)
    b = die(tmp_path, extra=True, prefer=("a.sv", "h.sv"))
    b.cpart[3] = "p0"
    b.F.cells[3].ports["d"], b.F.cells[1].ports["d"] = [1], [7]           # a.q[0] -> h -> b, was a.q[0] -> b
    new = C.snapshot(ref, b, "plan", ["h.q[0]"])
    move = [("L1", "a.q[0]", "h.q[0]")]
    with pytest.raises(C.CarryRefused, match="other readers"):
        C.compare(ref, old, new, ADDED)
    for n, v in (("r", ref), ("o", old), ("n", new)):
        (tmp_path / f"{n}.json").write_text(json.dumps(v))
    out = tmp_path / "out.json"
    assert C.main(["carry", *(str(tmp_path / f"{n}.json") for n in "ron"), str(out), "--added", "prefer=h.sv",
                   "--moved-driver", "L1:a.q[0]=h.q[0]"]) == 0
    got = json.loads(out.read_text())
    SSG.validate_guard(got, b)
    assert [r["drivers"] for r in got["lanes"]] == [[["h", "q", 0]], [["a", "q", 1]]] and got["payload_sha256"] == SBR.payload_sha256(got["lanes"])
    assert got["cells"]["h"] == dict(fingerprint=SBR.cell_fingerprint(b.F.cells[3]), part="p0")
    assert [e["module"] for e in got["rtl_sources"]] == ["ma", "mh"] and ref["lanes"][0]["drivers"] == [["a", "q", 0]]
    for bad_move, reason in ((("L2", "a.q[0]", "h.q[0]"), "not on lane"), (("L1", "a.q[0]", "h.q[1]"), "not an output")):
        with pytest.raises(C.CarryRefused, match=reason):
            C.compare(ref, old, new, ADDED, moved_drivers=[bad_move])
    for change, reason in ((lambda s: s["also"]["h.q[0]"]["readers"][0].__setitem__(1, 1), "readers"),
                           (lambda s: s["also"]["h.q[0]"]["readers"][0].__setitem__(2, 5), "readers"),
                           (lambda s: s["cells"]["h"].__setitem__(1, "p1"), "not an output in the partition")):
        bad = copy.deepcopy(new)
        change(bad)
        with pytest.raises(C.CarryRefused, match=reason):
            C.compare(ref, old, bad, ADDED, moved_drivers=move)


def test_glue_without_a_partition_is_no_reader(tmp_path):
    ref, old, _new, _ = pair(tmp_path)
    b = die(tmp_path, extra=True, prefer=("a.sv", "h.sv"))
    b.F.cells[3].ports["d"] = [1]
    with pytest.raises(C.CarryRefused, match="L1"):
        b.cpart[3] = "p2"
        C.compare(ref, old, C.snapshot(ref, b, "plan"), ADDED)
    b.cpart[3] = None
    C.compare(ref, old, C.snapshot(ref, b, "plan"), ADDED)


def test_snapshots_of_another_reference_plan_or_an_old_set_that_fails_refuse(tmp_path):
    ref, old, new, _ = pair(tmp_path)
    for snap, key, value, reason in ((old, "guard", "x", "does not pass"), (new, "plan_sha256", "x", "different plans"),
                                     (new, "reference_sha256", "x", "not of this reference"), (new, "source_rules_sha256", "x", "do not reproduce")):
        a, b = copy.deepcopy(old), copy.deepcopy(new)
        (a if snap is old else b)[key] = value
        with pytest.raises(C.CarryRefused, match=reason):
            C.compare(ref, a, b, ADDED)


def _with_readers(snap, lane, bit, rows):
    out = copy.deepcopy(snap)
    out["readers"].append(rows)
    out["lanes"][lane][bit] = len(out["readers"]) - 1
    return out


@pytest.mark.parametrize("was,now,named,reason", [
    ([["p1", 0, 5]], [["p1", 0, 1]], [], "other readers"),                    # fewer of the same kind
    ([["p1", 0, 5]], [["p1", 0, 1]], ["L1"], "may only gain"),
    ([["p1", 0, 1]], [["p1", 0, 5]], [], "other readers"),                    # more of the same kind
    ([["p1", 0, 1]], [["p1", 0, 5]], ["L1"], None),                           # beside a reader that was there
    ([["p1", 0, 1]], [["p1", 0, 1], ["p1", 1, 1]], ["L1"], "may only gain"),  # other stages in another partition
    ([["p1", 0, 1]], [["p1", 0, 1], ["p2", 0, 1]], ["L1"], "may only gain"),  # a partition that did not read it
    ([["p0", 0, 1], ["p1", 0, 1]], [["p0", 0, 2]], ["L1"], "may only gain"),  # gains at home, loses the far reader
    ([["p0", 0, 2], ["p1", 0, 1]], [["p0", 0, 1], ["p0", 1, 1], ["p1", 0, 1]], ["L1"], "may only gain"),
    ([["p0", 0, 1], ["p1", 0, 1]], [["p0", 0, 3], ["p1", 0, 1]], ["L1"], None),
])
def test_the_number_of_readers_is_compared(tmp_path, was, now, named, reason):
    ref, old, new, _ = pair(tmp_path)
    old, new = _with_readers(old, "L1", 0, was), _with_readers(new, "L1", 0, now)
    if reason is None:
        assert set(C.compare(ref, old, new, ADDED, changed_lanes=named)["changed_lanes"]) == {"L1"}
        return
    with pytest.raises(C.CarryRefused, match=reason):
        C.compare(ref, old, new, ADDED, changed_lanes=named)


def test_a_module_that_gets_its_first_file_must_be_named(tmp_path):
    ref, old, new, _ = pair(tmp_path)
    old["modules"]["mx"], new["modules"]["mx"] = None, ["h.sv", "0" * 64]
    with pytest.raises(C.CarryRefused, match="modules read from another file \\['mx'\\]"):
        C.compare(ref, old, new, ADDED)
    C.compare(ref, old, new, ADDED, redirected=["mx"])


def swap_file(tmp_path, body="module ma(input i, output o);\nendmodule\n"):
    """a.sv is replaced in the list by a2.sv, which holds the driver module ma"""
    old = die(tmp_path, prefer=("a.sv", "b.sv"))
    ref = frozen(old)
    (tmp_path / "a2.sv").write_text(body)
    new = die(tmp_path, prefer=("a2.sv", "b.sv"))
    return ref, C.snapshot(ref, old, "plan"), C.snapshot(ref, new, "plan"), new


def test_a_named_replacement_is_carried_and_the_receipt_follows_the_same_text(tmp_path):
    ref, old, new, b = swap_file(tmp_path)
    assert old["guard"] == "PASS" and new["guard"] != "PASS"
    for n, v in (("r", ref), ("o", old), ("n", new)):
        (tmp_path / f"{n}.json").write_text(json.dumps(v))
    out = tmp_path / "out.json"
    argv = ["carry", *(str(tmp_path / f"{n}.json") for n in "ron"), str(out)]
    assert C.main(argv + ["--redirected-module", "ma"]) == 3                         # replacement not named
    assert C.main(argv + ["--replaced", "prefer:a.sv=a2.sv"]) == 3 and not out.exists()   # module not named
    assert C.main(argv + ["--replaced", "prefer:a.sv=a2.sv", "--redirected-module", "ma"]) == 0
    got = json.loads(out.read_text())
    SSG.validate_guard(got, b)
    assert got["rtl_sources"][0] == dict(ref["rtl_sources"][0], file="a2.sv")
    assert got["lanes"] == ref["lanes"] and got["cells"] == ref["cells"]
    record = json.loads((tmp_path / "out.json.carry.json").read_text())
    assert record["replaced_rules"] == {"prefer": ["a.sv", "a2.sv"]} and record["redirected_receipts"] == {"ma": ["a.sv", "a2.sv"]}


def test_a_redirected_driver_module_with_another_text_refuses(tmp_path):
    ref, _old, new, _ = swap_file(tmp_path, "module ma(input i, output o);\nassign o = i;\nendmodule\n")
    with pytest.raises(C.CarryRefused, match="driver module ma"):
        C.redirect(ref["rtl_sources"], new, ["ma"])


@pytest.mark.parametrize("listed,named", [
    (("b.sv", "a2.sv"), ("a.sv", "a2.sv")),            # another place
    (("a2.sv", "h.sv"), ("a.sv", "a2.sv")),            # two replaced
    (("a.sv", "a2.sv", "b.sv"), ("a.sv", "a2.sv")),    # old one still there
    (("a2.sv", "b.sv"), ("a.sv", "b.sv")),             # new one was in the list already
    (("a2.sv", "b.sv"), ("h.sv", "a2.sv")),            # old one was never there
])
def test_any_other_replacement_refuses(tmp_path, listed, named):
    ref, old, _new, _ = swap_file(tmp_path)
    snap = C.snapshot(ref, die(tmp_path, prefer=listed), "plan")
    with pytest.raises(C.CarryRefused, match="rule prefer"):
        C.compare(ref, old, snap, {}, redirected=["ma"], replaced={"prefer": named})


def with_rules(snap, **rules):
    r = dict(snap["rules"], **rules)
    return dict(snap, rules=r, source_rules_sha256=C._sha(r))


@pytest.mark.parametrize("new,ok", [
    ([dict(inst="p", module="n", reason="x"), dict(inst="q", module="m", reason="y")], True),
    ([dict(inst="p", module="n", reason="other"), dict(inst="q", module="m", reason="y")], False),          # another key changed too
    ([dict(inst="q", module="m", reason="y"), dict(inst="p", module="n", reason="x")], False),              # another place
    ([dict(inst="p", module="n", reason="x"), dict(inst="q", module="n", reason="y")], False),              # two replaced
])
def test_the_module_of_one_record_can_be_replaced(tmp_path, new, ok):
    b = die(tmp_path); ref = frozen(b); snap = C.snapshot(ref, b, "plan")
    old = with_rules(snap, substitute_inst=[dict(inst="p", module="o", reason="x"), dict(inst="q", module="m", reason="y")])
    ref = dict(ref, source_rules_sha256=old["source_rules_sha256"]); old = dict(old, reference_sha256=C._sha(ref)); snap = dict(snap, reference_sha256=C._sha(ref))
    go = lambda: C.compare(ref, old, with_rules(snap, substitute_inst=new), {}, replaced={"substitute_inst": ("o", "n")})
    if ok:
        assert go()["replaced_rules"] == {"substitute_inst": ["o", "n"]}
    else:
        with pytest.raises(C.CarryRefused, match="rule substitute_inst"):
            go()


def test_a_define_is_an_addition_also_when_the_field_was_missing(tmp_path):
    b = die(tmp_path); ref = frozen(b); old = C.snapshot(ref, b, "plan"); new = with_rules(old, defines=["D"])
    assert old["rules"]["defines"] is None and C.compare(ref, old, new, {"defines": ["D"]})["added_rules"] == {"defines": ["D"]}
    with pytest.raises(C.CarryRefused, match="rule"):
        C.compare(ref, old, new, {})
