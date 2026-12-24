import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tiles as T  # noqa: E402


def test_boundaries_and_tile_of():
    xs = T.boundaries(0, 3100, 1000, 5)
    assert xs == [0, 1005, 2005, 3100]
    assert T.boundaries(0, 2100, 1000, 5) == [0, 1005, 2100]                # no sliver
    assert [T.tile_of(x, 0, xs, [0, 10])[0] for x in (0, 1004, 1005, 3100)] == [0, 0, 1, 2]


def test_seam_edges_prefer_the_crossing_direction():
    xs, ys = [0, 100, 200], [0, 100, 200]
    e = T.seam_edges([('M9', 90, 20, 110, 80), ('M8', 80, 40, 120, 60), ('M5', 10, 90, 30, 110), ('M6', 10, 10, 20, 20)],
                     xs, ys)
    assert e[(0, 0), (1, 0)] == [('M8', 40, 60), ('M8', 20, 80)]            # M8 runs across; the M9 box only joins
    assert e[(0, 0), (0, 1)] == [('M5', 10, 30)]


def test_tile_tree_reaches_pins_and_prunes_dead_ends():
    edges = {((0, 0), (1, 0)): 1, ((1, 0), (2, 0)): 1, ((1, 0), (1, 1)): 1, ((2, 0), (2, 1)): 1, ((2, 1), (1, 1)): 1}
    tree, lost = T.tile_tree({(0, 0), (2, 0), (5, 5)}, edges)
    assert tree == [((0, 0), (1, 0)), ((1, 0), (2, 0))] and lost == [(5, 5)]
    assert T.l_path((0, 0), (2, 1)) == [((0, 0), (1, 0)), ((1, 0), (2, 0)), ((2, 0), (2, 1))]


def test_pick_track_keeps_rule_clearance():
    tr = list(range(0, 1000, 80))
    used = set()
    j = T.pick_track(tr, used, [], 400, 0, 960, guard=2)
    assert tr[j] == 400
    used.update(range(j - 2, j + 3))
    k = T.pick_track(tr, used, [], 400, 0, 960, guard=2)
    assert abs(k - j) == 5                                                  # five tracks: both guards apart
    assert T.pick_track(tr, set(), [(300, 500)], 400, 0, 960, extra=100) in (2, 8)
    assert T.pick_track(tr, set(), [(0, 960)], 400, 0, 960) is None
    assert T.merge_intervals([(5, 9), (0, 6), (20, 30)]) == [(0, 9), (20, 30)]


def test_components_through_vias_and_seam_wire():
    wire = [('M8', (0, 0, 100, 10), None), ('M8', (90, 0, 110, 10), ('V', 1)), ('M9', (90, 0, 110, 10), ('V', 1)),
            ('M9', (95, 0, 105, 200), None)]
    pins = [[('M8', (0, 0, 5, 5))], [('M9', (95, 190, 105, 200))]]
    assert T.components(wire, pins) == 1
    assert T.components(wire[:1] + wire[3:], pins) == 2                     # without the via the layers do not join
    assert T.seam_wire('M8', True, 1000, 40, 100)[2:] == [('pt', 900, 40, -1), ('pt', 1100, 40, -2)]
    assert T.seam_wire('M9', False, 1000, 40, 100)[2:] == [('pt', 40, 900, -1), ('pt', 40, 1100, -2)]


def test_seam_wire_covers_both_terminals():
    assert T.terminal_length(24, 1000) == 200 and T.terminal_length(80, 1000) == 320


def test_seam_spacing_between_nets_uses_the_wider_rule():
    need = lambda lay, n, _: 160 if n == 'ck' else 40
    shapes = [('M8', (0, 0, 100, 80), 'ck'), ('M8', (0, 200, 100, 240), 'a'), ('M8', (0, 300, 100, 340), 'b'),
              ('M8', (50, 320, 90, 360), 'c'), ('M9', (0, 90, 100, 130), 'a')]
    v = T.spacing_pairs(shapes, need)
    assert sorted((x[2], x[3], x[1]) for x in v) == [('a', 'ck', 120.0), ('c', 'b', 0.0)]
    assert T.near_seams((0, 0, 100, 100), [150], [], 60) and not T.near_seams((0, 0, 100, 100), [200], [400], 60)


def test_shards_and_resume(tmp_path):
    tiles = [f't{i}' for i in range(10)]
    assert T.shard_tiles(tiles, '1/4') == ['t1', 't5', 't9']
    assert T.shard_tiles(tiles, '0,3/4') == ['t0', 't3', 't4', 't7', 't8']
    (tmp_path / 'routed.odb').write_text('x')
    assert not T.tile_done(tmp_path)                                          # killed while writing
    (tmp_path / 'drt.log').write_text('x\nOT_FLOW_DONE\n')
    assert T.tile_done(tmp_path)


