#!/usr/bin/env python3
"""KV-PAIR-REGEN (KV-DIEPLAN-E 12-05): regenerate the Qwen ROM pair image as a derive step of the KV row gate.

Why: a plan row that moves the d2d_kv <-> kvs_attn / HOST / embedding lanes leaves the committed pair image record
(bind/kvbind1025/pair_image_txdp.json) stale, and the strict bind ends on PARAM_REGEN (regen_kv_2350.txdp).  The recipe
("recompile the pair image on this bind (run_mu833.sh) and commit its D2D_TXDP_K + seams") was by hand.

Step (on a bind dir that holds bus_groups.json):
  1 values   KST / HOST_REC_RT / EMB_RT (boot_v36/kst.py) and ZB_ADD (r8/kv_ep_offset_regen.py laws): the strict bind that
             failed on the stale pair image wrote no param_regen.json, so run_mu833.sh cannot read ZB_ADD from the bind
  2 compile  run_mu833.sh twice with the recipe of record (boot_v36/pair_recipe.json): pad need, then at that pad
             (run_mu833.sh itself refuses a build without ONE token period)
  3 verify   token_gate.sh (static schedule, boot ABI, cross-die link check) and xdie_period_check.py on the assembled record
  4 install  into TREE, only after 3 passed, all or nothing (rename over, never in place; a failed write is rolled back):
             pair_image_txdp.json (the d2d_kv TXDP parameter; it also names the boot image and the bind lane depths it was
             compiled on), the compute include d2d_cal_image_qc_pair.svh, the KV calendar ROM profile AND its content at the
             controller's default VIAMAP path, and the KV boot image (targets 0..13, boot bundle) under boot_v36/image_pair_regen
The step runs when the strict bind reports the stale pair image, and also when the committed record names a boot image
compiled on other lane depths (a row can move boot targets without moving the seams).
The compute include is netlist constants of the COMPUTE die (u_cseq): when it changes the receipt says compute_cobind_required.
A token period different from the period of record is refused unless --allow-t-change (the consumers outside this die must
move with it).  Fails closed: any step -> verdict FAIL with the reason, TREE untouched.

usage: kv_pair_regen.py BIND TREE OUT --plan PLAN [--recipe JSON] [--tools ROOT] [--allow-t-change] [--no-install]
Stdlib only."""
import argparse
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = "physical/die_plan/qwen_kvsys"
RECIPE_REL = f"{Q}/boot_v36/pair_recipe.json"          # a die tree's own recipe, when it carries one
PINS = HERE / "kv_pair_pins"                           # else the recipe beside this tool (a launch tree takes tools, not physical, from rt)
PAIR_REL = f"{Q}/bind/kvbind1025/pair_image_txdp.json"
INCLUDE_REL = "rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh"
PROFILE_REL = f"{Q}/dcal_rom/profiles/cal_pair_regen"
CONTENT_REL = f"{Q}/dcal_rom/bind/position2144b19/content"      # qkd_d2d_cal_seq_pin_bc4 default VIAMAP directory
BOOT_REL = f"{Q}/boot_v36/image_pair_regen"
PROFILE_FILES = ("kv_dcal.hex", "kv_dcal.personalisation.json", "kv_dcal.profile.json", "kv_dcal_r0_c0.viamap.hex")
TARGETS = tuple(f"target{i}.hex" for i in range(14))
STALE = re.compile(r"PARAM_REGEN \S+: pair image \S+ is stale for this bind")
STACKS = ("WS", "WN", "ES", "EN")


class Refuse(Exception):
    pass


def stale_in(errors):
    """True when a strict bind's error list holds the stale pair image error (the gate's trigger)"""
    return any(STALE.search(str(e)) for e in errors or [])


