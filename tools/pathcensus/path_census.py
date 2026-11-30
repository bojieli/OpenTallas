#!/usr/bin/env python3
"""path_census.py (PATHCENSUS 11-29): failing TT setup paths of one kit at its furthest stage, read-only.

    path_census.py --kit KIT --out OUTDIR [--stage auto|signoff|grt|cts|place] [--paths 1500] [--image IMG]

Session = the kit's own: signoff -> KIT/signoff/tt/session.tcl (6_final + SPEF, golden SDC), cut before its dumps;
earlier stages -> KIT/postcts_gate.tcl (exact libraries, constraint.sdc, vclk bound, kit RC), cut before its measure.
place = same with ideal clocks (pre-CTS estimate).  The kit is mounted read-only; every output goes to OUTDIR.
Writes OUTDIR/paths.tsv (see path_census.tcl), OUTDIR/meta.json, OUTDIR/sta.log.  path_classify.py reads OUTDIR.
"""
import argparse, glob, json, os, re, shlex, subprocess, sys
from pathlib import Path

OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
STAGES = (("grt", "5_1_grt.odb"), ("cts", "4_cts.odb"), ("grt_prerepair", "5_1_grt.prerepair.odb"), ("place", "3_place.odb"))


def find_base(kit):
    b = sorted(glob.glob(f"{kit}/run/results/asap7/*/base"))
    return Path(b[0]) if b else None


def images(kit, forced):
    out = [forced] if forced else []
    for f in ("orfs_image.json", "orfs_image"):
        p = Path(kit) / f
        if p.is_file():
            out += re.findall(r"[\w./-]*orfs[\w./-]*:[\w.-]+", p.read_text(errors="replace"))
    out += ["openroad/orfs:asap7lock", "opentallas/orfs:asap7lock-grtoff", "openroad/orfs:asap7lock-ot5"]
    return list(dict.fromkeys(out))


def cut(text, marker):
    i = text.find(marker)
    if i < 0:
        sys.exit(f"path_census: marker {marker!r} not in session")
    return text[:text.rfind("\n", 0, i) + 1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kit", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--stage", default="auto")
    ap.add_argument("--paths", type=int, default=1500)
    ap.add_argument("--image", default="")
    a = ap.parse_args()
    kit, out = Path(a.kit).resolve(), Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    base = find_base(kit)
    so = kit / "signoff" / "signoff.json"
    stage, mounts, env = a.stage, [], {}
    if stage in ("auto", "signoff") and so.is_file() and (kit / "signoff/tt/session.tcl").is_file():
        stage = "signoff"
        inp = json.loads(so.read_text())["inputs"]
        sbase = Path(inp["base"])
        odb = sbase / "6_final.odb"
        skit = Path(inp.get("kit") or kit)
        if not odb.is_file():
            # a re-signed copy (eco kit) keeps its own routed result while signoff.json still names the source run
            if base is None or not (base / "6_final.odb").is_file() or not (base / "6_final.spef").is_file():
                sys.exit(f"path_census: signoff odb missing {odb}")
            sbase, odb, skit = base, base / "6_final.odb", kit
        elif not skit.is_dir():
            skit = kit
        tcl = cut((kit / "signoff/tt/session.tcl").read_text(), "proc so_ep_ps")
        mounts = [(sbase, "/base"), (kit / "signoff/tt/sdcdir", "/sdc"), (skit, "/work")]
        if (skit / "nomcap").is_dir():
            mounts.append((skit / "nomcap", "/nomcap"))
            env["OT_NOMCAP_DIR"] = "/nomcap"
    else:
        if base is None:
            sys.exit(f"path_census: no results base under {kit}")
        pick = [(s, base / f) for s, f in STAGES if (base / f).is_file() and (stage == "auto" or stage == s)]
        if not pick:
            sys.exit(f"path_census: no stage db for {stage} in {base}")
        stage, odb = pick[0]
        gate = (kit / "postcts_gate.tcl").read_text()
        tcl = cut(gate, "# pin-register set + measure")
        tcl = tcl.replace("/work/postcts_gate_${ot_pg_c}", "/out/postcts_gate_${ot_pg_c}")
        tcl = tcl.replace("/work/postcts_partition_binding", "/out/postcts_partition_binding")
        tcl = tcl.replace("/work/postcts_frozen_clock", "/out/postcts_frozen_clock")
        if stage == "place":
            tcl += "unset_propagated_clock [all_clocks]\nforeach c [all_clocks] { if {![llength [get_property $c sources]]} { set_clock_latency -source 0 $c } }\n"
        mounts = [(kit, "/work")]
        env.update(OT_CORNER="TT", ODB="/work/" + str(odb.relative_to(kit)))
        if stage.startswith("grt"):
            env["OT_POSTCTS_GRT"] = "1"
        if (kit / "nomcap").is_dir():
            env["OT_NOMCAP_DIR"] = "/work/nomcap"
    tcl += f"\nsource /pc/path_census.tcl\npc_census /out/paths.tsv {a.paths}\nexit\n"
    (out / "session.tcl").write_text(tcl)
    meta = dict(kit=str(kit), stage=stage, odb=str(odb), odb_mtime=int(odb.stat().st_mtime))
    me = Path(__file__).resolve().parent
    rc = 1
    for img in images(kit, a.image):
        if subprocess.run(["docker", "image", "inspect", img], capture_output=True).returncode:
            continue
        cmd = ["docker", "run", "--rm", "--label", "org.opentallas.stage=pathcensus"]
        for src, dst in mounts:
            cmd += ["-v", f"{src}:{dst}:ro"]
        cmd += ["-v", f"{out}:/out", "-v", f"{me}:/pc:ro"]
        for k, v in env.items():
            cmd += ["-e", f"{k}={v}"]
        cmd += [img, OPENROAD, "-no_init", "-exit", "/out/session.tcl"]
        with open(out / "sta.log", "w") as log:
            rc = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT).returncode
        meta.update(image=img, rc=rc, cmd=" ".join(map(shlex.quote, cmd)))
        if rc == 0 and (out / "paths.tsv").is_file():
            break
    (out / "meta.json").write_text(json.dumps(meta, indent=1) + "\n")
    ok = (out / "paths.tsv").is_file() and rc == 0
    print(f"PATH_CENSUS {'OK' if ok else 'FAIL'} stage={stage} out={out}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
