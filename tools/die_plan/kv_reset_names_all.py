"""kv_reset_names_all.py RECORD PLAN OUT --root TREE --tools T [--apply] : the chain step C-RESETCHAIN + ADV-RESET-NAME on ALL types (KVC1 12-09).
For every type with landing tables that reference reset relays / taps: (1) ADV-RESET-NAME: a referenced rst_rl_/clk_t name not emitted by the
type's solved reset tree / tap table = STALE; (2) reset_refresh.construct on a copy: any final / chain it would rebuild = NON-LITERAL chain.
Prints one line per stale type; --apply runs reset_refresh.refresh(RECORD -> PLAN, those types, resets anchor) and rechecks.  exit 0 = all
types clean (after apply if given), 1 = stale types remain.  A stale name that still exists binds silently to the wrong relay: the check
is the failing step of the hybrid chain."""
import copy, json, os, sys, time
from pathlib import Path
a = sys.argv
REC, PLAN, OUT = a[1], a[2], a[3]
ROOT = a[a.index("--root") + 1]
TOOLS = a[a.index("--tools") + 1]
APPLY = "--apply" in a
sys.path.insert(0, TOOLS)
os.environ["OT_REPO_ROOT"] = ROOT
os.environ["OT_ADV_RESETNAME_BUDGET_S"] = "7200"
import adv_reset_names as A
import reset_refresh as RF
plan_dir = Path(PLAN).parent
SC = plan_dir / "sidecar_kvdie_row6_1201.json"


def check(raw, path):
    os.environ.pop("OT_ADV_RESETNAME_TYPES", None)
    t0 = time.time()
    todo = A.candidates(raw, None)
    out = {}
    import schema
    import reset_tree as RT
    P = schema.Plan(raw, Path(path).parent / "die_plan.json")
    for tn, refs in todo:
        relays = taps = None
        try:
            if any(A.RELAY.match(v) for v in refs.values()):
                relays = {x["q"] for x in RT.for_type(P, tn)["relays"]}
            if any(A.TAP.match(v) for v in refs.values()):
                import schema as S
                taps = {p[0] for p in S.tap_grid(P, tn)}
        except Exception as e:  # noqa: BLE001
            out[tn] = dict(stale=-1, err="%s %s" % (type(e).__name__, str(e)[:100]))
            continue
        bad = A.stale(refs, relays, taps)
        out[tn] = dict(stale=len(bad), refs=len(refs), ex=["%s=%s" % x for x in bad[:2]])
    for tn, v in out.items():
        pass
    try:
        rep = RF.construct(copy.deepcopy(raw), str(SC), plan_dir, None)
    except Exception as e:  # noqa: BLE001
        rep = {}
        print("CONSTRUCT-ERROR %s %s" % (type(e).__name__, str(e)[:200]))
    for tn, r in (rep or {}).items():
        if r.get("failed"):
            out.setdefault(tn, dict(stale=0))["construct_failed"] = r["failed"][:120]
        elif r.get("finals") or r.get("chains"):
            out.setdefault(tn, dict(stale=0))["chains"] = [r.get("finals"), r.get("chains")]
    print("checked %d types with reset/tap references in %.0fs" % (len(todo), time.time() - t0), flush=True)
    return out


def bad_types(res):
    return sorted(t for t, v in res.items() if v.get("stale") or v.get("chains") or v.get("construct_failed") or v.get("err"))


raw = json.load(open(PLAN))
res = check(raw, PLAN)
bt = bad_types(res)
for t in bt:
    print("STALE", t, json.dumps(res[t])[:300], flush=True)
print("RESETNAMES before: %d stale/non-literal type(s) of %d checked: %s" % (len(bt), len(res), bt), flush=True)
if bt and APPLY:
    old = json.load(open(REC))
    rec = RF.refresh(old, raw, ROOT, plan_dir, set(bt), resets="anchor", picks={}, raw_fn=None)
    json.dump(raw, open(OUT, "w"), indent=1, ensure_ascii=False)
    open(OUT, "a").write("\n")
    res2 = check(raw, OUT)
    bt2 = bad_types(res2)
    for t in bt2:
        print("STILL", t, json.dumps(res2[t])[:300], flush=True)
    print("RESETNAMES after refresh: %d stale type(s): %s" % (len(bt2), bt2), flush=True)
    sys.exit(1 if bt2 else 0)
sys.exit(1 if bt else 0)
