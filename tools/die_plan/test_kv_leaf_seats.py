"""Contract tests of kv_leaf_seats.py (B routes clear blocks/narrow channels, D bit-ordered ribbons, netlist names).

Geometry: block A (400..600 x 0..330) sits on the straight line of chain `u_x.u_two` (depth 2); block C (620..700 x 0..330)
leaves a 20-um channel beside A.  The given stage places lie INSIDE block A, so every stage must move, and the only clear
way is over the top of both blocks.  Routes are checked here with this file's own box test, not the tool's.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, "kv_leaf_seats.py")
BLOCKS = [(400, 0, 600, 330), (620, 0, 700, 330)]
CHANNEL = (600, 0, 620, 330)
N2, N1 = 32, 46


def _draft():
    return {"outline_um": [1000, 600], "taps": [], "reserved_um": [],
            "hard_cores": [{"inst": "A", "origin_um": [400, 0], "outline_um": [200, 330]},
                           {"inst": "C", "origin_um": [620, 0], "outline_um": [80, 330]}]}


def _chains():
    two = {"inst": "u_x.u_two", "W": N2, "depth": 2, "reset": 0, "bits": list(range(N2)),
           "places": [[450, 200], [550, 200]],
           "src": [[300, 190 + i * 0.6] for i in range(N2)], "dst": [[750, 190 + i * 0.6] for i in range(N2)]}
    one = {"inst": "u_x.u_one", "W": N1, "depth": 1, "reset": 0, "bits": list(range(N1)),
           "places": [[200, 470]],
           "src": [[60, 450 + i * 0.8] for i in range(N1)], "dst": [[340, 450 + i * 0.8] for i in range(N1)]}
    return [two, one]


def _run(tmp, regs=None):
    dr, ch, out = (os.path.join(tmp, n) for n in ("draft.json", "chains.json", "out.json"))
    json.dump(_draft(), open(dr, "w")); json.dump(_chains(), open(ch, "w"))
    cmd = [sys.executable, TOOL, dr, ch, out]
    if regs is not None:
        rp = os.path.join(tmp, "regs.txt"); open(rp, "w").write("\n".join(regs) + "\n"); cmd += ["--regs", rp]
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p, (json.load(open(out))["relay_sites"] if os.path.exists(out) else None), out


def _hit(x, y, boxes):
    return any(b[0] - 1.1 < x < b[2] + 1.1 and b[1] - 1.1 < y < b[3] + 1.1 for b in boxes)


def _seg_clear(a, b, boxes):
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]))) + 1
    return not any(_hit(a[0] + (b[0] - a[0]) * s / n, a[1] + (b[1] - a[1]) * s / n, boxes) for s in range(n + 1))


def _route_clear(a, b, boxes):
    return any(_seg_clear(a, m, boxes) and _seg_clear(m, b, boxes) for m in ((b[0], a[1]), (a[0], b[1])))


def _mid(ps):
    return (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))


def _all_regs():
    r = ["u_x.u_two.genblk1.g_line.line[%d]" % (N2 * k + b) for k in range(2) for b in range(N2)]
    return r + ["u_x.u_one.q[%d]" % b for b in range(N1)]


def test_bank_routes_clear_blocks_and_channel(tmp_path):
    p, s, _ = _run(str(tmp_path), _all_regs())
    assert p.returncode == 0, p.stdout + p.stderr
    st = [_mid([s["u_x.u_two.genblk1.g_line.line[%d]" % (N2 * k + b)] for b in range(N2)]) for k in range(2)]
    pts = [(300, 200)] + st + [(750, 200)]
    for a, b in zip(pts, pts[1:]):
        assert _route_clear(a, b, BLOCKS + [CHANNEL]), (a, b, st)
    for xy in s.values():
        assert not _hit(xy[0], xy[1], BLOCKS + [CHANNEL]), xy
    assert "bank-to-bank routes over a block or a channel under 60 um: 0" in p.stdout


def test_ribbon_across_travel_in_bit_order(tmp_path):
    p, s, _ = _run(str(tmp_path), _all_regs())
    assert p.returncode == 0, p.stdout + p.stderr
    seats = [s["u_x.u_one.q[%d]" % b] for b in range(N1)]     # travel in x: lanes across = y
    ys = [xy[1] for xy in seats]
    assert ys == sorted(ys) or ys == sorted(ys, reverse=True), ys
    width = max(ys) - min(ys) + 0.54          # footprint across = seat spread + one row pitch (RS 2)
    assert abs(width - N1 / 23) <= 0.54, width
    depth = max(xy[0] for xy in seats) - min(xy[0] for xy in seats)
    assert depth > width, (depth, width)      # a ribbon, not a square cluster


def test_names_alias_and_drop(tmp_path):
    regs = [r for r in _all_regs() if r != "u_x.u_one.q[5]"]
    p, s, out = _run(str(tmp_path), regs)
    assert p.returncode == 0, p.stdout + p.stderr
    assert "u_x.u_one.q[0]" in s and "u_x.u_one.q[5]" not in s
    assert not any("g_one" in k for k in s)
    assert set(s) <= set(regs)
    assert open(out + ".dropped.tsv").read().split() == ["u_x.u_one.genblk1.g_one.line[5]"]
    assert "dropped (no register in --regs) 1" in p.stdout


def test_wrong_regs_list_fails(tmp_path):
    # #1994 review: a --regs list of another block wrote 0 seats and still said KVSEAT PASS
    p, s, _ = _run(str(tmp_path), ["u_other.r[%d]" % k for k in range(200)])
    assert p.returncode == 1, p.stdout + p.stderr
    assert "KVSEAT FAIL" in p.stdout and "REGS FAIL" in p.stdout
    assert s == {}


def test_regs_list_missing_many_fails(tmp_path):
    # half the registers missing (stale netlist) is a failure, not 55 silent drops
    regs = [r for r in _all_regs() if not r.startswith("u_x.u_one.")]
    p, _, _ = _run(str(tmp_path), regs)
    assert p.returncode == 1, p.stdout + p.stderr
    assert "REGS FAIL" in p.stdout


def test_empty_regs_file_fails(tmp_path):
    p, _, _ = _run(str(tmp_path), [])
    assert p.returncode == 1, p.stdout + p.stderr
    assert "REGS FAIL" in p.stdout


def test_without_regs_depth1_keys_are_q(tmp_path):
    p, s, _ = _run(str(tmp_path))
    assert p.returncode == 0, p.stdout + p.stderr
    assert "u_x.u_one.q[7]" in s and "checked against the netlist: NO" in p.stdout


def test_route_not_only_footprint(tmp_path):
    """Thin wall (400..410 x 0..300) between the source and the given place of stage 0 (430, 200): the ribbon there is
    legal, but both L routes from the source cross the wall.  kvseat3 kept that place; B must lift stage 0 above it."""
    d = {"outline_um": [1000, 600], "taps": [], "reserved_um": [],
         "hard_cores": [{"inst": "WALL", "origin_um": [400, 0], "outline_um": [10, 300]}]}
    c = {"inst": "u_w.u_s", "W": 16, "depth": 2, "reset": 0, "bits": list(range(16)), "places": [[430, 200], [600, 200]],
         "src": [[300, 195 + i * 0.6] for i in range(16)], "dst": [[750, 195 + i * 0.6] for i in range(16)]}
    dr, ch, out = (os.path.join(str(tmp_path), n) for n in ("draft.json", "chains.json", "out.json"))
    json.dump(d, open(dr, "w")); json.dump([c], open(ch, "w"))
    p = subprocess.run([sys.executable, TOOL, dr, ch, out], capture_output=True, text=True)
    assert p.returncode == 0, p.stdout + p.stderr
    s = json.load(open(out))["relay_sites"]
    st = [_mid([s["u_w.u_s.genblk1.g_line.line[%d]" % (16 * k + b)] for b in range(16)]) for k in range(2)]
    wall = [(400, 0, 410, 300)]
    for a, b in zip([(300, 200)] + st, st + [(750, 200)]):
        assert _route_clear(a, b, wall), (a, b, st)


def test_source_pins_in_core_halo_are_not_blocked(tmp_path):
    """Core pins sit inside their core's halo box; the route may leave that box (else every first hop reads blocked)."""
    d = {"outline_um": [1000, 600], "taps": [], "reserved_um": [],
         "hard_cores": [{"inst": "CORE", "origin_um": [200, 100], "outline_um": [200, 300]}]}
    c = {"inst": "u_p.u_s", "W": 16, "depth": 1, "reset": 0, "bits": list(range(16)), "places": [[600, 250]],
         "src": [[400.5, 245 + i * 0.6] for i in range(16)], "dst": [[800, 245 + i * 0.6] for i in range(16)]}
    dr, ch, out = (os.path.join(str(tmp_path), n) for n in ("draft.json", "chains.json", "out.json"))
    json.dump(d, open(dr, "w")); json.dump([c], open(ch, "w"))
    p = subprocess.run([sys.executable, TOOL, dr, ch, out], capture_output=True, text=True)
    assert p.returncode == 0 and "under 60 um: 0" in p.stdout, p.stdout + p.stderr


