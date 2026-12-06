#!/usr/bin/env python3
"""AUTOLOOP/CONS-KV 2026-12-03 (DIECOMP/T3 schema v0.4 "pair_token_period"): ONE command that turns a KV die bind + the
KV lag table into every artifact of the Qwen ROM pair that carries a period or a die depth.  It chains the tools the
KV-PERIOD lane used by hand (results/rtl/kv_img_mu833_1203_onet/{build,gate}.sh); it is not a second period mechanism:
the token period stays the frame compiler's T (run_mu833.sh ONE-PERIOD) and xdie_period_check.py stays the judge.

  pair_regen.py --tree T --bind BIND --out OUT [--lag TABLE --plan PLAN --base-bind BASE] [--profile-name N]
                [--gates token|full|none] [--nc32 FILE] [--record-base DIR] [--old-target1 HEX] [--rebind] [--install REPO]

  1 lag      physical/die_plan/qwen_kvsys/autoloop_lag.json (kv_lag.py scopes); lane:* entries need --bind = the bind of
             the lagged plan and --base-bind = the bind without it; the bind must carry every lane (else refused).
             --rebind makes that bind first (kv_rebind_head.py: plan rows + bind head only, no kit, no P&R).
  2 image    run_mu833.sh BIND OUT/img: die ages, KV programme, boot images, pair image at the frame T; the token period
             and the attention-service pad are LEARNED, never given.
  3 include  OUT/include/d2d_cal_image_qc_pair.svh (compute u_cseq constants)
  4 profile  OUT/profiles/<name>/kv_dcal{.hex,.profile.json,.personalisation.json,_r0_c0.viamap.hex} (KV calendar ROM)
  5 script   OUT/qc_pair_image_gen.sh: the hand-kept env of tools/qwen_split/qc_pair_image_gen.sh, derived; it is run
             and must give the image of step 2
  6 gates    token gate (static schedule, boot ABI, cross-die link) + compute command calendar equality; full = + the
             tb_mu_kv_boot RTL bench with its 4 mutants and the old-GAP-words control
  7 record   OUT/record (the record layout) + xdie_period_check.py
  OUT/lag.json: the measured lag (diecomp.lag.v1), read back from the bind: every lane member's as-built ages.
  OUT/regen.json: every input and output by sha256.  Empty lag + the bound bind = the committed files byte for byte
  (OUT/identity.json against --record-base).  --install copies include, profile and gen script into REPO.
Exit 0 all PASS, 1 a check failed, 2 usage / lag refused, 4 the compiler refused (no single period).  Stdlib only."""
import argparse
import gzip
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))
import kv_lag as L  # noqa: E402

PROFILE = HERE / "pair_profile.json"
PROFILE_FILES = ("kv_dcal.hex", "kv_dcal.profile.json", "kv_dcal.personalisation.json", "kv_dcal_r0_c0.viamap.hex")
OLD_NC32_LINE = 'git show "$NC32:rtl/qwen_sys/static_kv_die_20261017/qkd_kv_ctl_nc32_face.sv" > "$G/src/nc32_face.sv"'
OLD_H_LINE = '^H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../.." && pwd); cd "$R"'
MUTANTS = (("kb_sealwrong", "lprg fault 04"), ("kb_u0gap", "user 0 differs from MU 0"),
           ("kb_collide", "lprg fault 10"), ("kb_gapnot", "lprg fault 01"))
KNOWN_GAPS = [
    "HASHBIND (DIECOMP 12-03): D2D period 293376 exists with 5 different (FIRST_TOKEN, ADM_LEN) sets; this command makes "
    "the 293439 set(s) from one source, it does not retire the older copies",
    "HASHBIND: the KV bound ROM via map is absent from the sealed live tree and from main; this command writes a profile "
    "directory, binding it (VIAMAP of u_dcal.u_profile) is not done here",
    "the compute face L/E calendars, QSLOT bookings and the QC glue netlist (u_cseq constants) are not rebuilt here",
    "no QC-die lane -> pair knob map: pair:* lag entries are written by their owner",
]


