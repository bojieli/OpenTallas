"""Plan a private HEAD east-strip timing trial and compare matched input windows.

This helper never activates a trial. A complete die and sender signoff are separate.
The plan feeds post_route_drv/hold_eco_internal_insert.tcl on a routed copy.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re

SENDER = "ot_s81hd_mesh_estrip"
TARGET = "ot_s81hd_mesh_ep"
MESHES = ("mesh0S", "mesh7N", "mesh7S")
TX = {f"{m}_estrip->{m}/m_tx_i" for m in MESHES}
SOURCES = {"mesh0S": ("lk_WS0", "sst2"), "mesh7N": ("lk_EN0", "nst9"), "mesh7S": ("lk_ES0", "sst9")}


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def sha(path):
    with open(path, "rb") as f:
        h = hashlib.sha256()
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
        return h.hexdigest()


def groups():
    widths = dict.fromkeys(TX, 65)
    clocks = set()
    instances = dict.fromkeys(MESHES, TARGET)
    for m, sources in SOURCES.items():
        instances[m + "_estrip"] = SENDER
        for src, suffix in zip(sources, ("ia", "ib")):
            instances[src] = "ot_s81hd_serdes" if suffix == "ia" else "ot_s81hd_st_str"
            bus = f"{src}->{m}/"
            widths[bus + "coll_" + suffix] = 515
            clocks.add(bus + "fclk_in_coll_" + suffix)
            for ctl in ("cland_dn_fault", "cland_dn_ready", "cland_fstart_in"):
                widths[bus + ctl + "_coll_" + suffix] = 1
    return instances, widths, clocks


def check_run(r, c, instances):
    require(type(c.get("exit")) is int and c["exit"] == 0, "STA execution failed")
    coverage = c["clock_endpoint_coverage"]
    catalog = c["clock_endpoint_catalog"]
    require(catalog["complete"] is True and catalog["errors"] == 0 and catalog["masters"]
            and coverage["verdict"] == "PASS" and coverage["status"] == "NO_UNEXPANDED_CHILD_ETM"
            and coverage["expanded_child_flop_pairs"] == "NO_LUMPED_CHILD_CLOCKS"
            and coverage["raw_pair_basis"] == "visible_clock_pins"
            and set(coverage["instantiated_masters"]) == set(catalog["masters"]), "clock endpoint coverage")
    stitch = r["stitch"]
    require(r["spine_tree"]["spef"] is True and r["seam_groups"] == 27 and r["seam_bits"] == 3303
            and stitch["nets"] == 3958 and stitch["merged_die_nets"] == 24
            and stitch["skipped_multi_top"] == [], "incomplete parent RC")
    for name in set(instances.values()) | {"die_ctree"}:
        module = stitch["modules"][name]
        require(module["core_nets"] > 0 and module["port_nets"] > module["port_nets_kept_in_core"] >= 0,
                f"missing RC for {name}")


def check_pair(g, pair):
    src, to = g.split("->")
    dst = to.split("/")[0]
    sp, ep = pair
    require(sp.startswith(src + "/") and ep.startswith(dst + "/"), f"misbound endpoints on {g}")
    if g in TX:
        cell = sp.removeprefix(src + "/u_ft_m_tx_ft_s2/").removesuffix("/CLK")
        require(re.fullmatch(r"(q\[([0-9]|[1-5][0-9]|6[0-3])\]\$_DFF_P_|eq\$_DFF_PN0_)", cell)
                and sp == f"{src}/u_ft_m_tx_ft_s2/{cell}/CLK"
                and ep == f"{dst}/u_bin_m_tx_i/{cell}/D", f"TX bit mismatch on {g}")


def window(root, views):
    """Require both analyses of the exact same sender and check every related path group."""
    instances, widths, clocks = groups()
    results = {}
    skew = {}
    identity = None
    for corner in ("TT", "FF"):
        r = json.loads((root / corner / "die_sta.json").read_text())
        require((r["mode"], r["spine"], r["period_ps"], r["unc_setup_ps"], r["unc_hold_ps"]) ==
                ("ilm", "tree", 833, 0, 25), "unexpected timing settings")
        require(r["instances"] == instances, "unexpected sender or receiver")
        hashes = {}
        for mod in set(instances.values()):
            v = r["view_evidence"][mod]
            require(v["kind"] == "real" and v["spef_present"] is True, mod)
            hashes[mod] = (v["netlist_sha256"], v["spef_sha256"])
            require(all(re.fullmatch("[a-f0-9]{64}", h) for h in hashes[mod]), mod)
        require(hashes[SENDER] == views, "sender view mismatch")
        require(identity is None or identity == hashes, "mixed views across corners")
        identity = hashes
        c = r["corners"][corner]
        check_run(r, c, instances)
        require(set(c["clock_transfers"]) == clocks and
                all(x["status"] == "PASS" and x["source_clocks"] == x["receiver_clocks"] ==
                    x["common"] == "1" for x in c["clock_transfers"].values()), "forwarded clock")
        require(set(c["seams"]) == set(widths), "incomplete or unexpected seams")
        results[corner] = c["seams"]
        skew[corner] = c["pairskew"]
        for g, width in widths.items():
            for k in ("min", "max"):
                e = c["seams"][g][k]
                require(type(e["bits"]) is int and type(e["paths"]) is int and
                        e["bits"] == e["paths"] == width and type(e["worst"]) in (int, float) and
                        math.isfinite(e["worst"]) and
                        type(e["neg"]) is int and 0 <= e["neg"] <= width and
                        (e["worst"] >= 0 or e["neg"] > 0), g)
                check_pair(g, (e["start"], e["end"]))
                require(all(type(e[x]) in (str, float, int) and 0 < float(e[x]) < math.inf
                            for x in ("launch", "capture")), g)
            p = c["pairskew"][g]
            require(type(p["n"]) is int and p["n"] >= width and
                    all(type(p[key]) in (float, int) and math.isfinite(p[key])
                        for key in ("max_cppr", "min_cppr", "crpr_hold", "crpr_setup")), g)
            for edge, corr, sign in (("min", "crpr_setup", 1), ("max", "crpr_hold", -1)):
                check_pair(g, p[edge + "_pair"])
                require(p[corr] >= 0 and type(p[edge]) in (float, int) and math.isfinite(p[edge]) and
                        math.isclose(p[edge + "_cppr"], p[edge] + sign*p[corr], abs_tol=0.005, rel_tol=0),
                        f"inconsistent CPPR on {g}")
    return results, identity, skew


def compare(before, after):
    base, old, old_skew = before
    trial, new, new_skew = after
    require(all(old[m] == new[m] for m in old if m != SENDER), "unrelated views changed")
    require(all(a != b for a, b in zip(old[SENDER], new[SENDER])), "unchanged netlist or SPEF")
    for c in ("TT", "FF"):
        for g, r in base[c].items():
            pre, post = old_skew[c][g], new_skew[c][g]
            require(pre["n"] == post["n"], "clock pair count")
            if g in TX:
                require(pre["n"] == 65, f"unexpected TX pair count {g}")
            else:
                require(pre == post, f"unrelated skew changed {c} {g}")
            for k in ("min", "max"):
                b, a = r[k], trial[c][g][k]
                if g in TX:
                    require(a["neg"] == 0 and a["worst"] > 0, f"{c} {k} {g}")
                else:
                    require(b == a, f"unrelated seam changed {c} {k} {g}")
    return {g: {c: dict(trial[c][g], skew_before=old_skew[c][g], skew_after=new_skew[c][g])
                for c in trial} for g in sorted(TX)}


def attachments(path):
    """Read the narrow OpenROAD DEF form. Reject a shared input or output link."""
    outputs, incoming, cells = {}, {}, {}
    design = []
    with open(path) as f:
        for line in f:
            fields = line.split()
            if fields[:1] == ["DESIGN"]:
                design.append(fields[1:])
            if fields[:1] != ["-"]:
                continue
            m = re.fullmatch(r"    - (output\d+) BUFx2_ASAP7_75t_R \+ .*", line.rstrip())
            if m:
                require(m[1] not in cells, "repeated driver")
                cells[m[1]] = True
            m = re.fullmatch(r"    - (m_tx_ft_o\[(\d+)\]) \( PIN \1 \) \( (output\d+) Y \) \+ USE SIGNAL", line.rstrip())
            if m:
                bit = int(m[2])
                require(bit not in outputs, "duplicate bit")
                outputs[bit] = m[3]
            m = re.fullmatch(r"    - (net\d+) \( (output\d+) A \) \( u_ft_m_tx_ft_s2/_\d+_ Y \) \+ USE SIGNAL", line.rstrip())
            if m:
                require(m[2] not in incoming, "duplicate buffer input")
                incoming[m[2]] = m[1]
    require(design == [[SENDER, ";"]], "wrong DEF top")
    drivers = set(outputs.values())
    require(set(outputs) == set(range(65)) and len(drivers) == 65 and
            drivers <= cells.keys() and drivers <= incoming.keys() and
            len({incoming[v] for v in drivers}) == 65, "expected 65 distinct single-load launch links")
    return sorted(drivers)


def read_case(root, sender):
    return window(root, tuple(sha(sender / name) for name in ("6_final.v", "6_final.spef")))


def plan(before, design, count):
    """Count is explicit because the routed delay depends on capacitance and slew."""
    base, _, _ = before
    require(type(count) is int and 1 <= count <= 10, "expected 1..10 hold cells per launch")
    require(any(base["FF"][g]["min"]["neg"] for g in TX), "no hold repair required")
    require(all(base["TT"][g]["max"]["neg"] == 0 and base["TT"][g]["max"]["worst"] > 0
                for g in TX), "no setup headroom")
    return "".join(f"{name}/A\t{count}\n" for name in attachments(design))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("baseline", type=Path, help="directory with TT and FF die_sta.json reports")
    p.add_argument("sender", type=Path, help="baseline hd_mesh_e directory with 6_final.v and 6_final.spef")
    sub = p.add_subparsers(dest="action", required=True)
    q = sub.add_parser("plan", help="print a private trial input TSV")
    q.add_argument("design", type=Path, help="routed hd_mesh_e DEF from the same ODB")
    q.add_argument("--stages", required=True, type=int)
    q = sub.add_parser("compare", help="check both corners and all 27 groups in a new routed trial")
    q.add_argument("trial", type=Path)
    q.add_argument("candidate", type=Path)
    a = p.parse_args()
    try:
        before = read_case(a.baseline, a.sender)
        if a.action == "plan":
            print(plan(before, a.design, a.stages), end="")
        else:
            checks = compare(before, read_case(a.trial, a.candidate))
            print(json.dumps({"scope": "input window only", "release": False, "groups": checks}, indent=2))
    except (OSError, ValueError, KeyError, TypeError) as e:
        p.error(str(e))


if __name__ == "__main__":
    main()
