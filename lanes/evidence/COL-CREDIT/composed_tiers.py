#!/usr/bin/env python3
"""COL-CREDIT 12-06: per-type tier of every tile-composed column whose parts are all bound exported records (composition_check qualifies).
A type's tier flag holds only when EVERY tile unit's record holds it.  routed = export + router DRC recorded + all-layer short scan 0 + powered;
routed_drc = router DRC 0; routed_timing = TT >= -42 and FF >= 0; signed = record verdict SIGNED.  writes lanes/TILE-COMPOSED-TIERS.tsv"""
import csv, gzip, json, os, sys, time
H = os.path.expanduser("~/coord"); R = "/srv/opentallas-scratch2/claude/rt/current/tools"
W = "/srv/opentallas-scratch2/claude/COL-CREDIT"
sys.path[:0] = [R + "/explorer/tools", R + "/autopilot", R + "/die_plan", H + "/tools"]
import record_meta, composition_check as CC
comp = json.load(open(W + "/wt/physical/die_plan/s81/diecomp/composition.json"))
rows = CC.load_rows(H + "/lanes/TILE-CONTRACTS.tsv")
scans = {l.split("\t")[0]: l.split("\t")[1] for l in open(H + "/lanes/SHORT-SCAN.tsv") if not l.startswith("#")}
def record(sha):
    f = H + "/signed-store/records/%s/%s.json.gz" % (sha[:2], sha)
    if os.path.exists(f):
        e = json.load(gzip.open(f, "rt")); j = e.get("signoff_json")
        if isinstance(j, str):
            import base64
            j = json.loads(gzip.decompress(base64.b64decode(j)))
        return j
    for n in os.listdir(H + "/lanes/evidence/COL-CREDIT"):
        p = H + "/lanes/evidence/COL-CREDIT/" + n
        if n.startswith("signoff_") and __import__("hashlib").sha256(open(p, "rb").read()).hexdigest() == sha: return json.load(open(p))
    return None
cache = {}
def tile(row):
    k = row["rec"]
    if k in cache: return cache[k]
    j = record(k)
    if not j: cache[k] = dict(routed=None, drc=None, timing=None, signed=None, note="record %s not readable" % k[:12]); return cache[k]
    ev = record_meta.tier_evidence(j)
    odb = row["odb_sha256"] or (j.get("pg_connectivity") or {}).get("odb_sha256")
    short = ev["short_scan"] == "PASS" or str(scans.get(odb, "")) == "0"
    tt, ff = ev["tt_ps"], ev["ff_ps"]
    ih = j.get("internal_hold") or {}
    if ih.get("complete") and not ih.get("violators"): ff = ih.get("wns_ps")      # parent port-start hold is not a type defect (OWNER 12-06)
    power = ev["power"]
    if power != "POWERED" and odb and odb.startswith("f651c88718a4"):
        r = json.load(open(H + "/lanes/evidence/COL-CREDIT/pg_et02_f651c887.json"))
        if r.get("verdict") == "PASS" and r.get("odb_sha256") == odb: power = "POWERED"      # COL-CREDIT PG rerun (record run was OOM-killed)
    if power != "POWERED" and odb and odb.startswith("197db3da45d4"):
        r = json.load(open(H + "/lanes/evidence/COL-CREDIT/pg_h9r1_197db3da.json"))
        if r.get("verdict") == "PASS" and r.get("odb_sha256") == odb: power = "POWERED"      # COL-CREDIT PG rerun of h9r1
    routed = bool(row["export"]) and ev["drc_router"] is not None and short and power == "POWERED"
    cache[k] = dict(routed=routed, drc=routed and ev["drc_router"] == 0, timing=routed and tt is not None and ff is not None and tt >= -42 and ff >= 0,
                    signed=j.get("verdict") == "SIGNED", note="drc=%s short=%s power=%s tt=%s ff=%s %s" % (ev["drc_router"], "0" if short else ev["short_scan"], power, tt, ff, j.get("verdict")))
    return cache[k]
out = []
for name, e in sorted(comp["types"].items()):
    ok, waits = CC.check_type(name, e, rows)
    if not ok: continue
    flags = dict(routed=True, drc=True, timing=True, signed=True); notes = []
    for mod, cnt, contract, lef, exact in CC.units(e):
        hit = [tile(r) for r in rows if r["module"] == mod and r["contract"] == contract and r["lef_sha256"] == lef and r["export"]] or \
              [tile(r) for r in rows if r["module"] == mod and r["contract"] == contract and r["lef_sha256"] == lef]
        best = max(hit, key=lambda t: sum(bool(t[a]) for a in flags))
        for a in flags: flags[a] = flags[a] and bool(best[a])
        notes.append("%s[%s]" % (mod, best["note"]))
    out.append((name, flags, notes))
with open(H + "/lanes/TILE-COMPOSED-TIERS.tsv", "w") as f:
    f.write("# COL-CREDIT %s: tile-composed column types, tier = AND over tiles. seam obligations open; equivalence PENDING\n" % time.strftime("%F %H:%M PST"))
    f.write("# PROVISIONAL (every row): the six tiles do not fit the column outline (1.755 of 1.770 mm2, no packing) and no assembled routed column database exists; the tile-composed column question is with the owner\n")
    f.write("type\trouted\trouted_drc\trouted_timing\tsigned_all_tiles\tstatus\ttiles\n")
    for n, fl, notes in out:
        f.write("\t".join([n] + [str(int(fl[a])) for a in ("routed", "drc", "timing", "signed")] + ["PROVISIONAL", "; ".join(notes)]) + "\n")
print("types", len(out), {a: sum(fl[a] for _, fl, _ in out) for a in ("routed", "drc", "timing", "signed")})
for k, v in cache.items(): print(k[:12], v["routed"], v["drc"], v["timing"], v["signed"], v["note"])
