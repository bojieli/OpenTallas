"""EXPORT-GATE 12-11: the gate's always-widened cone (PUSH_CONE) names every directory a generator reads by a COMPUTED path.  gen_phys.write_type_kit reads
tools/mem_compiler/rom_declared_logic.json that way (Path(__file__).parent.parent / 'mem_compiler' / ...), no test source names it, so a lane clone without
that directory failed test_die_bays*::write_type_kit tests on the first gate round and passed after the failure-driven widening (attempt 2 / 3, 12-11)."""
import pathlib, re, subprocess

HERE = pathlib.Path(__file__).resolve().parent
SRC = (HERE / "ot-push-main").read_text()


def push_cone():
    return re.search(r"^PUSH_CONE = \((.*?)\)", SRC, re.M).group(1)


def test_push_cone_names_the_computed_path_dependencies():
    cone = push_cone()
    assert '"rtl/lib"' in cone and '"tools/mem_compiler"' in cone


def test_gen_phys_still_reads_the_declared_logic_table_by_computed_path():
    gp = (HERE.parent / "die_plan" / "gen_phys.py").read_text()
    assert '"mem_compiler" / "rom_declared_logic.json"' in gp               # if this moves, drop the cone entry with it


def test_every_push_cone_dir_is_tracked():
    for d in re.findall(r'"([^"]+)"', push_cone()):
        out = subprocess.run(["git", "ls-tree", "--full-tree", "-d", "--name-only", "HEAD", d], cwd=HERE, capture_output=True, text=True).stdout.strip()
        assert out == d, d
