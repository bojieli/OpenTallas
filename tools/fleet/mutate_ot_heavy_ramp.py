"""Run directly to verify each ramp-charge mutation fails a CLI assertion."""

import tempfile
import subprocess
import sys
import shutil
from pathlib import Path

R = "ot-heavy-reconcile"
L = "ot_admit_ledger.py"
T = "test_ot_heavy_ramp_cli.py"
mutants = [
    ("duplicate-holds", "ot-heavy", "&& _ramp_hold_logged=1", "&& _ramp_hold_logged=0"),

    (
        "silent-empty",
        R,
        "if not units:\n        # An idle",
        "if False:\n        # An idle",
    ),
    ("silent-cap", R, "if need < peak:", "if False:"),
    ("no-idle-cap", R, "if ordinary and not rows:", "if False:"),
    ("cap-priority", R, "if ordinary and not rows:", "if not rows:"),
    ("cap-pending", R, "if ordinary and not rows:", "if ordinary and not units:"),
    ("cap-settled", R, "if ordinary and not rows:", "if ordinary and not charged:"),
    (
        "cap-declared",
        R,
        "max(float(mem), min(peak, avail - headroom))",
        "min(peak, avail - headroom)",
    ),
    (
        "cap-slice",
        R,
        "min(peak, avail - headroom)",
        "min(peak, avail - headroom - die_slice_gb())",
    ),
    ("round-replay", L, "repr(float(x))", "repr(round(float(x)))"),
    ("warning-only-on-burst", "ot-heavy", 'if [ -n "$_over" ] || [', "if ["),
    (
        "skip-small-snapshot",
        "ot-heavy",
        'if [ "$_dieby" = 1 ] && ! [[',
        'if [ "$_dieby" = 1 ] || ! [[',
    ),
    ("slice-math", L, " - float(slice_gb)", ""),
    ("slice-log", R, "need, die_slice_gb())", "need, 0)"),
    ("slice-decision", R, "_rcp, die_slice_gb())", "_rcp, 0)"),
    (
        "skip-scan",
        R,
        "if young is None:",
        "if young is None: young = []\n    if False:",
    ),
    (
        "drop-ttl",
        R,
        'if time.time() - os.path.getmtime(_f) < conf("LEDGER_RAMP_S"):',
        "if True:",
    ),
    (
        "double-live",
        R,
        "if _u not in _live and not completion_status",
        "if not completion_status",
    ),
    (
        "double-ledger",
        R,
        'if _gclass == "ordinary" and not _ramp_on:',
        'if _gclass == "ordinary":',
    ),
    (
        "ignore-simple-peak",
        R,
        'and conf("SIMPLE_PEAK"))     # FLEET-FIX',
        " )     # FLEET-FIX",
    ),
    (
        "ignore-min-n",
        R,
        'hist.get(c), conf("PEAK_PCT"), conf("PEAK_MIN_N")',
        'hist.get(c), conf("PEAK_PCT"), 3',
    ),
    (
        "fallthrough",
        R,
        "            return\n        _static = static_like",
        "            pass\n        _static = static_like",
    ),
    ("cli-tail", R, 'if FIG["ramp"]\n', "if False\n"),
    (
        "pending-meta",
        R,
        'young.append((_u, float(_m), _mm[1] if len(_mm) > 1 else "?"',
        'young.append((_u, float(_m), "?"',
    ),
]


def main():
    here = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp)
        for name, file, old, new in [("baseline", R, None, None), *mutants]:
            for filename in [R, L, T, "ot_job_class.py", "ot-heavy"]:
                shutil.copy(here / filename, dest / filename)
            if old is not None:
                target = dest / file
                src = target.read_text()
                if src.count(old) != 1:
                    raise RuntimeError(f"{name}: expected one source match")
                target.write_text(src.replace(old, new))
            run = subprocess.run(
                [sys.executable, "-B", str(dest / T)],
                capture_output=True,
                text=True,
                timeout=60,
                cwd=dest,
            )
            failures = [
                line for line in run.stderr.splitlines() if line.startswith("FAIL:")
            ]
            if old is None:
                run.check_returncode()
            elif run.returncode != 1 or not failures or "ERROR:" in run.stderr:
                raise RuntimeError(
                    f"{name}: expected assertion failure, got {run.stderr}"
                )
            print(name, *failures)


if __name__ == "__main__":
    main()
