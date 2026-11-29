#!/usr/bin/env python3
"""ot-clk: die-agnostic die clock driver (CLK-TOOL-1, phases P0 + P1).

One config file per die (tools/clk/configs/<die>.yaml) describes the die clock build that die_trial.py runs today:
plan event inputs, the clock stack (cell / wire-RC model), the top form (link_htree / spine_fishbone / htree ...),
the region form (DME or none) and the ledgered residual tools (snakes, tap pads).  No die name appears in this file;
die quirks live only in the configs.

P0 (replay): `argv` renders the exact die_trial.py `kit` argv a config stands for; `replay` runs it (fleet host only,
never localhost) into a new directory and compares clock/tree.json + clock/ctree.v byte-for-byte with the reference
run named in the config.

P1 (fail-closed stage model): any build whose region form uses a stage model (region DME) must name a stage-model entry
in tools/clk/stage_registry.json whose key (cell, clock_rc, corner, edge) equals the config's clock stack.  There is no
implicit default: the BUFx24 1x-ladder model that die_trial uses when --region-dme-stage-cal is absent is itself a
registry entry (cell BUFx24) and is rejected on an inverter tree (the DIE-S81-17 failure).  `kit` refuses to run on a
failed check; `argv --legacy` / `replay --legacy` reproduce historical runs and print the stage verdict instead.

Usage:
  ot_clk.py check   CONFIG                      stage-model check (exit 1 on FAIL)
  ot_clk.py argv    CONFIG [--legacy] [--out D] print the die_trial kit argv (JSON list)
  ot_clk.py kit     CONFIG --out D [--workers N] fail-closed build: check, write stage cal, run die_trial kit
                                                (the die_trial kit lands in D/kit, not D)
  ot_clk.py replay  CONFIG --out D [--legacy]   P0: run kit, cmp clock outputs vs the config's reference run
  ot_clk.py replay  CONFIG --out D --compare-only   re-judge an existing replay (no die_trial run)
  ot_clk.py refit   CONFIG --tree T --arr-prefix P --id ID (--tap-from CAL | --tap K1 K2) -o CAL [--write]
                                                per-stack refit on routed legs (fit_dme_stage_cal) -> registry entry
                                                keyed by the config's stack (cell, clock_rc); --write appends it
  ot_clk.py register --cal FILE --id ID --cell C --clock-rc R [--route LABEL] [--basis TEXT]
                                                print a registry entry for a die_trial --region-dme-stage-cal file
  ot_clk.py native-source --target ODB --tree TREE --netlist CTREE --out DIR [--legalize-sites]
                                                connect exact new clock graph to native M7 taps, with actual row/site geometry
  ot_clk.py rec     CONFIG --trial DIR --stage grt|drt   region.form mesh: routed trial -> explicit_mesh_signoff rec

eco (CLK-ECO-1): a config with an `eco` section {base_tree, resite_types: [T..], max_leaf_leg_um, lift_tol_ps, match_um,
plan_root, calib: RUN_DIR, balance_types: [T..], balance_ps} makes `kit` (and `argv`) INCREMENTAL: before die_trial runs, tools/clk/tree_eco.py re-sites the tree of record
base_tree on the config's plan (site-matched taps keep their leaf; moved/new taps reuse freed leaves or hang on the best
region node; stranded leaves and pile-ups at stale keep-outs re-site) into OUT/eco/tree_eco.json, and die_trial kit gets
--tree-json on it (the kit re-lays the touched legs on its own legal-site map and fixes parity).
Trunk seeding is the DEFAULT (C-DIECLOCK-TRUNK-UNPINNED, resolve_eco): `argv` / `kit` (not replay, not --legacy) take
eco.base_tree from the plan's clock.spine.tree_of_record (sha12-verified) when the config names none; a plan with a bound
trunk (clock.spine.trunk) and no tree_of_record is refused unless the config opts out with eco: {base_tree: none, reason}.

region.form mesh (CLK-TOOL-6): the region clock is built by tools/clk/mesh_form.py from the config section region.mesh
(every die value explicit, no defaults), not by die_trial.  check/argv/kit/replay/rec take the same CONFIG; kit writes
OUT/mesh/<part>/ per region of region.parts; replay compares each part with event.reference_mesh_dirs[part]; refit
refuses (an equal-leg mesh tree consumes no stage model); duty reads the OT_EDGES v1 files of region.mesh.edges: both.
"""
import argparse
import hashlib
import itertools
import json
import os
import re
import subprocess
import time
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Isolated Python omits the script directory; resolve adjacent clock helpers explicitly.
sys.path.insert(0, str(HERE))
REPO = HERE.parent.parent
DIE_TRIAL = REPO / "tools" / "die_plan" / "die_trial.py"
REGISTRY = HERE / "stage_registry.json"
SCHEMA_CFG = "ot_clk_config/1"
SCHEMA_REG = "ot_clk_stage/1"

# die_trial --clock-cell value -> library cell (die_trial.BUF / die_trial.CLK_INV); inv and inv2 share the cell,
# inv2 places them in pairs (even inverters per leg).
CELLS = {"buf": "BUFx24_ASAP7_75t_R", "inv": "CKINVDCx16_ASAP7_75t_R", "inv2": "CKINVDCx16_ASAP7_75t_R"}
POLARITY = {"buf": "noninv", "inv": "inv", "inv2": "pair"}
STAGE_FORMS = ("dme",)       # region forms whose builder consumes a stage model
MESH_FILES = ("pilot.json", "pilot.def", "run.tcl", "run_ff.tcl", "run.sh")   # mesh-form build outputs compared on replay


class ConfigError(Exception):
    pass


# ---------------------------------------------------------------------------------------------------------------- YAML
def _split_flow(body):
    """split a flow list/map body on commas outside quotes ("a,b" stays one item, as in PyYAML)"""
    out, cur, q = [], [], None
    for ch in body:
        if q:
            q = None if ch == q else q
        elif ch in "\"'":
            q = ch
        elif ch == ",":
            out.append("".join(cur))
            cur = []
            continue
        cur.append(ch)
    out.append("".join(cur))
    return out


def _scalar(s):
    s = s.strip()
    if s == "" or s in ("~", "null"):
        return None
    if s in ("true", "false"):
        return s == "true"
    if s[0] in "\"'" and s[-1] == s[0]:
        return s[1:-1]
    if s[0] == "[" and s[-1] == "]":
        body = s[1:-1].strip()
        return [_scalar(x) for x in _split_flow(body)] if body else []
    if s[0] == "{" and s[-1] == "}":
        body = s[1:-1].strip()
        return {k.strip(): _scalar(v) for k, v in (pair.split(":", 1) for pair in _split_flow(body))} if body else {}
    if re.fullmatch(r"[-+]?\d+", s):
        return int(s)
    if re.fullmatch(r"[-+]?(\d+\.\d*|\.\d+|\d+)([eE][-+]?\d+)?", s):
        return float(s)
    return s


def _strip_comment(line):
    out, q = [], None
    for i, ch in enumerate(line):
        if q:
            q = None if ch == q else q
        elif ch in "\"'":
            q = ch
        elif ch == "#" and (i == 0 or line[i - 1] in " \t"):
            break
        out.append(ch)
    return "".join(out).rstrip()


