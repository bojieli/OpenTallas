"""KIT-COPY 12-25 (COORD): a start that fails on host B left no kit on host A, where it had been generated (r8c9cba7ae and two more).  The driver ran on A and took
itself for the hub.  Here the shell of kit_wave runs for real: every host is a folder, `ssh HOST` a shim that maps the kit folder and the machine-id into it."""
import os
import subprocess
from types import SimpleNamespace

import pytest

import kit_wave as KW

A, B, HUB = "epyc7", "epyc13", "intel2"


@pytest.fixture
def fleet(tmp_path, monkeypatch):
    """the driver's own folder is the kit path W; ssh to another host works in that host's folder; the driver's machine-id is the real one"""
    bind = tmp_path / "bin"
    bind.mkdir()
    st = SimpleNamespace(tmp=tmp_path, log=[])

    def drive_from(me):
        st.me, st.W = me, str(tmp_path / me / "w")
        (bind / "ssh").write_text(f"""#!/bin/bash
while [ $# -gt 0 ]; do case "$1" in -o) shift 2;; -*) shift;; *) break;; esac; done
h=$1; shift; [ -e {tmp_path}/down_$h ] && exit 255
c="$*"; [ "$h" = {me} ] || c=$(python3 -I -c 'import sys; c, a, b, h = sys.argv[1:]; print(c.replace(a, b).replace("/etc/machine-id", h))' "$c" {tmp_path}/{me}/ {tmp_path}/$h/ {tmp_path}/$h/machine-id)
exec bash -c "$c"
""")
        (bind / "ssh").chmod(0o755)
    for h in (A, B, HUB):
        (tmp_path / h).mkdir()
        (tmp_path / h / "machine-id").write_text(f"id-{h}\n")
    d = tmp_path / ".local" / "bin" / "ot-delete"
    d.parent.mkdir(parents=True)
    d.write_text(f"#!/bin/bash\n[ -e {tmp_path}/refuse ] && {{ echo \"SKIP $1: in use\"; exit 0; }}\nrm -r -- \"$1\"; echo \"$1\" >> {tmp_path}/deleted\n")
    d.chmod(0o755)
    monkeypatch.setenv("PATH", f"{bind}:{os.environ['PATH']}")
    monkeypatch.setenv("HOME", str(tmp_path))
    drive_from(HUB)
    st.drive_from = drive_from

    def run(stage, argv, idempotent=False):
        st.log.append(stage)
        p = subprocess.run(argv, capture_output=True, text=True)
        return p.returncode, p.stdout + p.stderr
    st.run = run

    def kit(h, files=None):
        g = tmp_path / h / "w" / "gen" / "T"
        g.mkdir(parents=True)
        for n, t in (files or {"config.mk": "x", "kit dir.v": "y"}).items():
            (g / n).write_text(t)
        return g
    st.kit = kit
    st.gen = lambda h: tmp_path / h / "w" / "gen"
    return st


def drop(f, x, made, G=A):
    return KW.drop_copy(f.run, f.W, x, G, HUB, "/spec", made, f"clean_{x}")


def test_a_proven_copy_of_this_run_goes_through_ot_delete(fleet):
    f = fleet
    f.kit(A), f.kit(B)
    why = drop(f, B, {B})
    assert why == "" and not f.gen(B).exists() and f.gen(A).exists()
    assert (f.tmp / "deleted").exists()


def test_the_driver_on_the_generation_host_keeps_the_kit(fleet):
    """the fault: the clean step for the hub ran on the driver's host, which was the generation host"""
    f = fleet
    f.drive_from(A)
    f.kit(A)
    why = drop(f, HUB, {HUB})
    assert "SAME_MACHINE" in why and (f.gen(A) / "T" / "config.mk").exists() and not (f.tmp / "deleted").exists()


@pytest.mark.parametrize("case", ["not made", "one file more", "other content", "source gone", "source down", "no machine-id", "ot-delete refuses", "empty copy", "unreadable file"])
def test_anything_unproven_keeps_the_copy(fleet, case):
    f = fleet
    f.kit(A), f.kit(B)
    made = {B}
    if case == "not made":
        made = set()
    elif case == "one file more":
        (f.gen(B) / "T" / "3_place.odb").write_text("only here")
    elif case == "other content":
        (f.gen(B) / "T" / "config.mk").write_text("z")
    elif case == "source gone":
        f.gen(A).rename(f.tmp / "moved")
    elif case == "source down":
        (f.tmp / f"down_{A}").write_text("")
    elif case == "no machine-id":
        (f.tmp / A / "machine-id").write_text("")
    elif case == "ot-delete refuses":
        (f.tmp / "refuse").write_text("")
    elif case == "empty copy":
        for p in (f.gen(B) / "T").iterdir():
            p.unlink()
    elif case == "unreadable file":
        (f.gen(B) / "T" / "config.mk").chmod(0)
    assert drop(f, B, made) and f.gen(B).exists() and not (f.tmp / "deleted").exists()


