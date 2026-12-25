#!/usr/bin/env python3
"""m4_tip_repair: post-route step of a hard-core kit for the deck's M4 line-end rules (S81-NNCORE 12-03).

The OpenROAD ASAP7 detailed router does not enforce M4.S.3 / S.4 / S.5 (tip-to-tip and 44 nm parallel run on adjacent tracks): a
route-DRC-clean core carries them in the KLayout deck (NNfd: 168 markers, wire tips against wire tips and against off-grid PDN V4 pads).
This step adds M4 patch stubs on the owning routed nets, chosen with the deck's own M4 section (m4_tip_eval.py), in the routed DB; then
fill / finish / abstract / sign-off are re-run and the flat deck on the new core GDS is the blocking verdict.  Netlist unchanged
(6_final.v compared); no instance moves.

  python3 -I m4_tip_repair.py --src KIT --work DIR --master TOP [--image IMG] [--threads 16] [--mem 16]
      -> DIR/kit (repaired, re-signed private copy), DIR/gds/TOP.gds, DIR/result.json; exit 0 iff SIGNED, netlist equal, 0 M4 markers
KIT is never modified."""
import argparse, collections, hashlib, json, os, re, shutil, subprocess, sys
from pathlib import Path
from xml.etree import ElementTree

T = Path(__file__).resolve().parent
sys.path.insert(0, str(T))
OR = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"


from post_edit_drc import drc_markers


def counts(lyrdb):
    r = ElementTree.parse(lyrdb).getroot()
    return dict(collections.Counter(i.findtext("category", "").strip("'") for i in r.find("items").findall("item")))


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def ban_box(marker):
    """-> (x0, y0, x1, y1 nm, [net names]) of one marker line"""
    v = [int(round(float(x) * 1000)) for x in re.findall(r"\(\s*(-?[\d.]+), (-?[\d.]+)\s*\)", marker) for x in x]
    return v[0], v[1], v[2], v[3], re.findall(r"net:(\S+)", marker)


def blames(box, edit):
    """is this stub next to (within 100 nm of) a marker box of one of its net's markers?"""
    r, n = edit["rect"], edit["net"].replace("\\", "")
    return any(n == m.replace("\\", "") for m in box[4]) and r[0] <= box[2] + 100 and r[2] >= box[0] - 100 and r[1] <= box[3] + 100 and r[3] >= box[1] - 100