def mini_yaml(text):
    """The YAML subset the configs use (block maps, block lists of scalars, flow lists/maps of scalars, comments).
    Used only when PyYAML is absent; test_ot_clk.py checks it against PyYAML on every config."""
    lines = [(len(ln) - len(ln.lstrip(" ")), ln.strip()) for ln in map(_strip_comment, text.splitlines()) if ln.strip()]

    def block(i, ind):
        if lines[i][1].startswith("- "):
            out = []
            while i < len(lines) and lines[i][0] == ind and lines[i][1].startswith("- "):
                out.append(_scalar(lines[i][1][2:]))
                i += 1
            return out, i
        out = {}
        while i < len(lines) and lines[i][0] == ind:
            key, _, rest = lines[i][1].partition(":")
            if rest.strip():
                out[key.strip()] = _scalar(rest)
                i += 1
            elif i + 1 < len(lines) and lines[i + 1][0] > ind:
                out[key.strip()], i = block(i + 1, lines[i + 1][0])
            else:
                out[key.strip()] = None
                i += 1
        return out, i

    doc, i = block(0, lines[0][0]) if lines else ({}, 0)
    if i != len(lines):
        raise ConfigError(f"mini_yaml: cannot parse line {i}: {lines[i][1]!r}")
    return doc


def load_yaml(path):
    text = Path(path).read_text()
    try:
        import yaml
    except ImportError:
        return mini_yaml(text)
    return yaml.safe_load(text)


# ------------------------------------------------------------------------------------------------------------- config
def brace(pattern):
    """bash-style brace expansion: a{x,y}{0..2} -> ax0 ax1 ax2 ay0 ay1 ay2 (bash order)"""
    parts = re.split(r"(\{[^{}]*\})", pattern)
    alts = []
    for p in parts:
        if p.startswith("{") and p.endswith("}"):
            body = p[1:-1]
            m = re.fullmatch(r"(-?\d+)\.\.(-?\d+)", body)
            alts.append([str(k) for k in range(int(m[1]), int(m[2]) + 1)] if m else body.split(","))
        else:
            alts.append([p])
    return ["".join(t) for t in itertools.product(*alts)]


def region_list(spec, cfg):
    """region set spec -> ordered list.  spec: list of names / brace patterns, or {all_from_map: true} (every region
    of inputs.region_map, sorted), or 'all' (die_trial keyword)."""
    if spec is None:
        return None
    if spec == "all":
        return "all"
    if isinstance(spec, dict):
        if spec.get("all_from_map"):
            m = json.loads(Path(cfg["inputs"]["region_map"]).read_text())["part_region"]
            return sorted(set(m.values()))
        raise ConfigError(f"unknown region set spec {spec}")
    out = []
    for item in spec:
        out.extend(brace(str(item)))
    return out


def load_config(path):
    cfg = load_yaml(path)
    if not isinstance(cfg, dict) or cfg.get("schema") != SCHEMA_CFG:
        raise ConfigError(f"{path}: schema must be {SCHEMA_CFG}")
    mesh = (cfg.get("region") or {}).get("form") == "mesh"
    for k in ("die", "event", "inputs", "stack") + (() if mesh else ("top",)):
        if k not in cfg:
            raise ConfigError(f"{path}: missing '{k}'")
    if cfg["stack"].get("cell") not in CELLS:
        raise ConfigError(f"{path}: stack.cell must be one of {sorted(CELLS)}")
    cfg.setdefault("region", {"form": "none"})
    cfg.setdefault("residual", {})
    return cfg


def _fmt(v):
    """number formatting as the die scripts wrote it (250 not 250.0; 1.78 stays 1.78)"""
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v)


def rebase_plan(cfg, out):
    """inputs.pins_rebase: plan events whose hard-core pins_file points into a (deleted) worktree are replayed from a
    plan copy whose pins_file paths are rewritten onto the pin tables committed in THIS repo.  Only hard_cores[].pins_file
    is touched (the one plan-relative sidecar die_trial reads besides die_io.json, which must not exist next to such a
    plan); the copy is written beside the kit and the rewrite is recorded.  Returns (plan path, provenance or None)."""
    i = cfg["inputs"]
    rb = i.get("pins_rebase")
    if not rb:
        return i["plan"], None
    src = Path(i["plan"])
    if (src.parent / "die_io.json").is_file():
        raise ConfigError(f"pins_rebase: {src.parent}/die_io.json is a plan-dir sidecar; a moved plan copy would lose it")
    raw = src.read_bytes()
    plan = json.loads(raw)
    old, new = rb["from"], rb.get("to_repo", "")
    done = {}
    for tn, t in sorted(plan.get("partition_types", {}).items()):
        for hc in t.get("hard_cores", []):
            pf = hc.get("pins_file")
            if not pf:
                continue
            if not pf.startswith(old):
                raise ConfigError(f"pins_rebase: type {tn} pins_file {pf!r} does not start with {old!r}")
            rel = new + pf[len(old):]
            tgt = (REPO / rel).resolve()
            if not tgt.is_file() or REPO.resolve() not in tgt.parents:
                raise ConfigError(f"pins_rebase: {rel} is not a file inside the repo ({REPO})")
            hc["pins_file"] = str(tgt)
            done[pf] = dict(repo_path=rel, sha256=hashlib.sha256(tgt.read_bytes()).hexdigest()[:16])
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    dst = out / ("ot_clk_plan_" + src.name)
    dst.write_text(json.dumps(plan, indent=1) + "\n")
    return str(dst), dict(plan=str(src), plan_sha256=hashlib.sha256(raw).hexdigest()[:16], copy=str(dst),
                          pins_files=done)


def fill_region_map(cfg, out, plan=None):
    """inputs.region_fill (CLK-TOOL-7): plan parts missing from inputs.region_map get a region by rule, e.g. parts split
    after the map was made inherit the region of the part they were split from.  Each rule {prefix, from, default}: every
    plan part whose name starts with `prefix` and is not in the map gets map[from] (or `default` if `from` is unmapped).
    The filled map (original order, filled parts appended in plan order) is written beside the kit.
    Returns (region map path or None, provenance or None)."""
    i = cfg["inputs"]
    rules = i.get("region_fill")
    if not rules:
        return i.get("region_map"), None
    if not i.get("region_map"):
        raise ConfigError("inputs.region_fill needs inputs.region_map")
    src = Path(i["region_map"])
    raw = src.read_bytes()
    reg = json.loads(raw)["part_region"]
    names = [p["name"] for p in json.loads(Path(plan or i["plan"]).read_text())["partitions"]]
    added = {}
    for r in rules:
        if set(r) - {"prefix", "from", "default"} or "prefix" not in r:
            raise ConfigError(f"inputs.region_fill rule {r}: keys prefix (required), from, default")
        for n in names:
            if n.startswith(str(r["prefix"])) and n not in reg:
                v = reg.get(r.get("from"), r.get("default"))
                if v is None:
                    raise ConfigError(f"inputs.region_fill {r}: part {n} has no region")
                reg[n] = added[n] = v
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    dst = out / ("ot_clk_regions_" + src.name)
    dst.write_text(json.dumps(dict(part_region=reg), indent=1) + "\n")
    return str(dst), dict(region_map=str(src), sha256=hashlib.sha256(raw).hexdigest()[:16], copy=str(dst),
                          rules=rules, added=added)


