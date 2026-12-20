#!/usr/bin/env python3
"""R23 L2/L3: the top routed signal layer of every counted database, MEASURED from its exported DEF (never from config.mk).
Writes LAYERS-MEASURED.tsv (sha, die, unit, top, tracks pitch of M10/M11 in nm, source) and derives OLD-STACK.tsv from it: signal
wire on M12 or above, or on an M10 / M11 whose track pitch is not 124 nm.  A database with no DEF takes the wire census of its ODB
scan (pin sweep results) or is listed UNMEASURED.  Incremental: a sha already measured is not read again.  Run on the hub."""
import concurrent.futures
import json
import os
import re
import subprocess
import sys
import threading

AWK = r'''/^TRACKS / { for (i = 1; i <= NF; i++) { if ($i == "STEP") s = $(i + 1); if ($i == "LAYER") l = $(i + 1) } if (l == "M10" || l == "M11") step[l] = s; next }
/^UNITS DISTANCE MICRONS / { u = $4 }
/^NETS / { n = 1; next }  /^END NETS/ { n = 0 }
n { for (i = 1; i < NF; i++) if (($i == "ROUTED" || $i == "NEW" || $i == "FIXED") && $(i + 1) ~ /^M[0-9]+$/) { v = substr($(i + 1), 2) + 0; if (v > top) top = v; seen = 1 } }
END { if (!u) u = 1000; printf "%d %d %d %d\n", seen ? top : 0, step["M10"] * 1000 / u, step["M11"] * 1000 / u, seen }'''


def classify(top, p10, p11):
    """-> None (current stack) or the reason the database is on the superseded stack"""
    if top >= 12:
        return "signal wire on M%d (no block signal above M11)" % top
    if top == 11 and (p11 != 124 or p10 not in (0, 124)):
        return "wire on M11 at %d nm pitch" % p11
    if top == 10 and p10 != 124:
        return "wire on M10 at %d nm pitch" % p10
    if top in (10, 11):
        # stack13 at 124 nm: OWNER 12-17 / 12-08: the default routing stack is M1-M9 and M10 / M11 signal wire is allowed ONLY as a listed exception
        # (lanes/M10-M11-EXCEPTIONS.tsv).  Until 12-19 this returned None, so a counted record with wire on M10 / M11 and no exception row carried no
        # old-stack mark (kv3_pv_v2ne: 7167 / 1904 wire units, counted unmarked).  It is listed here; tally_marks.old_stack drops the rows an exception grants.
        return "signal wire on M%d (124 nm stack13): counts only with a listed M10-M11 exception" % top
    return None


def parse_awk(out):
    top, p10, p11, seen = (int(x) for x in out.split())
    return (top, p10, p11) if seen else None


def write_old_stack(lanes, rows, counted):
    """rows: LAYERS-MEASURED rows [sha, die, unit, top, p10, p11, source] of the counted databases; counted: {sha: ...}.  Rewrites lanes/OLD-STACK.tsv (atomic) from the
    measured rows (classify); an earlier listing of a database that is no longer counted is SKIPPED and named in a `# skipped N rows` header comment.  -> (old rows, unmeasured rows)"""
    old = [r for r in rows if r[3] != "UNMEASURED" and classify(int(r[3][1:]), int(r[4]), int(r[5]))]
    unm = [r for r in rows if r[3] == "UNMEASURED"]
    tmp = lanes + "/OLD-STACK.tsv.tmp"
    prior = []
    if os.path.exists(lanes + "/OLD-STACK.tsv"):
        prior = [ln.rstrip("\n").split("\t") for ln in open(lanes + "/OLD-STACK.tsv") if not ln.startswith("#") and ln.strip()]
    with open(tmp, "w") as fh:
        fh.write("# odb sha256\tdie\tunit\ttop signal layer\t(GENERATED from the databases by evidence/LAYERS2/layers_measured.py; superseded stack: OWNER 12-08 reroute pending; do not edit)\n")
        done = {r[0] for r in old}
        # COUNT-AUDIT 12-19: a database that is no longer counted is SKIPPED, not carried (7 of 13 listed rows were uncounted M12 databases): the header says how many and which
        # units, so the loss is visible in the file itself.  A database that comes back is measured again by the next run.
        skipped = [r for r in prior if len(r) >= 4 and r[0] not in done and r[0] not in counted]
        names = sorted({r[2] for r in skipped})
        fh.write("# skipped %d rows: db not counted: %s\n" % (len(skipped), ", ".join(names[:40]) + (" ... (%d more)" % (len(names) - 40) if len(names) > 40 else "") if skipped else "none"))
        for r in old:
            fh.write("\t".join(r[:4]) + "\n")
    os.replace(tmp, lanes + "/OLD-STACK.tsv")
    return old, unm


