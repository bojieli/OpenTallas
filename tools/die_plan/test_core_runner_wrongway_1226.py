"""ROUTER-BY-BUILD 12-26: every core kit runner switches the router's top wrong-way fix on when, and only when, the image's label says its router has patch 80"""
import os
import re
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
RUNNERS = ["physical/die_plan/s81/cores/legacy/gen_core_kit_legacy.py", "physical/die_plan/qwen_compute/cores/legacy/gen_core_kit_qc.py",
           "physical/die_plan/qwen_kvsys/cores/harden/run_kit_kv.sh", "physical/die_plan/s81/cores/svc/run_kit.sh"]
LABEL = "6cb3f2b+79-x.patch:1+80-drt-top-wrongway.patch:411f"


def _args(tmp_path, runner, label, config="export DESIGN_NAME = x\n", env=None):
    """the docker arguments of the kit run: the WWE line and the first two lines of the run command are cut out of the runner and executed with a stand-in docker"""
    text = (ROOT / runner).read_text()
    head = next(ln for ln in text.splitlines() if ln.startswith("WWE="))
    i = re.search(r'^\S+ run --rm --name "\$NAME"', text, re.M).start()
    run = text[i:].splitlines()[:2]
    run[1] = run[1].split("-w /OpenROAD-flow-scripts/flow")[0] + ' "$IMAGE"'
    assert text.index(head) < i
    (tmp_path / "config.mk").write_text(config)
    d = tmp_path / "docker"
    d.write_text("#!/bin/bash\nif [ \"$1\" = image ]; then [ -n \"$LABEL\" ] || exit 1; echo \"$LABEL\"; else printf '%s\\n' \"$@\"; fi\n")
    d.chmod(0o755)
    sh = f'K={tmp_path}; IMAGE=img; NAME=n; CPUS=1; MEM=1; DOCKER=docker; DK=docker; S1=; KWRS_GRTA=\n{head}\n' + "\n".join(run) + "\n"
    r = subprocess.run(["bash", "-c", sh], capture_output=True, text=True, env={"PATH": f"{tmp_path}:{os.environ['PATH']}", "LABEL": label, **(env or {})})
    assert r.returncode == 0, r.stderr
    out = r.stdout.splitlines()
    assert out[-1] == "img" and any(x.startswith("HUID=") for x in out)
    return [out[k + 1] for k, x in enumerate(out) if x == "-e" and "WRONGWAY" in out[k + 1]]


@pytest.mark.parametrize("runner", RUNNERS)
def test_the_fix_follows_the_image(tmp_path, runner):
    assert _args(tmp_path, runner, LABEL) == ["OT_DRT_TOP_WRONGWAY=1"]
    assert _args(tmp_path, runner, "6cb3f2b+72-x.patch:1") == []
    assert _args(tmp_path, runner, "") == []                                                                   # an image docker does not know


@pytest.mark.parametrize("runner", RUNNERS)
def test_a_value_of_the_kit_or_the_caller_stays(tmp_path, runner):
    assert _args(tmp_path, runner, LABEL, "export OT_DRT_TOP_WRONGWAY = 0\n") == []                            # config.mk decides
    assert _args(tmp_path, runner, LABEL, env={"OT_DRT_TOP_WRONGWAY": "0"}) == ["OT_DRT_TOP_WRONGWAY=0"]
