"""Summarize a fresh OpenROAD report beside the source-bound router count."""
import csv
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path


def summarize(root):
    primary = root / "primary-records"
    rows = list(csv.reader((root / "ledger.tsv").read_text().splitlines(), delimiter="\t"))
    result = []
    for number, prefix in [(20, "row20"), (25, "front3")]:
        odb, signoff_sha, _, die, design = rows[number - 1][:5]
        record = primary / "MERGED-DRC" / "rec" / f"{die}__{design}__{odb[:8]}" / "signoff.json"
        assert hashlib.sha256(record.read_bytes()).hexdigest() == signoff_sha
        signoff = json.loads(record.read_bytes())
        assert signoff["route"]["drc_source"] == "5_2_route.json"
        router = signoff["route"]["drc"]
        raw = primary / f"{prefix}-5_2_route.json"
        if raw.exists():
            assert json.loads(raw.read_bytes())["detailedroute__route__drc_errors"] == router
        text = gzip.decompress((primary / f"{prefix}-fresh.rpt.gz").read_bytes())
        types = Counter(line.removeprefix("violation type: ") for line in text.decode().splitlines()
                        if line.startswith("violation type: "))
        result.append(dict(row=number, design=design, odb_sha256=odb, signoff_sha256=signoff_sha,
                           period_ps=signoff["die_period_ps"], archived_tt_setup_ps=signoff["corners"]["tt"]["sdc_wns_max"],
                           archived_ff_hold_ps=signoff["corners"]["ff"]["sdc_wns_min"],
                           internal_ff_hold_ps=signoff["internal_hold"]["wns_ps"],
                           archived_ff_gate=signoff["checks"]["hold_ff"]["verdict"],
                           router_drc=router, router_source=signoff["inputs"]["metrics"]["5_2_route.json"],
                           router_metrics_sha256=hashlib.sha256(raw.read_bytes()).hexdigest() if raw.exists() else None,
                           fresh_diagnostic=sum(types.values()), fresh_types=types,
                           fresh_report_sha256=hashlib.sha256(text).hexdigest()))
    return result


if __name__ == "__main__":
    print(json.dumps(summarize(Path(__file__).resolve().parent), indent=2))
