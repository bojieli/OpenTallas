"""12-25/26: kit_link_same.py links the byte-identical step databases of one idle kit and leaves everything uncertain alone."""
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_link_same as K  # noqa: E402

STEPS = ["1_synth", "2_4_floorplan_pdn", "2_floorplan", "3_3_place_gp", "3_5_place_dp", "3_place", "4_1_cts", "4_cts", "5_1_grt", "5_2_route", "5_3_fillcell",
         "5_route", "6_final"]
SAME = {"2_floorplan": "2_4_floorplan_pdn", "3_place": "3_5_place_dp", "4_cts": "4_1_cts", "5_route": "5_3_fillcell"}


class Host:
    """docker, systemctl and make as the tool sees them"""

    def __init__(self):
        self.containers, self.state, self.plans, self.calls, self.ps_rc, self.on_make = {}, "inactive", ["same"], 0, 0, None

    def __call__(self, cmd, timeout=0):
        out = lambda s="", rc=0, e="": SimpleNamespace(stdout=s, stderr=e, returncode=rc)  # noqa: E731
        if cmd[:2] == ["docker", "ps"]:
            return out("\n".join(self.containers), self.ps_rc)
        if cmd[:2] == ["docker", "inspect"]:
            return out("\n".join("/%s\ttrue\t%s" % (c, json.dumps(m)) for c, m in self.containers.items()))
        if cmd[0] == "systemctl":
            return out(self.state + "\n")
        if cmd[:2] == ["docker", "run"]:
            assert any(x.endswith(":/work:ro") for x in cmd) and "make -n" in cmd[-1]
            self.calls += 1
            if self.on_make:
                self.on_make(self.calls)
            return out(self.plans[min(self.calls, len(self.plans)) - 1])
        raise AssertionError(cmd)


@pytest.fixture
def kit(tmp_path):
    k = tmp_path / "gen" / "u"
    r = k / "run/results/asap7/dp_u/base"
    r.mkdir(parents=True)
    (k / "config.mk").write_text("x\n")
    for i, s in enumerate(STEPS):
        f = r / (s + ".odb")
        f.write_bytes((SAME.get(s, s) + "-data").encode() * 50)
        os.utime(f, ns=(0, (1000 + i) * 10**9))
    holds, proc = tmp_path / "paths.d", tmp_path / "proc"
    holds.mkdir(), proc.mkdir()
    (holds / "a.txt").write_text("# list\n/srv/elsewhere\twhy\n")
    return SimpleNamespace(k=k, r=r, holds=holds, proc=proc, host=Host(), tmp=tmp_path, said=[], keep=lambda: ({"0" * 64: "KV/other"}, None))


def go(x, apply=True):
    return K.work(str(x.k), apply, run=x.host, proc=str(x.proc), me=(), say=x.said.append, holds=str(x.holds), keep=lambda: x.keep())


def cut(x):
    return K.split(str(x.k), run=x.host, proc=str(x.proc), me=(), say=x.said.append, holds=str(x.holds))


def states(x):
    f = x.k / K.RECORD
    return [json.loads(ln)["state"] for ln in f.read_text().splitlines()] if f.exists() else []


def ino(x, s):
    return os.stat(x.r / (s + ".odb")).st_ino


def snap(x):
    return {f.name: (f.stat().st_ino, f.stat().st_mtime_ns, f.stat().st_nlink, f.read_bytes()) for f in sorted(x.r.iterdir())}


def refused(x, word):
    before = snap(x)
    with pytest.raises(K.Refused, match=word):
        go(x)
    assert {n: v for n, v in snap(x).items()} == before


def process(x, pid="77", cmd="sleep", fd=None, cwd="/", maps=""):
    d = x.proc / pid
    (d / "fd").mkdir(parents=True)
    (d / "cmdline").write_bytes(cmd.replace(" ", "\0").encode())
    (d / "maps").write_text(maps)
    os.symlink(cwd, d / "cwd")
    if fd:
        os.symlink(fd, d / "fd/3")


def test_dry_run_changes_nothing_and_tells_sha_and_size(kit):
    before = snap(kit)
    r = go(kit, apply=False)
    assert (r["pairs"], r["linked"]) == (4, 0) and r["bytes"] == sum((kit.r / (s + ".odb")).stat().st_size for s in SAME)
    assert snap(kit) == before and not (kit.k / K.RECORD).exists() and kit.host.calls == 0
    assert sum(K.sha(kit.r / (s + ".odb")) in "\n".join(kit.said) for s in SAME) == 4


