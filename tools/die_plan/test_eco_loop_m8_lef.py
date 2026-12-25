"""M8-GRANT-LEF: the ECO abstract step applies the kit's m8_grant.py fixlef like the kit flow does."""
import os
import subprocess
from pathlib import Path

import eco_loop as EL


def _kit(tmp_path, grant=True, tool_rc=0, lef=True):
    d = tmp_path / "kit"
    base = d / "run" / "results" / "asap7" / "dp_x" / "base"
    base.mkdir(parents=True)
    (d / "config.mk").write_text("")
    if lef:
        (base / "x.lef").write_text("BLANKET\n")
    if grant:
        (d / "m8_grant.json").write_text("{}")
        (d / "m8_grant.py").write_text("import sys,pathlib\nassert sys.argv[1]=='fixlef'\n"
                                       "p=pathlib.Path(sys.argv[-1]); p.write_text(p.read_text()+'FIXED\\n'); sys.exit(%d)\n" % tool_rc)
    dk = tmp_path / "dk"
    dk.write_text("#!/bin/sh\nexit 0\n")
    os.chmod(dk, 0o755)
    rc = subprocess.run(["bash", "-c", EL.ABSTRACT_SH, "eco_abstract", str(d), "1", "1", "img", str(dk), "0"]).returncode
    return rc, (base / "x.lef")


def test_grant_kit_gets_fixlef(tmp_path):
    rc, lef = _kit(tmp_path)
    assert rc == 0 and lef.read_text() == "BLANKET\nFIXED\n"


def test_kit_without_grant_is_unchanged(tmp_path):
    rc, lef = _kit(tmp_path, grant=False)
    assert rc == 0 and lef.read_text() == "BLANKET\n"


def test_fixlef_failure_or_missing_lef_fails_the_step(tmp_path):
    assert _kit(tmp_path / "a", tool_rc=1)[0] == 9
    assert _kit(tmp_path / "b", lef=False)[0] == 9
