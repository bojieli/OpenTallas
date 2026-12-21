"""TOOLFIX-E 12-21 (R94 item 25): a signed export archives constraint.sdc, sdc_lint.json, config.mk and the plan binding (kit_plan.json, kit_env_provenance.json)
in the AGIdock record dir; a planted kit that lacks any of them fails loudly."""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import auto_export as AE  # noqa: E402
from test_auto_export import rec  # noqa: E402

BINDING = ("constraint.sdc", "sdc_lint.json", "config.mk", "kit_plan.json", "kit_env_provenance.json")


def plant(tmp_path, drop=None, keep_kit=True, where_lint="signoff"):
    kit = tmp_path / "claude" / "k" / "work"
    base = kit / "base"
    base.mkdir(parents=True)
    (base / "6_final.odb").write_bytes(b"\0" * (2 << 20))
    sod = tmp_path / "claude" / "k" / "signoff"
    sod.mkdir()
    for name in BINDING:
        if name == drop:
            continue
        target = sod if (name == "sdc_lint.json" and where_lint == "signoff") else kit
        (target / name).write_text("{}" if name.endswith(".json") else "x\n")
    named = kit if keep_kit else tmp_path / "claude" / "gone"            # the record names a kit directory that no longer exists
    (sod / "signoff.json").write_text(json.dumps(rec(odb=str(base / "6_final.odb"), kit=str(named))))
    return kit, sod


def probe(tmp_path, **env):
    e = dict(os.environ, HOME=str(tmp_path / "home"), **env)
    r = subprocess.run([sys.executable, "-I", "-", "scan", json.dumps(dict(hours=1, roots=[str(tmp_path / "claude")]))], input=AE.PROBE,
                       text=True, capture_output=True, env=e, check=True)
    return [json.loads(line) for line in r.stdout.splitlines() if line.startswith("{")][0]


def test_every_binding_file_travels_to_the_agidock_record_dir(tmp_path):
    kit, sod = plant(tmp_path)
    u = probe(tmp_path)
    assert "err" not in u and u["kit_binding_missing"] == []
    got = {f for _, f in AE.meta_files(dict(files=[tuple(x) for x in u["files"]]))}
    assert set(BINDING) <= got


@pytest.mark.parametrize("name", BINDING)
def test_a_planted_kit_missing_any_binding_file_fails_loudly(tmp_path, name):
    plant(tmp_path, drop=name)
    u = probe(tmp_path)
    assert name in u.get("err", "") and "kit binding files missing" in u["err"]
    assert u["kit_binding_missing"] == [name]


def test_sdc_lint_is_found_in_the_kit_too(tmp_path):
    plant(tmp_path, where_lint="kit")
    u = probe(tmp_path)
    assert "err" not in u and "sdc_lint.json" in {f for _, f in u["files"]}


def test_a_kit_already_gone_lists_the_files_but_does_not_block(tmp_path):
    plant(tmp_path, keep_kit=False)
    u = probe(tmp_path)
    assert u["kit_binding_missing"] and "config.mk" in u["kit_binding_missing"]
    assert "kit binding" not in u.get("err", "")


def test_the_escape_hatch_lists_instead_of_failing(tmp_path):
    plant(tmp_path, drop="kit_plan.json")
    u = probe(tmp_path, OT_EXPORT_KIT_BINDING="0")
    assert "err" not in u and u["kit_binding_missing"] == ["kit_plan.json"]
