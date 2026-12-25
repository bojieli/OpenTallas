"""OPS-LANE 12-13 (COORD yes, OPTF): ot-run forwards OT_EXPORT_DIE / OT_EXPORT_ELEMENT / OT_EXPORT_KIND to the remote unit.
The remote command line is built from an allow-list of env words; the INDEX hints the auto-export hook reads (signoff.py auto_export_enqueue,
auto_export.py) were dropped, so a hand-started job's spool row got die null."""
import importlib.machinery
import importlib.util
import pathlib
import re
import subprocess

HERE = pathlib.Path(__file__).resolve().parent


def load():
    loader = importlib.machinery.SourceFileLoader("ot_run_export_env", str(HERE / "ot-run"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
    loader.exec_module(m)
    return m


def remote_of(m, monkeypatch):
    seen = {}

    class P:
        def __init__(self, argv, **kw):
            if "--tag " not in argv[-1]:
                self.stderr = iter([])
                return
            seen["remote"] = argv[-1]
            tag = argv[-1].split("--tag ")[1].split()[0]
            self.stderr = iter([f"OT_RUN_RTPIN {tag} /srv/opentallas-scratch2/claude/rt/aaaa11112222 current\n".encode()])

        def wait(self):
            return 255

        def kill(self):
            pass
    with monkeypatch.context() as mp:      # undone before the test runs its own subprocess
        mp.setattr(m.subprocess, "Popen", P)
        mp.setattr(m, "_OTS", None)
        m.run("h", 1, ["true"], quiet=True)
    return seen["remote"]


def test_export_hints_reach_the_job_shell(monkeypatch):
    m = load()
    monkeypatch.setenv("OT_EXPORT_DIE", "qwen_kvsys")
    monkeypatch.setenv("OT_EXPORT_ELEMENT", "kv3_hg_v1p6")
    monkeypatch.setenv("OT_EXPORT_KIND", "type")
    r = remote_of(m, monkeypatch)
    head = r[:r.index("/usr/local/bin/ot-heavy")]
    words = re.findall(r"\bOT_EXPORT_(?:DIE|ELEMENT|KIND)=\S+", head)
    assert sorted(words) == ["OT_EXPORT_DIE=qwen_kvsys", "OT_EXPORT_ELEMENT=kv3_hg_v1p6", "OT_EXPORT_KIND=type"]
    # dummy job: the words, applied as a prefix, are visible to the job command
    out = subprocess.run(["bash", "-c", " ".join(words) + ' bash -c \'echo "$OT_EXPORT_DIE $OT_EXPORT_ELEMENT $OT_EXPORT_KIND"\''],
                         capture_output=True, text=True).stdout.strip()
    assert out == "qwen_kvsys kv3_hg_v1p6 type"


def test_unset_adds_nothing_and_unsafe_values_are_dropped(monkeypatch):
    m = load()
    for k in ("OT_EXPORT_DIE", "OT_EXPORT_ELEMENT", "OT_EXPORT_KIND"):
        monkeypatch.delenv(k, raising=False)
    assert "OT_EXPORT_" not in remote_of(m, monkeypatch)
    monkeypatch.setenv("OT_EXPORT_DIE", "x; rm -rf /")
    monkeypatch.setenv("OT_EXPORT_ELEMENT", "$(id)")
    assert "OT_EXPORT_" not in remote_of(m, monkeypatch)
