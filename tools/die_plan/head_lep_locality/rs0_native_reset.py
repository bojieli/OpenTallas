"""Run the original HEAD PHY release fixture against the rate in the new plan."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys


def run(plan, fixtures, repo, compiler, output):
    raw = json.loads(plan.read_text())
    clocks = raw["partition_types"]["hd_serdes"]["clock"]["pad_clock"]["pins"]
    recovered = next(p["period_ps"] for p in clocks if p["name"] == "pma_rck")
    half_core = raw["die"]["period_ps"] / 2
    half_recovered = recovered * 1.0003 / 2
    bench = output / "native_bench"
    bench.mkdir(parents=True)
    for name in ("native_single_tb.sv", "native_single_v2_tb.sv"):
        text = (fixtures / name).read_text()
        assert text.count("always #416.5 clk") == text.count("#416.62495") == 1
        text = text.replace("always #416.5 clk", f"always #{half_core:g} clk")
        (bench / name).write_text(text.replace("#416.62495", f"#{half_recovered:.8f}"))
    for name in ("leaf_reset.sv", "leaf_clock.sv"):
        shutil.copyfile(fixtures / name, bench / name)
    for name in ("run_single.sh", "run_single_v2.sh"):
        text = (fixtures / name).read_text()
        original = Path(re.search(r"-o (/\S+\.vvp)", text)[1]).parent
        original_repo = re.search(r"-I(/\S+)/rtl/dsrom_sys/s81_link", text)[1]
        # The upstream fixtures contain absolute unquoted paths.
        if any(re.search(r"[^A-Za-z0-9_./@+-]", str(path)) for path in (repo, bench)):
            raise ValueError("fixture needs shell-safe source and output paths")
        script = bench / name
        script.write_text(text.replace(str(original), str(bench)).replace(original_repo, str(repo)))
        result = subprocess.run(["bash", script], cwd=bench)
        if result.returncode:
            # The original one-edge fixture can miss the clock-binding mutant.
            # Require the two-edge fixture to catch it independently.
            if name != "run_single.sh" or (bench / "single_leaf_clock.rc").read_text().strip() != "0":
                result.check_returncode()
    for case in ("single_positive", "single_early_hold", "single_ignore_lock", "single_leaf_reset",
                 "single_v2_positive", "single_v2_leaf_clock"):
        code = int((bench / f"{case}.rc").read_text())
        log = (bench / f"{case}.log").read_text()
        positive = case.endswith("_positive")
        if (code == 0) != positive or ("HEAD_NATIVE_RELEASE PASS" if positive else "FATAL:") not in log:
            raise ValueError(f"native proof failed at {case}")
    subprocess.run([sys.executable, "-I", compiler, "--root", repo, "--plan", plan,
                    "--proof-dir", bench, "--out", output / "native_receipt"], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("plan", "fixtures", "repo", "compiler", "output"):
        parser.add_argument(arg, type=lambda s: Path(s).resolve())
    run(**vars(parser.parse_args()))
