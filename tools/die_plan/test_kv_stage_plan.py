"""kv_stage_plan.py on a synthetic die (REVIEW-KVLEAF-GUNIT 12-28).

One hard core sits across the straight way of a KST chain; the plan must go round it with clear L routes (rule B, checked
here with the test's own box test), give every chain of the KST group the same depth, keep places off the core, fail
closed when a relay with no stage knob needs a stage, and turn group depths into the RTL words.
"""
import json
import subprocess
import sys
from pathlib import Path

import pytest

TOOL = Path(__file__).with_name("kv_stage_plan.py")
P = "u_bound.u_g_kv_u_kv."
CORE = (400.0, 0.0, 600.0, 300.0)   # 200 x 300 um core; 100 um channel above it (wide enough for B)


def row():
    return {"outline_um": [1200.0, 400.0], "hard_cores": [{"inst": "core", "origin_um": [CORE[0], CORE[1]],
            "outline_um": [CORE[2] - CORE[0], CORE[3] - CORE[1]]}], "taps": []}


def chain(inst, depth, src, dst, places, bits=4):
    return {"inst": P + inst, "W": bits, "depth": depth, "reset": 0, "bits": list(range(bits)),
            "places": places, "src": [list(src)] * bits, "dst": [[list(dst)]] * bits}


def run(tmp_path, chains, *extra):
    (tmp_path / "row.json").write_text(json.dumps(row()))
    (tmp_path / "ch.json").write_text(json.dumps(chains))
    r = subprocess.run([sys.executable, str(TOOL), str(tmp_path / "row.json"), str(tmp_path / "ch.json"),
                        str(tmp_path / "out.json"), str(tmp_path / "g.tsv"), *extra], capture_output=True, text=True, timeout=600)
    out = json.loads((tmp_path / "out.json").read_text()) if (tmp_path / "out.json").exists() else None
    return r, out


def crosses(a, b, box):
    """the axis-parallel segment a-b enters the open box (the core with a 3 um halo)"""
    x0, x1 = sorted((a[0], b[0])); y0, y1 = sorted((a[1], b[1]))
    return box[0] - 3 < x1 and x0 < box[2] + 3 and box[1] - 3 < y1 and y0 < box[3] + 3


def clear(a, b):
    return any(not crosses(a, c, CORE) and not crosses(c, b, CORE) for c in ((b[0], a[1]), (a[0], b[1])))


def centres(z):
    return [tuple(z["src"][0])] + [tuple(p) for p in z["places"]] + [tuple(z["dst"][0][0])]


def test_detour_equal_depth_and_words(tmp_path):
    blocked = chain("u_bank.g_kve[0].u_id", 1, (330, 50), (670, 50), [[500, 50]])        # straight through the core; the
    # way round (up past y 300, 100 um channel) is ~890 um: one stage cannot reach both ends, so the detour needs 2
    near = chain("u_bank.g_kve[1].u_id", 1, (100, 350), (250, 350), [[175, 350]])        # same KST group (block 0), clear
    r, out = run(tmp_path, [blocked, near])
    assert r.returncode == 0 and "KVPLAN PASS" in r.stdout, r.stdout + r.stderr
    z = {o["inst"]: o for o in out}
    a, b = z[P + "u_bank.g_kve[0].u_id"], z[P + "u_bank.g_kve[1].u_id"]
    assert a["depth"] >= 2 and a["depth"] == b["depth"]                     # the detour needs stages; the group follows
    for o in (a, b):
        assert len(o["places"]) == o["depth"]
        pts = centres(o)
        assert all(clear(p, q) for p, q in zip(pts, pts[1:])), pts           # B with the test's own box test
        assert not any(CORE[0] - 3 < x < CORE[2] + 3 and CORE[1] - 3 < y < CORE[3] + 3 for x, y in o["places"])
        assert all(abs(p[0] - q[0]) + abs(p[1] - q[1]) <= 370 + 1e-6 for p, q in zip(pts[1:-1], pts[2:-1]))
    words = [l for l in r.stdout.splitlines() if l.startswith("WORDS of the plan")][0]
    assert "KV_KST=64'h%016X" % a["depth"] in words                        # block 0 nibble = the new depth
    assert "WORDS of the input depths:" in r.stdout and "KV_KST=64'h0000000000000001" in r.stdout


