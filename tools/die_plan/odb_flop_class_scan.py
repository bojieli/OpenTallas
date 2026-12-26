#!/usr/bin/env python3
"""ODB-FLOP-SCAN (read-only): sequential cell masters of COUNTED OpenROAD databases (6_final.odb / in.odb), no netlist needed.

Same question as lec_flop_class_scan.py: negative-edge flops (DFFL*, SDFL*) in a counted db whose RTL has no falling-edge
clock are a suspect LEC EQUIVALENT (lec.py compared no clock edge before PR #1191).  This tool

  tcl                     print the OpenROAD Tcl that counts the instance masters of every db listed in $ODB_LIST
                          (file: key<TAB>path per line; one container run for many dbs); output lines
                          `ODBSCAN<TAB>key<TAB>master<TAB>count` / `ODBERR<TAB>key<TAB>message`
  (the Tcl also lists the instance names of the negative-edge flops: `ODBNEG<TAB>key<TAB>name`; the report groups them by
                          name pattern, NAME_GROUPS, and gives name_verdict DESIGNED-NAMED / MIXED / UNNAMED)
  report --units U --scan S [--repo DIR]   merge the Tcl output with U (key<TAB>unit<TAB>family<TAB>db sha12<TAB>sha check<TAB>path)
                          and the RTL of the unit found under DIR (kits/<unit>*/rtl): one table row per unit
Verdict: OK (no negative-edge flop, or a cause in the RTL) / SUSPICIOUS (negative-edge flops, RTL found, no falling-edge
clock) / RTL-UNKNOWN (negative-edge flops, no RTL found) / UNREADABLE (db not read; the reason is in the note).  Counts are
printed for every unit.  A db whose sha does not match the counted one is never scanned (SHA-MISMATCH).
Run it on a host like the drc_truth runs:  ot-run --hosts H --mem 8 --dir DIR -- docker run ... openroad -no_splash -exit script.tcl
"""
import argparse
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lec_flop_class_scan as fs  # noqa: E402

TCL = r"""
# counts the instance masters of every db in $env(ODB_LIST) (key<TAB>path)
set fh [open $::env(ODB_LIST) r]
while {[gets $fh line] >= 0} {
  if {[string trim $line] eq "" || [string index $line 0] eq "#"} continue
  lassign [split $line "\t"] key path
  if {[catch {
    set db [odb::dbDatabase_create]
    odb::read_db $db $path
    set block [[$db getChip] getBlock]
    array unset cnt
    set negs {}
    foreach inst [$block getInsts] {
      set m [[$inst getMaster] getName]
      if {![info exists cnt($m)]} { set cnt($m) 0 }
      incr cnt($m)
      if {[regexp {^(DFFL|SDFL|DFFASRL)} $m]} { lappend negs [$inst getName] }
    }
    foreach m [lsort [array names cnt]] { puts "ODBSCAN\t$key\t$m\t$cnt($m)" }
    foreach n [lsort $negs] { puts "ODBNEG\t$key\t$n" }
    odb::dbDatabase_destroy $db
  } msg]} { puts "ODBERR\t$key\t[string map {\n { } \t { }} $msg]" }
}
close $fh
exit
"""

BASE = re.compile(r"_ASAP7_75t_[RLS]+$")


# instance-name groups of negative-edge flops, in match order.  Every pattern is ANCHORED at a generated name template
# (a bare substring such as lockup / ft_hop / negedge / u_ring / res_n would also take designer-unrelated names):
#   lockup: bind.py lockup stations ot_dp_lk instances u_lk_nk_<reg>_<port> and u_fl_<o>_<k> (a whole path component)
#   negrl-relay: gen_rtl.py relay tree u_rrl_<k> (ot_dp_rrelay_nl / _fn: regs state / q)
#   clock-landing-ring: bind.py _KIT_LAND_INST ot_dp_clk_landing* instances u_cland_<bus>; their cells (u_ring.*, sf, ...)
#       sit below that instance; the sle_cland wrapper names its ring instance u_w
#   reset-entry-negedge: pin_entry_phase.py ot_dp_rrelay_ph cap_f (negedge) inside u_rst_in / u_run_in
_TOP = r"(?:u_bound\.)?"
NAME_GROUPS = [
    ("lockup", re.compile(r"(?:^|[./])(?:u_lk_nk_|u_fl_)\w+(?:[/.]|\$|$)")),
    ("negrl-relay", re.compile(r"(?:^|[./])u_rrl_\w+/(?:q|state)(?:\$|$)")),
    ("clock-landing-ring", re.compile(r"^" + _TOP + r"(?:u_cland_\w+/|u_w/u_ring\.)")),
    ("reset-entry-negedge", re.compile(r"^" + _TOP + r"u_(?:rst|run)_in/cap_f(?:\$|$)")),
]


def group_names(names):
    """negative-edge flop instance names -> ({group: n}, {group: first 5 names}); unmatched names are group 'other'"""
    cnt, ex = {}, {}
    for n in names:
        g = next((g for g, rx in NAME_GROUPS if rx.search(n)), "other")
        cnt[g] = cnt.get(g, 0) + 1
        if len(ex.setdefault(g, [])) < 5:
            ex[g].append(n)
    return cnt, ex


def name_verdict(cnt):
    """DESIGNED-NAMED: every negative-edge instance name matches a designed pattern; MIXED: some do; UNNAMED: none; - : none"""
    n = sum(cnt.values())
    if n == 0:
        return "-"
    other = cnt.get("other", 0)
    return "DESIGNED-NAMED" if other == 0 else ("UNNAMED" if other == n else "MIXED")