def kit_argv(cfg, out, stage_cal_path=None, workers=None, plan=None, region_map=None):
    """die_trial.py kit argv for a config (flag order is irrelevant to die_trial; values are exact)"""
    if is_mesh(cfg):
        raise ConfigError("region.form mesh is built by tools/clk/mesh_form.py (ot_clk kit), not by die_trial")
    i, st, top, reg, res = cfg["inputs"], cfg["stack"], cfg["top"], cfg["region"], cfg["residual"]
    a = ["kit", plan or i["plan"], "--out", str(out)]
    if i.get("views"):
        a += ["--views", i["views"]]
    # inputs.plan_root (11-19): folder(s) for plan-relative inputs of a plan composed outside its prep folder
    pr = i.get("plan_root")
    if pr is not None:
        pr = [pr] if isinstance(pr, str) else pr
        if not isinstance(pr, list) or not pr or not all(isinstance(x, str) and x for x in pr):
            raise ConfigError("inputs.plan_root must be a path or a non-empty list of paths")
        for x in pr:
            a += ["--plan-root", x]
    # Native START/reset contracts are present only when the same plan's
    # abstracts and signal netlist emit their infrastructure terminals.
    # Omission keeps historical clock-only kit bytes unchanged.
    for key, flag in (("landing_infra", "--landing-infra"), ("reset_infra", "--reset-infra")):
        enabled = i.get(key, False)
        if not isinstance(enabled, bool):
            raise ConfigError(f"inputs.{key} must be a boolean")
        if enabled:
            a.append(flag)
    # opt-in inputs.island_sites (CLOCK-128-R7 die_trial kit --island-sites): die clock cell sites
    # (die_tree_plan / ot_clock_sites/1 / mesh.json) whose M1-M3 OBS (+M7 PG) windows are opened in every plan
    # abstract of the hit types; absent -> the full-outline OBS abstracts are byte-identical to before
    isl = i.get("island_sites")
    if isl is not None:
        if isinstance(isl, str):
            isl = [isl]
        if not isinstance(isl, list) or not isl or not all(isinstance(x, str) and x for x in isl):
            raise ConfigError("inputs.island_sites must be a path or a non-empty list of paths")
        a += ["--island-sites"] + isl
        if i.get("island_margin_um") is not None:
            a += ["--island-margin-um", _fmt(float(i["island_margin_um"]))]
    elif i.get("island_margin_um") is not None:
        raise ConfigError("inputs.island_margin_um needs inputs.island_sites")
    if region_map or i.get("region_map"):
        a += ["--region-trees", region_map or i["region_map"]]
    if i.get("feed"):
        a += ["--feed", i["feed"]]
    a += ["--tree-form", top["form"]]
    for k, flag in (("leaf_um", "--leaf-um"), ("rep_um", "--rep-um")):
        if top.get(k) is not None:
            a += [flag, _fmt(top[k])]
    if top.get("site_legal"):
        a.append("--tree-site-legal")
    if top.get("site_slide"):
        a.append("--tree-site-slide")
    for k, v in (top.get("opts") or {}).items():
        a += ["--tree-opt", f"{k}={_fmt(v)}"]
    if top.get("rep_on_leg"):                   # blocked leg repeater slides along its planned leg (opt-in)
        a.append("--rep-on-leg")
    if top.get("rep_off_leg_max") is not None:  # kit fails when a repeater lands farther than UM off its leg
        a += ["--rep-off-leg-max", _fmt(top["rep_off_leg_max"])]
    if top.get("rep_reach_max") is not None:    # CLK-TOOL-4: re-place any non-snake leg (global FEED incl.) whose
        a += ["--rep-reach-max", _fmt(top["rep_reach_max"])]   # snapped span > UM; priced record meta.reach_fix
    if top.get("rep_reach_report"):             # report mode: list every leg with no placement within reach (JSON lines)
        a += ["--rep-reach-report", str(top["rep_reach_report"])]
    if top.get("rep_actual_max") is not None:   # post-build guard: every actual cell/tap hop <= UM (actual_reach.json)
        a += ["--rep-actual-max", _fmt(top["rep_actual_max"])]
    if top.get("detour_seam_pass"):             # CLKLOC-3 lane: A* wire routes may cross partition seam slivers
        a.append("--detour-seam-pass")
    if top.get("body_sites"):                   # CLK-TOOL-7: clock sites keep the native cell body legal
        a.append("--clock-body-sites")
    if top.get("type_keepouts"):                # opt-in: clock sites avoid type clock.keepouts_um (bare PHY bodies)
        a.append("--clock-type-keepouts")
    if top.get("point_keepouts_um") is not None:  # opt-in: clock sites avoid planned register points (FT cells, START, stations)
        a += ["--clock-point-keepouts", _fmt(float(top["point_keepouts_um"]))]
    if top.get("chain_hop_max") is not None:    # CLK-TOOL-7: DME chain candidates with a hop > UM are rejected
        a += ["--chain-hop-max", _fmt(top["chain_hop_max"])]
    det = top.get("detour", "astar")
    if det == "adaptive":                       # CLK-TOOL-7: failed A* detour retried around the connected macro wall
        a.append("--detour-adaptive")
    elif det != "astar":
        raise ConfigError(f"top.detour {det!r}: astar | adaptive")
    if st.get("clock_rc", "ndr") != "ndr":
        a += ["--clock-rc", st["clock_rc"]]
    if st["cell"] != "buf":
        a += ["--clock-cell", st["cell"]]
    eb = st.get("edge_balance", "none")
    if eb == "dme_alt":                         # CLK-TOOL-8: region DME branch polarity chosen per node (duty)
        if st["cell"] != "inv2":
            raise ConfigError("stack.edge_balance dme_alt needs stack.cell inv2")
        a.append("--clock-edge-alt")
    elif eb != "none":
        raise ConfigError(f"stack.edge_balance {eb!r}: none | dme_alt")
    if reg.get("form", "none") == "dme":
        mode = reg.get("dme_mode", True)
        a += ["--region-dme"] + ([] if mode is True else [str(mode)])
        only = region_list(reg.get("only"), cfg)
        if only is not None:
            a += ["--region-dme-only", ",".join(only)]
        e = reg.get("early") or {}
        if e.get("tt") is not None:
            a += ["--region-dme-early", _fmt(e["tt"])]
        if e.get("ff") is not None:
            a += ["--region-dme-early-ff", _fmt(e["ff"])]
        if e.get("mode", "hang") != "hang":
            a += ["--region-dme-early-mode", e["mode"]]
        if reg.get("sink_offsets"):     # DIE-CORETAP-1119: per-port core tap DME sink offsets (die_trial)
            a += ["--region-dme-sink-offsets", str(reg["sink_offsets"])]
            if e.get("mode", "hang") != "merge":
                a += ["--region-dme-early-mode", "merge"]
        mo = region_list(e.get("merge_only"), cfg)
        if mo:
            a += ["--region-dme-early-merge-only", ",".join(mo)]
        if stage_cal_path:
            a += ["--region-dme-stage-cal", str(stage_cal_path)]
        if reg.get("actual_max") is not None:   # coherent physical DME legs: one snapped legal chain prices + emits each leg
            a += ["--region-dme-actual-max", _fmt(reg["actual_max"])]
        amr = reg.get("actual_max_region")     # opt-in per-region physical stage bound, "REG:UM[,REG:UM]" or {REG: UM}
        if amr:
            if reg.get("actual_max") is None:
                raise ConfigError("region.actual_max_region needs region.actual_max")
            if isinstance(amr, dict):
                amr = ",".join(f"{k}:{_fmt(v)}" for k, v in sorted(amr.items()))
            a += ["--region-dme-actual-max-region", str(amr)]
        sg = reg.get("seam_groups")     # opt-in: path of a JSON {region: [[part/port, ...], ...]} (seam launch + capture tap groups)
        if sg:
            a += ["--region-dme-seam-groups", str(sg)]
        mp = reg.get("merge_parts")     # opt-in: regions whose partitions share ONE DME tree, "REG[,REG]" or a list
        if mp:
            if isinstance(mp, (list, tuple)):
                mp = ",".join(sorted(str(x) for x in mp))
            a += ["--region-dme-merge-parts", str(mp)]
        w = workers if workers is not None else reg.get("workers")
        if w and int(w) > 1:
            a += ["--region-dme-workers", str(int(w))]
        # CLKLOC-4 lane opt-in street-region (fishbone) DME form: region.street = all | [regions], street_gap_um
        stl = region_list(reg.get("street"), cfg)
        if stl:
            a += ["--region-dme-street", stl if stl == "all" else ",".join(stl)]
            if reg.get("street_gap_um") is not None:
                a += ["--region-dme-street-gap-um", _fmt(reg["street_gap_um"])]
            if reg.get("street_column"):
                a.append("--region-dme-street-column")
            if reg.get("street_vlayer"):
                a += ["--region-dme-street-vlayer", str(reg["street_vlayer"])]
    elif reg.get("form", "none") == "mesh":
        raise ConfigError("region.form mesh is built by tools/clk/mesh_form.py (ot_clk kit), not by die_trial")
    elif reg.get("form", "none") != "none":
        raise ConfigError(f"region.form {reg['form']!r}: only dme / mesh / none are wired")
    sn = region_list(res.get("snake"), cfg)
    if sn:
        a += ["--region-dme-snake", sn if sn == "all" else ",".join(sn)]
    if res.get("tap_pad"):
        a += ["--tap-pad", res["tap_pad"]]
    if res.get("cell_paths"):
        a.append("--cell-paths")
    for x in cfg.get("extra_argv") or []:      # flags not yet modelled as config keys (listed in the README)
        a.append(str(x))
    if cfg.get("eco"):                         # CLK-ECO-1: the re-sited tree of record replaces the built tree
        if "--tree-json" in a:
            raise ConfigError("eco and an explicit --tree-json in extra_argv are exclusive")
        a += ["--tree-json", str(eco_tree_path(out))]
    return a