def test_fixed_relay_fails_closed(tmp_path):
    fixed = chain("u_misc.u_x", 1, (330, 50), (670, 50), [[500, 50]])
    r, out = run(tmp_path, [fixed])
    assert r.returncode == 1 and "KVPLAN FAIL" in r.stdout and "RTL change" in r.stdout, r.stdout


def test_clear_chain_kept(tmp_path):
    near = chain("u_bank.g_kve[1].u_id", 2, (100, 350), (350, 350), [[180, 350], [260, 350]])
    r, out = run(tmp_path, [near])
    assert "KVPLAN PASS" in r.stdout
    assert out[0]["plan"] == "kept" and out[0]["places"] == [[180, 350], [260, 350]] and out[0]["depth"] == 2


def test_place_in_core_gets_no_exemption(tmp_path):
    """in-core exemption guard: a stage place inside the core must not exempt the core from B (only pins may)."""
    inside = chain("u_bank.g_kve[1].u_id", 1, (300, 150), (380, 150), [[500, 150]])
    r, out = run(tmp_path, [inside])
    assert out[0]["plan"] != "kept", r.stdout
    assert not any(CORE[0] - 3 < x < CORE[2] + 3 and CORE[1] - 3 < y < CORE[3] + 3 for x, y in out[0]["places"])


def row_taps(taps):
    d = row(); d["taps"] = [{"name": n, "xy": list(xy)} for n, xy in taps]; return d


def test_tap_limit_steers_cuts_or_names_risk(tmp_path):
    """--tap-max: a detour cut whose nearest tap is full moves to a cut with tap room; a limit that cannot be met is
    reported as TAPLOAD RISK (exit 1 only with --tap-strict)."""
    full = chain("u_bank.g_kve[4].u_id", 1, (300, 380), (600, 380), [[450, 385]], bits=8)        # kept (KST block 1); fills t_a
    blocked = chain("u_bank.g_kve[0].u_id", 1, (330, 50), (670, 50), [[500, 50]], bits=8)       # detour over the core
    (tmp_path / "row.json").write_text(json.dumps(row_taps([("t_a", (450, 360)), ("t_b", (330, 330)), ("t_c", (700, 150))])))
    (tmp_path / "ch.json").write_text(json.dumps([full, blocked]))
    go = lambda *x: subprocess.run([sys.executable, str(TOOL), str(tmp_path / "row.json"), str(tmp_path / "ch.json"),
                                    str(tmp_path / "out.json"), str(tmp_path / "g.tsv"), *x], capture_output=True, text=True, timeout=600)
    r = go("--tap-max", "8")
    assert "KVPLAN PASS" in r.stdout and "TAPLOAD RISK" not in r.stdout, r.stdout      # the detour avoided t_a
    r = go("--tap-max", "4")                                                           # 8-bit chains cannot fit 4 per tap
    assert "TAPLOAD RISK" in r.stdout and "KVPLAN PASS" in r.stdout, r.stdout
    r = go("--tap-max", "4", "--tap-strict")
    assert r.returncode == 1 and "KVPLAN FAIL" in r.stdout, r.stdout


def far_legs(o):
    """hops as kv_leaf_seats measures them: first hop to the farthest source bit, last hop to the farthest sink pin."""
    src = [tuple(p) for p in o["src"]]; dst = [tuple(p) for q in o["dst"] for p in q]; pl = [tuple(p) for p in o["places"]]
    m = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1])
    return [max(m(q, pl[0]) for q in src)] + [m(a, b) for a, b in zip(pl, pl[1:])] + [max(m(pl[-1], q) for q in dst)]


