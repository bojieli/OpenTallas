#!/usr/bin/env python3
"""KV-IDSTRAP row ID-CONST-FALSE (COORD 11-30): the position-ID legs that const_id_legs proves constant take no stages.

IN must carry the KV-PCIN C-PC-PHY-INGRESS row; PROOF is const_id_legs `check` on IN's bound netlist.  A (type, core, port)
leg is edited only when its type's leg is proven in the report; every other leg keeps its stages and seats.  Edits:
(1) its relay_depth ID rows and relay_rank_sites seats go; (2) a core_link_pipe depth the ingress row had raised
returns to BASE's (the plan before the ingress row) when every leg of every selected holder of that module is proven;
(3) partition_types.<t>.const_false_path records the core pins; gen_phys writes `set_false_path -through` on exactly
those pins and sdc_lint accepts exactly that command.

usage: rows_kv_idfalse.py IN BASE OUT REPORT PROOF.json"""
import hashlib
import json
import re
import sys
from pathlib import Path

ID_PORTS = ("pc__pc", "pc__cfg_stack")
SEAT_PORT = {"pc__pc": "pc_pc", "pc__cfg_stack": "pc_cfg_stack"}


def proven_legs(plan, proof):
    """{type: [leg records]} for the plan types; a type's (core, port) is proven only if every record of it is"""
    by_module = {}
    for tn, t in plan["partition_types"].items():
        by_module[t.get("module") or tn] = tn
        by_module.setdefault(tn, tn)
    seen = {}
    for r in proof["legs"]:
        m = r["module"]
        tn = by_module.get(m) or by_module.get(re.sub(r"_part$", "", m))
        if tn is None:
            raise SystemExit(f"ID-CONST-FALSE: bound module {m} of the proof is no plan partition type")
        seen.setdefault((tn, r["core"], r["port"]), []).append(r)
    out = {}
    for (tn, core, port), rs in sorted(seen.items()):
        if port in ID_PORTS and all(r["proven"] for r in rs):
            out.setdefault(tn, []).append(dict(inst=core, port=port, width=rs[0]["width"]))
    return out


def apply(plan, base, proof):
    good = proven_legs(plan, proof)
    types = plan["partition_types"]
    done = {}
    for tn, legs in good.items():
        t = types[tn]
        drop = {(leg["inst"][2:], leg["port"]) for leg in legs}          # bound u_kvpc0 -> plan hard core kvpc0
        for inst, _ in drop:
            if inst not in {h["inst"] for h in t.get("hard_cores") or []}:
                raise SystemExit(f"ID-CONST-FALSE {tn}: {inst} is not a hard core of the type")
        rows = t.get("relay_depth") or []
        gone = [r for r in rows if (r["inst"], r.get("port")) in drop]
        keep = [r for r in rows if (r["inst"], r.get("port")) not in drop]
        if "relay_depth" in t:
            t["relay_depth"] = keep
        pat = [re.compile(r"u_y_xd_%s_%s_\d+_\d+\.q" % (re.escape(i), SEAT_PORT[p])) for i, p in sorted(drop)]
        seats = [k for k in t.get("relay_rank_sites") or {} if any(x.fullmatch(k) for x in pat)]
        for k in seats:
            del t["relay_rank_sites"][k]
        t["const_false_path"] = [dict(inst=leg["inst"], port=leg["port"], width=leg["width"]) for leg in legs]
        done[tn] = dict(legs=len(legs), rows=len(gone), stages=sum(r["D"] for r in gone), seats=len(seats))
    pipes = restore_link_pipe(plan, base, good)
    return done, pipes


def restore_link_pipe(plan, base, good):
    cfg = (plan.get("clock") or {}).get("core_link_pipe") or {}
    old = ((base.get("clock") or {}).get("core_link_pipe") or {}).get("modules") or {}
    out = {}
    for module, ports in (cfg.get("modules") or {}).items():
        for port in ID_PORTS:
            if port not in ports or old.get(module, {}).get(port, ports[port]) == ports[port]:
                continue
            holders = [(tn, h["inst"]) for tn, t in plan["partition_types"].items()
                       if tn in (cfg.get("types") or []) or cfg.get("all") and tn not in (cfg.get("except") or [])
                       for h in t.get("hard_cores") or [] if h.get("module") == module]
            if holders and all(any(g["inst"] == "u_" + i and g["port"] == port for g in good.get(tn, [])) for tn, i in holders):
                out[f"{module}.{port}"] = [ports[port], old[module][port]]
                ports[port] = old[module][port]
    return out


def main(argv):
    src, base, dst, rep, proof = argv
    raw = Path(src).read_bytes()
    plan = json.loads(raw)
    pr = json.loads(Path(proof).read_text())
    if pr.get("schema") != "opentallas.const_id_legs.v1":
        raise SystemExit("ID-CONST-FALSE: PROOF is not a const_id_legs report")
    done, pipes = apply(plan, json.loads(Path(base).read_bytes()), pr)
    if not done:
        raise SystemExit("ID-CONST-FALSE: no proven leg")
    with open(dst, "w") as f:
        json.dump(plan, f, indent=1, ensure_ascii=False)
        f.write("\n")
    tot = {k: sum(v[k] for v in done.values()) for k in ("legs", "rows", "stages", "seats")}
    Path(rep).write_text(json.dumps(dict(row="ID-CONST-FALSE", base_sha256=hashlib.sha256(raw).hexdigest(),
                                         proof_sha256=hashlib.sha256(Path(proof).read_bytes()).hexdigest(),
                                         netlist_sha256=pr["netlist_sha256"], types=done, core_link_pipe=pipes,
                                         totals=tot), indent=1) + "\n")
    print(f"ID-CONST-FALSE: {len(done)} types, {tot}, core_link_pipe {pipes}")


if __name__ == "__main__":
    main(sys.argv[1:])