def test_work_queue_claims_each_tile_once(tmp_path, monkeypatch):
    import json
    ran = []
    for i in range(3):
        (tmp_path / f't{i}').mkdir()
        (tmp_path / f't{i}' / 'region.odb').write_text('x' * (i + 1))
    (tmp_path / 'tiles.json').write_text(json.dumps(dict(tiles=['t0', 't1', 't2'])))
    (tmp_path / 'claims').mkdir()
    (tmp_path / 'claims' / 't1.done').write_text('')                           # finished by another worker
    monkeypatch.setattr(T, 'route_tile', lambda a, out, t: ran.append(t) or t != 't0')
    import pytest
    with pytest.raises(SystemExit):
        T.main(['work', '--dir', str(tmp_path), '--jobs', '1'])
    assert ran == ['t2', 't0', 't0']                    # heaviest first, done skipped, the failed tile tried again
    assert (tmp_path / 'claims' / 't2.done').exists() and not (tmp_path / 'claims' / 't0.done').exists()


def test_seams_move_off_the_clock_cells():
    xs, stuck = T.clear_seams([0, 1000, 2000, 3000], [(990, 1040), (1030, 1100), (1850, 2600)], 100)
    assert xs == [0, 990, 2000, 3000] and stuck == 1


def test_report_is_clean_only_with_every_check(tmp_path):
    import argparse
    import json
    (tmp_path / 't0_0').mkdir()
    (tmp_path / 'tiles.json').write_text(json.dumps(dict(stats={}, tiles=['t0_0'])))
    (tmp_path / 't0_0' / 'drt.log').write_text('OT_FLOW_DONE\n')
    (tmp_path / 't0_0' / 'routed.odb').write_text('x')
    (tmp_path / 't0_0' / 'drt_drc.rpt').write_text('')
    a = argparse.Namespace(dir=tmp_path)
    T.report(a)
    assert not json.loads((tmp_path / 'report.json').read_text())['clean']    # no merge, no merged check
    (tmp_path / 'connectivity.json').write_text(json.dumps(dict(stats={}, tiles_missing=[], opens=[])))
    T.report(a)
    assert not json.loads((tmp_path / 'report.json').read_text())['clean']    # seam check missing
    (tmp_path / 'connectivity.json').write_text(json.dumps(dict(stats={'seam_spacing_violations': 0}, tiles_missing=[],
                                                                opens=[])))
    T.report(a)
    assert json.loads((tmp_path / 'report.json').read_text())['clean']


def test_a_crossing_that_only_straddles_the_seam_comes_last():
    xs, ys = [0, 1000, 2000], [0, 1000]
    boxes = [('M4', 990, 100, 1080, 200),                                   # pin stack: reaches 10 to the west
             ('M8', 100, 500, 400, 600), ('M8', 390, 500, 990, 600), ('M8', 980, 500, 1900, 600)]   # chain across
    info = {}
    e = T.seam_edges(boxes, xs, ys, 300, info)
    assert e[(0, 0), (1, 0)] == [('M8', 500, 600), ('M4', 100, 200)]
    assert info[(0, 0), (1, 0), 'M4', 100, 200] == 10 and info[(0, 0), (1, 0), 'M8', 500, 600] == 900
    assert T.seam_edges(boxes, xs, ys)[(0, 0), (1, 0)] == [('M4', 100, 200), ('M8', 500, 600)]      # old order: first
    assert T.crossing_depth(boxes, 'M8', 0, 1000, 500, 600) == 900 and T.crossing_depth(boxes, 'M7', 0, 1000, 0, 9) == 0


def test_replay_pairs_keep_exact_seats_and_edge_signs():
    plan = T.terms_from_seams(
        [["one", 0, 100, "M4", 177], ["two", 1, 200, "M5", 133]],
        [0, 100, 200], [0, 200, 400],
    )
    assert dict(plan[(0, 0)]) == {"one": [["E", "M4", 177]]}
    assert dict(plan[(1, 0)]) == {"one": [["W", "M4", 177]], "two": [["N", "M5", 133]]}
    assert dict(plan[(1, 1)]) == {"two": [["S", "M5", 133]]}


def test_cached_master_obstructions_match_reflected_seam_geometry():
    from collections import defaultdict
    from unittest.mock import Mock

    master = Mock()
    master.getWidth.return_value = 30
    master.getHeight.return_value = 40
    master.getId.return_value = 1
    master.getLib.return_value.getId.return_value = 3
    shape = Mock()
    shape.getTechLayer.return_value.getName.return_value = "M7"
    shape.xMin.return_value = 2
    shape.xMax.return_value = 8
    shape.yMin.return_value = 4
    shape.yMax.return_value = 10
    master.getObstructions.return_value = [shape]
    inst = Mock()
    inst.getMaster.return_value = master
    inst.getOrient.return_value = "MY"
    inst.getBBox.return_value.xMin.return_value = 100
    inst.getBBox.return_value.yMin.return_value = 200
    blocked = defaultdict(list)
    cache = {}
    for _ in range(2):
        T.add_master_seam_blocks(inst, [0, 121, 200], [0, 211, 300], {"M7"}, 1, cache, blocked)
    assert dict(blocked) == {(0, 121, "M7"): [(204, 210)] * 2,
                             (1, 211, "M7"): [(122, 128)] * 2}
    master.getObstructions.assert_called_once()


