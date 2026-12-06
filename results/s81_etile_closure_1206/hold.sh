#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
kit=$root/etile_seed
base=$kit/run/results/asap7/dp_ot_s81_etile__t1/base
support=$root/hold_inputs
mkdir -p "$support"
python3 - "$root" "$support" <<'PY'
import csv, pathlib, re, shutil, sys
root,support=map(pathlib.Path,sys.argv[1:])
seed=root/"etile_seed"
for c in ("tt","ff"):
    source=seed/"signoff"/c
    dest=support/c
    shutil.copytree(source,dest)
    script=(dest/"cmd.sh").read_text()
    script=re.sub(r"/srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/etile/gen/ot_s81_etile__t1",str(seed),script)
    script=script.replace(str(source),str(dest))
    script=script.replace("docker run --rm",f"docker run --rm --user {__import__('os').getuid()}:{__import__('os').getgid()}")
    (dest/"cmd.sh").write_text(script)
    measured=root/f"seed_paths_{c}"/"targeted.tsv"
    with measured.open() as f:
        actual={r["endpoint"]:float(r["slack_ps"]) for r in csv.DictReader(f,delimiter="\t")}
    assert len(actual)==30
    table=dest/f"ep_{c}.tsv"
    if c=="tt":
        with table.open() as f:
            old={r["endpoint"]:float(r["tt_setup_slack_ps"]) for r in csv.DictReader(f,delimiter="\t")}
        old.update(actual)
        table.write_text("endpoint\ttt_setup_slack_ps\n"+"".join(f"{key}\t{val:.6f}\n" for key,val in old.items()))
    else:
        with table.open() as f:
            old=list(csv.DictReader(f,delimiter="\t"))
        assert all(abs(float(r["ff_hold_slack_ps"])-actual[r["endpoint"]])<0.006 for r in old)
        for r in old: r["ff_hold_slack_ps"]=f"{actual[r['endpoint']]:.6f}"
        with table.open("w") as f:
            writer=csv.DictWriter(f,fieldnames=list(old[0]),delimiter="\t",lineterminator="\n")
            writer.writeheader()
            writer.writerows(old)
        sess=dest/"session.tcl"
        text=sess.read_text()
        # These 30 rows have been independently identified as flattened std-cell D/RESETN pins.
        tool=(root/"source/tools/die_plan/hold_eco_internal_run.py").read_text()
        old_key=re.search(r"^OLD_EK = '(.*)'$",tool,re.M)[1]
        assert all(r["end_kind"] == "reg" and r["endpoint"].rsplit("/",1)[1] in ("D","RESETN") for r in old)
        if old_key in text: sess.write_text(text.replace(old_key,'set ek "reg"'))
PY
sha256sum "$base"/6_final.{odb,sdc,spef} "$support"/{ff/ep_ff,tt/ep_tt}.tsv > "$support/inputs.sha256"
OT_AUTO_EXPORT=0 python3 -I source/tools/die_plan/hold_eco_internal_run.py \
 --base "$base" --kit "$kit" --name ot_s81_etile__t1 --out "$root/hold_eco" \
 --first-signoff "$support" --threads 12 --sign-image openroad/orfs:asap7lock \
 --max-worst-ps 30 --slot-radius-um 12