def test_split_keeps_end_hop_to_farthest_sink(tmp_path):
    """29 Dec (g_kvq[15].u_rd, 507 um end legs): a group split of the last hop must keep the new last stage within
    --end-hop of the FARTHEST sink pin, not of the sink centre.  Sinks at x 450 and twice at x 1150 (centre x 917):
    the middle of the hop place -> centre (x ~858) is 408 um from the x 450 sink."""
    x = chain("u_bank.g_kve[2].u_id", 1, (700, 360), (0, 0), [[800, 360]])
    x["dst"] = [[[450, 360], [1150, 360], [1150, 360]]] * 4
    deep = chain("u_bank.g_kve[1].u_id", 2, (100, 360), (250, 360), [[150, 360], [200, 360]])   # same KST group, depth 2
    r, out = run(tmp_path, [x, deep], "--hop", "350", "--end-hop", "380")
    assert r.returncode == 0 and "KVPLAN PASS" in r.stdout, r.stdout + r.stderr
    o = {o["inst"]: o for o in out}[P + "u_bank.g_kve[2].u_id"]
    assert o["depth"] == 2 and len(o["places"]) == 2
    lg = far_legs(o)
    assert lg[0] <= 380.01 and lg[-1] <= 380.01 and all(g <= 350.01 for g in lg[1:-1]), (lg, o["places"])


def test_kept_chain_hops_measured_to_farthest_bit(tmp_path):
    """a given place 350 um from the source centre but 395 um from the farthest source bit is not kept as given
    (29 Dec, g_cp.u_pod: a kept 395 um first hop became a 406 um register leg)."""
    c = chain("u_bank.g_kve[1].u_id", 1, (50, 350), (600, 350), [[400, 350]])
    c["src"] = [[50, 305], [50, 395]] * 2
    r, out = run(tmp_path, [c], "--hop", "350", "--end-hop", "380")
    assert out[0]["plan"] != "kept", r.stdout
    assert all(g <= 380.01 for g in far_legs(out[0])), (far_legs(out[0]), out[0]["places"])
    ok = chain("u_bank.g_kve[1].u_id", 1, (50, 350), (600, 350), [[380, 350]])
    ok["src"] = [[50, 310], [50, 390]] * 2                                                   # 330 + 40 = 370: kept
    r, out = run(tmp_path, [ok], "--hop", "350", "--end-hop", "380")
    assert out[0]["plan"] == "kept" and "KVPLAN PASS" in r.stdout, r.stdout


def test_cp_tag_queue_budget(tmp_path):
    """PIN + POUT (KV_SEAM pool seam stages) must fit the pool tag queue: 2^KV_CPQ >= PIN + POUT + VLAT + 1.
    Bench 29 Dec: KV_CPQ 3 with PIN 2, POUT 1 passes, POUT 2 faults CP.  A detour that adds a POUT stage fails closed
    at the default --cpq 3 and passes with --cpq 4."""
    pin = chain("g_cp.u_pid", 2, (100, 350), (300, 350), [[160, 350], [230, 350]])          # kept, PIN 2
    pout = chain("g_cp.u_pod", 1, (330, 50), (670, 50), [[500, 50]])                          # detour: POUT 1 -> 2
    r, out = run(tmp_path, [pin, pout])
    assert r.returncode == 1 and "KVPLAN FAIL" in r.stdout and "CP tag queue: PIN + POUT = " in r.stdout, r.stdout
    r, out = run(tmp_path, [pin, pout], "--cpq", "4")
    assert r.returncode == 0 and "KVPLAN PASS" in r.stdout, r.stdout
    assert {o["inst"]: o["depth"] for o in out}[P + "g_cp.u_pod"] >= 2
    assert [l for l in r.stdout.splitlines() if l.startswith("WORDS of the plan")][0].split("|")[0].rstrip().endswith("KV_CPQ=4")


def test_dnx_floor_covers_ctd(tmp_path):
    """CTD deeper than the input DNX - (DNX-CTD): DNX is raised so the DNX-CTD chains stay DNX - CTD deep"""
    def straight(inst, depth):
        places = [[10.0 + 1180.0 * (k + 1) / (depth + 1), 350.0] for k in range(depth)]
        return chain(inst, depth, (10.0, 350.0), (1190.0, 350.0), places)
    r, out = run(tmp_path, [straight("u_bank.g_ct[0].g_r.u_d", 3), straight("g_dnx.u_d", 11), straight("g_dnx.u_v", 9)])
    assert r.returncode == 0, r.stdout + r.stderr
    depth = {c["inst"][len(P):]: c["depth"] for c in out}
    assert depth == {"u_bank.g_ct[0].g_r.u_d": 3, "g_dnx.u_d": 12, "g_dnx.u_v": 9}
    assert all(len(c["places"]) == c["depth"] for c in out)