def parse_names(text):
    """Tcl output -> {key: [negative-edge flop instance names]}"""
    out = {}
    for ln in text.splitlines():
        f = ln.split("\t")
        if f[0] == "ODBNEG" and len(f) >= 3:
            out.setdefault(f[1], []).append(f[2])
    return out


def parse_scan(text):
    """Tcl output -> ({key: {master base name: count}}, {key: message})"""
    counts, errs = {}, {}
    for ln in text.splitlines():
        f = ln.split("\t")
        if f[0] == "ODBSCAN" and len(f) == 4 and f[3].isdigit():
            counts.setdefault(f[1], {})[BASE.sub("", f[2])] = counts.get(f[1], {}).get(BASE.sub("", f[2]), 0) + int(f[3])
        elif f[0] == "ODBERR" and len(f) >= 3:
            errs[f[1]] = f[2][:200]
    return counts, errs


def classes(masters):
    """{master base: n} -> dict(pos, neg, latch, icg, other, neg_types)"""
    c = dict(pos=0, neg=0, latch=0, icg=0, other=0, neg_types={})
    for m, n in masters.items():
        if m.startswith("ICG"):
            c["icg"] += n
        elif m.startswith(("DFF", "SDF", "DHL", "DLL")):
            k = fs.classify_cell(m)
            c[k] += n
            if k == "neg":
                c["neg_types"][m] = n
    return c


def rtl_for_unit(repo, unit):
    """RTL text usage of the kit RTL under repo whose directory is <unit> or <unit>__*: (files, falling-edge terms, latch uses)
    or None.  The repo kit is the plan's RTL, which may differ from the counted build: the note says so."""
    pats = [f"**/kits/{unit}/rtl", f"**/kits/{unit}__*/rtl", f"**/{unit}/rtl"]
    dirs = []
    for p in pats:
        dirs += glob.glob(os.path.join(repo, p), recursive=True)
    files = sorted({f for d in dirs for f in glob.glob(os.path.join(d, "*.sv")) + glob.glob(os.path.join(d, "*.v"))})
    if not files:
        return None
    neg = lat = 0
    for f in files:
        n, l = fs.rtl_usage(open(f, errors="replace").read())
        neg, lat = neg + n, lat + l
    return files, neg, lat


def verdict(c, rtl):
    if c["neg"] == 0:
        return "OK", "no negative-edge flop in the db"
    if rtl is None:
        return "RTL-UNKNOWN", f"{c['neg']} negative-edge flops ({c['neg_types']}); no RTL found"
    if rtl[1] > 0:
        return "OK", f"{c['neg']} negative-edge flops; repo RTL has {rtl[1]} falling-edge clock term(s)"
    return "SUSPICIOUS", f"{c['neg']} negative-edge flops and no falling-edge clock in the repo RTL ({len(rtl[0])} files)"


COLS = ["family", "unit", "key", "db_sha12", "sha_check", "pos", "neg", "latch", "icg", "other", "rtl_negedge", "rtl_latch",
        "verdict", "name_groups", "name_verdict", "name_examples", "note", "path"]


def report(units_txt, scan_txt, repo=None):
    counts, errs = parse_scan(scan_txt)
    negnames = parse_names(scan_txt)
    rows = []
    for ln in units_txt.splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        key, unit, fam, sha12, shachk, path = (ln.split("\t") + [""] * 6)[:6]
        r = dict(family=fam, unit=unit, key=key, db_sha12=sha12, sha_check=shachk, path=path, pos="-", neg="-", latch="-",
                 icg="-", other="-", rtl_negedge="-", rtl_latch="-", name_groups="-", name_verdict="-", name_examples="-")
        if shachk != "match":
            r.update(verdict="SHA-MISMATCH" if shachk == "MISMATCH" else "UNREADABLE",
                     note="db not scanned: " + ("sha differs from the counted sha" if shachk == "MISMATCH" else shachk))
        elif key in errs or key not in counts:
            r.update(verdict="UNREADABLE", note="openroad: " + errs.get(key, "no output for this db"))
        else:
            c = classes(counts[key])
            rtl = rtl_for_unit(repo, unit) if repo else None
            if rtl:
                r["rtl_negedge"], r["rtl_latch"] = rtl[1], rtl[2]
            r.update({k: c[k] for k in ("pos", "neg", "latch", "icg", "other")})
            r["verdict"], r["note"] = verdict(c, rtl)
            if negnames.get(key):
                g, ex = group_names(negnames[key])
                r["name_groups"] = ",".join(f"{k}={v}" for k, v in sorted(g.items()))
                r["name_verdict"] = name_verdict(g)
                r["name_examples"] = "; ".join(f"{k}: " + " | ".join(v) for k, v in sorted(ex.items()))
        rows.append(r)
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("tcl")
    p = sub.add_parser("report")
    p.add_argument("--units", required=True)
    p.add_argument("--scan", required=True)
    p.add_argument("--repo")
    a = ap.parse_args(argv)
    if a.cmd == "tcl":
        sys.stdout.write(TCL)
        return 0
    rows = report(open(a.units).read(), open(a.scan).read(), a.repo)
    print("\t".join(COLS))
    for r in rows:
        print("\t".join(str(r.get(c, "-")) for c in COLS))
    return 1 if any(r["verdict"] == "SUSPICIOUS" for r in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
