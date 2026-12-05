"""Recover the NL kit's two timing masters and regenerate its golden SDC.

Run from the lane checkout. Supply the exported signoff JSON
and an empty scratch output directory. All git reads use immutable commits.
"""
import argparse
import hashlib
import importlib
import json
from pathlib import Path
import subprocess
import sys
import tarfile

VIEW_REV = "be5c065c5ce42ffb1569abfd0055332745356049"
PROVENANCE = "physical/die_plan/qwen_compute/qcviews_1111/views/qfd_tile_nl_a0c/provenance.json"
EXPORT_REV = "b969848c4623e6ea9b91e75d59e761f1ca7c0b30"
GENERATOR = "physical/die_plan/qwen_compute/cores/legacy/gen_core_kit_qc.py"

def git_bytes(rev, path):
    return subprocess.check_output(["git", "show", f"{rev}:{path}"])

def recover(signoff, out):
    record_bytes = signoff.read_bytes()
    provenance = json.loads(git_bytes(EXPORT_REV, PROVENANCE))
    if hashlib.sha256(record_bytes).hexdigest() != provenance["export"]["signoff_sha256"]:
        raise ValueError("Signoff receipt differs from the NL export")
    record = json.loads(record_bytes)
    kit = provenance["kit"]
    out.mkdir(parents=True)
    hashes = {}
    for corner in ("tt", "ff"):
        for endpoint in record["corners"][corner]["clock_endpoint_coverage"]["models"]:
            master = endpoint["master"]
            name = f"{master}_{corner}.lib"
            data = git_bytes(VIEW_REV, f"results/codex_qc_a0_2340/views/{master}/{name}")
            digest = hashlib.sha256(data).hexdigest()
            if digest != endpoint["liberty_sha256"]:
                raise ValueError(f"Liberty mismatch for {name}")
            (out / name).write_bytes(data)
            hashes[name] = digest
    generator_rev = kit["repo_rev"]
    with subprocess.Popen(["git", "archive", generator_rev, GENERATOR, "tools/die_plan"], stdout=subprocess.PIPE) as proc:
        with tarfile.open(fileobj=proc.stdout, mode="r|") as archive:
            archive.extractall(out / "source", filter="data")
        if proc.wait():
            raise RuntimeError("git archive failed")
    sys.path.insert(0, str(out / "source" / Path(GENERATOR).parent))
    generator = importlib.import_module("gen_core_kit_qc")
    seam = kit["seam_hold"]
    data = generator.sdc(kit["period_ps"], kit["insertion_ps"], kit["insertion_tol_ps"],
                         kit["clocks"], kit["resets"], kit["module"],
                         (seam["sender_ps"], seam["seam_ps"])).encode()
    (out / "constraint.sdc").write_bytes(data)
    hashes["constraint.sdc"] = hashlib.sha256(data).hexdigest()
    return hashes

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("signoff", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    print(json.dumps(recover(args.signoff, args.out.resolve()), indent=2, sort_keys=True))
