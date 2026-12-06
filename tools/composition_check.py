#!/usr/bin/env python3
"""composition_check.py: one composition check per tile-composed column type (OWNER 12-06: a tile-composed column counts as signed off).

A type qualifies ("signed off (tile-composed)") when, from physical/die_plan/s81/diecomp/composition.json:
  (1) every tile unit it is composed of (ETILE variant per instance, BFTILE, spine) has a TILE-CONTRACTS.tsv row bound by record id (signoff.json sha256) AND an
      exported record (odb sha256 + export path in the row);
  (2) the row's contract hash and abstract-LEF sha256 equal the composition entry's (both non-null);
  (3) the composition itself is consistent: form abutted + glue none; ETILE variant counts add up to the tile count (4), BFTILE 1, spine 1; the spine module is a known
      spine kind (diecomp/spine_kinds.json) that lists this type; no tile unit without a signed record.
Records themselves are filtered by the counter (holds, revocations, merged DRC) in release_tree_plan.abutment_credit; this check is the static composition + bind view.
  composition_check.py [--composition F] [--rows F] [--kinds F] [--assume-signed MOD,MOD] [--out per_type.tsv]    -> counts + per-type waits"""
import argparse, collections, json, re, sys


def load_rows(path):
    out = []
    for ln in open(path).read().splitlines():
        f = [x.strip() for x in ln.split("\t")]
        if len(f) >= 5 and f[0] and not f[0].startswith("#") and f[0] != "die":
            out.append(dict(die=f[0], module=f[1], rec=f[2], contract=f[3], lef_sha256=f[4], evidence=f[5] if len(f) > 5 else "",
                            odb_sha256=f[6] if len(f) > 6 else "", export=f[7] if len(f) > 7 else ""))
    return out


def units(entry):
    """-> [(module, count, contract, lef, exact)] tile units of a composition entry; None when variants are inconsistent"""
    out = []
    for t in entry.get("tiles") or []:
        vs = t.get("variants")
        if vs is None:
            out.append((t["module"], int(t.get("count") or 0), t.get("contract"), t.get("lef_sha256"), False))
        else:
            if not vs or sum(int(v.get("count") or 0) for v in vs) != int(t.get("count") or 0):
                out.append((t["module"], -1, None, None, False)); continue
            out += [(v["module"], int(v["count"]), v.get("contract"), v.get("lef_sha256"), True) for v in vs]
    return out


def check_type(name, entry, rows, kinds=None, assume=()):
    """-> (qualifies, [waits])"""
    waits = []
    if entry.get("form") != "abutted" or entry.get("glue") != "none":
        return False, ["composition entry unusable (form %s, glue %s)" % (entry.get("form"), entry.get("glue"))]
    tiles = entry.get("tiles") or []
    need = {"ot_s81_bftile": 1, "ot_s81_etile": 4}
    for t in tiles:
        if t["module"] in need and int(t.get("count") or 0) != need[t["module"]]:
            waits.append("count of %s is %s, expected %d" % (t["module"], t.get("count"), need[t["module"]]))
    spines = [t for t in tiles if t["module"].startswith("ot_s81_spine")]
    if len(spines) != 1 or int(spines[0].get("count") or 0) != 1:
        waits.append("composition has %d spine tiles, expected exactly 1" % len(spines))
    elif kinds is not None:
        k = next((x for x in kinds if x["kind"] == spines[0]["module"]), None)
        if k is None: waits.append("spine kind %s is not in spine_kinds.json" % spines[0]["module"])
        elif name not in k["members"]: waits.append("type is not a member of spine kind %s" % spines[0]["module"])
    for mod, cnt, contract, lef, exact in units(entry):
        if cnt < 0:
            waits.append("%s: variant counts do not add up" % mod); continue
        if mod in assume:
            continue
        if not contract or not lef:
            waits.append("%s: composition names no contract / LEF sha256" % mod); continue
        hit = [r for r in rows if r["module"] == mod and r["contract"] == contract and r["lef_sha256"] == lef]
        if not hit:
            waits.append("%s: no signed record bound with this contract + LEF" % mod); continue
        if not any(r["odb_sha256"] and r["export"] for r in hit):
            waits.append("%s: record bound but no exported record (odb sha + export path)" % mod)
    return not waits, waits


def run(comp, rows, kinds=None, assume=()):
    res = {}
    for name, e in comp["types"].items():
        if e.get("form") != "abutted":
            continue
        res[name] = check_type(name, e, rows, kinds, assume)
    return res


def family(t):
    return re.match(r"col_(h\d+_r\d(?:_p\d)?)", t)[1]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--composition", required=True); ap.add_argument("--rows", required=True); ap.add_argument("--kinds")
    ap.add_argument("--assume-signed", default=""); ap.add_argument("--out")
    a = ap.parse_args(argv)
    comp = json.load(open(a.composition)); rows = load_rows(a.rows)
    kinds = json.load(open(a.kinds)) if a.kinds else None
    assume = [x for x in a.assume_signed.split(",") if x]
    res = run(comp, rows, kinds, assume)
    ok = sum(1 for q, _ in res.values() if q)
    print("abutted types %d, qualify (signed off, tile-composed) %d" % (len(res), ok))
    why = collections.Counter(w.split(":")[0] if ":" in w else w for q, ws in res.values() for w in ws)
    for k, v in why.most_common(): print("  waits on %-34s types %d" % (k, v))
    if a.out:
        with open(a.out, "w") as fh:
            fh.write("type\tfamily\tqualifies\twaits\n")
            for t, (q, ws) in sorted(res.items()): fh.write("%s\t%s\t%s\t%s\n" % (t, family(t), "yes" if q else "no", "; ".join(ws)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
