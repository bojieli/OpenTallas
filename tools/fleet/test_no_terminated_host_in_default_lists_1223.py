"""TOOLFIX 12-23 (COORD): no default host list / fleet constant names a terminated host (intel1, epyc2, epyc4, epyc5, epyc6).
The live fleet is intel2 (hub), intel3, epyc7, 8, 9, 10, 13, 14.  A list entry costs an ssh failure per pass ("Could not resolve hostname intel1").
Scanned: every line of tools/**/*.py|*.sh|ot-* that assigns a name containing HOSTS / FLEET / hosts, except tuples that exist to NAME terminated hosts."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[1]
DEAD = r"(?<![\w-])(intel1|epyc2|epyc4|epyc5|epyc6)(?![\w-])"
ASSIGN = re.compile(r"^\s*[A-Za-z_]*(HOSTS|FLEET|hosts)[A-Za-z_]*\s*=")
EXEMPT_NAME = re.compile(r"TERMINATED|RETIRED|NO_SSH|ALIAS")
ALLOW = {  # (file, reason): lines that legitimately name a terminated host
    "autopilot/placement_visual_agent.py": "validation set of host names an old verdict may carry, not a probe list",
    "die_plan/model_corr.py": "substring test 'is this a fleet host name' (key-cardinal = intel1's hostname)",
    "fleet/prune_codex/classify.py": "historic one-off classifier of old Codex trees on old hosts",
}


def scan():
    bad = []
    for p in sorted(ROOT.rglob("*")):
        rel = p.relative_to(ROOT).as_posix()
        if not p.is_file() or p.suffix not in (".py", ".sh", "") or "evidence" in rel or p.name.startswith("test_") or rel in ALLOW:
            continue
        if p.suffix == "" and not p.name.startswith("ot-"):
            continue
        try:
            text = p.read_text()
        except (UnicodeDecodeError, OSError):
            continue
        for n, line in enumerate(text.splitlines(), 1):
            code = line.split("#")[0] if not line.lstrip().startswith(("'", '"')) else line
            if ASSIGN.match(code) and not EXEMPT_NAME.search(code.split("=")[0]) and re.search(DEAD, code):
                bad.append("%s:%d: %s" % (rel, n, line.strip()[:110]))
    return bad


def test_no_default_host_list_names_a_terminated_host():
    assert scan() == []


def test_scan_finds_a_planted_name(tmp_path, monkeypatch):
    f = tmp_path / "x.py"
    f.write_text('HOSTS = ["intel1", "intel2"]\nTERMINATED_HOSTS = ("intel1",)\nRUNHOSTS="epyc7 epyc2"\n')
    monkeypatch.setattr(__import__(__name__).__dict__.get("pathlib", pathlib).Path, "rglob", lambda self, pat: [f] if self == ROOT else [], raising=False)
    monkeypatch.setattr(pathlib.Path, "relative_to", lambda self, other: pathlib.PurePosixPath("x.py"), raising=False)
    got = scan()
    assert len(got) == 2 and "intel1" in got[0] and "epyc2" in got[1], got
