"""Project row3 score timing using a prior measured padding bind and the row3 wrapper cuts."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


def read(path):
    return json.loads(path.read_text())


def save(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n")


def digest(path):
    return hashlib.file_digest(path.open("rb"), "sha256").hexdigest()


def project(row3, padded, tools, output):
    original = row3 / "gate" / "bind"
    baseline = read(original / "bind_svc_arrival.json")
    if (baseline["misaligned_nodes"], baseline["torn_words"]) != (13, 3):
        raise ValueError("This projection requires the row3 bind with 13 misaligned nodes and 3 torn words.")
    lat = read(padded)
    if lat["hypothetical"] or lat["torn"]:
        raise ValueError("A measured, untorn padding bind is required.")
    for sid, source in baseline["slices"].items():
        sl = lat["slices"][str(int(sid))]
        for way in ("in", "out"):
            if sl["seam_" + way] != source["seam_" + way]:
                raise ValueError(f"Seam depth changed on {sid}/{way}")
            sl["cut_" + way] = source["cut_d"]
            sl["A_" + way] = sl["seam_" + way] + sl["cut_" + way]
    lat["hypothetical"] = True
    lat["derivation"] = "Projection from row3 cuts and the measured padded G2g lanes"
    output.mkdir(parents=True, exist_ok=False)
    headers = output / "headers"
    latency = output / "candidate-lat.json"
    save(latency, lat)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    for script, args in (
        ("svc_rs_embed.py", ["--heads", "8"]),
        ("svc_rs_embed.py", []),
        ("svc_rs_tree.py", ["--allq"]),
    ):
        subprocess.run([sys.executable, str(tools / "s81_dv/svc_rs" / script),
                        "--lat", str(latency), "--out", str(headers), *args], env=env, check=True)
    db = read(original / "bus_groups.json")
    pads = {"rsv__svc_0__svc_1": 6, "attn__svc_14__svc_15": 5, "hbm__svc_9__svc_8": 3}
    edits = []
    for group in db["landing"]:
        for m in group["members"]:
            if m["lane"] in pads:
                before = pads[m["lane"]]
                if m["landed_stages"] != before:
                    raise ValueError(f"Lane stages changed: {m}")
                m["landed_stages"] = before + 2
                edits.append({"lane": m["lane"], "before": before, "after": before + 2,
                              "sink": group["sink"], "bits": m["sink_bits"]})
    if len(edits) != 7 or {e["lane"] for e in edits} != pads.keys():
        raise ValueError(f"Unexpected pad coverage: {edits}")
    projection = output / "projection"
    projection.mkdir()
    save(projection / "bus_groups.json", db)
    script = (original / "asbuilt.ys").read_text()
    (projection / "asbuilt.ys").write_text(f"-I{headers.resolve()} " + script)
    report = output / "projected.json"
    run = subprocess.run([sys.executable, "-I", str(tools / "die_plan/svc_arrival_check.py"),
                           str(projection), "--tree", str(row3 / "tree_mat"), "--json", str(report)], env=env)
    result = read(report)
    if run.returncode != 2 or result["misaligned_nodes"] or result["torn_words"] or not result["undetermined"]:
        raise ValueError(f"Projection failed, see {report}")
    return {"input_hashes": {str(p): digest(p) for p in (padded, original / "bind_svc_arrival.json",
                    original / "bus_groups.json", original / "asbuilt.ys")}, "edits": edits,
            "misaligned_nodes": result["misaligned_nodes"], "torn_words": result["torn_words"],
            "root": result["undetermined"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("row3", "padded", "tools", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    save(args.output / "projection-summary.json", project(args.row3, args.padded, args.tools, args.output))