def die(code, msg):
    print("pair_regen: " + msg, file=sys.stderr)
    raise SystemExit(code)


def run(cmd, log, cwd, env):
    log = Path(log)
    log.parent.mkdir(parents=True, exist_ok=True)
    with log.open("w") as f:
        f.write("# " + " ".join(shlex.quote(str(c)) for c in cmd) + "\n")
        f.flush()
        return subprocess.run([str(c) for c in cmd], cwd=str(cwd), env=env, stdout=f, stderr=subprocess.STDOUT).returncode


def base_env():
    e = {k: v for k, v in os.environ.items() if not k.startswith(("OT_KV_", "D2D_")) and k not in ("CST", "KST", "HRT", "EMBRT")}
    e["PYTHONDONTWRITEBYTECODE"] = "1"
    e["PATH"] = os.path.expanduser("~/.local/opentallas-tools/bin") + os.pathsep + e.get("PATH", "")
    return e


def image_env(profile, knobs, tree):
    e = base_env()
    e.update(CST=",".join(str(x) for x in knobs["CST"]), OT_KV_HEAD_PREP_EDGES=str(knobs["HEAD_PREPARE_EDGES"]),
             OT_KV_CAL_OFS=str(knobs["CAL_OFS"]), OT_KV_LINK_PHY=str(knobs.get("LINK_PHY", 5)), OT_KV_COMPUTE_RECORD_TXD=str(knobs["COMPUTE_RECORD_TXD"]),
             OT_KV_MU_FRAME_F=str(knobs["MU_FRAME_F"]), OT_KV_MU_LINK_WINDOWS=str(knobs["MU_LINK_WINDOWS"]),
             OT_KV_CORE_SPLITS=str(Path(tree) / profile["core_splits"]))
    return e


def recipe_values(text):
    out = {}
    for k in ("KST", "HRT", "EMBRT", "F", "SERVICE_PAD"):
        m = re.search(rf"\b{k}=(\S+)", text)
        if not m:
            die(1, f"RECIPE names no {k}")
        out[k] = m.group(1)
    return out


def gen_script(text, knobs, rv, T):
    """the committed qc_pair_image_gen.sh with every D2D_* value replaced by the derived one (comments kept)"""
    want = dict(D2D_DIE_STAGES=",".join(str(x) for x in knobs["CST"]) + "/" + rv["KST"],
                D2D_HEAD_PREPARE_EDGES=knobs["HEAD_PREPARE_EDGES"], D2D_HOST_STAGES=rv["HRT"], D2D_EMB_STAGES=rv["EMBRT"],
                D2D_CAL_OFS=knobs["CAL_OFS"], D2D_COMPUTE_RECORD_TXD=knobs["COMPUTE_RECORD_TXD"],
                D2D_ATTN_SERVICE_PAD=rv["SERVICE_PAD"], D2D_TOKEN_PERIOD=T)
    if "LINK_PHY" in knobs:   # a profile without the knob (link phy 5, the historical image) keeps a script without the export
        want["D2D_PHY_EDGES"] = knobs["LINK_PHY"]
    for k, v in want.items():
        text, n = re.subn(rf"(?m)^(export (?:[^#\n]*? )?{k}=)[^\s#]+", lambda m: m.group(1) + str(v), text)
        if n != 1:
            die(1, f"qc_pair_image_gen.sh: expected one export of {k}, found {n}")
    return text


def script_env(text):
    env = {}
    for line in text.splitlines():
        if line.startswith("export D2D_"):
            for tok in shlex.split(line.split("#")[0])[1:]:
                k, v = tok.split("=", 1)
                env[k] = v
    return env


def price_record(base_price, report, static, bench_starts, pad):
    p = json.loads(Path(base_price).read_text())
    mf = report["mu_frame"]
    F, H, T = mf["F"], mf["H"], mf["T"]
    starts = {}
    for line in Path(bench_starts).read_text().splitlines():
        if line.strip():
            s, u, _ = map(int, line.split())
            if s < H:
                starts.setdefault(str(u), []).append(s)
    p["frame"].update(F=F, H=H, T_latency_user=T, filler_first_starts=static["filler_first_starts"], token_starts=starts)
    clk, tpf = p["clock_hz"], p["frame"]["tokens_per_frame"]
    p["tok_s"] = dict(latency_user=round(clk / T, 1), filler_each=round(clk / H, 1), aggregate=round(sum(tpf) * clk / H, 1))
    p["added"]["attention_service_pad"] = int(pad)
    p["period"].update(T=T, d2d_token_period=T, link_unpadded_token_path=report["link"]["token_period_unpadded"])
    return p


