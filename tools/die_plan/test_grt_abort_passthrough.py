"""GRT-ABORT-PASS 12-18 (COORD): the stage-local GRT knobs in tools/fleet/grt_env_pass.GRT_PASS_ENV reach the ORFS
container only when the launching env sets them non-empty, through both kit drivers (gen_phys.RUN_KIT = each kit's
run_kit.sh, and the KV core driver run_kit_kv.sh; HBM is parked and untouched).  Unset or empty: the docker argv is exactly
the pre-change argv, and the runner fingerprint (kit_resume.runner_norm, a synth-stage resume input) is the one of the
runner before #283.  An unsafe value ('0 --privileged') stops the driver with exit 10 before docker runs.

The docker command is cut out of each driver and run by bash with a stub `docker` that dumps its argv."""
import importlib.util
import os
from pathlib import Path
import subprocess
import sys

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "tools/autopilot"))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


GEP = _load("grt_env_pass_test", ROOT / "tools/fleet/grt_env_pass.py")
GP = _load("gen_phys_grta_test", HERE / "gen_phys.py")
import kit_resume as KR  # noqa: E402

KV = ROOT / "physical/die_plan/qwen_kvsys/cores/harden/run_kit_kv.sh"
PRE_283 = "3797eb64d2e"          # main just before #283 (the runner whose fingerprint must not move)
KNOBS = ["OT_GRT_ABORT", "OT_GRT_ABORT_ITER", "OT_GRT_ABORT_ITER_OVF", "OT_GRT_ABORT_FINAL_OVF", "OT_GRT_ABORT_FALL_SPAN",
         "OT_GRT_ABORT_FALL_PCT", "OT_GRT_ABORT_LAST_WAIT", "OT_GRT_RESID_BINS", "OT_GRT_RESID_SINGLE"]
# Frozen: the -e names each driver passed before the pass-through with no optional knob set (S1, LEC match, GRTM all off).
DRIVERS = {
    "run_kit": dict(start='docker run --rm --name "$NAME"', token=' "${GRTD[@]}" ${KWRS_GRTA}-e OT_KIT_IR=',
                    anchor=b"OT_KIT_IR=defer",
                    env=["OT_FLOW_TAG", "HUID", "HGID", "OT_S1", "OT_LAYOUT_RENDER", "OT_GRT_RESID_MAX",
                         "OT_ROUTECUT_FORCE", "OT_KIT_IR", "OT_LEC_HINTS_PRESEED", "OT_LEC_EARLY_COMPARE",
                         "OT_LEC_SUPERSET_VEC"]),
    "run_kit_kv": dict(start='$DK run --rm --name "$NAME"', token=' ${KWRS_GRTA}-w /OpenROAD', anchor=b"-w",
                       env=["HUID", "HGID", "OT_S1", "OT_LAYOUT_RENDER", "OT_GRT_RESID_MAX", "OT_ROUTECUT_FORCE"]),
}


def _text(which, tmp_path):
    if which == "run_kit":
        p = tmp_path / "run_kit.sh"
        p.write_text(GP.RUN_KIT)                   # gen_phys writes RUN_KIT verbatim as the kit's run_kit.sh
        return p.read_text()
    return KV.read_text()                          # gen_core_kit_kv.py copies it verbatim into the kit


def _parts(which, text):
    lines = text.splitlines()
    grta = [l for l in lines if l.startswith("KWRS_GRTA=")]
    i = [n for n, l in enumerate(lines) if l.startswith(DRIVERS[which]["start"])]
    assert len(i) == 1, i
    j = i[0]
    while lines[j].endswith("\\"):
        j += 1
    return grta, "\n".join(lines[i[0]:j + 1])


def _run(tmp_path, grta, cmd, env):
    out = tmp_path / "argv.bin"
    if out.exists():
        out.unlink()
    script = "\n".join([
        'set -u; docker() { printf "%s\\0" "$@" > "$ARGV_OUT"; }; DK=docker',
        'K=%s; GOAL=g; NAME=n; CPUS=4; MEM=8; FT=ft; S1=; WWE=; GIMAGE=img; IMAGE=img; LEC_SUPERSET_DEFAULT=0' % tmp_path,
        'CHILD_RO=(); LEC_MATCH_DOCKER=(); GRTD=(); KWRS_PT=; KWRS_F=; KWRS_M=; KWRS_G=; KWRS_GRTA=',
        *grta, cmd])
    e = {"PATH": os.environ["PATH"], "ARGV_OUT": str(out), **env}
    r = subprocess.run(["bash", "-c", script], capture_output=True, text=True, env=e)
    return r, (out.read_bytes().split(b"\0")[:-1] if out.exists() else None)


