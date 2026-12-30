"""ENV-HOOK-PASS 12-30: a gen_env knob that only a kit .tcl hook reads must reach config.mk (S81-SERDES OT_CHN_PAD_TARGET never reached the container);
a knob nothing reads refuses a stage-2 launch.  run_item runs for real; the hook-pass and config reads run in bash on a real kit dir."""
import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import env_effect as EE  # noqa: E402
import kit_wave as KW  # noqa: E402
import test_kit_wave_stop_before_place as H  # noqa: E402

HOOK = "set t [ot_chn_env OT_CHN_PAD_TARGET -30]\nif {[info exists ::env(OT_POSTCTS_SETUP_STOP_PS)]} {}\nset ::env(OT_IN_RUNNER)\n"
ENV = {"OT_CHN_PAD_TARGET": "40", "OT_POSTCTS_SETUP_STOP_PS": "off", "OT_STAGE": "2"}


def make_kit(kit):
    kit.mkdir(parents=True, exist_ok=True)
    (kit / "config.mk").write_text("export DESIGN_NAME = x")                       # no trailing newline on purpose
    (kit / "h.tcl").write_text(HOOK)
    (kit / "stage").write_text("2\n")
    (kit.parent / "run_kit.sh").write_text("docker run -e OT_IN_RUNNER img\n")


class Fake(H.Fake):
    def __call__(self, argv, **kw):
        s = " ".join(argv)
        if argv[0] == "bash" and (EE.HOOK_PASS_MARK in s or KW.ENV_EFFECT_MARK in s):
            self.calls.append(s)
            if not (self.kit / "config.mk").exists():
                make_kit(self.kit)
            p = H.REAL_RUN(argv, capture_output=True, text=True, timeout=60)
            return SimpleNamespace(returncode=p.returncode, stdout=p.stdout, stderr=p.stderr)
        return super().__call__(argv, **kw)


def go(d, env):
    kit = d / "w" / "gen" / "T"
    fake = Fake(kit)
    with patch.object(KW, "repick_stage_hosts", lambda sp, cfg_path=None, **_kw: sp), patch.object(KW, "PLACE_POLL_S", 0), \
            patch.object(KW.subprocess, "run", fake), patch.object(KW, "env_early_refusal", lambda *a: dict(refuse=[], advisory=[], later=[])):
        rc = KW.run_item(H.make_spec(d, gen_env=env, stop_before_place=True))
    return rc, json.loads((d / "result.json").read_text()), kit


def test_run_item_writes_hook_knobs_into_config_mk(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_STAGE", raising=False)
    rc, res, kit = go(tmp_path, ENV)
    cfg = (kit / "config.mk").read_text().splitlines()
    assert cfg == ["export DESIGN_NAME = x", "export OT_CHN_PAD_TARGET = 40", "export OT_POSTCTS_SETUP_STOP_PS = off"], (rc, res, cfg)
    assert rc == 0 and res["stage"] == "kit_ready", res


def test_run_item_refuses_a_stage2_knob_nothing_reads(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_STAGE", raising=False)
    rc, res, kit = go(tmp_path, dict(ENV, OT_NOBODY_READS_THIS="5"))
    assert rc != 0 and res["stage"] == "env_effect" and "OT_NOBODY_READS_THIS" in json.dumps(res), res


def test_stage1_keeps_the_advisory_line(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_STAGE", raising=False)
    rc, res, kit = go(tmp_path, {"OT_STAGE": "1", "OT_NOBODY_READS_THIS": "5"})
    assert rc == 0 and res["stage"] == "kit_ready", res


def test_script_twice_adds_once_and_unsafe_values_are_not_written(tmp_path):
    kit = tmp_path / "gen" / "T"
    make_kit(kit)
    pairs = EE.hook_pass_candidates({"OT_IN_RUNNER": "1", "OT_CHN_PAD_TARGET": "-90", "OT_POSTCTS_SETUP_STOP_PS": "a$b", "OT_GEN_X": "1", "OT_STAGE": "2"}, known=set())
    assert pairs == [("OT_CHN_PAD_TARGET", "-90"), ("OT_IN_RUNNER", "1")]
    for _ in range(2):
        subprocess.run(["bash", "-c", EE.hook_pass_script(pairs, str(kit))], check=True)
    assert (kit / "config.mk").read_text().count("OT_CHN_PAD_TARGET") == 1


def test_unwritable_config_fails_the_pass(tmp_path):
    kit = tmp_path / "gen" / "T"
    make_kit(kit)
    (kit / "config.mk").chmod(0o444)

    def run(stage, argv, idempotent=False):
        p = subprocess.run(argv, capture_output=True, text=True)
        return p.returncode, p.stdout + p.stderr
    err = KW.env_hook_pass({"gen_env": ENV}, run, lambda c: ["bash", "-c", c], str(kit))
    (kit / "config.mk").chmod(0o644)
    assert err


def test_run_item_refuses_a_conflicting_config_value_at_every_stage(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_STAGE", raising=False)
    for stage, line in (("2", "export OT_CHN_PAD_TARGET = -30"), ("1", "override export OT_CHN_PAD_TARGET := -30 # by hand")):
        d = tmp_path / stage
        d.mkdir()
        make_kit(d / "w" / "gen" / "T")
        (d / "w" / "gen" / "T" / "config.mk").write_text(line + "\n")
        rc, res, kit = go(d, {"OT_CHN_PAD_TARGET": "40", "OT_STAGE": stage})
        assert rc != 0 and res["stage"] == "env_effect" and "OT_CHN_PAD_TARGET='40' requested but config.mk holds '-30'" in res.get("why", json.dumps(res)), res
        assert (kit / "config.mk").read_text() == line + "\n"


def test_same_value_already_in_config_is_no_conflict():
    pairs = [("OT_A", "40"), ("OT_B", "off"), ("OT_C", "1")]
    out = "KW_ENV_HAVE export OT_A = 40.0 # note\nKW_ENV_HAVE export OT_B = 0\nKW_ENV_HAVE export OT_C = 0\nKW_ENV_HAVE export OT_C ?= 7\n"
    assert EE.hook_conflicts(pairs, out) == [("OT_C", "1", "0")]


def test_early_check_takes_the_stage_of_the_spec(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_STAGE", raising=False)
    monkeypatch.setattr(KW, "knob_writer_scan", lambda sp, keys, sh: {})          # nothing in the tree could write it
    import env_provenance as EP
    monkeypatch.setattr(EP, "judge", lambda *a: (True, []))
    monkeypatch.setattr(KW, "env_provenance_decl", lambda *a: {})

    def early(stage):
        sp = {"gen_env": {"OT_NOBODY_READS_THIS": "5", "OT_STAGE": stage}, "work": str(tmp_path), "item": "T", "gen_host": "h"}
        return KW.env_early_refusal(sp, tmp_path / "spec.json", lambda h, c: (0, "ENV_EARLY_DONE"))
    assert [s for s, _ in early("2")["refuse"]] == ["env_effect"]
    assert early("1")["refuse"] == [] and early("1")["advisory"]
