#!/usr/bin/env python3
"""Token rate of S81 (DeepSeek-V4.1 ROM) with the rows of the accepted-cost ledger, and with the read of the selected rows
as its own term.

  s81_ledger_rate.py [--read CYCLES] [--exchange CYCLES]      print AR / MTP tok/s
  s81_ledger_rate.py --json                                   the same as one JSON object

The token path (results/arch/token_path_20261009/ds_rom.json, ds_rom_mtp.json) is solved again with two terms on the row fetch
of the eight layers that select:
  read       cycles in which a die reads the selected rows it holds from its own HBM   (node attn.gather, 811 in the path)
  exchange   cycles in which it takes in the rows of the other dies                    (node attn.rows_allgather)
The 30 layers that reuse a selection wait for both when they do not hold the rows yet; they get the selection as soon as it is
known.  All other S81 rows of results/arch/accepted_cost_ledger_1013.json that are not superseded are added as they stand.
The ledger prices the exchange (SVC.ROWS_INGRESS) for AR only; here MTP gets it too, and every further position of an MTP step
pays the added cycles of the slowest stage once more, as in tools/throughput/accepted_cost.py.

Not included: several users on one HBM, the time on the links between the dies of the exchange, a selection that arrives with the
normal stage message instead of ahead of it.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/throughput"))
import accepted_cost as AC  # noqa: E402

PATHS = dict(ar="results/arch/token_path_20261009/ds_rom.json", mtp="results/arch/token_path_20261009/ds_rom_mtp.json")
LEDGER = "results/arch/accepted_cost_ledger_1013.json"
SELECT = (2, 8, 14, 20, 24, 28, 32, 36)     # layers that make a selection
LAYERS = range(2, 40)
READ, EXCHANGE = 811, 3809                  # the path's own read price; the measured row ingress of the ledger
EXCHANGE_GROUP = "SVC.ROWS_INGRESS"


def ledger_rows(led):
    return [r for r in led["rows"] if r["design"] == "s81" and r["status"] != "superseded"]


def other_cycles(led, workload):
    """added cycles of every ledger row except the row exchange, which is a term of its own here"""
    return sum((r.get("per_workload", {}).get(workload) or {}).get("added_cycles") or 0.0
               for r in ledger_rows(led) if not r["group"].startswith(EXCHANGE_GROUP))


def rate(doc, led, workload, read=READ, exchange=EXCHANGE):
    """tok/s with the given read and exchange cycles"""
    if read < 0 or exchange < 0:
        raise ValueError("cycles cannot be negative")
    nodes, edges = doc["nodes"], doc["edges"]
    by = {n["id"]: n for n in nodes}
    pre, delta = ("V." if workload == "mtp" else ""), {}
    for layer in LAYERS:
        gather, allg = f"{pre}L{layer}.attn.gather", f"{pre}L{layer}.attn.rows_allgather"
        if layer in SELECT:
            delta[gather], delta[allg] = read - by[gather]["cycles"], exchange - by[allg]["cycles"]
        elif allg in by:
            delta[allg] = read + exchange - by[allg]["cycles"]
    base, _ = AC.solve(nodes, edges)
    wave = [n["id"] for n in nodes if n.get("op") == "wave.busy"]
    if wave:
        busy = {g["id"]: g["cycles"] for g in doc["groups"] if g.get("kind") in ("stage", "layer", "embed") and g["id"].startswith("V.")}
        worst = max(busy.values())
        for n in nodes:
            if n.get("group") in busy:
                busy[n["group"]] += delta.get(n["id"], 0.0)
        for i in wave:
            delta[i] = max(busy.values()) - worst
    new, _ = AC.solve(nodes, edges, delta)
    tot = doc["totals"]
    return tot["tok_s"] * tot["cycles"] / (tot["cycles"] + new - base + other_cycles(led, workload))


def load(root=ROOT):
    return {w: json.loads((root / p).read_text()) for w, p in PATHS.items()}, json.loads((root / LEDGER).read_text())


def rates(read=READ, exchange=EXCHANGE, root=ROOT):
    docs, led = load(root)
    return {w: round(rate(d, led, w, read, exchange), 1) for w, d in docs.items()}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--read", type=float, default=READ)
    ap.add_argument("--exchange", type=float, default=EXCHANGE)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    r = rates(a.read, a.exchange)
    if a.json:
        print(json.dumps(dict(read_cycles=a.read, exchange_cycles=a.exchange, tok_s=r)))
    else:
        print(f"read {a.read:,.0f} exchange {a.exchange:,.0f} cycles: AR {r['ar']:,.1f} MTP {r['mtp']:,.1f} tok/s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
