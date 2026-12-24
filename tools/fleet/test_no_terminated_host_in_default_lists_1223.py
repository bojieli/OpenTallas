"""TOOLFIX 12-23 (COORD): no default host LIST names a terminated host (intel1, epyc2, epyc4, epyc5, epyc6), and the live hosts stay in the lists this
PR edited.  The live fleet is intel2 (hub), intel3, epyc7, 8, 9, 10, 13, 14 (+ localhost).  A dead entry costs an ssh failure per pass.

What counts as a host list (found by syntax, not by variable name):
  * python (.py and python ot-* scripts, parsed with ast): any tuple / list / set with >= 2 host-name string elements, a dict with >= 2 host-name
    keys, or a string of >= 2 host names separated by comma / space (optionally host=N), at any depth, multi-line included, in assignments,
    function defaults, keyword arguments and bare expressions; the right side of `in` / `not in` is an exclusion test and is skipped;
  * shell (.sh and bash ot-* scripts): any logical line (backslash continuations joined, comments dropped) where a dead host name is adjacent,
    separated only by commas / blanks, to another host name.
A hit is excused only by the name patterns in EXEMPT_NAME (lists that exist to NAME dead hosts) or by an ALLOW entry (file, name) with a reason;
an ALLOW entry that no longer matches anything fails (exceptions cannot rot).
KEEP_LIVE lists, per edited list, the live hosts that must stay: an edit that drops one fails."""
import ast, functools, pathlib, re, warnings

