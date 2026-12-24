#!/usr/bin/env python3
"""view_pin_gate.py -- the closed view's signal pin rectangles must be those of the database the view claims.

Cause (kit4n): closed views (real10/real8/views/<type>/ot_s81hd_*.lef) carried pin boxes of OLD databases for 5 M7 rst_start_raw_* pins in 4 types
(LEF box 24 nm wider on one side than the counted db); nothing in the kit noticed, and the die router landed on the stale box.

  openroad -no_splash -exit -python view_pin_gate.py dump --odb 6_final.odb --out T.pins.json     (once per type, next to the block-metal map)
  python3 view_pin_gate.py check --lef VIEW.lef --dump T.pins.json [--odb-sha256 SHA]            (pure python)
  die_trial.py kit ... --view-pins DIR [--view-pins-require] [--allow-view-pin-mismatch TYPE]

DIR holds <type>.pins.json (schema ot_view_pins/1: odb, odb_sha256, dbu, pins [[name, layer, x0, y0, x1, y1, sigtype], ...] in db units).
The kit compares it with the view it read, and the dump's odb_sha256 must be the one the block-metal map recorded for that type
(abstract record block_metal_obs.odb_sha256): the map and the pins then describe one database.

Compared: layers M4-M9, signal pins (LEF USE other than POWER / GROUND; db sigtype other than POWER / GROUND), RECT shapes only, in nm,
as a SET of (pin name, rect) per layer.  A db pin name may carry the prefix `ot_fwb_n_` the LEF lacks (stripped when the stripped
name is a LEF pin and the full name is not).  A LEF POLYGON on a compared layer cannot be compared: it is counted and fails the gate.
"""
import argparse
import hashlib
import json
import os
import re
import sys

SCHEMA = "ot_view_pins/1"
LAYERS = ("M4", "M5", "M6", "M7", "M8", "M9")
PREFIX = "ot_fwb_n_"
PG = ("POWER", "GROUND")
_NUM = r"(-?[\d.]+)"
_RECT = re.compile(r"^RECT\s+(?:MASK\s+\d+\s+)?" + r"\s+".join([_NUM] * 4) + r"\s*;")


def lef_pins(text, layers=LAYERS):
    """-> ({layer: {(name, (x0,y0,x1,y1) nm)}}, n_polygons_on_layers, all pin names); signal pins of the LEF, parsing stops at the macro's OBS"""
    pins, poly, cur, lay, uses, names = [], 0, None, None, {}, set()
    for ln in text.splitlines():
        s = ln.strip()
        if s == "OBS":
            break
        if s.startswith("PIN "):
            cur = s.split()[1].replace("\\", "")
            uses.setdefault(cur, "SIGNAL")
            names.add(cur)
        elif cur and s.startswith("USE "):
            uses[cur] = s.split()[1].rstrip(";")
        elif s.startswith("END ") and cur and s.split()[1].replace("\\", "") == cur:
            cur = lay = None
        elif cur and s.startswith("LAYER "):
            lay = s.split()[1]
        elif cur and s.startswith("POLYGON"):
            poly += lay in layers
        elif cur:
            m = _RECT.match(s)
            if m:
                pins.append((cur, lay, tuple(int(round(float(v) * 1000)) for v in m.groups())))
    out = {L: set() for L in layers}
    for name, L, r in pins:
        if L in out and uses.get(name) not in PG:
            out[L].add((name, r))
    return out, poly, names


def db_pins(dump, lef_names, layers=LAYERS, prefix=PREFIX):
    """-> {layer: {(lef-side name, rect nm)}} of the db pin dump; names mapped onto the LEF's"""
    dbu = dump["dbu"]
    out = {L: set() for L in layers}
    for name, L, x0, y0, x1, y1, sig in dump["pins"]:
        if L not in out or str(sig) in PG:
            continue
        name = name.replace("\\", "")
        if name not in lef_names and name.startswith(prefix) and name[len(prefix):] in lef_names:
            name = name[len(prefix):]
        out[L].add((name, tuple(int(round(v * 1000.0 / dbu)) for v in (x0, y0, x1, y1))))
    return out


def compare(lef_text, dump, layers=LAYERS, prefix=PREFIX):
    """-> dict(status PASS|FAIL, lef_pins, db_pins (rect counts), polygons, diffs: [{layer, pin, lef, db}] sorted)"""
    lp, poly, names = lef_pins(lef_text, layers)
    dp = db_pins(dump, names, layers, prefix)
    diffs = []
    for L in layers:
        for name in sorted({n for n, _ in lp[L] ^ dp[L]}):
            diffs.append(dict(layer=L, pin=name, lef=sorted(r for n, r in lp[L] if n == name),
                              db=sorted(r for n, r in dp[L] if n == name)))
    return dict(status="FAIL" if diffs or poly else "PASS", lef_pins=sum(map(len, lp.values())),
                db_pins=sum(map(len, dp.values())), polygons=poly, diffs=diffs)


def diff_text(res, n=5):
    s = "; ".join(f"{x['layer']} {x['pin']}: LEF {x['lef']} != db {x['db']}" for x in res["diffs"][:n])
    if res["polygons"]:
        s += f"; {res['polygons']} POLYGON shape(s) on compared layers"
    return s + (f" (+{len(res['diffs']) - n} more pins)" if len(res["diffs"]) > n else "")


