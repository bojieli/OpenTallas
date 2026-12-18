"""GRT-ABORT-PASS 12-18 (COORD): run_kit.sh passes OT_GRT_ABORT into the ORFS container only when the launching env sets
it non-empty.  Unset or empty, the docker argv is exactly the pre-change argv (the script text gains the GRTA lines).

The docker command is cut out of a generated run_kit.sh and run by bash with a stub `docker` that dumps its argv."""
import importlib.util
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
_spec = importlib.util.spec_from_file_location("gen_phys_grta_test", HERE / "gen_phys.py")
GP = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(GP)

TOKEN = ' "${GRTA[@]}"'
# The -e names the main ORFS run passed before 12-18 with no optional knob set (S1, LEC match, GRTM all off).
PRE_CHANGE_ENV = ["OT_FLOW_TAG", "HUID", "HGID", "OT_S1", "OT_LAYOUT_RENDER", "OT_GRT_RESID_MAX", "OT_ROUTECUT_FORCE",
                  "OT_KIT_IR", "OT_LEC_HINTS_PRESEED", "OT_LEC_EARLY_COMPARE", "OT_LEC_SUPERSET_VEC"]


def _kit(tmp_path):
    p = tmp_path / "run_kit.sh"
    p.write_text(GP.RUN_KIT)                       # gen_phys writes RUN_KIT verbatim as the kit's run_kit.sh
    return p.read_text().splitlines()


def _parts(lines):
    grta = [l for l in lines if l.endswith("# GRTA") and not l.lstrip().startswith("#")]
    i = [n for n, l in enumerate(lines) if l.startswith('docker run --rm --name "$NAME"')]
    assert len(i) == 1, i
    j = i[0]
    while lines[j].endswith("\\"):
        j += 1
    return grta, "\n".join(lines[i[0]:j + 1])


def _argv(tmp_path, grta, cmd, env):
    out = tmp_path / "argv.bin"
    script = "\n".join([
        'docker() { printf "%s\\0" "$@" > "$ARGV_OUT"; }',
        'K=%s; GOAL=g; NAME=n; CPUS=4; MEM=8; FT=ft; S1=; GIMAGE=img; LEC_SUPERSET_DEFAULT=0' % tmp_path,
        'CHILD_RO=(); LEC_MATCH_DOCKER=(); GRTD=()',
        *grta, cmd])
    e = {"PATH": os.environ["PATH"], "ARGV_OUT": str(out), **env}
    r = subprocess.run(["bash", "-c", script], capture_output=True, text=True, env=e)
    assert r.returncode == 0, r.stderr
    return out.read_bytes().split(b"\0")[:-1]


def _env_names(argv):
    w = argv.index(b"-w")
    return [argv[k + 1].split(b"=")[0].decode() for k in range(w) if argv[k] == b"-e"]


def test_template_wiring(tmp_path):
    lines = _kit(tmp_path)
    grta, cmd = _parts(lines)
    assert len(grta) == 1 and cmd.count(TOKEN) == 1
    assert sum(TOKEN in l for l in lines) == 1


def test_set_reaches_container_unset_or_empty_is_pre_change_argv(tmp_path):
    grta, cmd = _parts(_kit(tmp_path))
    unset = _argv(tmp_path, grta, cmd, {})
    assert _env_names(unset) == PRE_CHANGE_ENV
    assert not any(a.startswith(b"OT_GRT_ABORT") for a in unset)
    # the pre-change docker line is this one without the GRTA token
    assert _argv(tmp_path, grta, cmd.replace(TOKEN, ""), {}) == unset
    assert _argv(tmp_path, grta, cmd, {"OT_GRT_ABORT": ""}) == unset
    for v in ("0", "1"):
        got = _argv(tmp_path, grta, cmd, {"OT_GRT_ABORT": v})
        k = unset.index(b"OT_KIT_IR=defer") - 1
        assert got == unset[:k] + [b"-e", b"OT_GRT_ABORT=" + v.encode()] + unset[k:]