def part_spread_gate(cfg, out, plan):
    """PART-SPREAD (11-29, review-1 B1): per-part tap arrival spread of the kit tree against the eco base
    tree; a part whose spread grows by more than the plan's clock.insertion_tol_ps (default 40) fails the kit (rc 3).
    No eco base tree: reported only.  -> rc"""
    import part_spread as PS
    tp = Path(out) / "kit" / "clock" / "tree.json"
    if not tp.is_file():
        return 0
    bt = ((cfg.get("eco") or {}).get("base_tree"))
    base = json.loads(Path(bt).read_text()) if isinstance(bt, str) and Path(bt).is_file() else None
    tol = 40.0
    try:
        tol = float(((json.loads(Path(plan).read_text()).get("clock") or {}).get("insertion_tol_ps")) or 40.0)
    except (OSError, ValueError, TypeError):
        pass
    cp = Path(out) / "kit" / "ot_clk_stage_cal.json"
    cal = json.loads(cp.read_text()) if cp.is_file() else None
    r = PS.gate(json.loads(tp.read_text()), base, tol, cal)
    (Path(out) / "part_spread.json").write_text(json.dumps(r, indent=1) + "\n")
    print("PART-SPREAD", json.dumps({k: v for k, v in r.items() if k != "worst_fails"}, default=str),
          "worst fails", r["worst_fails"][:5], file=sys.stderr, flush=True)
    return 3 if r["verdict"] == "FAIL" else 0


def eco_tree_path(kit_out):
    """CLK-ECO-1: the eco tree of a kit dir OUT/kit is OUT/eco/tree_eco.json"""
    return Path(kit_out).parent / "eco" / "tree_eco.json"


ECO_KEYS = {"base_tree", "resite_types", "max_leaf_leg_um", "lift_tol_ps", "match_um", "plan_root", "calib", "balance_types", "max_attach_leg_um",
            "balance_ps", "near_um", "keep_attach", "redo", "core_target_tapoff", "core_tol_ps", "no_feed_hang",
            "max_added_kids"}

TRUNK_CLASS = "C-DIECLOCK-TRUNK-UNPINNED"
TOR_FILES = ("tree_json", "ctree_v", "spef_tt")


def sha12(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:12]


def _plan_roots(cfg):
    """explicit plan roots of a config: inputs.plan_root, then --plan-root in extra_argv"""
    pr = (cfg.get("inputs") or {}).get("plan_root")
    out = [pr] if isinstance(pr, str) else list(pr or [])
    xa = [str(x) for x in cfg.get("extra_argv") or []]
    out += [xa[k + 1] for k, x in enumerate(xa[:-1]) if x == "--plan-root"]
    return [x for x in out if x]


def _resolve_plan_file(rel, plan_path, raw, roots):
    """a plan-relative asset, looked up as plan_inputs.resolve does: plan folder, explicit roots, OT_PLAN_ROOT,
    the plan's own plan_root, the tree root"""
    p = Path(rel)
    if p.is_absolute():
        return p if p.is_file() else None
    dirs = [Path(plan_path).resolve().parent] + [Path(r) for r in roots]
    dirs += [Path(r) for r in os.environ.get("OT_PLAN_ROOT", "").split(os.pathsep) if r]
    own = raw.get("plan_root")
    dirs += [Path(r) for r in ([own] if isinstance(own, str) else own or [])]
    dirs.append(REPO)
    for d in dirs:
        if (d / rel).is_file():
            return d / rel
    return None


def resolve_eco(cfg, plan_path=None):
    """C-DIECLOCK-TRUNK-UNPINNED: trunk seeding is the default for a die clock regen.  -> (config to build, provenance).
      eco {base_tree: none, reason: "..."}  explicit from-scratch opt-out (a reason is required); the eco section is dropped
      eco {base_tree: PATH, ...}             unchanged (an explicit tree of record)
      no eco / eco without base_tree / base_tree: tree_of_record
                                             eco.base_tree = the plan's clock.spine.tree_of_record.tree_json, after every
                                             tree_of_record file (tree_json, ctree_v, spef_tt) matches its sha12
    A plan whose clock.spine declares the bound trunk (clock.spine.trunk) and carries no tree_of_record raises unless the
    config opts out; a plan without a bound trunk builds from scratch as before (no other die is changed).  A plan file
    that does not exist (historical replay configs) is left to die_trial."""
    e = cfg.get("eco")
    if e is not None and not isinstance(e, dict):
        raise ConfigError("eco must be a map")
    bt = (e or {}).get("base_tree")
    if e is not None and isinstance(bt, str) and bt.strip().lower() == "none":
        reason = e.get("reason")
        if not isinstance(reason, str) or not reason.strip():
            raise ConfigError(f"eco.base_tree none (from-scratch die clock, {TRUNK_CLASS} opt-out) needs eco.reason")
        if set(e) - {"base_tree", "reason"}:
            raise ConfigError(f"eco.base_tree none takes only eco.reason; unexpected {sorted(set(e) - {'base_tree', 'reason'})}")
        c = {k: v for k, v in cfg.items() if k != "eco"}
        return c, dict(mode="opt_out", reason=reason.strip())
    if e is not None and "reason" in e:
        raise ConfigError("eco.reason belongs to the from-scratch opt-out (eco.base_tree none) only")
    if e is not None and bt not in (None, "tree_of_record"):
        return cfg, dict(mode="config", base_tree=str(bt))
    if e is None and "--tree-json" in [str(x) for x in cfg.get("extra_argv") or []]:
        return cfg, dict(mode="explicit_tree_json", why="extra_argv names --tree-json (a stamped tree, no TRUNK-PIN record)")
    src = Path(plan_path or cfg["inputs"]["plan"])
    if not src.is_file():
        if e is not None:
            raise ConfigError(f"eco: base_tree from clock.spine.tree_of_record, but plan {src} does not exist")
        return cfg, dict(mode="unchecked", why=f"plan {src} not found")
    raw = json.loads(src.read_text())
    sp = (raw.get("clock") or {}).get("spine") or {}
    tor = sp.get("tree_of_record")
    if not tor:
        if e is not None and not sp.get("trunk"):
            raise ConfigError(f"{TRUNK_CLASS}: the eco section names no base_tree (or base_tree: tree_of_record) but plan "
                              f"{src} has no clock.spine.tree_of_record")
        if sp.get("trunk"):
            raise ConfigError(f"{TRUNK_CLASS}: plan {src} declares a bound clock spine (clock.spine.trunk) but no "
                              f"clock.spine.tree_of_record, so this die clock regen would build the trunk from scratch; add "
                              f"tree_of_record {{tree_json, ctree_v, spef_tt}} (path + sha12) to the plan, or opt out "
                              f"explicitly with eco: {{base_tree: none, reason: \"...\"}}")
        return cfg, dict(mode="scratch", why="plan declares no bound clock spine (clock.spine.trunk)")
    roots = _plan_roots(cfg)
    files, bad = {}, []
    for k in TOR_FILES:
        ent = tor.get(k) or {}
        if not ent.get("path") or not ent.get("sha12"):
            bad.append(f"{k}: needs path and sha12")
            continue
        f = _resolve_plan_file(ent["path"], src, raw, roots)
        if f is None:
            bad.append(f"{k}: {ent['path']} not found")
            continue
        got = sha12(f)
        if got != ent["sha12"]:
            bad.append(f"{k}: {f} sha12 {got} != plan {ent['sha12']}")
        files[k] = dict(path=str(f), sha12=got)
    if bad:
        raise ConfigError(f"{TRUNK_CLASS}: plan {src} clock.spine.tree_of_record does not verify: " + "; ".join(bad))
    ne = dict(e or {}, base_tree=files["tree_json"]["path"])
    xa = [str(x) for x in cfg.get("extra_argv") or []]
    if not ne.get("plan_root") and "--plan-root" not in xa:
        ne["plan_root"] = roots if roots else str(src.resolve().parent)
    c = dict(cfg, eco=ne)
    return c, dict(mode="tree_of_record", plan=str(src), files=files)


