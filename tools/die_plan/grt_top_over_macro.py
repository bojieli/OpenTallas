"""Recipe key grt_top_over_macro (off by default): a core kit sources common_flow/grt_macro_top_layer.tcl as the last pre-GRT hook.

The router closes the kit's top layer over a macro that blocks the layer below it.  Main's hook opens it for GRT and restores the block's top layer
in its post hook BEFORE the kit's own post hooks run.  Measured on ot_s81sl_cap_rt (12-26): incremental reroutes after that keep the layer open, a
complete new global_route closes it again.  So a kit whose post hooks can start one is refused."""
import re
import shutil
from pathlib import Path

KEY = "grt_top_over_macro"
FILES = ("grt_macro_top_layer.tcl", "grt_macro_top_layer_post.tcl")
COMMON = Path(__file__).resolve().parents[2] / "physical/common_flow"
INCREMENTAL = re.compile(r"-(start|end)_incremental\b")


def commands(text):
    """lines without comments, continued lines joined"""
    return [ln for ln in (x.strip() for x in text.replace("\\\n", " ").split("\n")) if ln and not ln.startswith("#")]


def full_routes(name, text):
    """calls of global_route that are not shown to be incremental"""
    cmds, bad = commands(text), []
    for ln in cmds:
        for m in re.finditer(r"(?<![\w-])(?:::)?global_route(?!\w)", ln):
            head, rest = ln[:m.start()], re.split(r"[;\n]", ln[m.end():])[0]
            if re.search(r"(rename|info (procs|commands)|puts|proc)\s+\S*$|\"[^\"]*$", head) or INCREMENTAL.search(rest):
                continue
            v = re.match(r"\s*\{\*\}\$(\w+)", rest)
            sets = [x for x in cmds if v and re.search(r"\bset\s+%s\s" % v.group(1), x)]
            if sets and all(INCREMENTAL.search(x) for x in sets):
                continue
            bad.append(f"{name}: {ln[:120]}")
    return bad


def check_post(kd, first="grt_post_core.tcl"):
    """problems in the post-GRT hook and every kit file it names"""
    kd, todo, seen, bad = Path(kd), [first], set(), []
    if not (kd / first).is_file():
        return [f"{first} is missing"]
    while todo:
        f = todo.pop()
        if f in seen or not (kd / f).is_file():          # a named file the kit does not hold cannot run
            continue
        seen.add(f)
        text = (kd / f).read_text()
        bad += full_routes(f, text)
        for ln in commands(text):
            bad += [f"{f}: sources {p}, outside the kit" for p in re.findall(r"\bsource\s+(/\S+?)[\s\]}]*(?:$|;)", ln) if not p.startswith("/work/")]
            todo += re.findall(r"([\w.-]+\.tcl)\b", ln)
    return bad


def stage(kd, rec, modern=True, cfg=""):
    """-> record for freeze.json, or None when the recipe does not ask for it (kit unchanged)"""
    want = rec.get(KEY, False)
    if want is False:
        return None
    if want is not True:
        raise SystemExit(f"recipe {KEY} must be true or false, not {want!r}")
    if not modern:
        raise SystemExit(f"recipe {KEY} needs the modern flow")
    if "OT_GRT_NO_TOP_SHADOW" in cfg:
        raise SystemExit(f"recipe {KEY}: config.mk switches the hook off (OT_GRT_NO_TOP_SHADOW)")
    kd = Path(kd)
    bad = check_post(kd)
    if bad:
        raise SystemExit(f"recipe {KEY}: a complete new global route after the hook closes the top layer over the macros again: " + "; ".join(bad))
    for f in FILES:
        shutil.copyfile(COMMON / f, kd / f)
    pre = kd / "grt_pre_core.tcl"
    pre.write_text(pre.read_text().rstrip("\n") + f"\nsource /work/{FILES[0]}\n")          # last: no later hook may set the layers again
    return dict(hook=FILES[0], source="recipe " + KEY)