def test_apply_links_the_four_pairs_and_records_them(kit):
    before = snap(kit)
    assert go(kit)["linked"] == 4 and kit.host.calls == 2
    after = snap(kit)
    assert list(after) == list(before)
    for c, s in SAME.items():
        assert ino(kit, c) == ino(kit, s) == before[s + ".odb"][0]
        assert after[s + ".odb"][1] == before[s + ".odb"][1]                       # the source keeps its time
    assert {n: v[3] for n, v in after.items()} == {n: v[3] for n, v in before.items()}
    assert states(kit) == ["planned"] * 4 + ["linked"] * 4
    rec = [json.loads(ln) for ln in (kit.k / K.RECORD).read_text().splitlines()][4:]
    for q in rec:
        n = os.path.basename(q["copy"])
        assert q["inode_before"] == before[n][0] and q["inode_now"] == after[n][0] and q["size"] == len(after[n][3]) and q["sha256"] == K.sha(q["copy"])
    assert go(kit)["linked"] == 0                                                   # a second call finds nothing


def test_one_differing_byte_is_not_linked(kit):
    f = kit.r / "4_cts.odb"
    t = f.stat().st_mtime_ns
    b = bytearray(f.read_bytes())
    b[100] ^= 1
    f.write_bytes(b)
    os.utime(f, ns=(0, t))
    assert go(kit)["linked"] == 3 and ino(kit, "4_cts") != ino(kit, "4_1_cts") and f.read_bytes() == bytes(b)
    assert "different content" in "\n".join(kit.said)


@pytest.mark.parametrize("case", ["reader missing", "reader older", "copy older", "size", "symlink", "third name", "empty", "copy of 5_2"])
def test_pairs_left_alone(kit, case):
    s, c = kit.r / "3_5_place_dp.odb", kit.r / "3_place.odb"
    if case == "reader missing":
        (kit.r / "4_1_cts.odb").write_bytes(b"")
    elif case == "reader older":
        os.utime(kit.r / "4_1_cts.odb", ns=(0, 10**9))
    elif case == "copy older":
        os.utime(c, ns=(0, 10**9))
    elif case == "size":
        c.write_bytes(c.read_bytes() + b"x")
        os.utime(c, ns=(0, 1005 * 10**9))
    elif case == "symlink":
        for f, n in ((s, "a1"), (c, "a2")):                                       # both links, equally long
            f.rename(kit.tmp / n)
            f.symlink_to(kit.tmp / n)
            os.utime(f, ns=(0, 1004 * 10**9), follow_symlinks=False)
    elif case == "third name":
        os.link(s, kit.tmp / "third")
    elif case == "empty":
        for f in (s, c):
            t = f.stat().st_mtime_ns
            f.write_bytes(b"")
            os.utime(f, ns=(0, t))
    else:
        s, c = kit.r / "5_3_fillcell.odb", kit.r / "5_route.odb"
        (kit.r / "5_2_route.odb").write_bytes(s.read_bytes())
    go(kit)
    assert os.lstat(s).st_ino != os.lstat(c).st_ino


@pytest.mark.parametrize("case,word", [("open", "open"), ("cwd", "open"), ("mapped", "maps"), ("named", "names the kit"), ("mount", "mounted"), ("mount above", "mounted"),
                                       ("mount part", "mounted"), ("no docker", "docker"), ("job", "is active"), ("job unreadable", "no readable unit"),
                                       ("no config", "not a kit")])
def test_a_kit_in_use_is_refused(kit, case, word):
    f = str(kit.r / "1_synth.odb")
    if case == "open":
        process(kit, fd=f)
    elif case == "cwd":
        process(kit, cwd=str(kit.k / "run"))
    elif case == "mapped":
        process(kit, maps="7f00-7f01 r--p 00000000 08:01 12   %s\n" % f)
    elif case == "named":
        process(kit, cmd="bash run_kit.sh %s" % kit.k)
    elif case.startswith("mount"):
        src = {"mount": kit.k, "mount above": kit.k.parent, "mount part": kit.k / "run"}[case]
        kit.host.containers["c1"] = [dict(Source=str(src), RW=case == "mount above")]
    elif case == "no docker":
        kit.host.ps_rc = 1
    elif case.startswith("job"):
        (kit.k / "ot-run.job.json").write_text(json.dumps(dict(unit="oth-1" if case == "job" else "a b")))
        kit.host.state = "active"
    else:
        (kit.k / "config.mk").unlink()
    refused(kit, word)


def test_other_kits_and_ended_jobs_do_not_refuse(kit):
    process(kit, cmd="bash run_kit.sh %s2" % kit.k, fd=str(kit.k) + "2/x", cwd="/tmp")
    kit.host.containers["c1"] = [dict(Source=str(kit.k) + "2", RW=True), dict(Source=str(kit.tmp), RW=False)]
    (kit.k / "ot-run.job.json").write_text(json.dumps(dict(unit="oth-1")))
    assert go(kit)["linked"] == 4