def eco_argv(cfg, kit_out, cal, region_map, plan, die_trial):
    """CLK-ECO-1: tree_eco.py argv for the config's eco section (plan root: eco.plan_root, else the kit's --plan-root)"""
    e = cfg["eco"]
    bad = set(e) - ECO_KEYS
    if bad or "base_tree" not in e:
        raise ConfigError(f"eco: keys {sorted(ECO_KEYS)} (base_tree required); unknown {sorted(bad)}")
    xa = [str(x) for x in cfg.get("extra_argv") or []]
    root = e.get("plan_root") or [xa[k + 1] for k, x in enumerate(xa[:-1]) if x == "--plan-root"]
    roots = [root] if isinstance(root, str) else list(root or [])
    if not roots:
        raise ConfigError("eco: no plan root (eco.plan_root or --plan-root in extra_argv)")
    a = [str(HERE / "tree_eco.py"), str(e["base_tree"]), str(plan)] + [x for r in roots for x in ("--plan-root", str(r))] + ["--out",
         str(eco_tree_path(kit_out)), "--tools", str(Path(die_trial).resolve().parent),
         "--rep-um", _fmt(cfg["top"].get("rep_um", 150))]
    xk = kit_argv(cfg, kit_out)
    if "--region-dme-actual-max" in xk or "--clock-body-sites" in xk:
        a += ["--body-sites"]                  # the kit's site map (die_trial clock_site) is the body-site one
    if cal:
        a += ["--stage-cal", str(cal)]
    if region_map:
        a += ["--regions", str(region_map)]
    rt = e.get("resite_types") or []
    if rt:
        a += ["--resite-types", ",".join(rt if isinstance(rt, list) else [rt])]
    er = ((cfg.get("region") or {}).get("early") or {}).get("tt")
    if er:                                     # same model-ps ratio die_trial's DME early sinks use (--region-dme-early)
        a += ["--early-ratio", _fmt(er)]
    for k, f in (("max_leaf_leg_um", "--max-leaf-leg-um"), ("lift_tol_ps", "--lift-tol-ps"), ("match_um", "--match-um"),
                 ("balance_ps", "--balance-ps"), ("max_attach_leg_um", "--max-attach-leg-um"), ("near_um", "--near-um"),
                 ("core_tol_ps", "--core-tol-ps"), ("max_added_kids", "--max-added-kids")):
        if e.get(k) is not None:
            a += [f, _fmt(e[k])]
    if e.get("keep_attach"):                   # ECO loop: re-take a previous run's attaches, redo only the listed taps
        a += ["--keep-attach", str(e["keep_attach"])]
    if e.get("redo"):
        a += ["--redo", ",".join(e["redo"] if isinstance(e["redo"], list) else [e["redo"]])]
    for k, f in (("core_target_tapoff", "--core-target-tapoff"), ("no_feed_hang", "--no-feed-hang")):
        if e.get(k):
            a += [f]
    if e.get("calib"):                         # closed loop: a previous routed eco run dir (tree_eco --calib)
        a += ["--calib", str(e["calib"])]
    bt = e.get("balance_types") or []
    if bt:
        if not e.get("calib"):
            raise ConfigError("eco: balance_types needs calib (a routed run to measure the neighbour steps on)")
        a += ["--balance-types", ",".join(bt if isinstance(bt, list) else [bt])]
    return a


# --------------------------------------------------------------------------------------------------- stage registry
def coeff_sha(entry):
    body = {k: entry[k] for k in ("leg", "tap", "leg_FF", "tap_FF") if k in entry}
    return hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()[:16]


def load_registry(path=REGISTRY):
    r = json.loads(Path(path).read_text())
    if r.get("schema") != SCHEMA_REG:
        raise ConfigError(f"{path}: schema must be {SCHEMA_REG}")
    return {e["id"]: e for e in r["entries"]}


def stage_check(cfg, registry):
    """-> (ok, entry or None, reasons).  FAIL closed: a stage-consuming region form needs a named registry entry whose
    key matches the stack on cell, clock_rc and every corner/edge the builder uses."""
    reg_form = cfg["region"].get("form", "none")
    if reg_form not in STAGE_FORMS:
        return True, None, [f"region.form={reg_form}: builder balances geometrically, no stage model consumed"]
    st = cfg["stack"]
    want = dict(cell=CELLS[st["cell"]], polarity=POLARITY[st["cell"]], clock_rc=st.get("clock_rc", "ndr"))
    sm = cfg.get("stage_model") or {}
    eid = sm.get("entry")
    if not eid:
        return False, None, ["no stage_model.entry: region DME would fall back to die_trial's built-in BUFx24 1x "
                             "ladder model; name a registry entry fitted on this stack (no implicit default)"]
    e = registry.get(eid)
    if e is None:
        return False, None, [f"stage_model.entry {eid!r} not in the registry"]
    bad = []
    key = e["key"]
    for k, v in want.items():
        if key.get(k) != v:
            bad.append(f"stack {k}={v} but entry {eid} was fitted on {k}={key.get(k)}")
    for c in sm.get("corners", ["TT"]):
        if c not in key.get("corners", []):
            bad.append(f"entry {eid} has no {c} fit")
    if sm.get("edge", "rise") not in key.get("edges", []):
        bad.append(f"entry {eid} has no {sm.get('edge', 'rise')} fit")
    if e.get("coeff_sha") != coeff_sha(e):
        bad.append(f"entry {eid} coefficients do not match their recorded coeff_sha (edited by hand?)")
    if sm.get("coeff_sha") and sm["coeff_sha"] != e.get("coeff_sha"):
        bad.append(f"config pins coeff_sha {sm['coeff_sha']} but entry {eid} is {e.get('coeff_sha')}")
    return (not bad), e, bad or [f"entry {eid} matches {want} ({e.get('basis', '')})"]


