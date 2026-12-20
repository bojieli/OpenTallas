"""Preview an append-only Stage 1 counted exception for one full M11 arm.

Review only. No write mode. Appending the counted row would retire future
arm admission (ot_m12_hold reads the last row). It would grant the tally
an exception for one database and would not clear any DRC or timing mark.
"""
import argparse
import csv
import difflib
import hashlib
import json
from pathlib import Path
import re
import sys

import m11_exception as m


def require(ok, message):
    if not ok:
        raise ValueError(message)


def verify_resume(fs, kit, log):
    resume = kit + "/resume.json"
    raw = fs.read(resume) or b"{}"
    row = json.loads(raw)
    steps = row.get("reused_steps")
    require(row.get("schema") == "opentallas.kw_stage_resume.v1" and
            row.get("start") == "grt" and isinstance(steps, list) and "cts" in steps,
            "M9 must resume at GRT with CTS reused")
    layers = [line for line in (fs.read(log) or b"").decode().splitlines()
              if line.startswith("[INFO GRT-0021]")]
    require(layers and layers[-1].rstrip() == "[INFO GRT-0021] Max routing layer: M9", "last M9 comparator GRT-0021 must say M9")
    t, end = fs.mtime(resume), fs.mtime(log)
    require(t and end and t <= end, "resume missing or newer than log")
    base = str(Path(m.placed_db(kit)).parent)
    paths = fs.glob("[1-4]*", base)
    require(m.placed_db(kit) in paths, "missing M9 CTS database")
    for p in paths:
        ts = fs.mtime(p)
        require(ts and ts <= t, "stage 1-4 output missing or newer than resume: " + p)
    return hashlib.sha256(raw).hexdigest()


def preview(ledger, tally, args, fs):
    require(ledger.endswith("\n") and "\r" not in ledger, "expected LF-terminated ledger")
    rows = [line.split("\t") for line in ledger.splitlines()
            if line.split("\t")[0].strip() == args.unit]
    require(len(rows) == 1 and len(rows[0]) == 7, "need exactly one original row")
    old = rows[0]
    require(old[1] == "M11" and old[4] == "arm (not counted)" and old[6] == "-",
            "need unpromoted full M11 arm")
    require(old[5] in ("S81", "HEAD", "KV", "QC") and old[3] not in ("", "-"),
            "missing die or owner")
    bind = m.HOLD.parse_bind(old[2])
    require(bind and "expires" not in bind and bind["kit"] == args.kit and
            Path(args.kit).name == args.unit, "wrong or expired kit binding")

    matches = [r for r in csv.DictReader((s for s in tally.splitlines() if not s.startswith("#")),
                                        delimiter="\t")
               if r["unit"] == args.unit and r["die"] == old[5]]
    require(len(matches) == 1 and matches[0]["stage1"] == "yes", "need one counted Stage 1 row")
    r = matches[0]
    db = r["odb_sha256"]
    require(re.fullmatch("[a-f0-9]{64}", db), "need full database digest")
    raw = fs.read(args.kit + "/stage1/signoff.json")
    require(raw and hashlib.sha256(raw).hexdigest() == r["record"], "wrong Stage 1 record")
    rec = json.loads(raw)
    odb = str(Path(m.placed_db(args.kit)).with_name("6_final.odb"))
    require(rec["stage"] == 1 and rec["name"] == "dp_" + args.unit and
            rec["max_layer_used"] == "M11" and rec["inputs"]["kit"] == args.kit and
            rec["inputs"]["odb"] == odb and rec["inputs"]["odb_sha256"] == db and
            fs.sha256(odb) == db, "record, kit, layer or final ODB mismatch")

    resume_sha = verify_resume(fs, args.m9_kit, args.m9_fail_cite.rpartition(":")[0])
    replay = argparse.Namespace(**vars(args), owner=old[3], die=old[5], db="-",
                                m9_fail_host=fs.host)
    fresh = m.build_row(replay, fs, fs)
    # A relocated M11 kit may cite the original build host. No other change
    # (including any M9 cite, macro, CTS hash, or iterations) is accepted.
    reason = old[2]
    if args.original_host:
        require(m.HOST_OK.fullmatch(args.original_host) and fs.host, "invalid original host")
        prefix = args.kit + "/run/logs/"
        reason = reason.replace(args.original_host + ":" + prefix, fs.host + ":" + prefix)
    # #419 enriches the same-base text. For legacy arms only, reconstruct
    # that exact enrichment with the old common digest and our resume hash.
    if fresh[2] != reason:
        reason = re.sub(
            r"same base 4_cts[.]odb sha256 ([a-f0-9]{64}); same congestion iterations ([0-9]+)\)",
            lambda hit: (f"same base 4_cts.odb sha256 {hit[1]}; M9 4_cts.odb sha256 {hit[1]}; "
                         f"same congestion iterations {hit[2]}; GRT reusing CTS, resume.json sha256 {resume_sha})"),
            reason, count=1)
    require(fresh == old[:2] + [reason] + old[3:], "freshly measured arm differs from ledger")
    new = old.copy()
    new[4], new[6] = "counted at stage 1 (cited db)", db[:12]
    before = ledger.splitlines(keepends=True)
    return "".join(difflib.unified_diff(before, before + ["\t".join(new) + "\n"],
                                       "a/M10-M11-EXCEPTIONS.tsv", "b/M10-M11-EXCEPTIONS.tsv", n=0))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ("ledger", "tally", "unit", "kit", "m9-kit", "m9-fail-cite", "coord-ref", "host"):
        p.add_argument("--" + key, required=True)
    p.add_argument("--original-host", help="old M11 host if the kit moved")
    a = p.parse_args()
    try:
        ledger = Path(a.ledger).read_bytes()
        patch = preview(ledger.decode(), Path(a.tally).read_text(), a, m.Fs(a.host))
    except (OSError, ValueError, KeyError, TypeError, AttributeError, m.Refused) as e:
        p.error(str(e))
    print("PREVIEW ONLY, retires arm admission. Ledger SHA256", hashlib.sha256(ledger).hexdigest(),
          file=sys.stderr)
    print(patch, end="")


if __name__ == "__main__":
    main()