@pytest.mark.parametrize("where", ["k/.keep_stage_odbs", "k/.keep", "r/.keep-x", "above/.ot-keep-until", "k/.fork.json"])
def test_a_keep_marker_refuses(kit, where):
    base = {"k": kit.k, "r": kit.r, "above": kit.tmp / "gen"}[where.split("/")[0]]
    m = base / where.split("/")[1]
    m.write_text("")
    before = {s: ino(kit, s) for s in STEPS}
    with pytest.raises(K.Refused, match="keep marker"):
        go(kit)
    assert before == {s: ino(kit, s) for s in STEPS}


def test_a_hold_entry_refuses(kit):
    for p in (kit.k, kit.tmp / "gen", kit.r / "6_final.odb"):
        (kit.holds / "b.txt").write_text("%s\tCOUNT\n" % p)
        refused(kit, "hold entry")
    (kit.holds / "b.txt").write_text("%s2\tCOUNT\n" % kit.k)
    assert go(kit, apply=False)["pairs"] == 4
    for f in kit.holds.iterdir():
        f.unlink()
    refused(kit, "no hold list")


def test_an_eco_input_is_refused(kit):
    new = kit.tmp / "eco/in"
    new.mkdir(parents=True)
    kit.k.rename(new / "u")
    kit.k, kit.r = new / "u", new / "u/run/results/asap7/dp_u/base"
    refused(kit, "eco input")


def test_a_changed_make_plan_takes_everything_back(kit):
    before = snap(kit)
    kit.host.plans = ["one", "two"]
    with pytest.raises(K.Refused, match="make would"):
        go(kit)
    after = snap(kit)
    assert {n: v[1:] for n, v in after.items()} == {n: v[1:] for n, v in before.items()}
    assert states(kit) == ["planned"] * 4 + ["undone"] * 4 and "UNDONE" in kit.said[-1]


def test_a_change_between_reading_and_linking_is_seen(kit):
    f = kit.r / "4_cts.odb"

    def change(n):
        if n == 1:
            t = f.stat().st_mtime_ns
            f.write_bytes(f.read_bytes()[:-1] + b"X")
            os.utime(f, ns=(0, t))
    kit.host.on_make = change
    with pytest.raises(K.Refused, match="changed before"):
        go(kit)
    assert f.read_bytes().endswith(b"X") and all(ino(kit, c) != ino(kit, s) for c, s in SAME.items())


def test_a_user_who_comes_before_the_link_is_seen(kit):
    kit.host.on_make = lambda n: n == 1 and process(kit, fd=str(kit.r / "3_place.odb"))
    with pytest.raises(K.Refused, match="open"):
        go(kit)
    assert all(ino(kit, c) != ino(kit, s) for c, s in SAME.items())


def test_a_foreign_file_under_the_temporary_name_is_not_replaced(kit):
    t = kit.r / ("2_floorplan.odb" + K.TMP)
    t.write_text("someone's")
    with pytest.raises(K.Refused, match="not ours"):
        go(kit)
    assert t.read_text() == "someone's" and ino(kit, "2_floorplan") != ino(kit, "2_4_floorplan_pdn")


def test_a_step_that_renames_its_output_leaves_the_partner_alone(kit):
    go(kit)
    old = (kit.r / "4_1_cts.odb").read_bytes()
    n = kit.r / "new"
    n.write_bytes(b"rerun")
    os.replace(n, kit.r / "4_1_cts.odb")
    assert (kit.r / "4_cts.odb").read_bytes() == old


def test_the_tool_deletes_nothing():
    src = Path(K.__file__).read_text()
    assert not [w for w in ("unlink", "os.remove", "rmtree", "truncate", '"rm"') if w in src]


def test_exit_codes(kit):
    p = subprocess.run([sys.executable, K.__file__, str(kit.k / "none")], capture_output=True, text=True)
    assert p.returncode == 3 and "REFUSED" in p.stdout


# ---- review of 12-26: COUNT's keep list, in-place writers, a kill between link and record, a kit named through a symbolic link ----
def test_a_database_on_the_keep_list_is_not_linked(kit):
    x = K.sha(kit.r / "5_route.odb")
    kit.keep = lambda: ({x: "S81/unit"}, None)
    assert go(kit)["linked"] == 3 and ino(kit, "5_route") != ino(kit, "5_3_fillcell") and ino(kit, "4_cts") == ino(kit, "4_1_cts")
    assert any("5_route.odb: on COUNT's keep list (S81/unit" in t for t in kit.said)