def netlist_body(p):
    """Verilog netlist without comment lines (the writer's header only)."""
    return [x for x in Path(p).read_text().splitlines() if not x.startswith("//")]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--master", required=True)
    ap.add_argument("--image", default="openroad/orfs:asap7lock")
    ap.add_argument("--threads", default="16")
    ap.add_argument("--mem", default="16")
    a = ap.parse_args(argv)
    import eco_loop as EL
    import merged_gds_drc as M
    SRC, W = Path(a.src).resolve(), Path(a.work).resolve()
    W.mkdir(parents=True, exist_ok=True)
    K = W / "kit"
    if K.exists():
        raise SystemExit("m4_tip_repair: %s exists" % K)
    shutil.copytree(SRC, K, symlinks=True, ignore=shutil.ignore_patterns("signoff", "merged_gds_drc"))
    B = next((K / "run" / "results" / "asap7").glob("*/base"))
    SB = SRC / "run" / "results" / "asap7" / B.parent.name / "base"
    U = "%d:%d" % (os.getuid(), os.getgid())

    def sh(cmd, log, **kw):
        with open(W / log, "w") as f:
            rc = subprocess.call([str(c) for c in cmd], stdout=f, stderr=subprocess.STDOUT, **kw)
        print(log, "rc", rc, flush=True)
        if rc:
            raise SystemExit(rc)

    def dock(args, log, mounts):
        c = ["docker", "run", "--rm", "--network", "none", "--memory", a.mem + "g", "--user", U]
        for h, g in mounts:
            c += ["-v", "%s:%s" % (h, g)]
        sh(c + [a.image] + args, log)

    def core_gds(db, d):
        d.mkdir(exist_ok=True)
        sh([sys.executable, "-I", T / "merged_gds_drc.py", "core-gds", "--db", db, "--master", a.master, "--out", d / (a.master + ".gds"),
            "--view-lef", SB / (a.master + ".lef"), "--mem-gb", "8"], d.name + ".log")
        return d / (a.master + ".gds")

    deck = W / "deck"
    deck.mkdir(exist_ok=True)
    cut = ("awk '%s' %s > /w/beol.lydrc && echo '%s  /w/beol.lydrc' | sha256sum -c -" % (M.BEOL_AWK.replace("'", "'\\''"), M.DECK, M.PINNED_BEOL_DECK_SHA256))
    dock(["bash", "-c", cut], "deck.log", [(deck, "/w")])

    def flat_drc(gds, d):
        shutil.copy2(T / "m4_flat.rb", d / "flat.rb")
        dock(["klayout", "-b", "-r", "/w/flat.rb", "-rd", "in_gds=/w/" + gds.name, "-rd", "top=" + a.master, "-rd", "out_gds=/w/flat.gds"], d.name + ".flat.log", [(d, "/w")])
        dock(["klayout", "-b", "-r", "/k/beol.lydrc", "-rd", "in_gds=/w/flat.gds", "-rd", "report_file=/w/flat.lyrdb"], d.name + ".drc.log", [(d, "/w"), (deck, "/k")])
        return counts(d / "flat.lyrdb")

    before_gds = core_gds(SB / "6_final.odb", W / "before")
    before = flat_drc(before_gds, W / "before")
    ev = W / "eval"
    ev.mkdir(exist_ok=True)
    seed = ev / "5_2_route.in.odb"
    shutil.copy2(B / "5_2_route.odb", seed)
    mt = [(ev, "/w"), (T, "/t"), (deck, "/k"), (W / "before", "/g")]
    tool = [(ev, "/w"), (T, "/t")]

    def openroad(args, log, env):
        c = ["docker", "run", "--rm", "--network", "none", "--memory", a.mem + "g", "--user", U]
        for h, g in tool:
            c += ["-v", "%s:%s" % (h, g)]
        for k, v in env.items():
            c += ["-e", "%s=%s" % (k, v)]
        sh(c + [a.image, OR, "-threads", a.threads] + args, log)

    def router_drc(odb, tag):
        (ev / (tag + ".tcl")).write_text("read_db /w/%s\ndrt::check_drc -output_file /w/%s.drc.rpt\n" % (odb, tag))
        openroad(["-no_init", "-exit", "/w/%s.tcl" % tag], tag + ".drc.log", {})
        return drc_markers((ev / (tag + ".drc.rpt")).read_text())

    base_drc = router_drc(seed.name, "seed")
    openroad(["-python", "-no_init", "-exit", "/t/m4_tip_dump.py"], "dump.log", dict(ODB="/w/" + seed.name, OUT="/w/m4.json"))
    ban = []
    for attempt in range(10):
        (ev / "ban.json").write_text(json.dumps(ban))
        dock(["klayout", "-b", "-r", "/t/m4_tip_eval.py", "-rd", "gds=/g/%s.gds" % a.master, "-rd", "shapes=/w/m4.json", "-rd", "deck=/k/beol.lydrc",
              "-rd", "work=/w"], "eval%d.log" % attempt, mt)
        e = json.loads((ev / "edits.json").read_text())
        if e["remaining"] or not e["edits"]:
            raise SystemExit("m4_tip_repair: eval left %d M4 markers (%d edits)" % (len(e["remaining"]), len(e["edits"])))
        (ev / "edits.txt").write_text("".join("{%s} %d %d %d %d\n" % ((x["net"],) + tuple(x["rect"])) for x in e["edits"]))
        openroad(["-no_init", "-exit", "/t/m4_tip_apply.tcl"], "apply%d.log" % attempt,
                 dict(TOOL="/t", ODB="/w/" + seed.name, EDITS="/w/edits.txt", OUT="/w/5_2_route.odb"))
        assert "M4_TIP_APPLIED %d " % len(e["edits"]) in (W / ("apply%d.log" % attempt)).read_text()
        added = router_drc("5_2_route.odb", "new%d" % attempt) - base_drc
        print("ROUTER_DRC attempt", attempt, "base", sum(base_drc.values()), "added", sum(added.values()), flush=True)
        if not added:
            break
        new = [[x["net"], x["rect"]] for x in e["edits"] if any(blames(ban_box(m), x) for m in added)]
        if not new:
            raise SystemExit("m4_tip_repair: added router DRC markers not attributable to a stub: %s" % list(added)[:3])
        ban += new
    else:
        raise SystemExit("m4_tip_repair: stubs still add router DRC markers")
    try:                                  # the router's own database stays beside the repaired one: the sign-off compares them
        import route_bind as RB
        kept = RB.keep_routed(B, B, K)
    except Exception as exc:  # noqa: BLE001 - never stops the repair
        kept, _ = None, print("m4_tip_repair: %s: %s" % (type(exc).__name__, exc))
    if kept is None:
        print("m4_tip_repair WARN: no anchored router checkpoint kept beside %s: the sign-off cannot compare with it" % B)
    os.environ.setdefault("OT_ROUTE_BIND_BUDGET_S", "10800")
    (B / "5_2_route.odb").unlink()
    shutil.copy2(ev / "5_2_route.odb", B / "5_2_route.odb")
    sh(["docker", "run", "--rm", "--memory", a.mem + "g", "-v", "%s:/work" % K, "-w", "/OpenROAD-flow-scripts/flow", a.image, "bash", "-lc",
        "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=8 "
        "PWR_NETS_VOLTAGES= GND_NETS_VOLTAGES= do-5_3_fillcell do-5_route do-5_route.sdc do-finish; rc=$?; chown -R %s /work; exit $rc" % U], "finish.log")
    so = EL.stage_so(K, W, T)
    sh(["bash", "-c", EL.ABSTRACT_SH, "eco_abstract", K, "8", a.mem, a.image, EL.docker(), "1" if EL.hold_mm(SRC) else "0"], "abstract.log")
    sh([sys.executable, "-I", K / "signoff.py", "run", "--run-dir", K / "run", "--kit", K, "--out", K / "signoff", "--image", a.image, "--corners", "tt,ff"],
       "signoff.log", env=dict(os.environ, SIGNOFF_DOCKER="docker"))
    after = flat_drc(core_gds(B / "6_final.odb", W / "gds"), W / "gds")
    s = json.loads((K / "signoff" / "signoff.json").read_text())
    same = netlist_body(SB / "6_final.v") == netlist_body(B / "6_final.v")
    res = dict(schema="opentallas.m4_tip_repair.v1", master=a.master, src=str(SRC), src_odb_sha256=sha(SB / "6_final.odb"), odb_sha256=sha(B / "6_final.odb"),
               stubs=len(e["edits"]), router_check_drc_seed=sum(base_drc.values()), router_check_drc_added=0, flat_deck_before=before, flat_deck_after=after, netlist_equal=same, signoff=s.get("verdict"), reasons=s.get("reasons"))
    (W / "result.json").write_text(json.dumps(res, indent=1))
    print("M4_TIP_REPAIR", json.dumps(res), flush=True)
    ok = same and str(s.get("verdict", "")).startswith("SIGNED") and not any(k.startswith("M4.") for k in after)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
