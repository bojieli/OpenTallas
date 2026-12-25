"""SSH-TIMEOUT-1129 (FLEET-OPS-R5, COORD: a job sat 93 min behind an ssh probe of a terminated host): every ssh call in tools/ carries `-o ConnectTimeout=N` (and BatchMode=yes
so a host-key / password prompt can never wait for a tty), so a dead or re-keyed host ends a probe in seconds.  This scan covers
  (1) Python argv lists  ["ssh", ...] / ["timeout", N, "ssh", ...] / [SSH, ...]   -- list literal must hold an `-o ConnectTimeout=` pair (or ssh_opts splat);
  (2) Python string constants / f-strings that run `ssh` through a shell (`ssh -o ..`, `ssh host`)  -- the string must name ConnectTimeout;
  (3) shell scripts (*.sh and extension-less bash files)  -- every command-position `ssh` line (backslash continuations joined) must name ConnectTimeout.
Calls that go through host_health.run / clamp need no literal (clamp adds ConnectTimeout=8): list them in VIA_GUARD.  Anything else that is genuinely exempt goes to ALLOW with a reason;
the allowlist is exact (path, line text fragment) so a new unprotected call fails here."""
import ast
import re
from pathlib import Path

T = Path(__file__).resolve().parents[1]
SKIP_DIRS = {"__pycache__", "fixtures", "evidence", ".git"}
CT = "ConnectTimeout"

# (path under tools/, fragment of the offending source line) -> reason.  Keep EMPTY unless a call truly cannot take the option.
ALLOW = {
    ("autopilot/host_health.py", '!= ["ssh"]'): "a comparison against the program name, not a call",
    ("ot_reaper/ot_orphan_reaper.py", '("ssh", "sshd")'): "process NAMES the reaper must never kill, not a call",
    ("fleet/epyc6_retire/epyc6_retire.py", "ssh hostname"): "an error MESSAGE that names ssh, not an ssh call",
    ("closure_loop/ssh_transport.py", "LeaseTimeout("): "argv of an exception MESSAGE (what the lease waited for), never executed",
}


def files():
    for p in sorted(T.rglob("*")):
        if not p.is_file() or set(p.relative_to(T).parts) & SKIP_DIRS or p.name.startswith("test_") or p.stat().st_size > 3_000_000:
            continue
        if p.suffix in (".py", ".sh", "") or p.suffix == ".bash":
            try:
                head = p.read_bytes()[:200]
            except OSError:
                continue
            if p.suffix == "" and not head.startswith(b"#!"):
                continue
            yield p


def is_py(p, text):
    return p.suffix == ".py" or (p.suffix == "" and re.match(rb"#!.*python", text[:200].encode()))


def _const(n):
    return n.value if isinstance(n, ast.Constant) and isinstance(n.value, str) else None


def _text(n):
    """concatenated literal parts of a Constant / JoinedStr / BinOp(+, %) (None parts skipped)"""
    if isinstance(n, ast.Constant):
        return n.value if isinstance(n.value, str) else ""
    if isinstance(n, ast.JoinedStr):
        return "".join(_text(v) for v in n.values)
    if isinstance(n, ast.BinOp):
        return _text(n.left) + _text(n.right)
    if isinstance(n, (ast.List, ast.Tuple)):
        return " ".join(_text(e) for e in n.elts)
    return ""


SH_SSH = re.compile(r"(?:^|[;&|(`\s]|\$\()(?:/usr/bin/)?ssh\s+(?:-\S+\s+)*[\w$@{\[]")


def py_findings(p, src):
    out = []
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return out
    doc = set()
    for n in ast.walk(tree):
        if isinstance(n, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and n.body and isinstance(n.body[0], ast.Expr) and _const(n.body[0].value):
            doc.add(id(n.body[0].value))
    for n in ast.walk(tree):
        if isinstance(n, (ast.List, ast.Tuple)) and n.elts:
            first = [_const(e) for e in n.elts[:3]]
            if first[:1] == ["ssh"] or first[:1] == ["timeout"] and "ssh" in first or first[:1] == ["/usr/bin/ssh"]:
                if CT not in _text(n) and not any(isinstance(e, ast.Starred) for e in n.elts) and "-G" not in first + [_const(e) for e in n.elts[:4]] \
                        and _const(n.elts[1] if len(n.elts) > 1 else n.elts[0]) not in ("scp", "sftp", "rsync"):
                    out.append((n.lineno, "argv"))
        if isinstance(n, (ast.Constant, ast.JoinedStr)) and id(n) not in doc:
            t = _text(n)
            if t and SH_SSH.search(t) and CT not in t and "\n" not in t.strip() or (t and SH_SSH.search(t) and CT not in t and "\n" in t.strip() and any(
                    SH_SSH.search(l) and CT not in l and not l.lstrip().startswith("#") for l in t.splitlines())):
                if re.search(r"(?m)(^|[;&|(`\s]|\$\()(?:/usr/bin/)?ssh\s+-", t) or re.search(r"(?m)(^|[;&|(`\s]|\$\()ssh\s+\$?\{?[a-z_]*host|(^|[;&|(`\s])ssh\s+(\"\$|\$)", t):
                    out.append((n.lineno, "shell-string"))
    return out


def sh_findings(src):
    out, phys, i = [], src.split("\n"), 0
    while i < len(phys):
        start, buf = i + 1, phys[i]
        while buf.rstrip().endswith("\\") and i + 1 < len(phys):
            i += 1
            buf = buf.rstrip()[:-1] + " " + phys[i]
        i += 1
        s = buf.strip()
        if not s or s.startswith("#"):
            continue
        s = re.sub(r"\s#\s.*$", "", s)
        if re.search(r"(^|[;&|(`]\s*|\$\(|\bthen\s+|\bdo\s+|!\s+|\bif\s+)(?:/usr/bin/)?ssh\s", s) and CT not in s and not re.search(r"\becho\b.*\bssh\b", s):
            out.append((start, "shell"))
    return out


def scan():
    bad = []
    for p in files():
        try:
            src = p.read_text(errors="replace")
        except OSError:
            continue
        if "ssh" not in src:
            continue
        rel = str(p.relative_to(T))
        found = py_findings(p, src) if is_py(p, src) else sh_findings(src)
        srcl = src.splitlines()
        for ln, kind in found:
            line = srcl[ln - 1] if 0 < ln <= len(srcl) else ""
            if any(rel == a and frag in line for (a, frag) in ALLOW):
                continue
            bad.append((rel, ln, kind, line.strip()[:140]))
    return bad


def test_every_ssh_call_has_connect_timeout():
    bad = scan()
    assert not bad, "ssh call without -o ConnectTimeout=N (a dead host blocks the caller): " + "; ".join(f"{r}:{l} [{k}] {s}" for r, l, k, s in bad[:40]) + (f" ... {len(bad)} in all" if len(bad) > 40 else "")


def test_scanner_catches_the_unprotected_forms(tmp_path):
    py = 'import subprocess\nsubprocess.run(["ssh", "-o", "BatchMode=yes", "h", "true"])\nsubprocess.run(["ssh", "-o", "ConnectTimeout=5", "h", "true"])\nsubprocess.run(f"ssh -n {h} ls", shell=True)\nsubprocess.run(["timeout", "5", "ssh", "h", "x"])\n'
    f = py_findings(Path("x.py"), py)
    assert [ln for ln, _ in f] == [2, 4, 5]
    assert [ln for ln, _ in sh_findings("#!/bin/bash\nssh h true\nssh -o ConnectTimeout=5 h true\n# ssh h x\nx=$(ssh $h ls)\n")] == [2, 5]