def _argv(tmp_path, grta, cmd, env):
    r, argv = _run(tmp_path, grta, cmd, env)
    assert r.returncode == 0 and argv is not None, r.stderr
    return argv


def _env_names(argv):
    w = argv.index(b"-w")
    return [argv[k + 1].split(b"=")[0].decode() for k in range(w) if argv[k] == b"-e"]


def test_allowlist_is_the_ruled_set():
    assert list(GEP.GRT_PASS_ENV) == KNOBS
    assert "OT_GRT_RESID_MAX" not in GEP.GRT_PASS_ENV      # passed by the drivers with its own stage-1 default


@pytest.mark.parametrize("which", sorted(DRIVERS))
def test_driver_carries_the_shell_line(which, tmp_path):
    text = _text(which, tmp_path)
    grta, cmd = _parts(which, text)
    assert grta == [GEP.SHELL_LINE]
    assert cmd.count(DRIVERS[which]["token"]) == 1 and text.count("${KWRS_GRTA}") == 1


@pytest.mark.parametrize("which", sorted(DRIVERS))
def test_each_knob_alone_reaches_container_unset_or_empty_is_frozen_argv(which, tmp_path):
    d = DRIVERS[which]
    grta, cmd = _parts(which, _text(which, tmp_path))
    unset = _argv(tmp_path, grta, cmd, {})
    assert _env_names(unset) == d["env"]
    assert _argv(tmp_path, grta, cmd.replace("${KWRS_GRTA}", ""), {}) == unset     # the pre-change docker line
    assert _argv(tmp_path, grta, cmd, {k: "" for k in KNOBS}) == unset
    k0 = unset.index(d["anchor"]) - (1 if d["anchor"] != b"-w" else 0)
    for name in KNOBS:
        for v in ("0", "7"):
            got = _argv(tmp_path, grta, cmd, {name: v})
            assert got == unset[:k0] + [b"-e", ("%s=%s" % (name, v)).encode()] + unset[k0:], name
    every = _argv(tmp_path, grta, cmd, {k: "1" for k in KNOBS})
    assert every == unset[:k0] + [x for k in KNOBS for x in (b"-e", k.encode() + b"=1")] + unset[k0:]


@pytest.mark.parametrize("which", sorted(DRIVERS))
@pytest.mark.parametrize("bad", ["0 --privileged", "$(id)", "1;true", "*"])
def test_unsafe_value_stops_before_docker(which, bad, tmp_path):
    grta, cmd = _parts(which, _text(which, tmp_path))
    r, argv = _run(tmp_path, grta, cmd, {"OT_GRT_ABORT_ITER": bad})
    assert r.returncode == 10 and argv is None, (r.returncode, argv)
    assert "FAIL_PREFLOOR GRT knob OT_GRT_ABORT_ITER" in (tmp_path / "FAIL_PREFLOOR").read_text()


def test_runner_fingerprint_is_neutral():
    # the pass-through is invisible to runner_norm: removing it (KWRS_GRTA line + token) leaves the same normalized runner
    stripped = GP.RUN_KIT.replace(GEP.SHELL_LINE + "\n", "").replace("${KWRS_GRTA}", "")
    assert KR.runner_norm(GP.RUN_KIT) == KR.runner_norm(stripped)
    assert "GRTA" not in KR.runner_norm(GP.RUN_KIT) and "OT_GRT_ABORT" not in KR.runner_norm(GP.RUN_KIT)


def test_runner_fingerprint_equals_pre_283():
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"{PRE_283}:tools/die_plan/gen_phys.py"], capture_output=True, text=True)
    if r.returncode != 0:
        pytest.skip(f"{PRE_283} not in this checkout's object store")
    p = HERE / ".gen_phys_pre283_test.py"
    try:
        p.write_text(r.stdout)                     # same directory: its sibling imports resolve as for the live file
        old = _load("gen_phys_pre283", p)
    finally:
        p.unlink(missing_ok=True)
    assert KR.runner_norm(GP.RUN_KIT) == KR.runner_norm(old.RUN_KIT)
