#!/usr/bin/env python3
"""R8-REGEN-PVV (KV-DIEPLAN-D 12-05): regenerate the KV pv_v_pads table (kind kv_pv_v_landing) as a derive step of the R8 refresh.

Why: r8_refresh derives an extra table's members from the bind's bus_groups.json by id.  The KV pv_v_pads members are pvw_* ids of
the UNCOMPOSED bind (pvw_1__u_s0_b0.pe2 <- astk ...), while the composed bind names the same sinks by their composite
(native_composite_pv_*.s0__pe2), and the table's pad is a RULE (V-D-H = 0, astk pe2 one offset per source, --e-min-pad), not a
derivation.  A plan row that moves astk -> bank latency (hgi strip widening: +3 stages) left 1030 stale members, "rebound 0",
and R8_REFRESH FAIL UNDERIVED.  The recipe kv_pv_v_pads.py pads BIND_NOPVV R8_LANDING OUT.json --e-min-pad 10 was by hand.

This step does the recipe, in the refresh, after the other tables are current:
  1 BIND_NOPVV  bind.py r8-prepass of the same plan with the table removed from a temporary copy of the as-built's land_r8_extra
                (elab outputs of the bind dir are cloned beside it; nothing else is shared)
  2 names       the composed bind's sink names are mapped back to the member names the table uses, from the as-built's compose
                spec (composite port sK__X <- member, X; exactly the whole-port aliases bind_compose.port_alias builds, inverted)
  3 R8_LANDING  the (refreshed) land_r8 table, its composite pv sinks mapped back the same way, ids rebuilt
  4 pads        the tree's own kv_pv_v_pads.pads() (the law code is not copied), Bound view = the mapped bind
The table is replaced via tmp + rename (tree-write-guard applies in the caller).  Fails closed: any SystemExit / non-zero rc -> (False, why).
"""
import gzip, hashlib, importlib.util, json, os, re, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PADS_REL = "physical/die_plan/qwen_kvsys/r8/kv_pv_v_pads.py"
KEEP_OUT = ("bind_sinks.json", "bus_groups.json", "r8_derived.json", "r8_stale_all.json", "r8_stale_all.tsv", "bind_report.json")


def inverse_alias(spec):
    """{(composite inst, composite port): (member, member port)} for the whole, bit-identical port maps (bind_compose.port_alias, inverted)."""
    inv = {}
    for core in spec.get("cores", []):
        for pn, pd in core.get("ports", {}).items():
            idx = pd.get("indices", list(range(pd.get("lo", 0), pd.get("lo", 0) + len(pd["bits"]))))
            tgt = set(); ok = True
            for i, anchors in enumerate(pd["bits"]):
                for a in ([anchors] if isinstance(anchors, dict) else anchors):
                    tgt.add((a["member"], a["port"]))
                    ok = ok and a["bit"] == idx[i]
            if ok and len(tgt) == 1:
                inv.setdefault((core["inst"], pn), next(iter(tgt)))
    return inv


def load_spec(root, ab):
    p = Path(root) / ab["compose"]
    gz = p if p.name.endswith(".gz") else p.with_name(p.name + ".gz")
    if p.name.endswith(".gz") or (not p.exists() and gz.exists()):
        return json.loads(gzip.open(gz).read())
    return json.loads(p.read_text())


def rename_id(old_id, sink, port):
    return f"{sink}.{port}" + old_id[old_id.index("["):] if "[" in old_id else old_id


def tag(lane, sink_bits):
    """the composed bind splits one bank's bits into groups of different bound (same landing); kv_pv_v_pads.pads() finds a member by
    (sink, port, source, bit count, lane), so equal-size splits are told apart by tagging the lane with the bit ranges (stripped again)"""
    return f"{lane}#{json.dumps(sink_bits)}"


def make_bound(RC, inv):
    class MappedBound(RC.Bound):
        def members(self, source=None, sink=None, port=None):
            rs = re.compile(source) if source else None
            rk = re.compile(sink) if sink else None
            rp = re.compile(port) if port else None
            out = []
            for gi, mi, g, m in self.M:
                s, p = inv.get((g["sink"], m["sink_port"]), (g["sink"], m["sink_port"]))
                if rk and not rk.search(s):
                    continue
                if rs and not rs.search(m["source"]):
                    continue
                if rp and not rp.search(p):
                    continue
                self.used_m.add((gi, mi))
                out.append(dict(source=m["source"], sink=s, port=p, sink_part=g.get("sink_part"), src_part=g.get("src_part"),
                                asb=m["asbuilt_stages"], bound=m["bound_stages"], landed=m.get("landed_stages", m["bound_stages"]),
                                lane=tag(m.get("lane"), m.get("sink_bits", [[0, 0]])), bits=sum(b - a + 1 for a, b in m.get("sink_bits", [[0, 0]]))))
            return out
    return MappedBound