def _load(name, f):
    s = importlib.util.spec_from_file_location(name, f)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def zb_add(bus_groups, O):
    """ZB_ADD from the landed ASTK chain in bus_groups.json, by kv_ep_offset_regen's own laws (module O), all four stacks"""
    last, tables = {}, set()
    for st in STACKS:
        q, z, zn = {}, {}, set()
        for g in bus_groups["landing"]:
            ep = re.fullmatch(rf"astk_{st}__u_strip_u_strip_g_ep_(\d)__u_ep", g["sink"])
            for m in g["members"]:
                v = m.get("landed_stages")
                if not v:
                    continue
                if ep and m["sink_port"] == "qi":
                    q.setdefault(int(ep[1]), set()).add(v)
                elif ep and m["sink_port"] == "zi":
                    z.setdefault(int(ep[1]), set()).add(v)
                elif g["sink"].endswith("astk_" + st) and m["sink_port"] == O.ZN_PORT:
                    zn.add(v)
        if sorted(q) != list(range(8)) or sorted(z) != list(range(1, 8)) or len(zn) != 1 \
                or any(len(s) != 1 for s in list(q.values()) + list(z.values())):
            raise Refuse(f"ZB_ADD: stack {st}: ASTK chain depths incomplete or unequal (qi {sorted(q)} zi {sorted(z)} zn {sorted(zn)})")
        eo, arr = O.laws({k: min(v) for k, v in q.items()}, {k: min(v) for k, v in z.items()}, min(zn))
        tables.add(tuple(eo)); last[st] = arr
    if len(tables) != 1:
        raise Refuse(f"ZB_ADD: EP offsets differ between stacks")
    v = O.RTL_GAP + max(last.values()) - O.REF
    if v < O.RTL_GAP:
        raise Refuse(f"ZB_ADD {v}: chain shorter than the reference")
    return v


def bind_values(bind, tools):
    kst = Path(tools) / Q / "boot_v36/kst.py"
    bg = Path(bind) / "bus_groups.json"
    if not bg.is_file():
        raise Refuse(f"no {bg}")

    def run(*a):
        p = subprocess.run([sys.executable, "-I", "-B", str(kst), *a, str(bg)], capture_output=True, text=True)
        if p.returncode:
            raise Refuse(f"kst.py {a}: {(p.stderr or p.stdout).strip()[:300]}")
        return p.stdout.strip()
    O = _load("kv_ep_offset_regen_pr", Path(tools) / Q / "r8/kv_ep_offset_regen.py")
    return dict(KST=run(), HOST_REC_RT=int(run("--host-rt")), EMB_RT=int(run("--emb-rt")),
                ZB_ADD=zb_add(json.loads(bg.read_text()), O))


def is_stale(values, pair):
    return (str(pair.get("XDIE_SEAM_K")), int(pair.get("HOST_REC_RT", -1)), int(pair.get("EMB_RT", -1))) != \
        (values["KST"], values["HOST_REC_RT"], values["EMB_RT"])


def lanes_sha(bind):
    """identity of the landed lane depths of a bind (what the boot image is compiled from)"""
    bg = json.loads((Path(bind) / "bus_groups.json").read_text())
    rows = sorted(json.dumps([g["sink"], m.get("sink_port"), m.get("source"), m.get("sink_bits"), m.get("landed_stages")])
                  for g in bg["landing"] for m in g["members"])
    return hashlib.sha256("\n".join(rows).encode()).hexdigest()


def boot_stale(bind, pair):
    """True when the record names a regenerated boot image and the bind's lane depths are not the ones it was compiled on"""
    have = (pair.get("kv_boot_image") or {}).get("lanes_sha256")
    return bool(have) and have != lanes_sha(bind)


