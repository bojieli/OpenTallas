#!/usr/bin/env python3
"""rows_kv_pvalign.py PLAN_IN PLAN_OUT REPORT --tables TABLES.json [--types REGEX] [--header 0|1] [--etable E.json]
(KV-PVALIGN 12-06; script row for row_gate, plan-owned relay_depth rows; needs the relay_depth D cap 128, main 75bde2371c4)

PV receiver alignment of the bound KV die (CODEX2-PVALIGN bit-exact verdict: V early 19..73 on 64 intra-partition halfwords,
crossing halfwords off by 1 / 2, one vport 6 late, joins with declared input pipes).  TABLES.json is produced from the bind by
kv_pvalign_tables.py.  Per selected pv type this row
  * adds relay_depth sink rows {inst pvgG_pP, port sK__pv2, side sink, bits [lo, lo+127 (merged)], D = add} (note "KV-PVALIGN V");
    kv3_pv_v1n: its clock.core_link_pipe.sources vport D4 entry is deleted and each affected half gets D = add + src_pipe;
  * with --etable E.json adds E sink rows (port sK__pe2, 16-b halves, D = common phase - late_by, note "KV-PVALIGN E");
  * adds the header lengthening rows (note "KV-PVALIGN HDR") on the pair control pins of the late vport (the type that holds the
    control leaf; independent of --types; --header 0 turns it off);
  * deletes the declared input pipes of the pv joins (relay_depth sink rows pv_u_g*_j ts0-3 / sf / join_go; kv3_pv_v1n
    clock.core_link_pipe.modules ot_qwen_tp8_pv_join_t), every deleted row listed in the report (INTERNAL_PIPE digest audit).
It never touches vport pr_t / pr_valid sink pipes (they equalise the request tag; the report lists them).
Idempotent: rows tagged "KV-PVALIGN" are removed first.  Types not selected are byte-identical.
SELF-GATES (exit 1): sink inst not a hard core of its host type; D outside 1..128; overlapping relay_depth sink rows; table sink
not held by exactly one partition type; a selected type with core_link_pipe.sources left next to V rows.
"""
import collections, json, os, re, sys
from pathlib import Path

TAG = "KV-PVALIGN"
JOIN = re.compile(r"^pv_u_g\d+_j$")
JPORT = {"ts0", "ts1", "ts2", "ts3", "sf", "join_go"}
SINK = re.compile(r"^native_composite_(pv_[NS]_\d+e?)_(pvg\d+_p\d+)$")


