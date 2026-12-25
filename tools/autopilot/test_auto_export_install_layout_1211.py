"""EXPORT-GATE 12-11: auto_export.py runs on the archive host from ~/bin/{ot-auto-export,fleet,die_plan} with ONLY the files auto_export_cron.sh installs.
A new repo-local import of auto_export.py that the cron script does not fetch broke every export pull (export_gate, 42 failed ticks)."""
import ast, os, re, shutil, subprocess, sys
from pathlib import Path

HERE = Path(os.path.dirname(os.path.abspath(__file__)))
TOOLS = HERE.parent
CRON = (HERE / "auto_export_cron.sh").read_text()


def local_modules():
    return {p.stem: p for d in ("autopilot", "fleet", "die_plan") for p in (TOOLS / d).glob("*.py")}


def repo_imports(path, seen=None):
    """repo-local modules imported (at any depth in the file) by path, transitively"""
    mods, seen = local_modules(), seen if seen is not None else {}
    tree = ast.parse(Path(path).read_text())
    guarded = {id(n) for t in ast.walk(tree) if isinstance(t, ast.Try) and any(
        isinstance(h.type, ast.Name) and h.type.id == "ImportError" for h in t.handlers) for b in t.body for n in ast.walk(b)}
    for node in ast.walk(tree):
        if id(node) in guarded:      # `try: import X / except ImportError:` has a fallback (detach: a copied-out file uses Popen)
            continue
        names = [a.name.split(".")[0] for a in node.names] if isinstance(node, ast.Import) else \
                [node.module.split(".")[0]] if isinstance(node, ast.ImportFrom) and node.module and not node.level else []
        for n in names:
            if n in mods and n not in seen and mods[n] != Path(path):
                seen[n] = mods[n]
                repo_imports(mods[n], seen)
    return seen


def fetched():
    """dst names the cron script fetches: fetch "$snapshot" <dir>/<file>.py <dst>"""
    return set(re.findall(r'fetch "\$snapshot" \S+\.py (?:[\w-]+/)?(\w+)\.py', CRON))


def test_cron_fetches_every_repo_import_of_auto_export():
    # imports inside functions run only when that command runs, but they still need the file: a hard rule unless guarded by except ImportError
    need = {n for n in repo_imports(HERE / "auto_export.py") if n != "auto_export"}
    assert {"export_gate", "not_record"} <= need            # the walk sees the known imports
    missing = sorted(need - fetched())
    assert not missing, "auto_export.py imports %s, which auto_export_cron.sh does not fetch (add a fetch and a mv to its install dir)" % missing


def test_cron_installs_each_fetched_file_and_checks_the_staged_exporter_first():
    for n in fetched():
        assert re.search(r'mv -f -- "\$stage/[\w-]+/%s\.py"' % n, CRON), n
    assert CRON.index('auto_export.py" --help') < CRON.index("mv -f --")      # the staged exporter must start before any install


def test_exporter_starts_in_the_installed_layout(tmp_path):
    for sub, srcs in (("ot-auto-export", ["auto_export", "signed_compress", "grt_layer_table"]), ("fleet", ["not_record"]), ("die_plan", ["export_gate", "codex_lift", "routed_tier_check"])):
        (tmp_path / sub).mkdir()
        for n in srcs:
            shutil.copy(local_modules()[n], tmp_path / sub / (n + ".py"))
    r = subprocess.run([sys.executable, "-I", str(tmp_path / "ot-auto-export" / "auto_export.py"), "--help"], capture_output=True, text=True, cwd=str(tmp_path))
    assert r.returncode == 0, r.stderr[-400:]
    shutil.rmtree(tmp_path / "die_plan")
    r = subprocess.run([sys.executable, "-I", str(tmp_path / "ot-auto-export" / "auto_export.py"), "--help"], capture_output=True, text=True, cwd=str(tmp_path))
    assert r.returncode != 0 and "export_gate" in r.stderr                    # the failure mode is loud, not silent
