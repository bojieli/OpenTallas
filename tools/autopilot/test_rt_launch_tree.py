import hashlib
import json
from pathlib import Path
import subprocess


def launch(source, runtime, target, *pins):
    script = Path(__file__).with_name("rt_launch_tree.sh")
    return subprocess.run(
        ["bash", str(script), str(source), str(runtime), str(target), *map(str, pins)],
        capture_output=True,
        text=True,
    )


def test_sealed_source_launch_metadata_is_not_inherited(tmp_path):
    source = tmp_path / "source"
    runtime = tmp_path / "runtime"
    target = tmp_path / "launch"
    (source / "tools").mkdir(parents=True)
    (runtime / "tools").mkdir(parents=True)
    (source / "tools/source-only.py").write_text("# retained source tool\n")
    (runtime / "tools/clock.py").write_text("# current runtime tool\n")
    source_stamp = source / ".rt_launch_ok"
    source_stamp.write_text('{"rt":"old runtime","src":"old source"}\n')
    (source / ".rt_launch_filled").write_text("stale source fill\n")
    for marker in (source_stamp, source / ".rt_launch_filled"):
        marker.chmod(0o444)
    source.chmod(0o555)

    result = launch(source, runtime, target)
    assert result.returncode == 0, result.stderr
    target_stamp = target / ".rt_launch_ok"
    assert not target_stamp.is_symlink()
    stamp = json.loads(target_stamp.read_text())
    assert stamp["src"] == str(source)
    assert stamp["rt"] == str(runtime)
    assert stamp["pins"] == {}
    assert (target / ".rt_launch_filled").read_text() == "tools/source-only.py\n"
    assert (target / "tools/clock.py").samefile(runtime / "tools/clock.py")
    # C-RTLAUNCH-HARDLINK-PARTNER: a tree-only tool file is a copy, so the sealed source keeps link count 1
    filled, origin = target / "tools/source-only.py", source / "tools/source-only.py"
    assert origin.stat().st_nlink == 1 and not filled.samefile(origin) and filled.read_bytes() == origin.read_bytes()
    assert source_stamp.read_text() == '{"rt":"old runtime","src":"old source"}\n'
    assert (source / ".rt_launch_filled").read_text() == "stale source fill\n"

    before = target_stamp.stat().st_mtime_ns
    assert launch(source, runtime, target).returncode == 0
    assert target_stamp.stat().st_mtime_ns == before
    result = launch(source, source, target)
    assert result.returncode == 97
    assert "incompatible launch stamp" in result.stderr
    assert target_stamp.stat().st_mtime_ns == before


def test_launch_stamp_must_be_local_and_match_pinned_tools(tmp_path):
    source = tmp_path / "source"
    runtime = tmp_path / "runtime"
    pin_runtime = tmp_path / "pin_runtime"
    target = tmp_path / "launch"
    source.mkdir()
    (runtime / "tools").mkdir(parents=True)
    (pin_runtime / "tools/die_plan").mkdir(parents=True)
    pinned = pin_runtime / "tools/die_plan/relay.py"
    pinned.write_text("# pinned relay tool\n")
    (runtime / "tools/die_plan").mkdir()
    digest = hashlib.sha256(pinned.read_bytes()).hexdigest()
    args = (pin_runtime, f"relay.py={digest}")

    result = launch(source, runtime, target, *args)
    assert result.returncode == 0, result.stderr
    assert launch(source, runtime, target, *args).returncode == 0
    assert launch(source, runtime, target).returncode == 97

    marker = target / ".rt_launch_ok"
    inherited = source / ".rt_launch_ok"
    marker.rename(inherited)
    marker.symlink_to(inherited)
    result = launch(source, runtime, target, *args)
    assert result.returncode == 97
    assert marker.is_symlink()


def test_cleanup_of_an_incomplete_launch_tree_never_changes_rt_inode_modes(tmp_path):
    """SEALED-INODE-SHARED (COORD 11-26): a stale L made of cp -al hard links of rt files is removed without chmod on the files: the rt inode modes stay a-w"""
    import os
    import stat
    source = tmp_path / "source"
    runtime = tmp_path / "runtime"
    target = tmp_path / "launch"
    (source / "tools").mkdir(parents=True)
    (runtime / "tools/sub").mkdir(parents=True)
    f1, f2 = runtime / "tools/clock.py", runtime / "tools/sub/deep.py"
    f1.write_text("# rt tool\n")
    f2.write_text("# rt deep tool\n")
    for f in (f1, f2):
        f.chmod(0o444)
    for d in (runtime / "tools/sub", runtime / "tools", runtime):
        d.chmod(0o555)
    # an incomplete launch tree: hard links of rt files, dirs read-only, no .rt_launch_ok
    subprocess.run(["cp", "-al", str(runtime / "tools"), str(target)], check=True)       # target/ = links of rt/tools, no stamp
    os.chmod(target / "sub", 0o555)
    os.chmod(target, 0o555)
    assert (target / "clock.py").samefile(f1) and f1.stat().st_nlink == 2
    try:
        result = launch(source, runtime, target)
        assert result.returncode == 0, result.stderr
        for f in (f1, f2):
            assert stat.S_IMODE(f.stat().st_mode) == 0o444, f           # the rt inodes are still a-w
        assert f1.read_text() == "# rt tool\n" and f2.read_text() == "# rt deep tool\n"
        assert (target / ".rt_launch_ok").is_file() and (target / "tools/clock.py").samefile(f1)
    finally:
        for d in (runtime, runtime / "tools", runtime / "tools/sub"):
            d.chmod(0o755)