ROOT = pathlib.Path(__file__).resolve().parents[1]
DEAD = ("intel1", "epyc2", "epyc4", "epyc5", "epyc6")
LIVE = ("intel2", "intel3", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "localhost", "local")
_ALT = "|".join(sorted(DEAD + LIVE, key=len, reverse=True))
TOK = re.compile(r"^(?:ot-)?(%s)(?:=\d+)?$" % _ALT)
SHTOK = re.compile(r"(?<!\w)(?<!\w-)(?:ot-)?(%s)(?:=\d+)?(?![\w-])" % _ALT)
EXEMPT_NAME = re.compile(r"TERMINATED|RETIRED|NO_SSH|ALIAS|DEAD|OFF_LIMITS|\bOFF\b|EXCLUDE|SKIP", re.I)
ALLOW = {  # (file under tools/, name): why a dead host may stay
    ("autopilot/placement_visual_agent.py", "HOSTS"): "validation set of host names an old verdict may carry, not a probe list",
    ("die_plan/model_corr.py", "FLEET_HOSTS"): "substring test 'is this a fleet host name' (key-cardinal = intel1's hostname)",
    ("fleet/prune_codex/classify.py", "HOSTS"): "historic one-off classifier of old Codex trees on old hosts",
    ("cont_takeover/hc_specs.py", "spec"): "historic task spec that names the hosts of a finished 10-xx take-over",
    ("cont_takeover/idx_specs.py", "spec"): "historic task spec that names the hosts of a finished 10-xx take-over",
    ("fleet_viz/layout_store.py", "STREAM_ROOT"): "dict host -> path of an old stream root, looked up by key",
    ("hbm_die_v15/v16_fetch.py", "HOSTS"): "frozen v15/v16 HBM fetch script: its source hosts are gone, it is not a default",
    ("xdie_qtp8/launch.sh", "HOSTS"): "frozen TW3-QK 10-19 launcher: every host in it is gone, it is not a default",
    ("fleet/install_auto_clean.sh", ""): "echo text of a hostname refusal, not a list",
    ("fleet/install_docker_shim.sh", ""): "echo text of a hostname refusal, not a list",
    ("fleet/ot-gate-remote", ""): "echo text of a hostname refusal, not a list",
    # ot-run / ot-run-ap: per-host parameter tables read by key (.get(host)) or `in` tests; a dead key is never looked up for a live host.
    # Moving them is a scheduler change with its own tests (owed, separate PR).
    ("fleet/ot-run", "HOST_ROLE"): "per-host table read by .get(host)",
    ("fleet/ot-run", "SPILL_DST_ROOT_FLOOR"): "per-host table read by .get(host)",
    ("fleet/ot-run", "SPILL_DST_SCRATCH_FLOOR"): "per-host table read by .get(host)",
    ("fleet/ot-run", "NO_AVX512"): "membership test `h in NO_AVX512` for hosts that ARE probed",
    ("fleet/ot-run", "ROOT_SCRATCH_FLOOR_GB_HOSTS"): "host=GB parameter string parsed to a per-host table",
    ("fleet/ot-run", "ROOTFS_MIN_FREE_GB_HOSTS"): "host=GB parameter string parsed to a per-host table",
    ("fleet/ot-run", "cases"): "ot-run self-test data (--selftest)",
    ("fleet/ot-run", "two"): "ot-run self-test data (--selftest)",
    ("fleet/ot-run", "okc"): "ot-run self-test data (--selftest)",
    ("fleet/ot-run-ap", "OT_RUN_ROOT_SCRATCH_FLOOR_GB_HOSTS"): "host=GB parameter string parsed to a per-host table by ot-run",
    ("fleet/ot-run-ap", "OT_RUN_SCRATCH_DISK_FLOOR_GB_HOSTS"): "host=GB parameter string parsed to a per-host table by ot-run",
}
# the lists this PR edited (+ the ones the review found): the live hosts that must stay in each
_FLEET = {"epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3"}
KEEP_LIVE = {
    ("auto_owner/release_task_watch.py", "DEFAULT_HOSTS"): {"intel2"},
    ("autopilot/live_tree.py", "FLEET"): _FLEET,
    ("class_track/cut_pipeline.sh", "HOSTS"): _FLEET - {"epyc9"},
    ("die_plan/bind_fast.py", "DEFAULT_HOSTS"): _FLEET | {"intel2"},
    ("die_plan/clock_bay_maps_die.py", "HOSTS"): _FLEET | {"intel2"},
    ("die_plan/die_ci_cron.sh", "RUNHOSTS"): {"intel2"},
    ("die_plan/eco2/routed_ckpt.py", "LIVE_HOSTS"): _FLEET | {"intel2"},
    ("die_plan/long_leg_census.py", "GEN_HOSTS"): _FLEET,
    ("die_plan/real_views_refresh.sh", "hosts"): _FLEET | {"intel2"},
    ("die_plan/signoff_inventory.py", "HOSTS"): {"localhost", "intel2"},
    ("fleet/install_git_history_shim.sh", "HOSTS"): _FLEET | {"intel2", "localhost"},
    ("fleet/orphan_watch.py", "HOSTS"): _FLEET | {"intel2"},
    ("fleet/ot-autoclean.py", "HOSTS"): _FLEET | {"intel2", "localhost"},
    ("fleet/ot_autoclean.py", "HOSTS"): _FLEET | {"intel2"},
    ("fleet/release_tree_plan.py", "HOSTS"): _FLEET | {"intel2", "local"},
    # found by the review, fixed here
    ("fleet/ot-copy-reaper-hub", "HOSTS"): _FLEET,
    ("fleet/signed_store_ingest.py", "LIVE"): _FLEET | {"intel2"},
    ("fleet/signed_store_ingest.py", "ORDER"): {"intel2"},
    ("fleet_viz/plan_now.py", "HOSTS"): {"intel2"},
    ("fleet_viz/design_export_hook.py", "default"): {"epyc7", "epyc8"},
    ("kv_tok3/gen9_waiter3.sh", "HOSTS"): {"epyc7", "epyc8"},
}


def _host(tok):
    m = TOK.match(tok.strip())
    return m.group(1) if m else None