def run_nopvv_prepass(root, plan, asbuilt, table, bus_groups, ctx):
    """-> (nopvv bind dir, rc).  The temp as-built lives beside the real one (the launch tree sees the same files)."""
    ab = json.loads(Path(asbuilt).read_text())
    name = Path(table).name
    ab["land_r8_extra"] = [x for x in ab.get("land_r8_extra", []) if Path(x).name != name]
    tmp = Path(asbuilt).with_name(f".r8regen_nopvv_{os.getpid()}_{Path(asbuilt).name}")
    tmp.write_text(json.dumps(ab))
    src = Path(bus_groups).parent
    nv = src.with_name(src.name + "_nopvv")
    try:
        nv.mkdir(parents=True, exist_ok=True)
        for f in src.iterdir():
            if f.is_file() and f.name not in KEEP_OUT and not (nv / f.name).exists():
                subprocess.run(["cp", "--reflink=auto", str(f), str(nv / f.name)], check=True)
        cwd = Path(ctx.get("cwd") or root)
        rel = lambda p: os.path.relpath(p, root)  # noqa: E731
        cmd = [sys.executable, "-I", "-B", "tools/die_plan/bind.py", "r8-prepass", rel(plan), "--out", str(nv),
               "--asbuilt", rel(tmp), "--mem", str(ctx.get("mem") or 84)]
        env = dict(ctx.get("env") or os.environ)
        log = nv / "r8_regen_prepass.log"
        with open(log, "w") as lf:
            rc = subprocess.run(cmd, cwd=str(cwd), env=env, stdout=lf, stderr=subprocess.STDOUT).returncode
        return nv, rc
    finally:
        tmp.unlink(missing_ok=True)


def regen_pv_v(table, base_table, plan, asbuilt, bus_groups, root, ctx, stale_before):
    """-> (ok, info dict | why str).  Rewrites TABLE in place."""
    table = Path(table)
    old = json.loads(table.read_text())
    spec_path = Path(root) / PADS_REL
    if not spec_path.is_file():
        return False, f"no {PADS_REL} under {root}"
    ab = json.loads(Path(asbuilt).read_text())
    inv = inverse_alias(load_spec(root, ab)) if ab.get("compose") else {}
    nv, rc = run_nopvv_prepass(root, plan, asbuilt, table, bus_groups, ctx)
    if rc or not (nv / "bus_groups.json").is_file():
        return False, f"nopvv r8-prepass rc {rc} (log {nv}/r8_regen_prepass.log)"
    sys.path.insert(0, str(HERE))
    import regen_constants as RC
    RC.Bound = make_bound(RC, inv)
    spec = importlib.util.spec_from_file_location("kv_pv_v_pads_tree", str(spec_path))
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit as e:
        return False, f"{PADS_REL} import: {e}"
    r8 = json.loads(Path(base_table).read_text())
    mem = []
    for m in r8["members"]:
        key = (m["sink"], m["sink_port"])
        if key in inv:
            s, p = inv[key]
            m = dict(m, sink=s, sink_port=p, id=rename_id(m["id"], s, p))
        if m["sink"].startswith("pvw_") and m["sink_port"] in ("pv2", "pe2"):
            m = dict(m, lane=tag(m.get("lane"), m["sink_bits"]))
        mem.append(m)
    r8 = dict(r8, members=mem)
    e_min = int((old.get("summary") or {}).get("min_pe2_pad", 10))
    try:
        new = mod.pads(str(nv), r8, e_min)
    except SystemExit as e:
        return False, f"kv_pv_v_pads.pads --e-min-pad {e_min}: {e}"
    B = RC.Bound(str(nv))
    bm = {}
    for x in B.members(port=r"^(pv2|pe2)$"):
        bm[(x["sink"], x["port"], x["source"], x["lane"])] = (x["asb"], x["bound"])
    stale_after = sum(bm.get((x["sink"], x["sink_port"], x["source"], x["lane"])) != (x["asbuilt"], x["bound"]) for x in new["members"])
    for x in new["members"]:
        x["lane"] = x["lane"].split("#")[0]
    oid = {m["id"] for m in old["members"]}
    nid = {m["id"] for m in new["members"]}
    out = dict(old)
    out.update({k: new[k] for k in ("plan_binding", "pv_rule", "own_vport", "coverage") if k in new})      # the new table's, never the old one's
    out.update(members=new["members"], summary=dict(new["summary"], min_pe2_pad=e_min), source_bind=str(nv),
               source_r8_sha256=new["source_r8_sha256"],
               note=str(old.get("note", "")).split(" | R8-REGEN-PVV")[0] +
               f" | R8-REGEN-PVV: re-derived by r8_refresh (r8_regen_pvv.py) on {nv.name}, --e-min-pad {e_min}")
    if stale_after:
        return False, f"regenerated table still has {stale_after} member(s) not at the nopvv bind's bound/asbuilt"
    tmpf = table.with_name(table.name + ".r8regen.tmp")
    tmpf.write_text(json.dumps(out, indent=1) + "\n")
    os.replace(tmpf, table)
    return True, dict(members=len(out["members"]), ids_kept=len(oid & nid), ids_new=len(nid - oid), ids_gone=len(oid - nid),
                      stale_before=stale_before, stale_after=stale_after, nopvv=str(nv),
                      sha=hashlib.sha256(table.read_bytes()).hexdigest()[:16])
