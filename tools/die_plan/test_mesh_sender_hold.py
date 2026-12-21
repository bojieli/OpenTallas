import copy
import json

import pytest

import mesh_sender_hold as h


def fixture(tmp_path):
    instances, widths, clocks = h.groups()
    views = {m: dict(kind="real", spef_present=True, netlist_sha256="a"*64, spef_sha256="b"*64)
             for m in set(instances.values())}
    seams = {g: {edge: dict(bits=w, paths=w, worst=1000 if edge == "max" else 30, neg=0)
                 for edge in ("min", "max")} for g, w in widths.items()}
    pairs = {g: dict(n=w, max_cppr=25, min_cppr=5, crpr_hold=1, crpr_setup=2) for g, w in widths.items()}
    for g in widths:
        src, target = g.split("->")
        dst = target.split("/")[0]
        start, end = src + "/A", dst + "/D"
        if g in h.TX:
            start = src + "/u_ft_m_tx_ft_s2/q[2]$_DFF_P_/CLK"
            end = dst + "/u_bin_m_tx_i/q[2]$_DFF_P_/D"
        pairs[g].update(min=3, max=26, min_pair=[start, end], max_pair=[start, end])
        for row in seams[g].values():
            row.update(start=start, end=end, launch="123.4", capture="124.5")
    for c in ("TT", "FF"):
        (tmp_path / c).mkdir()
        corner = dict(seams=seams, pairskew=pairs, clock_transfers={g: dict(status="PASS", common="1", source_clocks="1", receiver_clocks="1") for g in clocks})
        corner.update(exit=0, clock_endpoint_catalog=dict(masters=["DFF"], errors=0, complete=True),
                      clock_endpoint_coverage=dict(verdict="PASS", status="NO_UNEXPANDED_CHILD_ETM",
                                                   expanded_child_flop_pairs="NO_LUMPED_CHILD_CLOCKS",
                                                   raw_pair_basis="visible_clock_pins", instantiated_masters=["DFF"]))
        modules = {m: dict(core_nets=10, port_nets=2, port_nets_kept_in_core=1)
                   for m in set(instances.values()) | {"die_ctree"}}
        data = dict(seam_groups=27, seam_bits=3303, spine_tree=dict(spef=True),
                    stitch=dict(nets=3958, merged_die_nets=24, skipped_multi_top=[], modules=modules), mode="ilm", spine="tree", period_ps=833, unc_setup_ps=0, unc_hold_ps=25,
                    instances=instances, corners={c: corner}, view_evidence=views)
        (tmp_path / c / "die_sta.json").write_text(json.dumps(data))
    return tmp_path


def design(tmp_path):
    dest = tmp_path / "sender.def"
    lines = [f"DESIGN {h.SENDER} ;"]
    for i in range(65):
        lines.extend([f"    - output{i} BUFx2_ASAP7_75t_R + PLACED ( 0 0 ) N ;",
                      f"    - m_tx_ft_o[{i}] ( PIN m_tx_ft_o[{i}] ) ( output{i} Y ) + USE SIGNAL",
                      f"    - net{i} ( output{i} A ) ( u_ft_m_tx_ft_s2/_{i}_ Y ) + USE SIGNAL"])
    dest.write_text("\n".join(lines))
    return dest


def cases(tmp_path):
    candidate = h.window(fixture(tmp_path), ("a"*64, "b"*64))
    baseline = copy.deepcopy(candidate)
    baseline[1][h.SENDER] = ("c"*64, "d"*64)
    for g in h.TX:
        baseline[0]["FF"][g]["min"].update(worst=-300, neg=65)
    return baseline, candidate


def test_plan_and_compare(tmp_path):
    a, b = cases(tmp_path)
    path = design(tmp_path)
    rows = h.plan(a, path, 9).splitlines()
    assert len(rows) == 65
    assert set(rows) == {f"output{i}/A\t9" for i in range(65)}
    assert set(h.compare(a, b)) == h.TX
    with pytest.raises(ValueError):
        h.plan(b, path, 9)
    with pytest.raises(ValueError):
        h.plan(a, path, 0)
    with pytest.raises(ValueError):
        h.compare(a, a)


@pytest.mark.parametrize("mesh", h.MESHES)
@pytest.mark.parametrize("corner,edge", [("TT", "max"), ("FF", "min")])
def test_refuse_unsafe_trial(tmp_path, mesh, corner, edge):
    before, after = cases(tmp_path)
    group = f"{mesh}_estrip->{mesh}/m_tx_i"
    after[0][corner][group][edge].update(worst=0, neg=1)
    with pytest.raises(ValueError):
        h.compare(before, after)