def check_view(lef_bytes, dump, map_odb_sha256, layers=LAYERS):
    """one type -> kit.json record.  map_odb_sha256: the database the block-metal map (the abstract's OBS) came from, or None"""
    rec = dict(view_sha256=hashlib.sha256(lef_bytes).hexdigest(), odb_sha256=dump.get("odb_sha256"),
               map_odb_sha256=map_odb_sha256)
    if map_odb_sha256 and dump.get("odb_sha256") != map_odb_sha256:
        return dict(rec, status="FAIL", lef_pins=0, db_pins=0, n_diffs=0, diffs=[],
                    why=f"pin dump is of database {str(dump.get('odb_sha256'))[:12]}, the block-metal map of {map_odb_sha256[:12]}")
    res = compare(lef_bytes.decode(), dump, layers)
    return dict(rec, status=res["status"], lef_pins=res["lef_pins"], db_pins=res["db_pins"], polygons=res["polygons"],
                n_diffs=len(res["diffs"]), diffs=res["diffs"][:10],
                why=diff_text(res) if res["status"] == "FAIL" else "")


def gate(ab, directory, waived=(), require=False):
    """the kit's gate over its abstract records ab[tn] (closed views only).  -> record for kit.json meta['view_pins'];
    SystemExit naming the first differing pins when a type FAILs and is not waived.  No directory: status UNVERIFIED."""
    views = {tn: a for tn, a in sorted(ab.items()) if a.get("source") == "closed view"}
    rec = dict(status="UNVERIFIED", dir=str(directory) if directory else None, waived=sorted(waived), types={})
    if not directory:
        rec["why"] = "no --view-pins DIR: closed views' pin boxes were not compared with their databases"
        return rec
    unused = sorted(set(waived) - set(views))
    if unused:
        raise SystemExit(f"die_trial kit: view pin gate: --allow-view-pin-mismatch names types with no closed view: {unused}")
    bad = []
    for tn, a in views.items():
        f = os.path.join(str(directory), f"{tn}.pins.json")
        if not os.path.isfile(f):
            r = dict(status="UNVERIFIED", why=f"no {f}")
            if require:
                bad.append((tn, r))
        else:
            with open(f) as fh:
                d = json.load(fh)
            if d.get("schema") != SCHEMA:
                raise SystemExit(f"die_trial kit: view pin gate: {f} is not a {SCHEMA} dump")
            with open(a["path"], "rb") as fh:
                vb = fh.read()
            r = check_view(vb, d, (a.get("block_metal_obs") or {}).get("odb_sha256"))
            want = a.get("source_lef_sha256")
            if want and want != r["view_sha256"]:       # the file changed since the kit read it: this is not the view the abstract came from
                r.update(status="FAIL", why=f"view file {a['path']} (sha {r['view_sha256'][:12]}) is not the bytes the kit read ({want[:12]})")
            r["dump"] = f
            if r["status"] == "FAIL":
                r["waived"] = tn in waived
                if tn not in waived:
                    bad.append((tn, r))
        rec["types"][tn] = r
    if bad:
        raise SystemExit("die_trial kit: view pin gate FAIL: the closed view's pin boxes are not those of the database it claims -- "
                         + " | ".join(f"{tn}: {r['why']}" for tn, r in bad[:3])
                         + " (fix the view, or --allow-view-pin-mismatch TYPE; recorded in kit.json view_pins)")
    st = {r["status"] for r in rec["types"].values()}
    rec["status"] = ("PASS" if st == {"PASS"} else "UNVERIFIED" if "UNVERIFIED" in st or not st else "WAIVED")
    return rec


def dump_odb(odb_path, out):
    import odb                                           # openroad python
    db = odb.dbDatabase.create()
    r = odb.read_db(db, odb_path)
    db = r if r is not None and hasattr(r, "getChip") else db
    blk = db.getChip().getBlock()
    res = []
    for bt in blk.getBTerms():
        for bp in bt.getBPins():
            for b in bp.getBoxes():
                lay = b.getTechLayer()
                if lay is not None:
                    res.append([bt.getName(), lay.getName(), b.xMin(), b.yMin(), b.xMax(), b.yMax(), str(bt.getSigType())])
    h = hashlib.sha256()
    with open(odb_path, "rb") as fh:
        for c in iter(lambda: fh.read(1 << 22), b""):
            h.update(c)
    with open(out, "w") as fh:
        json.dump(dict(schema=SCHEMA, design=blk.getName(), odb=odb_path, odb_sha256=h.hexdigest(),
                       dbu=blk.getDbUnitsPerMicron(), pins=res), fh)
    print("OT_VIEW_PINS", blk.getName(), len(res), "pin boxes", flush=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    d = sp.add_parser("dump", help="db pin dump (run under openroad -python)")
    d.add_argument("--odb", required=True)
    d.add_argument("--out", required=True)
    c = sp.add_parser("check", help="compare a view LEF with a pin dump")
    c.add_argument("--lef", required=True)
    c.add_argument("--dump", required=True)
    c.add_argument("--odb-sha256")
    a = ap.parse_args(argv)
    if a.cmd == "dump":
        dump_odb(a.odb, a.out)
        return 0
    with open(a.lef, "rb") as fh, open(a.dump) as dh:
        r = check_view(fh.read(), json.load(dh), a.odb_sha256)
    print(json.dumps(r, indent=1))
    return 0 if r["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
