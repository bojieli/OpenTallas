"""COUNT-AUDIT-1700: a macro kit's generate_abstract must write both corner libs (the signed view needs <mod>_ff.lib); preflight reports a kit with no bc corner."""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import eco_loop
import kit_preflight as KP


def _abstract_cmd(tmp_path, config):
    d = tmp_path / "kit"
    d.mkdir()
    (d / "config.mk").write_text(config)
    out = tmp_path / "args.txt"
    dk = tmp_path / "fakedocker"
    dk.write_text('#!/bin/bash\necho "$@" >> %s\nexit 0\n' % out)
    dk.chmod(0o755)
    subprocess.run(["bash", "-c", eco_loop.ABSTRACT_SH, "eco_abstract", str(d), "4", "8", "img", str(dk), "0"], check=False, capture_output=True)
    return [ln for ln in out.read_text().splitlines() if "do-generate_abstract" in ln][0]


def test_eco_abstract_corners_follow_bc_libs(tmp_path):
    a = tmp_path / "a"; a.mkdir()
    b = tmp_path / "b"; b.mkdir()
    assert "CORNERS=tc bc" in _abstract_cmd(a, "export CORNER = TC\nexport BC_LIB_FILES = $(BC_NLDM_LIB_FILES) /work/macros/a_ff.lib\n")
    assert "CORNERS" not in _abstract_cmd(b, "export CORNER = TC\n")


def test_gen_phys_run_script_abstract_both_corners_for_bc_lib_kits():
    src = (HERE / "gen_phys.py").read_text()
    m = re.search(r"if grep -q '\^export BC_LIB_FILES' /work/config.mk; then \\\$M do-generate_abstract \\\"CORNERS=tc bc\\\"; else \\\$M do-generate_abstract; fi", src)
    assert m, "the route/finish abstract step must pass CORNERS=tc bc when config.mk lists BC_LIB_FILES"


def test_preflight_reports_kit_without_bc_corner(tmp_path):
    (tmp_path / "config.mk").write_text("export CORNER = TC\nexport BC_LIB_FILES = x\n")
    assert KP.no_bc_corner(tmp_path) and "_ff.lib" in KP.no_bc_corner(tmp_path)[0]


def test_preflight_quiet_with_bc_corner_or_abstract_step(tmp_path):
    (tmp_path / "config.mk").write_text("export CORNERS = tc bc\n")
    assert KP.no_bc_corner(tmp_path) == []
    (tmp_path / "config.mk").write_text("export CORNER = TC\n")
    (tmp_path / "run_kit.sh").write_text('x; \\$M do-generate_abstract \\"CORNERS=tc bc\\"; y\n')
    assert KP.no_bc_corner(tmp_path) == []
    assert KP.no_bc_corner(tmp_path / "missing") == []


def _parent_kit(root, monkeypatch, stack="0"):
    import gen_phys
    monkeypatch.setenv("OT_EXACT_DEF_PIN_STACK", stack)
    kit = root / "leaf"
    (kit / "macros").mkdir(parents=True)
    (kit / "macros/ip_ff.lib").write_text("library(ip) {}\n")
    (kit / "config.mk").write_text("export BC_LIB_FILES = $(BC_NLDM_LIB_FILES) /work/macros/ip_ff.lib\n")
    gen_phys.write_kit_runner(root, [kit])
    (root / "run_kit.sh").chmod(0o755)
    return kit


def test_parent_route_finish_both_exports(tmp_path, monkeypatch):
    for stack in ("0", "1"):
        kit = _parent_kit(tmp_path / stack, monkeypatch, stack)
        assert KP.no_bc_corner(kit) == []
        (kit / "macros/ip_ff.lib").unlink()
        assert KP.no_bc_corner(kit)


def test_parent_no_inferred_corner_for_ambiguous_bc(tmp_path, monkeypatch):
    kit = _parent_kit(tmp_path, monkeypatch)
    cfg = kit / "config.mk"
    good = cfg.read_text()
    for text in ("", "#" + good, " " + good, good + good, "export BC_LIB_FILES =\n",
                 good.replace("ip_ff", "ip_tt"), good.replace("ip_ff", "stale_ff"),
                 good + "override BC_LIB_FILES =\n", "export BC_LIB_FILES_OLD = 1\n"):
        cfg.write_text(text)
        assert KP.no_bc_corner(kit), text


def test_stale_or_unrelated_parent_still_warns(tmp_path, monkeypatch):
    kit = _parent_kit(tmp_path, monkeypatch)
    run = tmp_path / "run_kit.sh"
    src = run.read_text()
    run.write_text(src + "# newer or unrelated\n")
    assert KP.no_bc_corner(kit)
    run.write_text(src)
    run.chmod(0o644)
    assert KP.no_bc_corner(kit)
    run.chmod(0o755)
    (kit / "run_kit.sh").write_text("exit 0\n")
    assert KP.no_bc_corner(kit)
    (kit / "run_kit.sh").unlink()
    proof = kit / "abstract_runner.sha256"
    proof.write_text("bad\n")
    assert KP.no_bc_corner(kit)
    proof.unlink()
    assert KP.no_bc_corner(kit)


def test_comment_or_wrong_condition_in_generated_launcher(tmp_path, monkeypatch):
    import gen_phys
    for n, bad in enumerate(("#  if", "  if false &&")):
        changed = "".join(line.replace("  if", bad, 1) if "do-generate_abstract" in line else line
                          for line in gen_phys.RUN_KIT.splitlines(keepends=True))
        with monkeypatch.context() as patch:
            patch.setattr(gen_phys, "RUN_KIT", changed)
            assert KP.no_bc_corner(_parent_kit(tmp_path / str(n), patch))


def test_parent_requires_bound_runner_and_nonempty_macro(tmp_path, monkeypatch):
    kit = _parent_kit(tmp_path, monkeypatch)
    monkeypatch.chdir(kit)
    assert KP.no_bc_corner(Path(".")) == []
    runner = tmp_path / "run_kit.sh"
    saved = tmp_path / "alternate.sh"
    runner.rename(saved)
    assert KP.no_bc_corner(kit)
    runner.symlink_to(saved)
    assert KP.no_bc_corner(kit)
    runner.unlink()
    saved.rename(runner)
    (kit / "macros/ip_ff.lib").write_bytes(b"")
    assert KP.no_bc_corner(kit)
