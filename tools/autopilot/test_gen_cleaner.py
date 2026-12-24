"""gen_cleaner: real execution in temp dirs.  Two fake hosts (src = PLACE host, dst = gen host) are directories; a stub `ssh` maps /srv/... paths into
<base>/<host>/srv/... (commands and stdin in, paths in the output mapped back); a stub ot-delete removes or refuses."""
import hashlib, json, os, stat, subprocess, sys, time
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_cleaner as GC

ROOT = "/srv/opentallas-scratch2"
WORK = f"{ROOT}/claude/lane/unit_1"
ATT = "/att/a1"
ODB = b"x" * 70000

SSH_STUB = r'''#!/bin/bash
# stub ssh: args: [-o X]... HOST CMD ; BASE env = fake host roots
while [ "$1" = "-o" ]; do shift 2; done
host="$1"; shift
rw() { sed "s#/srv/#$BASE/$host/srv/#g"; }
unrw() { sed "s#$BASE/$host/srv/#/srv/#g"; }
cmd=$(printf '%s' "$*" | rw)
inp=$(cat | rw)
printf '%s\n' "$inp" | bash -c "$cmd" 2> >(unrw >&2) | unrw
exit ${PIPESTATUS[1]}
'''
DEL_STUB = r'''#!/bin/bash
[ "$1" = "--" ] && shift
if [ -e "$STUB_REFUSE" ] ; then echo "SKIP $1: live ot-run client"; exit 0; fi
rm -rf "$1" && echo "DELETED $1"
'''


def tree_of(p):
    out = {}
    for r, ds, fs in os.walk(p):
        for f in fs:
            fp = os.path.join(r, f)
            out[fp] = hashlib.sha256(open(fp, "rb").read()).hexdigest()
        for d in ds:
            out[os.path.join(r, d) + "/"] = ""
    return out


def mk_copy(base, host, work=WORK, odb=ODB, route=False, age_h=48, with_odb=True, runkit=True):
    g = Path(base) / host / work.lstrip("/") / "gen"
    k = g / "unit_1" / "run/results/asap7/dp_u/base"
    k.mkdir(parents=True, exist_ok=True)
    if runkit:
        (g / "run_kit.sh").write_text("#!/bin/sh\n")
    if with_odb:
        (k / "3_place.odb").write_bytes(odb)
    if route:
        (k / "5_2_route.odb").write_bytes(b"r")
    t = time.time() - age_h * 3600
    for r, ds, fs in os.walk(g):
        for f in fs:
            os.utime(os.path.join(r, f), (t, t))
    return g


@pytest.fixture
def env(tmp_path, monkeypatch):
    base = tmp_path / "hosts"
    base.mkdir()
    ssh = tmp_path / "ssh"; ssh.write_text(SSH_STUB); ssh.chmod(0o755)
    dl = tmp_path / "ot-delete"; dl.write_text(DEL_STUB); dl.chmod(0o755)
    monkeypatch.setenv("BASE", str(base))
    monkeypatch.setenv("STUB_REFUSE", str(tmp_path / "refuse"))
    att = tmp_path / "att"; att.mkdir()
    (att / "spec.json").write_text(json.dumps({"work": WORK, "gen_host": "dst", "hub": "hubx", "hosts": ["src"], "item": "unit_1"}))
    state = tmp_path / "state.json"

    def write_state(extra=None, status="FAIL", started=None):
        items = {"k1": {"die": "d", "item": "unit_1", "status": status, "dir": str(att), "started": started or time.time() - 100 * 3600}}
        items.update(extra or {})
        state.write_text(json.dumps({"items": items}))
    write_state()

    def run(*extra, apply=False):
        a = ["--state", str(state), "--root", ROOT, "--ssh-cmd", str(ssh), "--ot-delete", str(dl), "--host", "src", "--local-name", "hubx",
             "--json", str(tmp_path / "out.json")] + list(extra) + (["--apply"] if apply else [])
        rc = GC.main(a)
        return json.loads((tmp_path / "out.json").read_text())

    class E:
        pass
    e = E(); e.base, e.run, e.write_state, e.tmp, e.att = base, run, write_state, tmp_path, att
    return e