def _py_lists(text, min_n=2):
    """-> [(lineno, name, [hosts])] for every host list in python source; None if it does not parse."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        try:
            tree = ast.parse(text)
        except (SyntaxError, ValueError):
            return None
    out = []

    def visit(node, ctx, parent):
        name = ctx
        if isinstance(node, ast.Assign):
            ns = [t.id for t in node.targets if isinstance(t, ast.Name)] + [t.attr for t in node.targets if isinstance(t, ast.Attribute)]
            name = ns[0] if ns else ctx
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            name = node.target.id
        elif isinstance(node, ast.keyword) and node.arg:
            name = node.arg
        elif isinstance(node, ast.arguments):
            pos = node.args[len(node.args) - len(node.defaults):]
            dflt = list(zip(pos, node.defaults)) + [(a, d) for a, d in zip(node.kwonlyargs, node.kw_defaults) if d is not None]
            for a, d in dflt:
                visit(d, a.arg, node)
            seen = {id(d) for _, d in dflt}
            for ch in ast.iter_child_nodes(node):
                if id(ch) not in seen:
                    visit(ch, ctx, node)
            return
        excl = isinstance(parent, ast.Compare) and node is not parent.left and any(isinstance(o, (ast.In, ast.NotIn)) for o in parent.ops)
        hs = None
        if not excl:
            if isinstance(node, (ast.Tuple, ast.List, ast.Set)):
                h = [_host(e.value) for e in node.elts if isinstance(e, ast.Constant) and isinstance(e.value, str)]
                hs = [x for x in h if x] if sum(1 for x in h if x) >= min_n else None
            elif isinstance(node, ast.Dict):
                h = [_host(k.value) for k in node.keys if isinstance(k, ast.Constant) and isinstance(k.value, str)]
                hs = [x for x in h if x] if sum(1 for x in h if x) >= min_n else None
            elif isinstance(node, ast.Constant) and isinstance(node.value, str) and len(node.value) < 400:
                toks = [t for t in re.split(r"[,\s]+", node.value.strip()) if t]
                h = [_host(t) for t in toks]
                hs = h if len(toks) >= min_n and all(h) else None
        if hs:
            out.append((node.lineno, name or "", hs))
        for ch in ast.iter_child_nodes(node):
            visit(ch, name, node)

    visit(tree, "", None)
    return out


def _sh_lists(text, min_n=2):
    """-> [(lineno, name, [hosts])] for shell source: logical lines with a dead host adjacent to another host name, plus every NAME=<hosts>
    assignment with >= 1 host name (so KEEP_LIVE sees the live ones too)."""
    out, lines, i = [], text.splitlines(), 0
    while i < len(lines):
        s, logical = i, lines[i]
        while logical.rstrip().endswith("\\") and i + 1 < len(lines):
            i += 1
            logical = logical.rstrip()[:-1] + " " + lines[i]
        i += 1
        if logical.lstrip().startswith("#"):
            continue
        code = re.sub(r"\s#.*$", "", logical)
        toks = list(SHTOK.finditer(code))
        if not toks:
            continue
        adj = any(re.fullmatch(r"[,\s]+", code[a.end():b.start()]) for a, b in zip(toks, toks[1:]))
        if not adj and not (min_n == 1 and len(toks) == 1 and re.match(r"\s*(?:export\s+)?\w+=", code)):
            continue                                     # (a lone name in an assignment is kept only so KEEP_LIVE can see it)
        pre = re.findall(r"(\w+)=", code[:toks[0].start()])    # the assignment nearest to the first host name: NAME=${VAR:-"a b"} -> NAME
        m = None if pre else re.search(r"\$\{(\w+)(?::?[-=])", code)
        out.append((s + 1, pre[-1] if pre else (m.group(1) if m else ""), [t.group(1) for t in toks]))
    return out


@functools.lru_cache(maxsize=8)
def host_lists(root, min_n=1):
    """-> [(rel path under root, lineno, name, [hosts])] for every python / shell file under root (test_* and evidence/ left out)."""
    res = []
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root).as_posix()
        if not p.is_file() or "evidence" in rel or p.name.startswith("test_") or p.suffix not in (".py", ".sh", ""):
            continue
        if p.suffix == "" and not p.name.startswith("ot-"):
            continue
        try:
            text = p.read_text()
        except (UnicodeDecodeError, OSError):
            continue
        first = text.split("\n", 1)[0]
        got = _py_lists(text, min_n) if (p.suffix == ".py" or "python" in first) else None
        if got is None:                                  # not python, or python that does not parse: the shell rule reads it line by line
            got = _sh_lists(text, min_n)
        res += [(rel, n, nm, hs) for n, nm, hs in got]
    return tuple(res)


def scan(root=ROOT, allow=None):
    """-> (violations, used allow keys): host lists that name a dead host and are neither exempt by name nor in ALLOW."""
    allow = ALLOW if allow is None else allow
    bad, used = [], set()
    for rel, n, nm, hs in host_lists(root):
        if len(hs) < 2:
            continue                                     # a single name is not a list
        dead = sorted(set(hs) & set(DEAD))
        if not dead or EXEMPT_NAME.search(nm):
            continue
        if (rel, nm) in allow:
            used.add((rel, nm))
            continue
        bad.append("%s:%d: %s names %s" % (rel, n, nm or "<unnamed list>", ",".join(dead)))
    return bad, used


def missing_live(root=ROOT, keep=None):
    """-> messages for edited lists that lost a live host or vanished."""
    keep = KEEP_LIVE if keep is None else keep
    have = {}
    for rel, n, nm, hs in host_lists(root):
        have.setdefault((rel, nm), set()).update(hs)
    out = []
    for key, want in sorted(keep.items()):
        if key not in have:
            out.append("%s %s: list not found" % key)
        elif want - have[key]:
            out.append("%s %s: lost live host(s) %s" % (key + (",".join(sorted(want - have[key])),)))
    return out


def test_no_default_host_list_names_a_terminated_host():
    bad, _ = scan()
    assert bad == []


def test_every_allow_entry_still_matches_a_list():
    _, used = scan()
    assert sorted(set(ALLOW) - used) == [], "stale ALLOW entries (the list is gone or no longer names a dead host): remove them"


def test_edited_lists_keep_every_live_host():
    assert missing_live() == []


def _tree(tmp_path, files):
    for rel, text in files.items():
        f = tmp_path / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text)
    return tmp_path


def test_scan_finds_planted_dead_hosts_in_every_list_shape(tmp_path):
    root = _tree(tmp_path, {
        "a.py": 'HOSTS = ["intel1", "intel2"]\nTERMINATED_HOSTS = ("intel1",)\nRUNHOSTS="epyc7 epyc2"\n',
        "multi.py": 'X = (\n    "epyc7",\n    "epyc8",\n    "epyc5",\n)\n',                                   # multi-line tuple, name X
        "dflt.py": 'import argparse\nd = argparse.ArgumentParser()\nd.add_argument("--h", default="epyc7,epyc8,intel1")\n',
        "fn.py": 'def f(hosts=("epyc9", "epyc4")):\n    return hosts\ntry:\n    pass\nexcept Exception:\n    H = [\'intel2\', \'epyc6\']\n',
        "tbl.py": 'T = {"epyc2": 1, "epyc7": 2}\n',
        "ot-tool": '#!/usr/bin/env python3\nLIVE = ("intel1", "intel2", "epyc7")\n',
        "r.sh": 'HOSTS=${REAP_HOSTS:-"intel1 epyc7 epyc8"}\n',
        "c.sh": 'RUN="a" \\\n  --hosts epyc7,epyc2 \\\n  b\n',
        "ok.py": 'if h not in ("localhost", "intel2", "epyc4"):\n    pass\nNOTE = "intel1"\nSINGLE = ["epyc2"]\n',   # exclusion test / single names: not lists
        "ok.sh": '# HOSTS="intel1 epyc7"\necho "run on intel1 only"\n',
    })
    bad, _ = scan(root, allow={})
    got = {b.split(":")[0] + ":" + b.split(": ")[1].split(" ")[0] for b in bad}
    assert got == {"a.py:HOSTS", "a.py:RUNHOSTS", "multi.py:X", "dflt.py:default", "fn.py:hosts", "fn.py:H", "tbl.py:T", "ot-tool:LIVE", "r.sh:HOSTS",
                   "c.sh:RUN"}, sorted(got)
    assert len(bad) == 10, bad


def test_scan_honours_exempt_names_and_allow(tmp_path):
    root = _tree(tmp_path, {"b.py": 'RETIRED_HOSTS = ("intel1", "epyc2")\nHOSTS = ("intel1", "epyc7")\n'})
    assert [b.split(": ")[1].split(" ")[0] for b in scan(root, allow={})[0]] == ["HOSTS"]
    bad, used = scan(root, allow={("b.py", "HOSTS"): "why"})
    assert bad == [] and used == {("b.py", "HOSTS")}


def test_missing_live_host_and_vanished_list_are_found(tmp_path):
    root = _tree(tmp_path, {"c.py": 'HOSTS = ("intel2", "epyc7")\n', "d.sh": 'HOSTS="intel2 epyc7 epyc8"\n'})
    keep = {("c.py", "HOSTS"): {"intel2", "epyc7", "epyc8"}, ("d.sh", "HOSTS"): {"intel2", "epyc7", "epyc8"}, ("e.py", "HOSTS"): {"intel2"}}
    assert missing_live(root, keep) == ["c.py HOSTS: lost live host(s) epyc8", "e.py HOSTS: list not found"]