def main():
    home = os.path.expanduser("~")
    lanes = home + "/coord/lanes"
    ag = "/archive/opentallas-signed-1114"
    ssh = ["ssh", "-i", home + "/.ssh/agidock_ot", "-o", "IdentitiesOnly=yes", "-o", "ControlPath=none", "-o", "BatchMode=yes", "-o", "ConnectTimeout=30", "ubuntu@155.103.253.53"]

    def agi(c, **kw):
        return subprocess.run(ssh + [c], capture_output=True, text=True, timeout=kw.get("timeout", 1800), check=True).stdout
    files = {}
    for ln in agi("cd %s && find . -maxdepth 4 -name '6_final.def*' -printf '%%P\\n'" % ag).split():
        files.setdefault(os.path.dirname(ln), set()).add(os.path.basename(ln))
    index = {}
    for ln in agi("cat %s/INDEX.tsv" % ag).split("\n"):
        f = ln.split("\t")
        if len(f) > 9 and f[0] != "die":
            d = os.path.dirname(f[9])[len(ag) + 1:]
            index[f[7]] = d if d in files else f[0] + "/" + f[1]
    counted = {}
    for ln in open(lanes + "/STAGE1-TALLY.tsv"):
        f = ln.rstrip("\n").split("\t")
        if len(f) > 8 and (f[3] == "yes" or f[5] == "yes") and f[8]:
            counted.setdefault(f[8], (f[0], f[1]))
    have = {}
    mf = lanes + "/LAYERS-MEASURED.tsv"
    if os.path.exists(mf):
        for ln in open(mf):
            f = ln.rstrip("\n").split("\t")
            if len(f) >= 7 and f[3] != "UNMEASURED" and not ln.startswith("#"):
                have[f[0]] = f
    sweep = lanes + "/evidence/LAYERS2/pinsweep/results"
    lock = threading.Lock()

    def measure(sha):
        die, unit = counted[sha]
        d = index.get(sha)
        name = next((n for n in ("6_final.def.zst", "6_final.def") if n in files.get(d, ())), None) if d else None
        got, src = None, ""
        if name:
            cat = "zstd -dcq" if name.endswith(".zst") else "cat"
            try:
                got = parse_awk(agi("%s '%s/%s/%s' | awk '%s'" % (cat, ag, d, name, AWK.replace("'", "'\\''"))))
                src = "def"
            except (subprocess.SubprocessError, ValueError):
                got = None
        if got is None and os.path.exists("%s/%s.json" % (sweep, sha)):
            st = json.load(open("%s/%s.json" % (sweep, sha))).get("stats") or {}
            wl = [int(k[1:]) for k, n in (st.get("wire_layers") or {}).items() if n and re.fullmatch(r"M\d+", k)]
            if wl:
                p = st.get("tech_pitch_nm") or {}
                got, src = (max(wl), p.get("M10", 0), p.get("M11", 0)), "odb-scan"
        row = [sha, die, unit] + (["M%d" % got[0], str(got[1]), str(got[2]), src] if got else ["UNMEASURED", "0", "0", ""])
        with lock:
            have[sha] = row
            with open(mf, "a") as fh:
                fh.write("\t".join(row) + "\n")
            if got and got[0] >= 10:
                print("LAYERS", unit, row[3], flush=True)
    with concurrent.futures.ThreadPoolExecutor(5) as ex:
        list(ex.map(measure, [s for s in counted if s not in have]))
    rows = [have[s] for s in counted if s in have]
    old, unm = write_old_stack(lanes, rows, counted)
    print("LAYERS counted %d measured %d unmeasured %d old-stack %d" % (len(counted), len(rows) - len(unm), len(unm), len(old)), flush=True)
    for r in unm[:40]:
        print("LAYERS UNMEASURED", r[1], r[2], r[0][:16])


if __name__ == "__main__":
    sys.exit(main())