def boot_files(img):
    """-> [(source, name)] of the KV boot image of IMG; refused when a target is missing or the bundle is not the compiler's"""
    cmp_ = Path(img) / "cmp_mu833"
    out = [(cmp_ / n, n) for n in TARGETS + ("boot_bundle.json",)] + [(Path(img) / n, n) for n in ("compile.env", "RECIPE")] \
        + [(Path(img) / "img_bnd/d2d_cal_image.svh", "d2d_cal_image.svh")]
    missing = [n for p, n in out if not p.is_file()]
    if missing:
        raise Refuse(f"boot image incomplete: {missing}")
    want = json.loads((cmp_ / "report.json").read_text()).get("boot_bundle_sha256")
    have = _sha(cmp_ / "boot_bundle.json")
    if want != have:
        raise Refuse(f"boot_bundle.json {have[:12]} is not the compile report's {str(want)[:12]}")
    return out


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def new_pair_record(old, img, values, cst, source):
    """img = {D2D_*: int} of the new pair image"""
    k = [(img["D2D_TXDP_K"] >> (8 * i)) & 0xff for i in range(4)]
    c = [(img["D2D_TXDP_C"] >> (8 * i)) & 0xff for i in range(4)]
    out = dict(old)
    src = dict(old.get("source") or {})
    if src.get("kv"):
        src["kv_prev"] = src["kv"]
    src["kv"] = source
    out.update(D2D_TXDP_K=k, D2D_TXDP_C=c, sv_literal=f"32'h{img['D2D_TXDP_K']:08x}", XDIE_SEAM_K=values["KST"],
               XDIE_DIE_STAGES=f"{cst}/{values['KST']}", HOST_REC_RT=values["HOST_REC_RT"], EMB_RT=values["EMB_RT"], source=src)
    return out


def period_gate(T, recipe, allow):
    if T != recipe["T"] and not allow:
        raise Refuse(f"token period moved: {T} != period of record {recipe['T']} ({recipe.get('record')}); every consumer of the pair "
                     "must move with it -- rerun with --allow-t-change once the compute die takes the new record")
    return dict(T_record=recipe["T"], T=T, delta=T - recipe["T"], tok_s_record=round(recipe["clock_hz"] / recipe["T"], 1),
                tok_s=round(recipe["clock_hz"] / T, 1))


def compiler_root(tools, recipe):
    """the tree the compiler runs from: --tools / OT_PAIR_COMPILER_ROOT / recipe compiler_root / this tool's repo.  A die data tree
    sealed before KV-PERIOD carries a run_mu833.sh without the one-period rule: refused, never compiled with it."""
    root = Path(tools or os.environ.get("OT_PAIR_COMPILER_ROOT") or recipe.get("compiler_root") or HERE.parents[1]).resolve()
    sh = root / Q / "boot_v36/run_mu833.sh"
    if not sh.is_file() or "ONE-PERIOD" not in sh.read_text():
        raise Refuse(f"compiler root {root}: no run_mu833.sh with the ONE-PERIOD rule")
    return root


def pc_group_depths(bind, plan, out, tools):
    """KV-LD-BOUND 12-25: the bound group-bus depths of every placed kv3_pc type -> out/pc_group_depths.json (landing LD of the boot
    image).  Read from this bind's own part RTL; a bind without it is refused (the declared rows miss stages, so they are no substitute)."""
    want = sorted({p["type"] for p in json.loads(Path(plan).read_text())["partitions"] if p["type"].startswith("kv3_pc")})
    if not want:
        return None
    rtl = []
    for t in want:
        f = next((c for c in (Path(bind) / d / f"{t}_part.sv" for d in (f"native_internal_stations/{t}", "rtl")) if c.is_file()), None)
        if f is None and (Path(bind) / "rtl" / f"{t}.sv").is_file():
            f = Path(bind) / "rtl" / f"{t}.sv"       # types bound without a separate part file
        if f is None:
            raise Refuse(f"{t}: the bind carries no {t}_part.sv; the landing LD of the boot image is read from the bound RTL")
        rtl += ["--rtl", f"{t}={f}"]
    dst = Path(out) / "pc_group_depths.json"
    r = subprocess.run([sys.executable, "-I", str(Path(tools) / "tools/qwen_kv_die/pc_group_depth.py"), "table", "--plan", str(plan),
                        "--out", str(dst), "--sources", str(Path(bind) / "asbuilt_sources.json"), *rtl], capture_output=True, text=True)
    if r.returncode:
        raise Refuse("pc_group_depth.py: " + (r.stdout + r.stderr).strip()[:600])
    return dst


