"""Set LEAF_ACCESS_KIT to an xv5_m11 kit to include the two OpenROAD replays."""
from hashlib import sha256
import os
from pathlib import Path
import re
import subprocess
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaf_access_probe as probe  # noqa: E402


def test_only_adds_an_obstruction(tmp_path, monkeypatch):
    pin = b"MACRO x\n  PIN y\n  END y\n"
    obs = b"  OBS\n      LAYER M5 ;\n        RECT 1 1 2 2 ;\n  END\nEND x\n"
    src = pin + obs
    new = pin + b"  OBS\n      LAYER M4 ;\n        RECT 0.000 0.210 0.144 0.330 ;\n" + obs[6:]
    rect = (0, 210, 144, 330)
    assert probe.patch(src, rect) == new
    for invalid in (pin, src + obs):
        with pytest.raises(ValueError, match="one OBS"):
            probe.patch(invalid, rect)
    lef = tmp_path / "x.lef"
    out = tmp_path / "out"
    monkeypatch.setattr(probe, "VIEWS", {
        "x.lef": ("y", rect, sha256(src).hexdigest(), sha256(new).hexdigest())})
    lef.write_bytes(src + b"\n")
    with pytest.raises(ValueError, match="unexpected source"):
        probe.build(tmp_path, out)
    assert not out.exists()
    lef.write_bytes(src)
    probe.build(tmp_path, out)
    assert (out / lef.name).read_bytes() == new
    assert (out / "DO_NOT_COUNT").exists()
    with pytest.raises(FileExistsError):
        probe.build(tmp_path, out)
    monkeypatch.setattr(probe, "patch", lambda content, window: content)
    with pytest.raises(ValueError, match="unexpected output"):
        probe.build(tmp_path, out)


@pytest.mark.parametrize("vn_y,vq_x,vq_y", [(34596, 544452, 440676), (52404, 613572, 432036)])
def test_openroad_access(tmp_path, vn_y, vq_x, vq_y):
    if not os.environ.get("LEAF_ACCESS_KIT"):
        pytest.skip("set LEAF_ACCESS_KIT to the directory containing stack13.lef and macros/")
    kit = Path(os.environ["LEAF_ACCESS_KIT"]).resolve()
    candidate = tmp_path / "candidate"
    probe.build(kit / "macros", candidate)
    # Match macro_place.tcl for t8/t72. Only the three affected nets are
    # connected. This isolates access from parent routing and power straps.
    (tmp_path / "probe.def").write_text(f"""VERSION 5.8 ;
DESIGN top ;
UNITS DISTANCE MICRONS 1000 ;
DIEAREA ( 0 0 ) ( 1200000 640000 ) ;
COMPONENTS 3 ;
- vn ot_s81sl_vn_b + FIXED ( 777732 {vn_y} ) S ;
- vq ot_s81sl_vq + FIXED ( {vq_x} {vq_y} ) S ;
- vs ot_s81sl_vs + FIXED ( 363012 423396 ) S ;
END COMPONENTS
PINS 3 ;
- A + NET A + DIRECTION OUTPUT + LAYER M4 ( -60 -12 ) ( 60 12 ) + FIXED ( 1199940 {vn_y+109044} ) N ;
- B + NET B + DIRECTION INPUT + LAYER M4 ( -60 -12 ) ( 60 12 ) + FIXED ( 60 {vq_y+13908} ) N ;
- C + NET C + DIRECTION OUTPUT + LAYER M4 ( -60 -12 ) ( 60 12 ) + FIXED ( 1199940 430680 ) N ;
END PINS
NETS 3 ;
- A ( PIN A ) ( vn hq_d[17] ) ;
- B ( PIN B ) ( vq u[245] ) ;
- C ( PIN C ) ( vs u[252] ) ;
END NETS
END DESIGN
""")
    (tmp_path / "probe.tcl").write_text(
        "read_lef [file join $::env(KIT) stack13.lef]\n"
        + "".join(f"read_lef [file join $::env(VIEWS) {f}]\n" for f in probe.VIEWS)
        + "read_def probe.def\nsource [file join $::env(KIT) make_tracks.tcl]\n"
          "set_routing_layers -signal M2-M11\npin_access\n")

    def run(views):
        return subprocess.run(["openroad", "-no_init", "-threads", "1", "-exit", "probe.tcl"],
                              cwd=tmp_path, env=dict(os.environ, KIT=str(kit), VIEWS=str(views)),
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=120)

    before = run(kit / "macros")
    assert before.returncode != 0, before.stdout
    assert set(re.findall(r"DRT-0073\] No access point for (\S+)\.", before.stdout)) == {
        "vq/u[245]", "vs/u[252]", "vn/hq_d[17]"}, before.stdout
    after = run(candidate)
    assert after.returncode == 0, after.stdout
    assert re.search(r"#macroNoAp\s*= 0\b", after.stdout), after.stdout
    assert re.search(r"#macroValidPlanarAp\s*= [1-9]", after.stdout), after.stdout
    assert "Complete pin access" in after.stdout, after.stdout
