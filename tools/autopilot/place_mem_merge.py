#!/usr/bin/env python3
"""FLEET-FIX 12-24 (COORD): merge the measured per-item PLACE memory table (place_mem_by_item_1224.json = 1.4 x measured peak, at least 24 GB)
into a kit_wave.json's global place_mem_gb_by_item.  Dry run by default (prints the change); --write rewrites the file.
Rules: existing patterns keep their place and win (first fnmatch pattern wins); an item already matched by an existing pattern is not added;
a single-run item is added only when it RAISES the memory above what place_mem_gb() gives now (one run never lowers a request) unless
--lower-single; an item whose table value is not above the current value is added only if it LOWERS by at least --min-gain GB and has >= --min-n (3) runs, and a lower is never below half the current value; plan() ignores die-level patterns;
killed runs count as a lower bound (the value already uses max(completed, killed))."""
import argparse, fnmatch, json, math, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as K


def plan(cfg, table, lower_single=False, min_gain=8, min_n=3, max_lower_frac=0.5):
    add, skipped = {}, []
    for item, e in sorted(table["items"].items()):
        if "gb" not in e:
            skipped.append((item, e.get("excluded", "no value")))
            continue
        die = {"KV": "qwen_kvsys", "S81": "s81"}.get(e.get("die"), e.get("die") or "?")
        cur = K.place_mem_gb(cfg, die, item)
        if any(fnmatch.fnmatchcase(item, p) for p in (cfg.get("place_mem_gb_by_item") or {})):
            skipped.append((item, "already matched by an existing global pattern"))
            continue
        new = int(e["gb"])
        if new > cur:
            add[item] = new
        elif cur - new >= min_gain and (e["n"] >= min_n or lower_single) and not e.get("killed_lower_bound"):
            # pass 1 never lowers by more than max_lower_frac of the current value
            add[item] = max(new, math.ceil(cur * (1 - max_lower_frac)))
        else:
            skipped.append((item, f"keeps {cur} (table {new}, n={e['n']})"))
    return add, skipped


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("config")
    ap.add_argument("--table", default=str(Path(__file__).with_name("place_mem_by_item_1224.json")))
    ap.add_argument("--lower-single", action="store_true")
    ap.add_argument("--min-gain", type=int, default=8)
    ap.add_argument("--min-n", type=int, default=3, help="runs needed to lower (review: n=2 held until the join covers more peaks)")
    ap.add_argument("--max-lower-frac", type=float, default=0.5, help="a lower is at most this fraction of the current value")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args(argv)
    cfg = json.load(open(a.config))
    add, skipped = plan(cfg, json.load(open(a.table)), a.lower_single, a.min_gain, a.min_n, a.max_lower_frac)
    raised = {k: v for k, v in add.items() if v > K.place_mem_gb(cfg, "?", k)}
    print(f"{len(add)} items to add ({len(raised)} raise, {len(add) - len(raised)} lower), {len(skipped)} skipped")
    if a.write and add:
        cfg.setdefault("place_mem_gb_by_item", {}).update(add)
        cp = Path(a.config)
        cp.with_name(cp.name + ".bak").write_bytes(cp.read_bytes())
        tmp = cp.with_name(cp.name + ".tmp")
        tmp.write_text(json.dumps(cfg, indent=1))
        os.replace(tmp, cp)
        print("written", a.config)
    return 0


if __name__ == "__main__":
    sys.exit(main())