def test_apply_without_a_usable_list_is_refused_and_a_dry_run_says_so(kit):
    kit.keep = lambda: (None, "the keep list is 90 min old")
    refused(kit, "keep list can't be used: the keep list is 90 min old")
    assert kit.host.calls == 0 and not states(kit)
    assert go(kit, apply=False)["pairs"] == 4 and any("--apply would be refused" in t for t in kit.said)


@pytest.mark.parametrize("late", ["listed", "gone"])
def test_the_list_is_asked_again_before_every_link(kit, late):
    x, n = K.sha(kit.r / "3_place.odb"), [0]

    def keep():
        n[0] += 1
        return ({"0" * 64: "o"}, None) if n[0] < 3 else (({x: "u"}, None) if late == "listed" else (None, "damaged"))
    kit.keep = keep
    with pytest.raises(K.Refused, match="keep list"):
        go(kit)
    assert all(ino(kit, c) != ino(kit, s) for c, s in SAME.items()) and states(kit) == ["planned", "undone"]


def lists(tmp_path, monkeypatch, rows, age=0, damage=False):
    f = tmp_path / "keep.tsv"
    body = [K.keep_dbs.HEAD % (int(time.time()) - age, len(rows))] + ["keep\t%s\t5\tHEAD/u" % r for r in rows] + ["release\t%s\th:/a" % r for r in rows] + ["# end", ""]
    f.write_text("\n".join(body[:-2] if damage else body))
    monkeypatch.setattr(K.keep_dbs, "LOCAL", str(f))
    monkeypatch.setattr(K.keep_dbs, "SEEN", str(tmp_path / "seen"))
    monkeypatch.setattr(K.keep_dbs, "MAX_AGE_S", 3600)                             # conftest.py raises it for the other tests


def test_the_real_list_file_is_read_and_a_release_changes_nothing(tmp_path, monkeypatch):
    lists(tmp_path, monkeypatch, ["a" * 64])
    assert K.keep_list() == ({"a" * 64: "HEAD/u"}, None)


@pytest.mark.parametrize("bad", ["missing", "old", "damaged", "empty"])
def test_a_missing_old_damaged_or_empty_list_is_no_list(tmp_path, monkeypatch, bad):
    lists(tmp_path, monkeypatch, [] if bad == "empty" else ["a" * 64], age=4000 if bad == "old" else 0, damage=bad == "damaged")
    if bad == "missing":
        monkeypatch.setattr(K.keep_dbs, "LOCAL", str(tmp_path / "none"))
    rows, why = K.keep_list()
    assert rows is None and why


def test_the_plan_is_on_disk_before_the_first_link(kit, monkeypatch):
    def killed(a, b):
        assert states(kit) == ["planned"]
        raise KeyboardInterrupt
    monkeypatch.setattr(K, "link", killed)
    with pytest.raises(KeyboardInterrupt):
        go(kit)
    assert states(kit)[0] == "planned"


def test_split_gives_the_copies_their_own_file_and_time_back(kit):
    before = snap(kit)
    go(kit)
    assert cut(kit) == 4 and states(kit)[-4:] == ["split"] * 4
    after = snap(kit)
    assert {n: v[1:] for n, v in after.items()} == {n: v[1:] for n, v in before.items()}
    with open(kit.r / "5_route.odb", "r+b") as f:                                  # an in-place writer after --split
        f.write(b"XX")
    assert (kit.r / "5_3_fillcell.odb").read_bytes() == before["5_3_fillcell.odb"][3]
    assert cut(kit) == 0


def test_split_refuses_a_kit_in_use_and_a_full_disk(kit, monkeypatch):
    go(kit)
    process(kit, fd=str(kit.r / "3_place.odb"))
    with pytest.raises(K.Refused, match="open"):
        cut(kit)
    (kit.proc / "77").rename(kit.tmp / "gone")
    monkeypatch.setattr(K.shutil, "disk_usage", lambda p: SimpleNamespace(free=K.SPARE))
    with pytest.raises(K.Refused, match="free space"):
        cut(kit)
    assert all(ino(kit, c) == ino(kit, s) for c, s in SAME.items())


def test_a_process_that_names_the_kit_through_the_given_link_is_seen(kit):
    ln = kit.tmp / "short"
    ln.symlink_to(kit.k)
    process(kit, cmd="bash wait.sh %s" % ln)
    with pytest.raises(K.Refused, match="names the kit"):
        K.work(str(ln), True, run=kit.host, proc=str(kit.proc), me=(), say=kit.said.append, holds=str(kit.holds), keep=kit.keep)
    assert all(ino(kit, c) != ino(kit, s) for c, s in SAME.items())