def apply(plan, tabs, sel, header=True):
    types = plan["partition_types"]
    ptype = {p["name"]: p["type"] for p in plan["partitions"]}
    rep = dict(rows_added=collections.Counter(), flops=collections.Counter(), deleted=[], errors=[], pr_tag_pipes_in_plan=[])

    def host(part, inst):
        """native sink pv_S_3 / pvgG_pP lives in partition pv_S_3 or pv_S_3e (odd groups): the one whose type has the hard core"""
        for cand in (part, part + "e"):
            tn = ptype.get(cand)
            if tn and any(h["inst"] == inst for h in types[tn].get("hard_cores", [])):
                return tn
        rep["errors"].append(f"no partition holds {part}.{inst}")
        return None

    for t in types.values():                       # idempotence
        if "relay_depth" in t:
            t["relay_depth"] = [r for r in t["relay_depth"] if not str(r.get("note", "")).startswith(TAG)]
    clp = (plan.get("clock") or {}).get("core_link_pipe") or {}
    for tn, t in sorted(types.items()):            # join pipes
        if not (tn.startswith("kv3_pv") and sel.search(tn)):
            continue
        keep = []
        for r in t.get("relay_depth", []):
            if r.get("side") == "sink" and JOIN.match(r["inst"]) and r.get("port") in JPORT:
                rep["deleted"].append(dict(type=tn, inst=r["inst"], port=r["port"], bits=r.get("bits"), D=r["D"]))
            else:
                keep.append(r)
        if "relay_depth" in t:
            t["relay_depth"] = keep
    if "kv3_pv_v1n" in clp.get("types", []) and sel.search("kv3_pv_v1n"):
        m = clp.get("modules", {}).pop("ot_qwen_tp8_pv_join_t", None)
        if m:
            rep["deleted"].append(dict(type="kv3_pv_v1n", core_link_pipe_module="ot_qwen_tp8_pv_join_t", ports=m))
        sp = clp.get("sources", {}).pop("qkd_pv16_vport_b", None)
        if sp:
            rep["deleted"].append(dict(type="kv3_pv_v1n", core_link_pipe_source="qkd_pv16_vport_b", ports=sp))
        if "sources" in clp and not clp["sources"]:
            clp.pop("sources")                      # schema: sources needs >= 1 entry
    want = collections.defaultdict(list)           # V rows
    for r in tabs["v_rows"]:
        m = SINK.match(r["sink"])
        if not m:
            rep["errors"].append(f"bad sink {r['sink']}")
            continue
        tn = host(m[1], m[2])
        if tn and sel.search(tn):
            D = r["add"] + (r["src_pipe"] if tn == "kv3_pv_v1n" else 0)
            if tn != "kv3_pv_v1n" and r["src_pipe"]:
                rep["errors"].append(f"{tn}: {r['sink']} has a source pipe outside kv3_pv_v1n")
            if D > 0:
                want[tn].append((m[2], r["port"], r["lo"], r["lo"] + 127, D, "V"))
    for r in tabs.get("e_rows", []):               # E sink pads at the common phase (table --etable: sink, port s?__pe2, half, add_stages)
        m = SINK.match(r["sink"])
        if not m:
            rep["errors"].append(f"bad E sink {r['sink']}")
            continue
        tn = host(m[1], m[2])
        if tn and sel.search(tn) and r["add_stages"] > 0:
            want[tn].append((m[2], r["port"], 16 * r["half"], 16 * r["half"] + 15, r["add_stages"], "E"))
    if header:                                     # header rows: the type that holds the control leaf, independent of --types
        for h in tabs.get("hdr", []):
            tn = next((n for n, t in types.items() if any(x.get("inst") == h["inst"] for x in t.get("hard_cores", []) + t.get("contents", []))), None)
            if tn is None:
                rep["errors"].append(f"no type holds {h['inst']}")
                continue
            for port, (lo, hi, n) in sorted(h["ports"].items()):
                want[tn].append((h["inst"], port, lo, hi, h["D"], "HDR"))
    for tn, rows in sorted(want.items()):
        t = types[tn]
        cores = {x["inst"] for x in t.get("hard_cores", []) + t.get("contents", [])}
        by = collections.defaultdict(list)
        for inst, port, lo, hi, D, kind in rows:
            if inst not in cores:
                rep["errors"].append(f"{tn}: {inst} is not a core / leaf of the type")
            elif not 1 <= D <= 128:
                rep["errors"].append(f"{tn}: {inst}.{port}[{lo}] D {D}")
            else:
                by[(inst, port, D, kind)].append((lo, hi))
        for (inst, port, D, kind), rs in sorted(by.items()):
            merged = []
            for lo, hi in sorted(rs):
                if merged and merged[-1][1] + 1 == lo:
                    merged[-1][1] = hi
                else:
                    merged.append([lo, hi])
            for lo, hi in merged:
                t.setdefault("relay_depth", []).append(dict(inst=inst, port=port, side="sink", bits=[lo, hi], D=D, note=f"{TAG} {kind}"))
                rep["rows_added"][kind] += 1
                rep["flops"][kind] += (hi - lo + 1) * D
    for tn, t in types.items():                    # overlap / source pipe conflicts; request-tag pipes
        seen = collections.defaultdict(list)
        for r in t.get("relay_depth", []):
            if r.get("side") != "sink":
                continue
            lo, hi = r.get("bits") or [0, 1 << 30]
            for a, b in seen[(r["inst"], r.get("port", "i"))]:
                if not (hi < a or lo > b):
                    rep["errors"].append(f"{tn}: overlapping sink rows {r['inst']}.{r.get('port')} [{lo},{hi}]")
            seen[(r["inst"], r.get("port", "i"))].append((lo, hi))
            if r.get("port") in ("pr_t", "pr_valid"):
                rep["pr_tag_pipes_in_plan"].append(dict(type=tn, inst=r["inst"], port=r["port"], D=r["D"]))
        if clp.get("sources") and tn in clp.get("types", []) and any(str(r.get("note", "")).startswith(TAG) for r in t.get("relay_depth", [])):
            rep["errors"].append(f"{tn}: V rows next to core_link_pipe.sources")
    rep["rows_added"], rep["flops"] = dict(rep["rows_added"]), dict(rep["flops"])
    rep["deleted_count"] = len(rep["deleted"])
    return rep


def main(argv):
    pin, pout, prep = argv[1:4]
    a = argv[4:]
    opt = lambda f, d=None: a[a.index(f) + 1] if f in a else d
    if not opt("--tables"):
        sys.exit("--tables TABLES.json (kv_pvalign_tables.py output) is required")
    tabs = json.loads(Path(opt("--tables")).read_text())
    if opt("--etable"):                            # E pads: list of {sink, port, half, add_stages} (common phase - late_by)
        tabs["e_rows"] = json.loads(Path(opt("--etable")).read_text())
    plan = json.loads(Path(pin).read_text())
    rep = apply(plan, tabs, re.compile(opt("--types", r"^kv3_pv")), header=opt("--header", "1") != "0")
    rep["tables"] = dict(path=opt("--tables"), bind=tabs.get("bind"))
    Path(pout).write_text(json.dumps(plan, separators=(",", ":")))
    Path(prep).write_text(json.dumps(rep, indent=1))
    print(f"KV-PVALIGN rows {rep['rows_added']} flops {rep['flops']} deleted {rep['deleted_count']} errors {len(rep['errors'])}")
    return 1 if rep["errors"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