def good(e, **k):
    src = mk_copy(e.base, "src", **{x: v for x, v in k.items() if x in ("age_h", "odb", "with_odb", "runkit")})
    mk_copy(e.base, "dst", route=k.get("route", True), odb=k.get("dst_odb", ODB), with_odb=k.get("dst_with_odb", True))
    return src


def row(res):
    assert len(res["rows"]) == 1, res
    return res["rows"][0]


def test_dry_run_lists_and_deletes_nothing(env):
    src = good(env)
    before = tree_of(env.base)
    r = row(env.run())
    assert r["decision"] == "DELETE" and r["path"] == f"{WORK}/gen" and r["host"] == "src" and r["route"] == "past-route"
    assert tree_of(env.base) == before and src.exists()


def test_apply_deletes_exact_path_only(env):
    src = good(env)
    r = row(env.run(apply=True))
    assert r["decision"] == "DELETED"
    assert not src.exists() and src.parent.exists()               # only gen/, not its parent
    assert (env.base / "dst" / WORK.lstrip("/") / "gen" / "run_kit.sh").exists()   # the gen host copy stays


def test_superseded_without_route(env):
    src = good(env, route=False)
    r = row(env.run()); assert r["decision"] == "KEEP" and r["route"] == "not-past-route"
    att2 = env.tmp / "att2"; att2.mkdir()
    (att2 / "spec.json").write_text(json.dumps({"work": "/srv/opentallas-scratch2/claude/lane/unit_2", "gen_host": "dst", "hub": "hubx", "hosts": []}))
    env.write_state({"k2": {"die": "d", "item": "unit_1", "status": "FAIL", "dir": str(att2), "started": time.time() - 10}})
    r = row(env.run()); assert r["decision"] == "DELETE" and r["route"] == "superseded"


def test_sha_differs_kept(env):
    good(env, dst_odb=b"y" * 70000)
    r = row(env.run(apply=True)); assert r["decision"] == "KEEP" and "different" in r["reason"]
    assert (env.base / "src" / WORK.lstrip("/") / "gen").exists()


def test_sha_missing_at_destination_kept(env):
    good(env, dst_with_odb=False)
    r = row(env.run(apply=True)); assert r["decision"] == "KEEP" and "not proven" in r["reason"]


def test_no_odb_on_source_kept(env):
    good(env, with_odb=False)
    r = row(env.run(apply=True)); assert r["decision"] == "KEEP" and "no 3_place.odb" in r["reason"]


def test_too_young_kept(env):
    src = good(env, age_h=2)
    r = row(env.run(apply=True)); assert r["decision"] == "KEEP" and "too young" in r["reason"] and src.exists()


def test_age_is_newest_file_not_dir(env):
    src = good(env)
    (src / "unit_1" / "fresh.log").write_text("now")               # one new file in an old tree
    r = row(env.run()); assert r["decision"] == "KEEP" and "too young" in r["reason"]


def test_not_past_route_not_superseded_kept(env):
    src = good(env, route=False)
    r = row(env.run(apply=True)); assert r["decision"] == "KEEP" and "not past detail route" in r["reason"] and src.exists()


def test_path_outside_root_refused(env):
    src = good(env)
    GC.main(["--state", str(env.tmp / "state.json"), "--root", "/srv/opentallas-scratch", "--ssh-cmd", str(env.tmp / "ssh"),
                   "--ot-delete", str(env.tmp / "ot-delete"), "--host", "src", "--local-name", "hubx", "--json", str(env.tmp / "o2.json"), "--apply"])
    rows = json.loads((env.tmp / "o2.json").read_text())["rows"]
    assert rows == [] and src.exists()                               # never even probed