def stage_cal_file(entry):
    """die_trial --region-dme-stage-cal JSON for a registry entry; None for the built-in model (die_trial default)"""
    if entry.get("builtin"):
        return None
    d = {k: entry[k] for k in ("leg", "tap", "leg_FF", "tap_FF") if k in entry}
    d["scope"] = f"ot_clk stage registry entry {entry['id']} ({entry.get('basis', '')})"
    d["source"] = entry.get("source", {})
    return d


def register_entry(cal_path, eid, cell, clock_rc, route=None, basis=None):
    c = json.loads(Path(cal_path).read_text())
    corners = ["TT"] + (["FF"] if "leg_FF" in c else [])
    e = dict(id=eid, key=dict(cell=CELLS[cell], polarity=POLARITY[cell], clock_rc=clock_rc, corners=corners,
                              edges=["rise"], route=route),
             basis=basis or c.get("scope", ""), source=dict(file=str(cal_path),
                                                            sha256=hashlib.sha256(Path(cal_path).read_bytes()).hexdigest(),
                                                            **(c.get("source") or {})))
    for k in ("leg", "tap", "leg_FF", "tap_FF", "rms_ps"):
        if k in c:
            e[k] = c[k]
    e["coeff_sha"] = coeff_sha(e)
    return e


def refit_entry(cfg, registry, a):
    """OWNER 12.17 (b): refit the region stage model of CONFIG's own stack on the routed legs of a tree it built.
    Runs fit_dme_stage_cal (rep_um from the config; built_with = the config's current registry model, so rms_built_ps
    shows how far the old model was off) and returns a registry entry keyed by the config's stack.cell/clock_rc."""
    sys.path.insert(0, str(REPO / "tools" / "die_plan"))
    import fit_dme_stage_cal
    st = cfg["stack"]
    argv = ["--tree", a.tree, "--arr-prefix", a.arr_prefix, "--corners", a.corners, "-o", a.o,
            "--rep-um", _fmt((cfg.get("top") or {}).get("rep_um", 250.0))]
    argv += ["--tap-from", a.tap_from] if a.tap_from else ["--tap"] + [str(x) for x in a.tap]
    if a.even_legs:
        argv.append("--even-legs")
    if getattr(a, "placed_stages", False):
        argv.append("--placed-stages")
    ok, cur, _ = stage_check(cfg, registry)
    built = stage_cal_file(cur) if (ok and cur) else None
    if built is not None:
        bp = Path(a.o).with_suffix(".built_with.json")
        bp.write_text(json.dumps(built, indent=1) + "\n")
        argv += ["--built-with", str(bp)]
    fit = fit_dme_stage_cal.main(argv)
    stats = {c: {k: f.get(k) for k in ("legs", "rms_ps", "rms_built_ps")} for c, f in fit["fit"].items()}
    basis = (f"ot_clk refit ({cfg['die']} {cfg['event'].get('name')}) of stack {st['cell']}/{st.get('clock_rc', 'ndr')}"
             f" on routed legs {a.arr_prefix}_<C>; " + ", ".join(f"{c} {v['legs']} legs rms {v['rms_ps']} ps"
                                                               f" (old model {v['rms_built_ps']})" for c, v in stats.items()))
    e = register_entry(a.o, a.id, st["cell"], st.get("clock_rc", "ndr"), a.route, basis)
    e["source"].update(tree=str(a.tree), arrivals=str(a.arr_prefix))
    e["fit"] = stats
    return e


def die_trial_rev(path):
    """provenance of the die_trial.py a build ran: path, file sha256, git commit of its checkout and whether its
    tools/die_plan is dirty (None outside a git checkout)"""
    path = Path(path)
    rev = dict(path=str(path), sha256=hashlib.sha256(path.read_bytes()).hexdigest()[:16] if path.is_file() else None)
    try:
        g = lambda *x: subprocess.run(["git", "-C", str(path.parent)] + list(x), capture_output=True, text=True,
                                      timeout=60).stdout.strip()
        rev["git_rev"] = g("rev-parse", "@") or None
        rev["dirty"] = bool(g("status", "--porcelain", "--", ".")) if rev["git_rev"] else None
    except (OSError, subprocess.SubprocessError):
        rev["git_rev"] = rev["dirty"] = None
    return rev


def reference_file(ref, f):
    """die runs that post-process the kit (clock_body_bays overlay) keep die_trial's own output as <stem>_GENERATED<ext>;
    compare against that when present"""
    g = Path(ref) / f"{Path(f).stem}_GENERATED{Path(f).suffix}"
    return g if g.is_file() else Path(ref) / f


def json_diff_keys(a, b, pre=""):
    """differing keys of two JSON objects: top level, and one level down inside 'meta' (tool-version provenance)"""
    out = []
    for k in sorted(set(a) | set(b)):
        if a.get(k) != b.get(k):
            if k == "meta" and isinstance(a.get(k), dict) and isinstance(b.get(k), dict):
                out += json_diff_keys(a[k], b[k], "meta.")
            else:
                out.append(pre + k)
    return out


def ctree_clock_cells(ctree_v):
    """library cells instantiated in a ctree.v (the physical record a tree.json meta.clock_cell must agree with)"""
    return sorted(set(re.findall(r"^\s*([A-Za-z0-9]+x[0-9A-Za-z]+_ASAP7_75t_[RLS])\s", Path(ctree_v).read_text(), re.M)))


def compare_replay(cfg, config, out, ok, why, rebase):
    """replay verdict of out/kit/clock vs the config's reference clock dir.  IDENTICAL_EXCEPT_META = every compared file
    byte-identical or differing only in tree.json meta keys; a meta key ABSENT in the reference (schema field added
    after the reference run, e.g. meta.clock_cell) is listed as meta_added and, for clock_cell, must name the cell
    family that the byte-identical ctree.v actually instantiates (else DIFFERENT)."""
    ref = Path(cfg["event"]["reference_clock_dir"])
    res = {}
    for f in cfg["event"].get("compare", ["tree.json", "ctree.v"]):
        x, y = out / "kit" / "clock" / f, reference_file(ref, f)
        res[f] = dict(identical=x.is_file() and y.is_file() and x.read_bytes() == y.read_bytes(),
                      sha_new=hashlib.sha256(x.read_bytes()).hexdigest()[:16] if x.is_file() else None,
                      sha_ref=hashlib.sha256(y.read_bytes()).hexdigest()[:16] if y.is_file() else None)
    for f, v in res.items():          # tree.json: name the differing top-level / meta keys (provenance-only diffs)
        x, y = out / "kit" / "clock" / f, reference_file(ref, f)
        v["reference_file"] = y.name
        if not v["identical"] and f.endswith(".json") and x.is_file() and y.is_file():
            jx, jy = json.loads(x.read_text()), json.loads(y.read_text())
            v["diff_keys"] = json_diff_keys(jx, jy)
            mx, my = jx.get("meta") or {}, jy.get("meta") or {}
            v["meta_added"] = [f"meta.{k}" for k in sorted(set(mx) - set(my))]
            if "clock_cell" in mx and "clock_cell" not in my:
                cv = out / "kit" / "clock" / "ctree.v"
                want = CELLS.get(mx["clock_cell"])
                have = ctree_clock_cells(cv) if cv.is_file() else []
                v["clock_cell_check"] = dict(meta=mx["clock_cell"], cell=want, ctree_cells=have,
                                             consistent=bool(want) and have == [want]
                                             and res.get("ctree.v", {}).get("identical", False))
    meta_only = all(v["identical"] or (v.get("diff_keys") is not None and
                                       all(k.startswith("meta.") for k in v["diff_keys"]) and
                                       v.get("clock_cell_check", {}).get("consistent", True))
                    for v in res.values())
    return dict(schema="ot_clk_replay/1", die=cfg["die"], event=cfg["event"].get("name"), config=str(config),
                reference=str(ref), stage_check="PASS" if ok else "FAIL", stage_why=why, pins_rebase=rebase,
                files=res,
                replay="IDENTICAL" if all(v["identical"] for v in res.values())
                else "IDENTICAL_EXCEPT_META" if meta_only else "DIFFERENT")


