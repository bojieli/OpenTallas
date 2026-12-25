#!/usr/bin/env python3
"""kit_sitecheck.py KITDIR [HALO_UM=4.0]   (PLACE-KV, v2 12-08)
Rule (COORD 12-08): no reserved die site (reserved_sites.tcl rectangle, die bay of die_bays.tsv) on a macro footprint or within HALO of one.
Macro boxes come from ground truth, never from name guessing:
  1. the newest placed / floorplan database of the kit (3_place.odb, else 3_*.odb, else 2_floorplan.odb / 2_2_floorplan_macro.odb): instance
     bounding boxes of every BLOCK master, dumped once by openroad in the kit's image through ot-heavy and cached in KIT/placekv_sitecheck/
     (cache key = database path, size, mtime);
  2. fallback (no database yet, or the dump failed; KIT_SITECHECK_NODUMP=1 forces it): macro_place.tcl location + orientation, master of each
     instance from the synthesized netlist (exact instance name), SIZE from the kit LEF of that master, width / height swapped for R90 forms.
Output (unchanged for the chains): 'SITECHECK kit ...' then '  ON ...' / '  NEAR ...' lines; exit 0 clean, 1 hits.
ANY error or missing input prints a line starting '  ON CHECK-ERROR' and exits 2, so a chain that counts '^  ON' holds instead of passing."""
import glob, json, os, re, subprocess, sys

DUMP = r'''
import json, os, odb
db = odb.dbDatabase.create(); odb.read_db(db, os.environ["ODB"])
blk = db.getChip().getBlock(); u = float(blk.getDbUnitsPerMicron()); out = []
for i in blk.getInsts():
    m = i.getMaster()
    if not m.isBlock(): continue
    b = i.getBBox()
    out.append([i.getName(), m.getName(), b.xMin() / u, b.yMin() / u, b.xMax() / u, b.yMax() / u, i.getOrient(), i.getPlacementStatus()])
json.dump(out, open(os.environ["OUT"], "w"))
print("PLACEKV_BOXDUMP", len(out))
'''

def newest_db(K):
    for pat in ("3_place.odb", "3_5_place_dp.odb", "3_4_place_resized.odb", "3_3_place_gp.odb", "3_*.odb", "2_floorplan.odb", "2_4_floorplan_pdn.odb", "2_2_floorplan_macro.odb"):
        f = sorted(glob.glob(f"{K}/run/results/asap7/*/base/{pat}"), key=os.path.getmtime)
        f = [x for x in f if os.path.getsize(x) > 100000]
        if f: return f[-1]
    return None

def image(K):
    for p in (f"{K}/../orfs_image", f"{K}/orfs_image"):
        if os.path.isfile(p):
            s = open(p).read().split()
            if s: return s[0]
    p = f"{K}/orfs_image.json"
    if os.path.isfile(p):
        j = json.load(open(p))
        for k in ("image", "tag", "name"):
            if isinstance(j.get(k), str): return j[k]
    return "openroad/orfs:asap7lock-ot6"

def boxes_odb(K):
    odbf = newest_db(K)
    if not odbf or os.environ.get("KIT_SITECHECK_NODUMP") == "1": return None, "no database" if not odbf else "dump disabled"
    D = f"{K}/placekv_sitecheck"; os.makedirs(D, exist_ok=True)
    st = os.stat(odbf); key = [os.path.relpath(odbf, K), st.st_size, int(st.st_mtime)]
    cj = f"{D}/macro_boxes.json"
    if os.path.isfile(cj):
        try:
            c = json.load(open(cj))
            if c.get("key") == key and c.get("boxes"): return c["boxes"], "odb:" + key[0] + " (cached)"
        except Exception: pass
    open(f"{D}/boxdump.py", "w").write(DUMP)
    tmp = f"raw_{os.getpid()}.json"
    cmd = ["docker", "run", "--rm", "--cpus=2", "--memory=40g", "-u", f"{os.getuid()}:{os.getgid()}", "-e", "HOME=/out", "-e", "ODB=/work/" + key[0], "-e", "OUT=/out/" + tmp,
           "-v", f"{K}:/work:ro", "-v", f"{D}:/out", image(K), "bash", "-c",
           "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -no_init -exit -python /out/boxdump.py"]
    if os.path.exists("/usr/local/bin/ot-heavy"): cmd = ["/usr/local/bin/ot-heavy", "--mem", "40", "--"] + cmd
    try:
        r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=5400)
        open(f"{D}/boxdump.log", "w").write(r.stdout or "")
        raw = json.load(open(f"{D}/{tmp}")); os.remove(f"{D}/{tmp}")
    except Exception as e:
        return None, f"dump failed ({type(e).__name__}: {str(e)[:120]}; {D}/boxdump.log)"
    if not raw: return None, "dump returned no BLOCK instance"
    bx = [[r_[0].replace("\\", ""), r_[2], r_[3], r_[4], r_[5], r_[1], r_[6]] for r_ in raw if r_[7] in ("FIRM", "LOCKED", "PLACED", "COVER")]
    un = [r_[0] for r_ in raw if r_[7] not in ("FIRM", "LOCKED", "PLACED", "COVER")]
    if un: return None, f"{len(un)} BLOCK instances unplaced in {key[0]} (e.g. {un[0]})"
    json.dump({"key": key, "boxes": bx}, open(cj + ".tmp", "w")); os.replace(cj + ".tmp", cj)
    return bx, "odb:" + key[0]