def test_reuse_requires_original_allocator_policy(tmp_path, monkeypatch):
    import json
    from types import SimpleNamespace

    import pytest

    checkpoint = tmp_path / "checkpoint.odb"
    checkpoint.write_bytes(b"test checkpoint")
    saved = tmp_path / "saved"
    saved.mkdir()
    (saved / "run.json").write_text(json.dumps({
        "ckpt": str(checkpoint),
        "ckpt_sha256": T.file_sha256(checkpoint),
        "gcell_um": 1.35,
    }))
    launches = []
    monkeypatch.setattr(T.subprocess, "run", lambda *args, **kwargs:
                        launches.append(args[0]) or SimpleNamespace(returncode=0))
    command = ["plan", "--ckpt", str(checkpoint), "--out", str(tmp_path / "output")]
    replay = command + ["--reuse-plan", str(saved)]
    saved_config = saved / "plan.json"
    with pytest.raises(ValueError, match="original plan.json"):
        T.main(replay)
    saved_config.write_text(json.dumps({"legacy_seams": False}))
    with pytest.raises(ValueError, match="missing allocator option thin_um"):
        T.main(replay)
    saved_config.write_text(json.dumps({"legacy_seams": False, "thin_um": T.THIN_UM}))
    with pytest.raises(ValueError, match="different allocator option legacy_seams"):
        T.main(replay + ["--legacy-seams"])
    with pytest.raises(ValueError, match="different allocator option thin_um"):
        T.main(replay + ["--thin-um", "1.5"])
    assert launches == []

    with pytest.raises(SystemExit) as exc:
        T.main(replay)
    assert exc.value.code == 0
    assert f"-v {saved}:/reuse:ro" in launches[-1]

    saved_config.unlink()
    with pytest.raises(SystemExit) as exc:
        T.main(command)
    assert exc.value.code == 0
    assert ":/reuse:ro" not in launches[-1]
    config = json.loads((tmp_path / "output" / "plan.json").read_text())
    assert config["legacy_seams"] is False and config["thin_um"] == T.THIN_UM


def test_cut_pool_runs_every_tile_and_stops_loudly_at_the_first_killed_child(tmp_path, capsys):
    import os, signal, pytest
    done = tmp_path / 'done'
    done.mkdir()

    def child(name):
        if name == 't1_1':
            os.kill(os.getpid(), signal.SIGKILL)          # what the memory limit does to a child
        (done / name).write_text('x')
    assert T.cut_pool(['t0_0', 't0_1'], 2, child) == [] and sorted(p.name for p in done.iterdir()) == ['t0_0', 't0_1']
    with pytest.raises(SystemExit) as e:
        T.cut_pool(['t1_1', 't2_2', 't3_3'], 1, child)     # jobs=1: t1_1 dies first, the others never start
    assert 'DRD_CUT_FATAL tile t1_1 killed by signal 9' in str(e.value)
    assert sorted(p.name for p in done.iterdir()) == ['t0_0', 't0_1']


def test_cut_pool_a_child_exception_is_a_failure_and_selection_skips_tiles(tmp_path):
    import pytest
    seen = []

    def child(name):
        seen.append(name)
        if name == 't9_9':
            raise RuntimeError('boom')
    with pytest.raises(SystemExit) as e:
        T.cut_pool(['t0_0', 't9_9'], 1, child, wanted=lambda n: n != 't0_0')
    assert 'tile t9_9 exit code 1' in str(e.value)


def test_mem_status_reports_this_process():
    m = T.mem_status()
    assert m.get('VmHWM', 0) > 0 and 'Private_Dirty' in m
    assert isinstance(T.cgroup_oom_kills(), int)


def test_select_tiles_keeps_named_and_refuses_unknown():
    import pytest
    pick = [(0, 0), (1, 2), (3, 3)]
    assert T.select_tiles(pick, None) == pick and T.select_tiles(pick, []) == pick
    assert T.select_tiles(pick, ['t3_3', 't0_0']) == [(0, 0), (3, 3)]
    with pytest.raises(ValueError):
        T.select_tiles(pick, ['t0_0', 't9_9'])


def test_cut_pool_ends_a_long_running_sibling_and_does_not_wait_for_it(tmp_path):
    import os, signal, time, pytest

    def child(name):
        if name == 'slow':
            time.sleep(60)
        elif name == 'die':
            time.sleep(0.5)
            os.kill(os.getpid(), signal.SIGKILL)
    t0 = time.time()
    with pytest.raises(SystemExit) as e:
        T.cut_pool(['slow', 'die'], 2, child)
    assert 'tile die killed by signal 9' in str(e.value) and time.time() - t0 < 20         # the 60 s sibling was killed, not waited for


def test_cut_pool_never_forks_an_unwanted_name(tmp_path):
    ran = tmp_path / 'ran'
    ran.mkdir()

    def child(name):
        (ran / name).write_text('x')
    assert T.cut_pool(['t0_0', 't1_1', 't2_2'], 3, child, wanted=lambda n: n == 't1_1') == []
    assert sorted(p.name for p in ran.iterdir()) == ['t1_1']