# ------------------------------------------------------------------------------------------------- region mesh form
def is_mesh(cfg):
    return (cfg.get("region") or {}).get("form") == "mesh"


def mesh_parts(cfg):
    parts = region_list(cfg["region"].get("parts"), cfg)
    if not parts or parts == "all":
        raise ConfigError("region.form mesh needs an explicit region.parts list")
    return parts


def mesh_plan(cfg):
    """what a mesh-form kit builds: inputs (with sha), parts, the region.mesh section and its sha"""
    import mesh_form
    i = cfg["inputs"]
    mesh_form.params(cfg["region"].get("mesh"))
    sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16] if Path(p).is_file() else None
    return dict(form="mesh", builder="tools/clk/mesh_form.py", plan=i["plan"], plan_sha256=sha(i["plan"]),
                tree=i["tree"], tree_sha256=sha(i["tree"]), parts=mesh_parts(cfg),
                mesh_sha=hashlib.sha256(json.dumps(cfg["region"]["mesh"], sort_keys=True).encode()).hexdigest()[:16])


def mesh_kit(cfg, out):
    import mesh_form
    built = {}
    for p in mesh_parts(cfg):
        built[p] = mesh_form.build(cfg["inputs"]["plan"], cfg["inputs"]["tree"], p, Path(out) / "mesh" / p,
                                   cfg["region"]["mesh"])
    return built


def compare_mesh(cfg, config, out):
    refs = (cfg["event"].get("reference_mesh_dirs") or {})
    files = cfg["event"].get("compare", list(MESH_FILES))
    res = {}
    for p in mesh_parts(cfg):
        if p not in refs:
            res[p] = dict(reference=None, identical=False, why="no event.reference_mesh_dirs entry")
            continue
        fr = {}
        for f in files:
            x, y = Path(out) / "mesh" / p / f, Path(refs[p]) / f
            fr[f] = dict(identical=x.is_file() and y.is_file() and x.read_bytes() == y.read_bytes(),
                         sha_new=hashlib.sha256(x.read_bytes()).hexdigest()[:16] if x.is_file() else None,
                         sha_ref=hashlib.sha256(y.read_bytes()).hexdigest()[:16] if y.is_file() else None)
        res[p] = dict(reference=refs[p], files=fr, identical=all(v["identical"] for v in fr.values()))
    return dict(schema="ot_clk_replay/1", die=cfg["die"], event=cfg["event"].get("name"), config=str(config),
                form="mesh", parts=res, replay="IDENTICAL" if all(v["identical"] for v in res.values()) else "DIFFERENT")