def test_decide_refuses_outside_root_and_dotdot():
    for w in ("/etc/x", "/srv/opentallas-scratch2", "/srv/opentallas-scratch2/../etc", "/srv/opentallas-scratch2/a b", "/srv/opentallas-scratch2/a;rm"):
        d = GC.decide({"work": w, "gen_host": "dst", "status": "FAIL", "dir": "d", "die": "x", "item": "y", "started": 1}, "src", {}, {}, [], None, [ROOT], 1, 1e9)
        assert d[0] == "KEEP" and "outside" in d[1]


def test_ot_delete_refusal_kept(env):
    src = good(env)
    (env.tmp / "refuse").write_text("1")
    r = row(env.run(apply=True)); assert r["decision"] == "KEPT" and "live ot-run" in r["reason"] and src.exists()


def test_running_attempt_kept(env):
    good(env); env.write_state(status="RUNNING")
    r = row(env.run()); assert r["decision"] == "KEEP" and "RUNNING" in r["reason"]


def test_foreign_claim_kept(env):
    src = good(env)
    c = src.parent / ".kit_claim"; c.mkdir(); (c / "owner").write_text("/some/other/spec")
    r = row(env.run()); assert r["decision"] == "KEEP" and "claimed" in r["reason"]


def test_not_gen_layout_kept(env):
    good(env, runkit=False)
    r = row(env.run()); assert r["decision"] == "KEEP" and "layout" in r["reason"]


def test_failing_host_does_not_stop_others(env):
    good(env)
    env.write_state()
    spec = json.loads((env.att / "spec.json").read_text()); spec["hosts"] = ["bad", "src"]; (env.att / "spec.json").write_text(json.dumps(spec))
    badssh = env.tmp / "ssh2"
    badssh.write_text('#!/bin/bash\nwhile [ "$1" = "-o" ]; do shift 2; done\n[ "$1" = bad ] && { echo no route >&2; exit 255; }\nexec ' + str(env.tmp / "ssh") + ' "$@"\n'); badssh.chmod(0o755)
    GC.main(["--state", str(env.tmp / "state.json"), "--root", ROOT, "--ssh-cmd", str(badssh), "--ot-delete", str(env.tmp / "ot-delete"), "--local-name", "hubx",
             "--json", str(env.tmp / "o3.json")])
    out = json.loads((env.tmp / "o3.json").read_text())
    assert "bad" in out["host_errors"] and [r["decision"] for r in out["rows"]] == ["DELETE"]


def test_gen_host_copy_never_candidate(env):
    mk_copy(env.base, "dst", route=True)
    spec = json.loads((env.att / "spec.json").read_text()); spec["hosts"] = ["dst"]; (env.att / "spec.json").write_text(json.dumps(spec))
    GC.main(["--state", str(env.tmp / "state.json"), "--root", ROOT, "--ssh-cmd", str(env.tmp / "ssh"), "--ot-delete", str(env.tmp / "ot-delete"),
                   "--local-name", "hubx", "--json", str(env.tmp / "o4.json")])
    assert json.loads((env.tmp / "o4.json").read_text())["rows"] == []


class _KW:
    @staticmethod
    def copyback_verdict(a, b):
        return ""


def _decide(host="src", mtime=1.0, **over):
    rec = {"work": WORK, "gen_host": "dst", "status": "FAIL", "dir": "d", "die": "x", "item": "y", "started": 1}
    copy = {"layout": True, "claim": "", "mtime": mtime, "proof": "", "route": []}
    dst = {"proof": "", "route": ["r"]}
    return GC.decide(rec, host, copy, dst, [], _KW, [ROOT], 3600, 1e9)


def test_decide_gen_host_copy_kept():
    assert _decide(host="dst")[0] == "KEEP" and _decide()[0] == "DELETE"


def test_decide_unknown_mtime_kept():
    d = _decide(mtime=None)
    assert d[0] == "KEEP" and "unknown" in d[1]