def compile_pair(bind, plan, out, tools, recipe, values, env0=None):
    """run_mu833.sh twice (pad need, then at that pad) -> (img dir, pad)"""
    # the recipe alone sets the compiler: a gate process carries die switches (OT_KV_*), seam overrides and D2D_* of its own
    env = {k: v for k, v in (env0 or os.environ).items()
           if not (k.startswith(("OT_KV_", "D2D_")) or k in ("CST", "KST", "HRT", "EMBRT", "NO_CONTRACT"))}
    env.update({k: str(v) for k, v in recipe["env"].items()})
    env.update(OT_KV_PLAN_JSON=str(Path(plan).resolve()), OT_KV_ASTK_ZB_ADD=str(values["ZB_ADD"]), PYTHONDONTWRITEBYTECODE="1")
    depths = pc_group_depths(bind, plan, out, tools)
    if depths:
        env["OT_KV_PC_GROUP_DEPTHS"] = str(depths.resolve())
    sh = Path(tools) / Q / "boot_v36/run_mu833.sh"

    def run(name, extra):
        log = out / f"{name}.log"
        with open(log, "w") as f:
            rc = subprocess.run(["bash", str(sh), str(Path(bind).resolve()), str(out / name)], env=dict(env, **extra),
                                stdout=f, stderr=subprocess.STDOUT).returncode
        if rc:
            raise Refuse(f"run_mu833.sh {name} rc {rc} (log {log})")
    run("img_need", {})
    pad = json.loads((out / "img_need/service_pad.json").read_text())["pad"]
    run("img", dict(OT_KV_ATTN_SERVICE_PAD=str(pad)))
    return out / "img", pad


GIT_FACE = 'git show "$NC32:rtl/qwen_sys/static_kv_die_20261017/qkd_kv_ctl_nc32_face.sv" > "$G/src/nc32_face.sv"'
HERE_LINE = 'H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../.." && pwd); cd "$R"'


def local_token_gate(text, home, root, face, wide=False):
    """the committed token gate with its two location-bound lines replaced (the committed evidence file is not edited): the
    nc32 controller face comes from the recipe's pinned copy instead of `git show` (a gate tree is not a git checkout)"""
    replacements = [(GIT_FACE, f'cp "{face}" "$G/src/nc32_face.sv"'), (HERE_LINE, f'H="{home}"; R="{root}"; cd "$R"')]
    if wide:
        replacements.append(('"$R/$A/tb_boot_age_miter.sv"',
                             '"$R/$A/tb_boot_age_miter_wide.sv" "$R/$D/qkd_kv_ctl_c32_dcfg_wide.sv"'))
    for a, b in replacements:
        if text.count(a) != 1:
            raise Refuse(f"token_gate.sh: expected exactly one line {a[:40]!r}")
        text = text.replace(a, b)
    return text


def gate_env(env0=None):
    """environment of the token gate: it builds two verilator benches, and the whole-die gate runs this step in a namespace whose home
    is read-only, so ccache (verilated.mk) must not be used (KV m2: "ccache: error: Read-only file system", no sim)"""
    # Verilator uses OBJCACHE ?= ccache. CCACHE_DISABLE still launches
    # the wrapper, which fails on hosts without a ccache binary.
    return dict(env0 or os.environ, PYTHONDONTWRITEBYTECODE="1", CCACHE_DISABLE="1", OBJCACHE="")


def build_reason(gate):
    """the first error lines of the token gate bench builds / runs, for the failure message only (never part of the verdict)"""
    out = []
    for rel in ("mu/build.log", "ages/build.log", "mu/run.log", "ages/run.log"):
        try:
            lines = (Path(gate) / rel).read_text(errors="replace").splitlines()
        except OSError:
            continue
        hit = [x.strip()[:200] for x in lines if re.search(r"^%Error|\berror:|\*\*\* \[|NOT RUN", x)]
        if hit:
            out.append(f"{rel}: {hit[0]}")
    return "; ".join(out)[:600]