# ---------------------------------------------------------------------------------------------------------- commands
def _prepare(cfg, out, legacy, registry):
    ok, entry, why = stage_check(cfg, registry)
    if not ok and not legacy:
        raise SystemExit("ot_clk: STAGE MODEL CHECK FAIL (build refused):\n  " + "\n  ".join(why))
    cal = None
    if entry is not None and ok:
        d = stage_cal_file(entry)
        if d is not None:
            out = Path(out)
            out.mkdir(parents=True, exist_ok=True)
            cal = out / "ot_clk_stage_cal.json"
            cal.write_text(json.dumps(d, indent=1) + "\n")
    elif legacy and (cfg.get("stage_model") or {}).get("legacy_cal"):
        cal = cfg["stage_model"]["legacy_cal"]         # replay of a run that passed a cal file directly
    return ok, why, cal


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for n in ("check", "argv", "kit", "replay"):
        p = sub.add_parser(n)
        p.add_argument("config")
        p.add_argument("--registry", default=str(REGISTRY))
        if n != "check":
            p.add_argument("--out", default="OUT")
            p.add_argument("--legacy", action="store_true",
                           help="reproduce a historical run: stage check reported, not enforced")
            p.add_argument("--workers", type=int, default=None)
        if n in ("kit", "replay"):
            p.add_argument("--die-trial", default=str(DIE_TRIAL),
                           help="die_trial.py to run (default: this checkout); path + git sha are recorded")
        if n == "replay":
            p.add_argument("--python", default=sys.executable)
            p.add_argument("--compare-only", action="store_true",
                           help="do not run die_trial: compare the clock outputs already in --out/kit/clock")
    rf = sub.add_parser("refit")
    rf.add_argument("config")
    rf.add_argument("--registry", default=str(REGISTRY))
    rf.add_argument("--tree", required=True)
    rf.add_argument("--arr-prefix", required=True)
    rf.add_argument("--corners", default="TT,FF")
    rf.add_argument("--id", required=True)
    g = rf.add_mutually_exclusive_group(required=True)
    g.add_argument("--tap-from")
    g.add_argument("--tap", nargs=2, type=float)
    rf.add_argument("--even-legs", action="store_true")
    rf.add_argument("--placed-stages", action="store_true",
                    help="fit retained native parent_of/sites chains, including isolated region coupons")
    rf.add_argument("--route")
    rf.add_argument("-o", required=True)
    rf.add_argument("--write", action="store_true", help="append the entry to --registry (refuses a duplicate id)")
    rc_ = sub.add_parser("rec", help="region.form mesh: routed trial -> explicit_mesh_signoff rec")
    rc_.add_argument("config")
    rc_.add_argument("--trial", required=True)
    rc_.add_argument("--stage", required=True, choices=("grt", "drt"))
    r = sub.add_parser("register")
    r.add_argument("--cal", required=True)
    r.add_argument("--id", required=True)
    r.add_argument("--cell", required=True, choices=sorted(CELLS))
    r.add_argument("--clock-rc", required=True, choices=("ndr", "1x"))
    r.add_argument("--route")
    r.add_argument("--basis")
    native = sub.add_parser("native-source", help="build fresh native clock source from exact new graph and target")
    import native_clock_source
    native_clock_source.add_arguments(native)
    local = sub.add_parser("local-entry", help="place one native clock-load isolation buffer per emitted stage group")
    import local_entry
    local_entry.add_arguments(local)
    leaf = sub.add_parser("leaf-drivers", help="no register sinks on trunk legs: planned leaf driver pair per register cluster "
                          "(config section leaf_drivers; writes new provider import inputs)")
    leaf.add_argument("config")
    leaf.add_argument("--registry", default=str(REGISTRY))
    leaf.add_argument("--out", required=True)
    duty = sub.add_parser("duty", help="measured both-edge duty with shared clock calibration")
    sys.path.insert(0, str(REPO / "tools" / "die_plan"))
    import clock_duty
    clock_duty.add_arguments(duty)
    a = ap.parse_args(argv)
    if a.cmd == "native-source":
        return native_clock_source.run(a)
    if a.cmd == "local-entry":
        return local_entry.run(a)
    if a.cmd == "duty":
        return clock_duty.run(a)
    if a.cmd == "leaf-drivers":
        import leaf_drivers
        cfg = load_config(a.config)
        lc = cfg.get("leaf_drivers")
        if not lc:
            raise ConfigError(f"{a.config}: leaf-drivers needs a leaf_drivers section")
        entry = (cfg.get("stage_model") or {}).get("entry")
        print(json.dumps(leaf_drivers.run(lc, a.out, load_registry(a.registry), entry), indent=1))
        return 0
    if a.cmd == "register":
        print(json.dumps(register_entry(a.cal, a.id, a.cell, a.clock_rc, a.route, a.basis), indent=1))
        return 0
    cfg = load_config(a.config)
    if is_mesh(cfg):
        return main_mesh(cfg, a)
    if a.cmd == "rec":
        raise ConfigError("rec needs region.form mesh")
    registry = load_registry(a.registry)
    if a.cmd == "refit":
        e = refit_entry(cfg, registry, a)
        if a.write:
            r = json.loads(Path(a.registry).read_text())
            if e["id"] in [x["id"] for x in r["entries"]]:
                raise ConfigError(f"registry already has an entry {e['id']!r}")
            r["entries"].append(e)
            Path(a.registry).write_text(json.dumps(r, indent=1) + "\n")
        print(json.dumps(e, indent=1))
        return 0
    if a.cmd == "check":
        ok, _, why = stage_check(cfg, registry)
        print(("PASS" if ok else "FAIL") + ": " + "; ".join(why))
        return 0 if ok else 1
    # C-DIECLOCK-TRUNK-UNPINNED: every die_trial build (argv / kit / replay, --legacy too) resolves the eco section the same
    # way: the plan's tree of record by default, the explicit opt-out, or the config's own base_tree.  Historical replay
    # configs whose plan file is gone resolve to "unchecked" and keep the config as written.
    seed = None
    if a.cmd in ("argv", "kit", "replay"):
        cfg, seed = resolve_eco(cfg)
        print(f"ot_clk: trunk seed {json.dumps(seed)}", file=sys.stderr, flush=True)
    if a.cmd == "argv":
        ok, why, cal = _prepare(cfg, a.out, a.legacy, registry)
        rmap, _ = fill_region_map(cfg, a.out)
        print(json.dumps(dict(stage_check="PASS" if ok else "FAIL", why=why,
                              argv=kit_argv(cfg, a.out, cal, a.workers, region_map=rmap),
                              **({"trunk_seed": seed} if seed else {})), indent=1))
        return 0
    out = Path(a.out)
    ok, why, cal = _prepare(cfg, out / "kit", a.legacy, registry)
    plan, rebase = rebase_plan(cfg, out)
    rmap, rfill = fill_region_map(cfg, out, plan)
    args = kit_argv(cfg, out / "kit", cal, a.workers, plan, rmap)
    out.mkdir(parents=True, exist_ok=True)
    dt = Path(a.die_trial).resolve()
    (out / ("ot_clk_argv_compare.json" if getattr(a, "compare_only", False) else "ot_clk_argv.json")).write_text(json.dumps(dict(config=str(a.config), stage_check="PASS" if ok else "FAIL",
                                                          why=why, pins_rebase=rebase, die_trial=die_trial_rev(dt),
                                                          argv=args, **({"region_fill": rfill} if rfill else {}),
                                                          **({"trunk_seed": seed} if seed else {})),
                                                          indent=1) + "\n")
    if getattr(a, "compare_only", False):          # re-judge an existing replay's clock outputs, no rebuild
        if not (out / "kit" / "clock").is_dir():
            print(f"compare-only: {out / 'kit' / 'clock'} missing", file=sys.stderr)
            return 2
        rc = 0
    else:
        # CLK-DME-LOG (11-02): say where the die_trial log goes (die_trial logs its stages and DME progress there, flushed)
        if cfg.get("eco"):          # CLK-ECO-1: re-site the tree of record first (same python, same die_trial tools)
            ea = eco_argv(cfg, out / "kit", cal, rmap, plan, dt)
            eco_tree_path(out / "kit").parent.mkdir(parents=True, exist_ok=True)
            erc = subprocess.call([getattr(a, "python", sys.executable), "-I"] + ea,
                                  stdout=open(out / "eco.log", "w"), stderr=subprocess.STDOUT)
            print(f"ot_clk: {time.strftime('%F %T')} tree_eco rc={erc} log {out / 'eco.log'}", file=sys.stderr, flush=True)
            if erc:
                print(json.dumps(dict(rc=erc, stage_check="PASS" if ok else "FAIL", out=str(out), failed="eco")))
                return erc
        print(f"ot_clk: {time.strftime('%F %T')} die_trial kit running, log {out / 'kit.log'}", file=sys.stderr, flush=True)
        t0 = time.time()
        rc = subprocess.call([getattr(a, "python", sys.executable), str(dt)] + args,
                             stdout=open(out / "kit.log", "w"), stderr=subprocess.STDOUT)
        print(f"ot_clk: {time.strftime('%F %T')} die_trial kit rc={rc} sec={time.time() - t0:.0f}", file=sys.stderr,
              flush=True)
        if rc == 0:
            rc = part_spread_gate(cfg, out, plan)
    if rc or a.cmd == "kit":
        print(json.dumps(dict(rc=rc, stage_check="PASS" if ok else "FAIL", out=str(out))))
        return rc
    verdict = compare_replay(cfg, a.config, out, ok, why, rebase)
    (out / "replay.json").write_text(json.dumps(verdict, indent=1) + "\n")
    print(json.dumps(verdict, indent=1))
    return 0 if verdict["replay"] in ("IDENTICAL", "IDENTICAL_EXCEPT_META") else 2


def main_mesh(cfg, a):
    """check/argv/kit/replay/rec for region.form mesh (no die_trial run, no stage model)"""
    if a.cmd == "check":
        mesh_plan(cfg)
        print("PASS: region.form=mesh: equal-leg tree balanced by construction, no stage model consumed")
        return 0
    if a.cmd == "refit":
        raise ConfigError("refit: region.form mesh consumes no stage model (equal-leg tree by construction)")
    if a.cmd == "rec":
        sys.path.insert(0, str(REPO / "tools" / "die_plan"))
        import explicit_mesh_signoff
        import mesh_form
        r, warn = mesh_form.rec(a.trial, a.stage, cfg["region"]["mesh"], explicit_mesh_signoff.mesh_rc)
        if warn:
            print("WARNING:", warn)
        print(json.dumps(dict(rec=str(Path(a.trial) / f"rec_{a.stage}.json"), nodes=len(r["nodes"]), segs=len(r["segs"]),
                              taps=len(r["taps"]))))
        return 0
    if a.cmd == "argv":
        print(json.dumps(dict(stage_check="PASS", why=["region.form=mesh"], mesh=mesh_plan(cfg)), indent=1))
        return 0
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    plan = mesh_plan(cfg)
    if not getattr(a, "compare_only", False):
        plan["built"] = mesh_kit(cfg, out)
    (out / ("ot_clk_argv_compare.json" if getattr(a, "compare_only", False) else "ot_clk_argv.json")).write_text(
        json.dumps(dict(config=str(a.config), stage_check="PASS", mesh=plan), indent=1) + "\n")
    if a.cmd == "kit":
        print(json.dumps(dict(rc=0, form="mesh", out=str(out), parts=plan["parts"])))
        return 0
    verdict = compare_mesh(cfg, a.config, out)
    (out / "replay.json").write_text(json.dumps(verdict, indent=1) + "\n")
    print(json.dumps(verdict, indent=1))
    return 0 if verdict["replay"] == "IDENTICAL" else 2


if __name__ == "__main__":
    sys.exit(main())