def stale_copies(tree, T):
    """calendar images / ROM profiles of the repository that still carry another period (report only)"""
    out = []
    tree = Path(tree)
    for p in sorted((tree / "rtl/qwen_sys/d2d_static_20261015").glob("*.sv*")):
        got = sorted({int(v) for v in re.findall(r"(?:D2D_TOKEN_PERIOD|\bPERIOD)\s*=\s*(?:\d+'d)?(\d{5,})", p.read_text())})
        if got and got != [T]:
            out.append(dict(file=str(p.relative_to(tree)), periods=got))
    for p in sorted((tree / "physical/die_plan/qwen_kvsys/dcal_rom/profiles").glob("*/kv_dcal.profile.json")):
        got = json.loads(p.read_text()).get("PERIOD")
        if got != T:
            out.append(dict(file=str(p.relative_to(tree)), periods=[got]))
    return out


def gz(src, dst):
    with open(dst, "wb") as f, gzip.GzipFile(filename="", mode="wb", fileobj=f, mtime=0) as g:
        g.write(Path(src).read_bytes())


def identity(out, record_base, include_ref, profile_ref, script_ref, name, include_name):
    """byte comparison of everything regenerated with its committed counterpart (record .gz files compared unpacked)"""
    out = Path(out)
    res = {}

    def cmp(label, a, b):
        a, b = Path(a), Path(b)
        if not b.is_file():
            res[label] = "NO-REFERENCE"
            return
        if not a.is_file():
            res[label] = "MISSING"
            return
        read = (lambda p: gzip.decompress(p.read_bytes())) if str(a).endswith(".gz") else (lambda p: p.read_bytes())
        x, y = read(a), read(b)
        if x == y:
            res[label] = "IDENTICAL"
        else:       # provenance fields that only name the build directory (absolute path -> file name)
            strip = lambda t: re.sub(rb'"/[^"\n]*/([^"/\n]+)"', rb'"\1"', t)
            res[label] = "IDENTICAL-BUT-PATHS" if str(a).endswith(".json") and strip(x) == strip(y) else "DIFFERS"
    for p in sorted((out / "record").rglob("*")):
        if p.is_file():
            r = p.relative_to(out / "record")
            cmp(f"record/{r}", p, Path(record_base) / r)
    cmp("include", out / "include" / include_name, include_ref)
    for n in PROFILE_FILES:
        cmp(f"profile/{n}", out / "profiles" / name / n, Path(profile_ref) / n)
    cmp("gen_script", out / "qc_pair_image_gen.sh", script_ref)
    return res