def verify(img, out, tools, recipe):
    """token_gate.sh + xdie_period_check on the record assembled from IMG and the gate's compute calendar -> facts"""
    tools = Path(tools)
    X = _load("xdie_period_check_pr", tools / "tools/qwen_static_schedule/xdie_period_check.py")
    gate = out / "gate"
    face = recipe["nc32_face"]
    if hashlib.sha256(Path(face["path"]).read_bytes()).hexdigest() != face["sha256"]:
        raise Refuse(f"nc32 face {face['path']} differs from the recipe's sha256")
    script = out / "token_gate_local.sh"
    script.write_text(local_token_gate((tools / recipe["token_gate"]).read_text(), (tools / recipe["token_gate"]).parent, tools,
                                       face["path"], wide=recipe["env"].get("OT_KV_BOOT_WIDE") == "1"))
    log = out / "token_gate.log"
    with open(log, "w") as f:
        rc = subprocess.run(["bash", str(script), str(img), str(gate)], cwd=str(tools),
                            env=gate_env(), stdout=f, stderr=subprocess.STDOUT).returncode
    if rc:
        why = build_reason(gate)
        raise Refuse(f"token_gate.sh rc {rc} (log {log})" + (f": {why}" if why else ""))
    rec = out / "record"
    shutil.rmtree(rec, ignore_errors=True)
    (rec / "link").mkdir(parents=True)
    shutil.copytree(gate / "link/dv", rec / "link/dv")
    shutil.copyfile(gate / "link/pair_calendar.json", rec / "link/pair_calendar.json")
    shutil.copyfile(gate / "link/image/price.json", rec / "price.json")
    shutil.copyfile(img / "img_bnd/d2d_cal_image.svh", rec / "d2d_cal_image.svh")
    p = subprocess.run([sys.executable, "-B", str(tools / "tools/mem_compiler/kv_dcal_profile.py"), "--sv",
                        str(rec / "d2d_cal_image.svh"), "--out", str(rec / "profile")], capture_output=True, text=True, cwd=str(tools))
    if p.returncode:
        raise Refuse(f"kv_dcal_profile.py rc {p.returncode}: {p.stderr[-300:]}")
    shutil.copyfile(rec / "profile/kv_dcal.profile.json", rec / "kv_dcal.profile.json")
    bad, facts = X.check(**X.load(rec, rec / "d2d_cal_image.svh", []))
    (rec / "check.json").write_text(json.dumps(dict(verdict="FAIL" if bad else "PASS", failures=bad, facts=facts), indent=1) + "\n")
    if bad:
        raise Refuse(f"xdie_period_check: {len(bad)} failure(s): {bad[:3]}")
    lc = gate / "link_check.json"
    return dict(facts=facts, link_check=json.loads(lc.read_text()) if lc.is_file() else None)


def install_plan(out, img):
    """-> [(source, tree-relative path)] of everything the step writes; every source must exist"""
    prof = out / "record/profile"
    plan = [(out / "pair_image_txdp.json", PAIR_REL), (out / "record/d2d_cal_image.svh", INCLUDE_REL)]
    for n in PROFILE_FILES:
        plan += [(prof / n, f"{PROFILE_REL}/{n}"), (prof / n, f"{CONTENT_REL}/{n}")]
    plan.append((prof / "kv_dcal_r0_c0.viamap.hex", f"{CONTENT_REL}/kv_dcal.viamap.hex"))     # the second name of the same words
    boot = boot_files(img)
    sums = out / "SHA256SUMS"
    sums.write_text("".join(f"{_sha(p)}  {n}\n" for p, n in boot if p.is_file()))
    plan += [(p, f"{BOOT_REL}/{n}") for p, n in boot] + [(sums, f"{BOOT_REL}/SHA256SUMS")]
    missing = [str(p) for p, _ in plan if p != out / "pair_image_txdp.json" and not p.is_file()]
    if missing:
        raise Refuse(f"install sources missing: {missing[:4]}")
    return plan