def test_script_has_no_recursive_file_chmod():
    """no chmod -R u+w anywhere in the launch script: that is the corruption path into sealed rt"""
    text = Path(__file__).with_name("rt_launch_tree.sh").read_text()
    code = [ln for ln in text.splitlines() if not ln.lstrip().startswith("#")]
    assert not any("chmod -R" in ln.split("#")[0] for ln in code)


def test_stamp_compares_the_runtime_by_sha_not_by_path(tmp_path):
    """STAMPSHA_1201: the same rt/<sha> spelled under another mount reuses the tree; a different sha is still refused"""
    source = tmp_path / "source"
    (source / "tools").mkdir(parents=True)
    rt_a = tmp_path / "scratch2" / "rt" / "0770aba07e65"
    rt_b = tmp_path / "scratch3" / "rt-data" / "0770aba07e65"
    rt_c = tmp_path / "scratch3" / "rt-data" / "2e170cb11dd1"
    for rt in (rt_a, rt_b, rt_c):
        (rt / "tools").mkdir(parents=True)
        (rt / "tools/clock.py").write_text("# tool\n")
    target = tmp_path / "launch"
    assert launch(source, rt_a, target).returncode == 0
    stamp = target / ".rt_launch_ok"
    before = stamp.stat().st_mtime_ns
    result = launch(source, rt_b, target)                 # same sha, other path: reused
    assert result.returncode == 0, result.stderr
    assert stamp.stat().st_mtime_ns == before
    link = tmp_path / "source_alias"; link.symlink_to(source)
    assert launch(link, rt_b, target).returncode == 0     # same die tree through a symlink: reused
    result = launch(source, rt_c, target)                 # another sha: still refused
    assert result.returncode == 97 and "incompatible launch stamp" in result.stderr


# FLEET-OPS-R5 12-12 (COORD, varG4P): empty-glob stamp and stale reuse
import os


def launch_env(source, runtime, target, **env):
    script = Path(__file__).with_name("rt_launch_tree.sh")
    return subprocess.run(["bash", str(script), str(source), str(runtime), str(target)],
                          capture_output=True, text=True, env=dict(os.environ, **env))


def _tree(tmp_path, nphys):
    source = tmp_path / "source"
    runtime = tmp_path / "runtime"
    (source / "tools").mkdir(parents=True)
    (runtime / "tools").mkdir(parents=True)
    (runtime / "tools/clock.py").write_text("# rt\n")
    (source / "physical").mkdir()
    for i in range(nphys):
        (source / "physical" / ("p%d" % i)).mkdir()
    return source, runtime, tmp_path / "launch"


def test_thin_view_fails_closed_and_writes_no_stamp(tmp_path):
    source, runtime, target = _tree(tmp_path, 1)          # the view lists ONE entry (the varG4P empty glob case)
    r = launch_env(source, runtime, target, RT_LAUNCH_MIN_PHYSICAL="2")
    assert r.returncode == 97, r.stderr
    assert "unreadable or partial view" in r.stderr
    assert not target.exists() and not (tmp_path / "launch.tmp").exists()
    assert not list(tmp_path.glob("launch*/.rt_launch_ok"))


def test_thin_view_is_allowed_by_default_the_check_is_opt_in(tmp_path):
    source, runtime, target = _tree(tmp_path, 1)
    r = launch_env(source, runtime, target)
    assert r.returncode == 0, r.stderr
    assert (target / ".rt_launch_ok").is_file()


def test_complete_tree_is_reused_untouched(tmp_path):
    source, runtime, target = _tree(tmp_path, 5)
    assert launch_env(source, runtime, target).returncode == 0
    stamp = target / ".rt_launch_ok"
    before = (stamp.stat().st_mtime_ns, stamp.stat().st_ino)
    r = launch_env(source, runtime, target)
    assert r.returncode == 0 and (stamp.stat().st_mtime_ns, stamp.stat().st_ino) == before
    assert "stale" not in r.stderr


def test_stamped_but_partial_tree_is_rebuilt_not_reused(tmp_path):
    source, runtime, target = _tree(tmp_path, 5)
    assert launch_env(source, runtime, target).returncode == 0
    for name in ("p1", "p2", "p3"):                        # a half-built tree that still carries the stamp
        (target / "physical" / name).unlink()
    assert len(list((target / "physical").iterdir())) == 2
    r = launch_env(source, runtime, target)
    assert r.returncode == 0, r.stderr
    assert "stale launch tree" in r.stderr
    assert len(list((target / "physical").iterdir())) >= 5
    assert (target / ".rt_launch_ok").is_file()


def test_existing_stamped_tree_is_not_reused_when_the_view_turns_empty(tmp_path):
    source, runtime, target = _tree(tmp_path, 5)
    assert launch_env(source, runtime, target).returncode == 0
    for i in range(1, 5):
        (source / "physical" / ("p%d" % i)).rmdir()        # the view now shows a single entry
    r = launch_env(source, runtime, target, RT_LAUNCH_MIN_PHYSICAL="3")
    assert r.returncode == 97 and "unreadable or partial view" in r.stderr