def gates(a, profile, tree, img, out, env, results):
    G, W = out / "gate", out / "work"
    gate_dir = REPO / profile["gate_dir"]
    W.mkdir(parents=True, exist_ok=True)
    script = (gate_dir / "token_gate.sh").read_text()
    if a.nc32:
        if OLD_NC32_LINE not in script:
            die(1, "token_gate.sh: the NC32 line moved")
        script = script.replace(OLD_NC32_LINE, f'cp {shlex.quote(str(Path(a.nc32).resolve()))} "$G/src/nc32_face.sv"')
    new_h = f'H={shlex.quote(str(gate_dir))}; R={shlex.quote(str(tree))}; cd "$R"'
    script, n = re.subn(re.escape(OLD_H_LINE[1:]), lambda m: new_h, script)
    if n != 1:
        die(1, "token_gate.sh: the root line moved")
    (W / "token_gate.sh").write_text(script)
    results["token_gate"] = "PASS" if run(["bash", W / "token_gate.sh", img, G], out / "log/token_gate.log", tree, env) == 0 else "FAIL"
    if results["token_gate"] != "PASS":
        return
    # the gate's environment = the build's compile.env
    cenv = dict(env, **L.compile_env(out))
    rc = run([sys.executable, HERE / "pair_gate_inputs.py", "bench", G, img, W / "mufrom"], out / "log/bench_inputs.log", tree, cenv)
    results["bench_inputs"] = "PASS" if rc == 0 else "FAIL"
    if rc:
        return
    rc = run([sys.executable, HERE / "pair_gate_inputs.py", "equality", G, img, W / "mufrom", W, W / "equality.json"],
             out / "log/equality.log", tree, cenv)
    results["command_calendar_equality"] = "PASS" if rc == 0 else "FAIL"
    rc = run([sys.executable, "-m", "tools.qwen_static_schedule.mu_kv_link_check", "--image", G / "link/image", "--link",
              G / "link", "--json", W / "link_check.json"], out / "log/link_check.log", tree, cenv)
    results["cross_die_link"] = "PASS" if rc == 0 else "FAIL"
    if a.gates == "full":
        boot_bench(a, tree, img, out, cenv, results)