def _writable_dir(d):
    have = d
    while not have.exists():                               # a new directory needs a writable existing ancestor first
        have = have.parent
    if not have.stat().st_mode & 0o200:                    # sealed trees carry read-only directories; the fork is private
        have.chmod(have.stat().st_mode | 0o200)
    d.mkdir(parents=True, exist_ok=True)


def _replace(src, dst):
    _writable_dir(dst.parent)
    tmp = dst.with_name(dst.name + ".pairregen.tmp")
    shutil.copyfile(src, tmp)
    os.replace(tmp, dst)


def install(tree, out, record, img, bind):
    """write everything or nothing -> {rel: sha256}; record = new pair_image_txdp dict (gains kv_boot_image)"""
    tree = Path(tree)
    boot = boot_files(img)
    record["kv_boot_image"] = dict(dir=BOOT_REL, boot_bundle_sha256=_sha(Path(img) / "cmp_mu833/boot_bundle.json"),
                                   targets_sha256={n: _sha(p) for p, n in boot if n in TARGETS}, lanes_sha256=lanes_sha(bind))
    (out / "pair_image_txdp.json").write_text(json.dumps(record, indent=1) + "\n")
    plan = install_plan(out, img)
    backup = out / "backup"
    shutil.rmtree(backup, ignore_errors=True)
    backup.mkdir()
    done, w = [], {}
    try:
        for k, (src, rel) in enumerate(plan):
            dst = tree / rel
            old = None
            if dst.is_file():
                old = backup / str(k)
                shutil.copyfile(dst, old)
            done.append((dst, old))
            _replace(src, dst)
            if _sha(dst) != _sha(src):
                raise Refuse(f"{rel}: written content differs from its source")
            w[rel] = _sha(dst)
    except BaseException:
        for dst, old in reversed(done):
            dst.with_name(dst.name + ".pairregen.tmp").unlink(missing_ok=True)
            if old is None:
                dst.unlink(missing_ok=True)
            else:
                _replace(old, dst)
        raise
    return w