def test_fails_closed_when_no_clear_route(tmp_path):
    d = _draft(); d["hard_cores"].append({"inst": "TOP", "origin_um": [380, 345], "outline_um": [340, 255]})
    dr, ch, out = (os.path.join(str(tmp_path), n) for n in ("draft.json", "chains.json", "out.json"))
    json.dump(d, open(dr, "w")); json.dump(_chains()[:1], open(ch, "w"))
    p = subprocess.run([sys.executable, TOOL, dr, ch, out], capture_output=True, text=True)
    assert p.returncode == 1 and "KVSEAT FAIL" in p.stdout, p.stdout + p.stderr
    assert "bank-to-bank routes over a block or a channel under 60 um: 0" not in p.stdout, p.stdout


def test_stacked_ribbons_keep_legs(tmp_path):
    """29 Dec (u_sid st0, 405-407 um): stages of several chains given the same place stack their ribbons; grown along the
    travel direction the end registers pass the 405 um leg limit although every centre is within it.  The tool must keep
    every leg within 403 um (LIM - 2) at the ribbon itself (a thicker ribbon across the travel direction), without leaning on
    the single-seat repair (which, before the fix, pushed 40 end registers to 404.5 here)."""
    d = {"outline_um": [1200, 600], "taps": [], "reserved_um": [], "hard_cores": []}
    ch = [{"inst": "u_k.u_s%d" % j, "W": 64, "depth": 2, "reset": 0, "bits": list(range(64)), "places": [[480, 300], [820, 300]],
           "src": [[100, 300]] * 64, "dst": [[1150, 300]] * 64} for j in range(12)]
    dr, cp, out = (os.path.join(str(tmp_path), n) for n in ("draft.json", "chains.json", "out.json"))
    json.dump(d, open(dr, "w")); json.dump(ch, open(cp, "w"))
    p = subprocess.run([sys.executable, TOOL, dr, cp, out], capture_output=True, text=True)
    assert p.returncode == 0 and "KVSEAT PASS" in p.stdout, p.stdout[-1500:] + p.stderr
    s = json.load(open(out))["relay_sites"]
    m = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1])
    for j in range(12):
        for b in range(64):
            s0, s1 = s["u_k.u_s%d.genblk1.g_line.line[%d]" % (j, b)], s["u_k.u_s%d.genblk1.g_line.line[%d]" % (j, 64 + b)]
            assert max(m((100, 300), s0), m(s0, s1), m(s1, (1150, 300))) <= 403, (j, b, s0, s1)