def boot_bench(a, tree, img, out, env, results):
    """tb_mu_kv_boot on the new image + 4 mutants + (--old-target1) the old calendar's words against the new events"""
    W = out / "work"
    B = W / "benchroot"
    for d in ("results/rtl/mu_qwen_1018/kvboot", "results/arch/qwen_kv_static_programme_1017/die", "rtl/test"):
        (B / d).mkdir(parents=True, exist_ok=True)
    for p in (W / "mufrom").iterdir():
        shutil.copyfile(p, B / "results/rtl/mu_qwen_1018/kvboot" / p.name)
    shutil.copyfile(img / "cmp_mu833/target2.hex", B / "results/arch/qwen_kv_static_programme_1017/die/target2.hex")
    for e in (tree / "rtl").iterdir():
        if e.name != "test" and not (B / "rtl" / e.name).exists():
            (B / "rtl" / e.name).symlink_to(e.resolve())
    for e in (tree / "rtl/test").resolve().iterdir():
        if not (B / "rtl/test" / e.name).exists():
            (B / "rtl/test" / e.name).symlink_to(e)
    d = (tree / "rtl/test/mu_qwen_1018").resolve()
    S = W / "benchscr"
    (S / "lists").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(d / "lists/tb_mu_kv_boot.f", S / "lists/tb_mu_kv_boot.f")
    sh = (d / "run_mu_kv_boot.sh").read_text()
    sh = re.sub(r'(?m)^cd "\$W"$', 'chmod -R u+w "$W"; cd "$W"', sh)
    sh = re.sub(r'(?m)^if \[ -n "\$MF" \]; then', 'chmod -R u+w "$W"\nif [ -n "$MF" ]; then', sh)
    (S / "run.sh").write_text(sh)
    env = dict(env, VERILATOR=os.path.expanduser("~/.local/opentallas-tools/verilator-5.050/bin/verilator"))
    rc = run(["bash", S / "run.sh", B, W / "bench", "tb_mu_kv_boot"], out / "log/tb_mu_kv_boot.log", tree, env)
    results["tb_mu_kv_boot"] = "PASS" if rc == 0 else "FAIL"
    for m, want in MUTANTS:
        rc = run(["bash", S / "run.sh", B, W / "bench", m], out / f"log/{m}.log", tree, env)
        log = W / "bench" / f"{m}.log"
        hit = log.is_file() and re.search(want, log.read_text(errors="replace"))
        results[f"mutant_{m}"] = "FAIL" if rc and hit else ("UNOBSERVED" if rc == 0 else "ERROR")
    if a.old_target1:
        B2 = W / "benchroot_old"
        shutil.copytree(B, B2, symlinks=True, dirs_exist_ok=True)
        shutil.copyfile(a.old_target1, B2 / "results/rtl/mu_qwen_1018/kvboot/target1.hex")
        same = Path(a.old_target1).read_bytes() == (img / "cmp_mu833/target1.hex").read_bytes()
        rc = run(["bash", S / "run.sh", B2, W / "bench_old", "tb_mu_kv_boot"], out / "log/old_words.log", tree, env)
        log = W / "bench_old/tb_mu_kv_boot.log"
        hit = log.is_file() and re.search(r"(?m)^(FAIL|%Error)", log.read_text(errors="replace"))
        results["mutant_old_calendar_words"] = ("UNOBSERVED" if rc == 0 else "FAIL" if hit else "ERROR")
        results["old_calendar_words_identical_to_new"] = same


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tree", default=str(REPO))
    ap.add_argument("--bind")
    ap.add_argument("--base-bind")
    ap.add_argument("--plan", help="die plan the lane:* scopes are resolved on")
    ap.add_argument("--lag", help="default physical/die_plan/qwen_kvsys/autoloop_lag.json of the repo, if present")
    ap.add_argument("--profile", default=str(PROFILE))
    ap.add_argument("--profile-name")
    ap.add_argument("--record-base")
    ap.add_argument("--out", required=True)
    ap.add_argument("--gates", choices=("token", "full", "none"), default="token")
    ap.add_argument("--nc32", help="copy of the native nc32 controller face the token gate pins by commit")
    ap.add_argument("--old-target1", help="boot image of the previous calendar (stale-calendar RTL control)")
    ap.add_argument("--rebind", action="store_true")
    ap.add_argument("--install")
    a = ap.parse_args(argv)
    profile = json.loads(Path(a.profile).read_text())
    tree, out = Path(a.tree).resolve(), Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    name = a.profile_name or profile["profile_name"]
    lag = a.lag
    if lag is None and (REPO / "physical/die_plan/qwen_kvsys/autoloop_lag.json").is_file():
        lag = str(REPO / "physical/die_plan/qwen_kvsys/autoloop_lag.json")
    try:
        ents = L.entries(lag)
        lanes = {}
        if any(L.LANE_SCOPE.fullmatch(e["scope"]) for e in ents):
            if not (a.plan and a.base_bind):
                die(2, "lane:* lag entries need --plan and --base-bind")
            lanes = L.lane_delta(L.load_json(a.plan), ents)
        knobs = L.pair_knobs(profile["knobs"], ents)
    except L.LagError as e:
        die(2, str(e))
    bind = a.bind
    if a.rebind:
        if not (lanes and lag):
            die(2, "--rebind without a lane lag: nothing to rebind (give --bind)")
        if not a.base_bind:
            die(2, "--rebind needs --base-bind")
        if run(rebind_cmd(profile, Path(lag).resolve(), out / "rebind", Path(a.base_bind).resolve()), out / "log/rebind.log", REPO, base_env()):
            die(1, "rebind failed: " + str(out / "log/rebind.log"))
        bind = out / "rebind/bind"
    if not bind:
        die(2, "--bind is required")
    bgf = L.bus_groups_file(bind)
    results = {}
    if lanes:
        bad, facts = L.bind_check(L.load_json(L.bus_groups_file(a.base_bind)), L.load_json(bgf), lanes)
        (out / "bind_check.json").write_text(json.dumps(dict(lanes=lanes, failures=bad, **facts), indent=1) + "\n")
        if bad:
            die(2, "the bind does not carry the lag: " + "; ".join(bad[:4]))
        results["bind_carries_lag"] = "PASS"

    # 2 images
    img = out / "img"
    env = image_env(profile, knobs, tree)
    rc = run(["bash", tree / "physical/die_plan/qwen_kvsys/boot_v36/run_mu833.sh", Path(bind).resolve(), img],
             out / "log/run_mu833.log", tree, env)
    if rc:
        die(4 if rc == 4 else 1, f"run_mu833.sh rc {rc}: {out / 'log/run_mu833.log'}")
    report = json.loads((img / "cmp_mu833/report.json").read_text())
    T = report["mu_frame"]["T"]
    rv = recipe_values((img / "RECIPE").read_text())

    # INPUT-SCHEMA v1.4: the lag record is read back from the bind this calendar is compiled from, never request + delta
    basef = L.bus_groups_file(a.base_bind) if a.base_bind else bgf
    measured = L.readback(L.load_json(basef), L.load_json(bgf), lanes, dict(
        base_bus_groups_sha256=L.sha(basef), bus_groups_sha256=L.sha(bgf), request_lag_sha256=L.sha(lag) if lag else None))
    (out / "lag.json").write_text(json.dumps(measured, indent=0) + "\n")

    # the stale-calendar check (kv_lag.py) re-runs the calendar's prep: it must reproduce this build's prep from this bind
    with tempfile.TemporaryDirectory() as td:
        got = L.prep_of(tree, bgf, out, td)
    want = dict({n: L.sha(img / "prep" / n) for n in L.PREP_FILES}, kst="|".join(rv[k] for k in ("KST", "HRT", "EMBRT")))
    results["prep_recompute_reproduces_calendar"] = "PASS" if got == want else "FAIL"

    # 3 include, 4 profile
    inc_name = Path(profile["include"]).name
    (out / "include").mkdir(exist_ok=True)
    shutil.copyfile(img / "img_bnd/d2d_cal_image.svh", out / "include" / inc_name)
    prof = out / "profiles" / name
    if run([sys.executable, REPO / "tools/mem_compiler/kv_dcal_profile.py", "--sv", out / "include" / inc_name, "--out", prof],
           out / "log/profile.log", REPO, base_env()):
        die(1, "kv_dcal_profile.py failed: " + str(out / "log/profile.log"))

    # 5 the second copy of the env, derived and proven
    script = gen_script((REPO / profile["gen_script"]).read_text(), knobs, rv, T)
    (out / "qc_pair_image_gen.sh").write_text(script)
    senv = dict(base_env(), **script_env(script))
    rc = run(["bash", tree / "tools/qwen_split/d2d_cal_image_production.sh", out / "work/qcpair"], out / "log/qc_pair.log", tree, senv)
    same = rc == 0 and (out / "work/qcpair/d2d_cal_image.svh").read_bytes() == (out / "include" / inc_name).read_bytes()
    results["gen_script_env_gives_same_image"] = "PASS" if same else "FAIL"

    # 6 gates, 7 record
    (out / "regen.json").write_text("{}\n")
    if a.gates != "none":
        gates(a, profile, tree, img, out, env, results)
    rec = out / "record"
    (rec / "link/dv").mkdir(parents=True, exist_ok=True)
    for t in range(14):
        p = img / f"cmp_mu833/target{t}.hex"
        if p.is_file():
            shutil.copyfile(p, rec / p.name)
    shutil.copyfile(img / "targets.sha256", rec / "targets.sha256")
    gz(img / "cmp_mu833/boot_bundle.json", rec / "boot_bundle.json.gz")
    gz(img / "prep/die_ages_bound_padded.json", rec / "die_ages_bound_padded.json.gz")
    for n in ("boot_ages_bound_padded.json", "vport_dq_pads.json"):
        shutil.copyfile(img / "prep" / n, rec / n)
    shutil.copyfile(img / "img_bnd/d2d_cal_image.svh", rec / "d2d_cal_image.svh")
    for src, dst in ((img / "service_pad.json", "service_pad.json"), (img / "period_first_pass.txt", "period_first_pass.txt")):
        if src.is_file():
            shutil.copyfile(src, rec / dst)
    shutil.copyfile(prof / "kv_dcal.profile.json", rec / "kv_dcal.profile.json")
    record_base = Path(a.record_base or REPO / profile["record"])
    G, W = out / "gate", out / "work"
    if results.get("bench_inputs") == "PASS":
        for src, dst in ((G / "static.json", "static.json"), (G / "abi.txt", "abi.txt"), (W / "equality.json", "equality.json"),
                         (W / "link_check.json", "link_check.json"), (G / "link/pair_calendar.json", "link/pair_calendar.json"),
                         (W / "mufrom/bench_starts.txt", "link/kv_bench_starts.txt"),
                         (W / "qcin/kv_fs_inputs.json", "link/kv_fs_inputs.json")):
            if src.is_file():
                shutil.copyfile(src, rec / dst)
        for p in (G / "link/dv").iterdir():
            shutil.copyfile(p, rec / "link/dv" / p.name)
        price = price_record(record_base / "price.json", report, json.loads((G / "static.json").read_text()),
                             W / "mufrom/bench_starts.txt", rv["SERVICE_PAD"])
        (rec / "price.json").write_text(json.dumps(price, indent=1) + "\n")

    inputs = dict(bus_groups=str(bgf), bus_groups_sha256=L.sha(bgf), lag=lag, lag_sha256=L.sha(lag) if lag else None,
                  lanes=lanes, knobs=knobs, profile_sha256=L.sha(a.profile), tree=str(tree))
    regen = dict(schema="diecomp.kv_pair_regen.v1", T=T, H=report["mu_frame"]["H"], recipe=rv, inputs=inputs,
                 include_name=inc_name, profile_name=name, results=results, stale_copies=stale_copies(REPO, T),
                 known_gaps=KNOWN_GAPS)
    (out / "regen.json").write_text(json.dumps(regen, indent=1) + "\n")
    if (rec / "price.json").is_file():
        rc = run([sys.executable, REPO / "tools/qwen_static_schedule/xdie_period_check.py", "--record", rec, "--compute-image",
                  out / "include" / inc_name, "--kv-profile", prof / "kv_dcal.profile.json", "--json", out / "xdie.json"],
                 out / "log/xdie.log", REPO, base_env())
        results["xdie_period_check"] = "PASS" if rc == 0 else "FAIL"
    regen["outputs"] = {str(p.relative_to(out)): L.sha(p) for d in ("record", "include", "profiles") for p in sorted((out / d).rglob("*"))
                        if p.is_file()}
    regen["outputs"]["qc_pair_image_gen.sh"] = L.sha(out / "qc_pair_image_gen.sh")
    (out / "regen.json").write_text(json.dumps(regen, indent=1) + "\n")
    ident = identity(out, record_base, REPO / profile["include"], REPO / profile["profiles_dir"] / profile["profile_name"],
                     REPO / profile["gen_script"], name, inc_name)
    (out / "identity.json").write_text(json.dumps(ident, indent=1) + "\n")

    bad = [k for k, v in results.items() if v in ("FAIL", "ERROR") and not k.startswith("mutant_")]
    bad += [k for k, v in results.items() if k.startswith("mutant_") and v == "ERROR"]
    if a.install and not bad:
        root = Path(a.install)
        shutil.copyfile(out / "include" / inc_name, root / profile["include"])
        (root / profile["profiles_dir"] / name).mkdir(parents=True, exist_ok=True)
        for n in PROFILE_FILES:
            shutil.copyfile(prof / n, root / profile["profiles_dir"] / name / n)
        shutil.copyfile(out / "qc_pair_image_gen.sh", root / profile["gen_script"])
    diff = sorted(k for k, v in ident.items() if not v.startswith("IDENTICAL"))
    paths = sorted(k for k, v in ident.items() if v == "IDENTICAL-BUT-PATHS")
    print("pair_regen: T %d H %d pad %s" % (T, regen["H"], rv["SERVICE_PAD"]))
    for k, v in results.items():
        print(f"  {k}: {v}")
    print(f"  identity vs committed: {len(ident) - len(diff)}/{len(ident)} identical ({len(paths)} but for build paths: "
          f"{paths}); not identical: {diff[:12]}")
    print("pair_regen " + ("FAIL " + ",".join(bad) if bad else "PASS"))
    return 1 if bad else 0


def rebind_cmd(profile, lag, out, base_bind):
    """the bind head of the lagged plan (tools/diecomp/kv_rebind_head.py): plan rows + bus_groups, no kit, no P&R"""
    r = profile["rebind"]
    cmd = [sys.executable, str(HERE / "kv_rebind_head.py"), "--src", r["src"], "--tools", r["tools"], "--base", r["base"],
           "--asbuilt", r["asbuilt"], "--base-bind", str(base_bind), "--out", str(out), "--lag", str(lag)]
    return cmd + [x for pre in r.get("pre_rows", []) for x in ("--pre-row", pre)]


if __name__ == "__main__":
    sys.exit(main())