def regen(bind, tree, out, plan, recipe_path=None, tools=None, allow_t_change=False, do_install=True):
    """-> receipt dict (verdict NOOP | PASS | FAIL); written to OUT/pair_regen.json"""
    bind, tree, out = Path(bind), Path(tree), Path(out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    R = dict(schema="opentallas.kv.pair_regen.v1", bind=str(bind), installed={})
    try:
        rp = Path(recipe_path or tree / RECIPE_REL)
        if not recipe_path and not rp.is_file():
            rp = PINS / "pair_recipe.json"
        recipe = json.loads(rp.read_text())
        face = recipe.get("nc32_face")
        if face and not Path(face["path"]).is_absolute():             # relative to the recipe, which pins it
            face["path"] = str(rp.resolve().parent / face["path"])
        tools = compiler_root(tools, recipe)
        R["tools"], R["recipe"] = str(tools), str(rp)
        old = json.loads((tree / PAIR_REL).read_text())
        R["values"] = values = bind_values(bind, tools)
        R["trigger"] = [n for n, t in (("seams", is_stale(values, old)), ("boot-lanes", boot_stale(bind, old))) if t]
        if not R["trigger"]:
            R["verdict"] = "NOOP"
        else:
            img, pad = compile_pair(bind, plan, out, tools, recipe, values)
            rep = json.loads((img / "cmp_mu833/report.json").read_text())
            T = rep["mu_frame"]["T"]
            R.update(pad=pad, F=rep["mu_frame"]["F"], H=rep["mu_frame"]["H"], aggregate_tok_s=rep["mu_frame"].get("aggregate_tok_s"))
            X = _load("xdie_img_pr", tools / "tools/qwen_static_schedule/xdie_period_check.py")
            new_img = X.parse_image((img / "img_bnd/d2d_cal_image.svh").read_text())
            old_inc = X.parse_image((tree / INCLUDE_REL).read_text()) if (tree / INCLUDE_REL).is_file() else {}
            R["image_changed"] = {k: [old_inc.get(k), new_img.get(k)] for k in sorted(new_img)
                                  if old_inc.get(k) != new_img.get(k) and new_img[k] < 1 << 32}
            R["compute_cobind_required"] = old_inc != new_img
            R["period"] = period_gate(T, recipe, allow_t_change)
            R["verify"] = verify(img, out, tools, recipe)
            rec = new_pair_record(old, new_img, values, recipe["env"]["CST"],
                                  f"KV-PAIR-REGEN: run_mu833.sh on {bind} (KST {values['KST']} HRT {values['HOST_REC_RT']} EMBRT "
                                  f"{values['EMB_RT']} ZB_ADD {values['ZB_ADD']} pad {pad} T {T}).  QC must bind the SAME image.")
            boot_files(img)                                       # refuse an incomplete image also under --no-install
            if do_install:
                R["installed"] = install(tree, out, rec, img, bind)
            R["pair_record"] = rec
            R["verdict"] = "PASS"
    except (Refuse, OSError, KeyError, ValueError) as e:
        R["verdict"], R["why"] = "FAIL", f"{type(e).__name__}: {e}"
    (out / "pair_regen.json").write_text(json.dumps(R, indent=1, default=str) + "\n")
    return R


def gate_step(bind_dir, tree, plan, out, errors, tools=None, allow_t_change=False, rebind=None, regen_fn=None):
    """the row gate's step after a strict bind.  Runs when ERRORS holds the stale pair image, or the tree's record names a boot
    image compiled on other lane depths than this bind's; else None.  A regeneration for stale seams is followed by REBIND()
    (-> bind rc), whose param_regen.json must carry the ZB_ADD the image was compiled with.
    -> dict(receipt, rebind_rc, why: None | str)"""
    seams = stale_in(errors)
    if not seams:
        if not (Path(tree) / PAIR_REL).is_file():
            return None
        try:
            if not boot_stale(bind_dir, json.loads((Path(tree) / PAIR_REL).read_text())):
                return None
        except (OSError, ValueError, KeyError) as e:
            return dict(receipt={}, rebind_rc=None, why=f"PAIR-REGEN: cannot compare the boot image with the bind: {type(e).__name__}: {e}")
    R = (regen_fn or regen)(bind_dir, tree, out, plan, tools=tools, allow_t_change=allow_t_change)
    r = dict(receipt=R, rebind_rc=None, why=None)
    if R["verdict"] != "PASS":
        r["why"] = f"PAIR-REGEN {R['verdict']}: {R.get('why') or 'bind says stale, the bind values match the record'}"
        return r
    if seams and rebind is not None:
        r["rebind_rc"] = rebind()
        try:
            pj = json.loads((Path(bind_dir) / "param_regen.json").read_text())
            zb = pj["record"]["ep_offset"]["zb_add"]
        except (OSError, ValueError, KeyError) as e:
            r["why"] = f"PAIR-REGEN: the rebind wrote no ZB_ADD to compare ({type(e).__name__})"
            return r
        if zb != R["values"]["ZB_ADD"]:
            r["why"] = f"PAIR-REGEN: rebind ZB_ADD {zb} != {R['values']['ZB_ADD']} the image was compiled with"
    return r


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("bind"); ap.add_argument("tree"); ap.add_argument("out")
    ap.add_argument("--plan", required=True); ap.add_argument("--recipe"); ap.add_argument("--tools")
    ap.add_argument("--allow-t-change", action="store_true"); ap.add_argument("--no-install", action="store_true")
    a = ap.parse_args(argv)
    R = regen(a.bind, a.tree, a.out, a.plan, a.recipe, a.tools, a.allow_t_change, not a.no_install)
    print(json.dumps({k: R.get(k) for k in ("verdict", "why", "values", "pad", "period", "compute_cobind_required")}))
    return 0 if R["verdict"] in ("PASS", "NOOP") else 1


if __name__ == "__main__":
    sys.exit(main())
