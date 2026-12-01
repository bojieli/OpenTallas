"""P-DEATH-UNCLASSIFIED 11-28 (FABLE-FLOW-2250): ADMISSION_BOOTSTRAP is a standalone script run on the gen host; df06818343d
replaced its subprocess.run probe with host_health HH.run, a name the script never imports, so every multi-source private
chain died at preflight_route with ADMISSION_TOOLS FAIL: name 'HH' is not defined (REVIEW-NOW-QC 5, PROP-LANDREACH 2, KV-HOLD).
Every name the bootstrap reads must be bound inside it or be a builtin."""
import ast
import builtins
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import autopilot as AP  # noqa: E402


def _unbound(src):
    tree = ast.parse(src)
    bound = set(dir(builtins))
    for n in ast.walk(tree):
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            bound |= {(a.asname or a.name).split(".")[0] for a in n.names}
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            bound.add(n.name)
            bound |= {a.arg for a in n.args.args + n.args.kwonlyargs} if not isinstance(n, ast.ClassDef) else set()
        elif isinstance(n, ast.Name) and isinstance(n.ctx, (ast.Store, ast.Del)):
            bound.add(n.id)
        elif isinstance(n, ast.ExceptHandler) and n.name:
            bound.add(n.name)
        elif isinstance(n, ast.arg):
            bound.add(n.arg)
    return sorted({n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)} - bound)


def test_admission_bootstrap_reads_only_names_it_binds():
    assert _unbound(AP.ADMISSION_BOOTSTRAP) == []


def test_checker_sees_the_hh_regression():
    assert _unbound(AP.ADMISSION_BOOTSTRAP.replace("probe=subprocess.run(", "probe=HH.run(")) == ["HH"]