def lef_sizes(K):
    S = {}
    for f in set(glob.glob(f"{K}/macros/**/*.lef", recursive=True) + glob.glob(f"{K}/*.lef") + glob.glob(f"{K}/lef/*.lef")):
        t = open(f, errors="replace").read()
        for m in re.finditer(r"^\s*MACRO\s+(\S+)\s*\n(.*?)^\s*END\s+\1\s*$", t, re.S | re.M):
            z = re.search(r"\bSIZE\s+([\d.]+)\s+BY\s+([\d.]+)", m[2]); c = re.search(r"\bCLASS\s+(\w+)", m[2])
            if z and (not c or c[1] == "BLOCK"): S[m[1]] = (float(z[1]), float(z[2]))
    return S

def boxes_fallback(K):
    mp = f"{K}/macro_place.tcl"
    if not os.path.isfile(mp): raise RuntimeError("no macro_place.tcl and no usable database")
    P = [(m[1].replace("\\", ""), float(m[2]), float(m[3]), m[4]) for m in
         re.finditer(r"place_macro\s+-macro_name\s+\{([^}]+)\}\s+-location\s+\{([\d.-]+)\s+([\d.-]+)\}(?:\s+-orientation\s+(\S+))?", open(mp).read())]
    if not P: raise RuntimeError("macro_place.tcl has no place_macro line")
    S = lef_sizes(K)
    if not S: raise RuntimeError("no BLOCK macro LEF in the kit")
    want = {p[0] for p in P}; master = {}
    nl = sorted(glob.glob(f"{K}/run/results/asap7/*/base/1_2_yosys.v") + glob.glob(f"{K}/1_synth_odb.v"), key=os.path.getmtime)
    rx = re.compile(r"^\s*(" + "|".join(re.escape(k) for k in sorted(S, key=len, reverse=True)) + r")\s+(\\\S+|[A-Za-z_][\w$.\[\]]*)\s*\(")
    for f in nl[::-1]:
        with open(f, errors="replace") as fh:
            for l in fh:
                m = rx.match(l)
                if m:
                    n = m[2].lstrip("\\")
                    if n in want: master[n] = m[1]
        if len(master) == len(want): break
    miss = sorted(want - set(master))
    if miss: raise RuntimeError(f"{len(miss)} macro instance(s) of macro_place.tcl not found in the netlist with a kit LEF master (e.g. {miss[0]}); no size guessed")
    bx = []
    for n, x, y, o in P:
        w, h = S[master[n]]
        if (o or "R0") in ("R90", "R270", "MXR90", "MYR90"): w, h = h, w
        bx.append([n, x, y, x + w, y + h, master[n], o or "R0"])
    return bx, "fallback:macro_place.tcl + netlist master + LEF SIZE"

def sites(K):
    R = []; seen = 0
    f = f"{K}/reserved_sites.tcl"
    if os.path.isfile(f):
        seen += 1
        for m in re.finditer(r"dbBlockage_create \$rs_b" + r"\s+\[expr \{round\(([\d.]+)\*\$rs_u\)\}\]" * 4, open(f).read()):
            R.append(("reserved_site",) + tuple(float(m[i]) for i in range(1, 5)))
    for f in glob.glob(f"{K}/run/results/asap7/*/base/die_bays.tsv"):
        seen += 1
        for l in open(f).read().splitlines()[1:]:
            c = l.split("\t")
            if len(c) >= 4: R.append(("die_bay_" + (c[5] if len(c) > 5 else "?"),) + tuple(float(v) for v in c[:4]))
    if not seen: raise RuntimeError("neither reserved_sites.tcl nor die_bays.tsv exists in the kit")
    return R

def main():
    K = os.path.abspath(sys.argv[1]); HALO = float(sys.argv[2]) if len(sys.argv) > 2 else 4.0
    if not os.path.isdir(K): raise RuntimeError(f"kit dir {K} missing")
    M, src = boxes_odb(K)
    if M is None:
        why = src; M, src = boxes_fallback(K); src += f" [{why}]"
    R = sites(K); on = []; near = []
    for k, x0, y0, x1, y1 in R:
        hit = None
        for n, a, b, c, d, *_ in M:
            if x0 < c and a < x1 and y0 < d and b < y1: hit = ("ON", n); break
            if hit is None and x0 < c + HALO and a - HALO < x1 and y0 < d + HALO and b - HALO < y1: hit = ("NEAR", n)
        if hit: (on if hit[0] == "ON" else near).append((k, x0, y0, x1, y1, hit[1].split(".")[-1]))
    print(f"SITECHECK kit {K} macros {len(M)} sites {len(R)} on_macro {len(on)} within_{HALO}um {len(near)} boxes_from {src}")
    for r in on: print("  ON", *r)
    for r in near[:60]: print("  NEAR", *r)
    return 1 if on or near else 0

if __name__ == "__main__":
    try: rc = main()
    except BaseException as e:
        if isinstance(e, SystemExit): raise
        print(f"SITECHECK kit {sys.argv[1] if len(sys.argv) > 1 else '?'} CHECK-ERROR")
        print(f"  ON CHECK-ERROR {type(e).__name__}: {str(e)[:300]} (site check did not run: treat as reserved site on a macro, HOLD)")
        sys.exit(2)
    sys.exit(rc)