def test_a_copy_onto_an_older_kit_loses_nothing_and_is_not_taken_as_made_here(fleet):
    f = fleet
    f.kit(A, {"config.mk": "new kit"})
    old = f.kit(B, {"config.mk": "old", "3_place.odb": "placed here only"})
    f.drive_from(B)
    cmd = KW.sync_kit_cmd(f.W, HUB, HUB, f"{f.tmp}/{A}/w/gen/", "S")
    p = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    assert "KW_COPY_NEW" not in p.stdout and (old / "config.mk").read_text() == "new kit" and not (old / "3_place.odb").exists()
    kept = f.tmp / B / "w" / "gen.replaced_S" / "T"
    assert (kept / "3_place.odb").read_text() == "placed here only" and (kept / "config.mk").read_text() == "old"


def test_a_first_copy_says_so(fleet):
    f = fleet
    f.kit(A)
    f.drive_from(B)
    cmd = KW.sync_kit_cmd(f.W, HUB, HUB, f"{f.tmp}/{A}/w/gen/", "S")
    p = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True)
    assert p.returncode == 0 and "KW_COPY_NEW" in p.stdout and (f.gen(B) / "T" / "config.mk").exists() and not (f.tmp / B / "w" / "gen.replaced_S").exists()


# the whole driver, with faked commands ---------------------------------------------------------------------------------------------------
def drive(monkeypatch, tmp_path, answer, **over):
    import json

    import test_kit_wave_clean as C
    calls = []
    base = C.fake_run_factory(calls, run_rc=over.pop("run_rc", 0))

    def fake(argv, **kw):
        s = " ".join(argv)
        a = answer(argv, s)
        if a is not None:
            calls.append(s)
            return SimpleNamespace(returncode=a[0], stdout=a[1], stderr="")
        r = base(argv, **kw)
        if "KW_RT_MIRROR" in s:
            r.stdout = "KW_RT_MIRROR_HAVE\n"
        return r
    monkeypatch.setattr(KW.subprocess, "run", fake)
    monkeypatch.setattr(KW, "hold_generation_directory", lambda *_: C.contextlib.nullcontext(SimpleNamespace(poll=lambda: None)))
    monkeypatch.setattr(KW.time, "sleep", lambda _s: None)
    p = C.spec(tmp_path, over.pop("gen_host", A))
    sp = json.loads(p.read_text())
    sp.update(over)
    p.write_text(json.dumps(sp))
    rc = KW.run_item(p)
    return rc, calls, json.loads((tmp_path / "result.json").read_text())


def lacks_tree(host):
    return lambda argv, s: (97, f"KW_RT_TOOLS FAIL: die tree /src missing on {host}\n") if argv[0] in ("ssh", "timeout") and f" {host} " in f" {s} " and "rt_launch_tree.sh" in s else None


def test_a_place_host_without_the_tree_stops_before_the_kit_is_generated(monkeypatch, tmp_path, capsys):
    rc, calls, res = drive(monkeypatch, tmp_path, lacks_tree("epyc13"), hosts=["epyc13"], tools_rt="/rt/0123456789ab", tools_sha="0" * 40)
    assert rc and res["stage"] == "place_host" and "die tree /src missing on epyc13" in str(res)
    assert not [c for c in calls if "gen_phys.py" in c or "run_kit.sh" in c]


def test_one_good_place_host_is_enough_and_the_other_is_dropped(monkeypatch, tmp_path, capsys):
    rc, calls, res = drive(monkeypatch, tmp_path, lacks_tree("epyc13"), hosts=["epyc13", "epyc2"], tools_rt="/rt/0123456789ab", tools_sha="0" * 40)
    out = capsys.readouterr().out
    assert res["stage"] != "place_host" and "KW_PLACE_HOST epyc13 dropped" in out
    place = [c for c in calls if "run_kit.sh" in c and " place " in c and "--hosts" in c]
    assert place and all("epyc13" not in c.split("--hosts ")[1].split()[0] for c in place)


def test_a_place_host_that_does_not_answer_is_kept(monkeypatch, tmp_path, capsys):
    def silent(argv, s):
        return (255, "ssh: timeout") if lacks_tree("epyc13")(argv, s) else None
    rc, calls, res = drive(monkeypatch, tmp_path, silent, hosts=["epyc13"], tools_rt="/rt/0123456789ab", tools_sha="0" * 40)
    assert res["stage"] != "place_host" and "did not answer" in capsys.readouterr().out


@pytest.mark.parametrize("clean", ["1", None])
@pytest.mark.parametrize("run_rc", [0, 97])
def test_a_start_from_the_generation_host_never_removes_its_kit(monkeypatch, tmp_path, clean, run_rc):
    """r8c9cba7ae: generated on epyc7 by a driver on epyc7 (hub intel2), place on epyc13 failed with 97; the clean step for "intel2" ran on epyc7"""
    monkeypatch.setenv("OT_KW_CLEAN", clean) if clean else monkeypatch.delenv("OT_KW_CLEAN", raising=False)
    same = lambda argv, s: (5, "KW_COPY_SAME_MACHINE\n") if "KW_COPY_UNPROVEN" in s else None      # noqa: E731
    rc, calls, res = drive(monkeypatch, tmp_path, same, hosts=["epyc2"], run_rc=run_rc)
    i = next(i for i, c in enumerate(calls) if "rsync -a --delete" in c)
    assert [c for c in calls[i:] if "run_kit.sh" in c]
    assert not [c for c in calls[i:] if "rm -rf /w/gen" in c or "ot-delete /w/gen" in c]