@pytest.mark.parametrize("case", ["missing", "wrong_sender", "clock", "cap", "short", "nan", "skew", "exit", "missing_exit", "bool_exit", "bool_launch", "negative", "scalar", "coverage", "launch", "cppr", "pair", "bit", "stitch", "spine"])
def test_window_omissions(tmp_path, case):
    f = fixture(tmp_path) / "FF" / "die_sta.json"
    q = json.loads(f.read_text())
    c = q["corners"]["FF"]
    g = sorted(h.TX)[1]
    if case == "missing":
        del c["seams"][g]
    if case == "wrong_sender":
        q["instances"]["mesh7N_estrip"] = h.TARGET
    if case == "clock":
        next(iter(c["clock_transfers"].values()))["status"] = "FAIL"
    if case == "cap":
        q["view_evidence"][h.SENDER]["spef_sha256"] = "c"*64
    if case == "short":
        c["seams"][g]["min"]["paths"] -= 1
    if case == "nan":
        c["seams"][g]["max"]["worst"] = float("nan")
    if case == "skew":
        c["pairskew"][g]["n"] -= 1
    if case == "exit":
        c["exit"] = 99
    if case == "missing_exit":
        del c["exit"]
    if case == "bool_exit":
        c["exit"] = False
    if case == "bool_launch":
        c["seams"][g]["max"]["launch"] = True
    if case == "negative":
        c["seams"][g]["min"]["capture"] = "-2"
    if case == "scalar":
        next(row["max"] for row in c["seams"].values() if row["max"]["bits"] == 1)["paths"] = True
    if case == "coverage":
        c["clock_endpoint_coverage"]["verdict"] = "FAIL"
    if case == "launch":
        c["seams"][g]["min"]["launch"] = "NA"
    if case == "cppr":
        c["pairskew"][g]["max_cppr"] = 999999
    if case == "pair":
        c["pairskew"][g]["min_pair"] = ["foo/A", "bar/D"]
    if case == "bit":
        p = c["seams"][g]["min"]
        p["end"] = p["end"].replace("q[2]", "q[3]")
    if case == "stitch":
        q["stitch"]["merged_die_nets"] = 0
    if case == "spine":
        q["spine_tree"]["spef"] = False
    f.write_text(json.dumps(q))
    with pytest.raises(ValueError):
        h.window(tmp_path, ("a"*64, "b"*64))


def test_preserve_other_receivers(tmp_path):
    a, b = cases(tmp_path)
    g = next(k for k in a[0]["TT"] if k not in h.TX)
    b[0]["FF"][g]["min"]["worst"] -= 1
    with pytest.raises(ValueError):
        h.compare(a, b)


@pytest.mark.parametrize("token", ["( output6 Y )", "( output15 A )", h.SENDER, "output12 BUFx2"])
def test_no_ambiguous_def(tmp_path, token):
    f = design(tmp_path)
    f.write_text(f.read_text().replace(token, token + " ( other A )"))
    with pytest.raises(ValueError):
        h.attachments(f)


def test_order_path_at_fixed_sites():
    from itertools import permutations
    from pathlib import Path
    import subprocess

    file = Path(__file__).parent / "post_route_drv" / "hold_eco_internal_insert.tcl"
    script = file.read_text().split("proc ot_hei_run")[0]
    sites = [(7, 4), (12, 5), (16, 4), (7, 9), (9, 4), (2, 9)]
    raw = " ".join(f"{{{x} {y} o{i}}}" for i, (x, y) in enumerate(sites))
    script += f"""
set sites {{{raw}}}
set ans [ot_hei_order_path {{0 0}} $sites {{15 12}}]
if {{[lsort $sites] ne [lsort $ans]}} {{ exit 2 }}
puts [lmap p $ans {{lindex $p 2}}]
if {{![catch {{ot_hei_order_path {{0 0}} [concat $sites $sites] {{15 12}}}}]}} {{ exit 3 }}
"""
    r = subprocess.run(["tclsh"], input=script, capture_output=True, text=True, check=True)
    assert not r.stderr
    indices = [int(v[1:]) for v in r.stdout.split()]

    def score(order):
        path = [(0, 0), *order, (15, 12)]
        return sum(abs(x-u)+abs(y-v) for (x, y), (u, v) in zip(path, path[1:]))

    assert score([sites[i] for i in indices]) == min(map(score, permutations(sites)))


def test_order_incompatible_with_wire_window():
    from pathlib import Path
    import subprocess

    file = Path(__file__).parent / "post_route_drv" / "hold_eco_internal_insert.tcl"
    script = file.read_text().rsplit("\not_hei_run", 1)[0] + """
set ::ot_hei_order_chain 1
set ::ot_hei_wire_window 8000
if {![catch {ot_hei_run} msg]} {exit 2}
puts $msg
"""
    r = subprocess.run(["tclsh"], input=script, capture_output=True, text=True, check=True)
    assert not r.stderr
    assert r.stdout.strip() == "OT_HEI order_chain incompatible with wire_window"
