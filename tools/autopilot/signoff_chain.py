#!/usr/bin/env python3
"""Continue a reviewed kit through its existing runner, sign-off and routed LEC.

Runs inside the same ot-run allocation as the physical runner. Diagnostic CTS/GRT
goals remain diagnostics. Existing runner corner/hold policy takes precedence.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import tempfile
import sys
import time
from contextlib import contextmanager
from pathlib import Path


def load(path):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return {}


# gates a SIGNED record must carry PASS (TT setup / FF hold with one mode per corner, DRV slew/cap, clock insertion vs
# the bound band, DRC, antenna; the PG census is report-only, COORD 12-03); a missing gate is NOT RUN, never PASS
REQUIRED_GATES = ("setup_tt", "hold_ff", "drv", "clock", "drc", "antenna")


def _profile_module():
    """tools/die_plan/signoff_profile.py: in the admission bundle (die_plan/ beside this file) or a repo checkout"""
    here = Path(__file__).resolve().parent
    for d in (here / "die_plan", here.parent / "die_plan"):
        if (d / "signoff_profile.py").is_file():
            import importlib.util
            spec = importlib.util.spec_from_file_location("signoff_profile", d / "signoff_profile.py")
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            return mod
    raise RuntimeError("signoff_profile.py not staged with the chain (R-MINIMAL profile)")


def minimal():
    """OWNER 11-13 R-MINIMAL (default) vs OT_SIGNOFF_PROFILE=legacy"""
    return os.environ.get("OT_SIGNOFF_PROFILE", "minimal").strip().lower() != "legacy"


def signed(physical):
    """the record passes sign-off under the active profile.  minimal: re-judged here from the record's measured numbers
    (DRC 0, TT setup >= -42 ps, FF hold >= 0), so a record from an older kit-frozen signoff.py is judged by R-MINIMAL
    too; legacy: SIGNED or LOCAL_PASS_NEEDS_PARENT as before"""
    if minimal():
        return _profile_module().judge(physical)["verdict"] == "SIGNED"
    return physical.get("verdict") in ("SIGNED", "LOCAL_PASS_NEEDS_PARENT")


def signoff_gates(physical):
    if minimal():
        j = _profile_module().judge(physical)
        return dict(j["gates"])
    checks = physical.get("checks") or {}
    out = {}
    for k in REQUIRED_GATES:
        v = checks.get(k)
        out[k] = (v.get("verdict") or "NOT RUN") if isinstance(v, dict) else str(v) if v else "NOT RUN"
    corners = physical.get("corners") or {}
    for c in ("tt", "ff"):
        if corners and not (corners.get(c) or {}).get("done"):
            out["corner_" + c] = "NOT RUN"
    return out


def proof_stale(proof, base):
    """'' when lec.json and lec.log are both newer than 6_final.odb and 6_final.v, else the reason"""
    try:
        ref = max((base / n).stat().st_mtime for n in ("6_final.odb", "6_final.v") if (base / n).exists())
    except ValueError:
        return "routed 6_final.odb/.v missing for the proof mtime check"
    for n in ("lec.json", "lec.log"):
        p = proof / n
        if not p.is_file():
            return f"routed LEC {n} missing"
        if p.stat().st_mtime <= ref:
            return f"routed LEC {n} is not newer than 6_final (stale proof)"
    return ""


LATE_ECO_KEYS = ("verdict", "reason", "eligibility", "root", "base_signoff", "base_routed_db", "base_metrics", "best",
                 "flow", "wall_s", "max_iter", "hold_margin_ps", "kind", "schema")


def eco_tool():
    """tools/die_plan/eco_loop.py: in the admission bundle (die_plan/ beside this file) or in a repo checkout"""
    here = Path(__file__).resolve().parent
    for p in (here / "die_plan" / "eco_loop.py", here.parent / "die_plan" / "eco_loop.py"):
        if p.is_file():
            return p
    return None


def late_eco_enabled(kit, flag=True):
    """default ON (OWNER 11-01 20:0x); opt-out: --no-late-eco, OT_LATE_ECO=0, or a KIT/late_eco.off marker"""
    return bool(flag) and os.environ.get("OT_LATE_ECO", "1") != "0" and not (Path(kit) / "late_eco.off").exists()


RT_ROOT = "/srv/opentallas-scratch2/claude/rt"


def current_eco_tool(dest=None, host=None, run=subprocess.run, local=True):
    """FABLE-FLOW-1555 (C): the late ECO reads eco_loop.py + post_route_drv (prd_mk.sh ...) from rt/current AT RUN TIME, not from the admission
    bundle frozen at submit (4 of 4 late ECOs of jobs submitted before 8f3d1679753 died on the old prd_mk).  rt/current is read directly when it is
    visible, else (sealed job: /srv is hidden) tools/die_plan + physical/common_flow of the hub's rt/current are fetched over ssh
    (as the admission bootstrap fetches its bundle) into a job-local repo-shaped tree.  -> (eco_loop.py path, rt sha) or (None, why)"""
    cur = Path(RT_ROOT) / "current"
    if local and (cur / "tools/die_plan/eco_loop.py").is_file():
        return (cur / "tools/die_plan/eco_loop.py").resolve(), os.path.basename(os.path.realpath(cur))
    host = host or os.environ.get("AP_ADMISSION_HUB", "hub")
    dest = Path(dest or tempfile.mkdtemp(prefix="eco-rt-", dir=os.environ.get("TMPDIR") or "/tmp"))
    rt = RT_ROOT
    cmd = (f"cd {rt} && s=$(readlink current) && cd current && echo RT_SHA=$s >&2 && "
           "tar -cf - --exclude=__pycache__ --exclude='test_*' tools/die_plan physical/common_flow")
    try:
        src = subprocess.Popen(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=15", host, cmd],
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        ex = run(["tar", "-C", str(dest), "-xf", "-"], stdin=src.stdout)
        src.stdout.close()
        err = src.stderr.read().decode(errors="replace")
        rc = src.wait()
    except (OSError, subprocess.SubprocessError) as e:
        return None, f"fetch from {host} failed: {e}"
    sha = (err.split("RT_SHA=", 1)[1].split()[0] if "RT_SHA=" in err else "?")
    tool = dest / "tools/die_plan/eco_loop.py"
    if rc or getattr(ex, "returncode", 1) or not tool.is_file():
        return None, f"fetch from {host} rc {rc}: {err.strip()[-200:]}"
    return tool, sha


def late_eco(kit, record, runner, mem, threads, run=subprocess.call, current=current_eco_tool):
    """KW-ECO-1: the late-stage ECO loop on the kit's routed DB -> eco_loop result dict (None: tool missing)"""
    tool, why = current() if current else (None, "off")
    if tool:
        print(f"LATE_ECO_TOOLS rt {why}: eco_loop.py + post_route_drv from rt/current ({tool.parent}); ECO sign-off signoff.py {_sha(tool.parent / 'signoff.py')}", flush=True)
    else:
        tool = eco_tool()
        print(f"LATE_ECO_TOOLS SKIPPED rt/current ({why}); using the admission bundle copy {tool}", flush=True)
    if tool is None:
        return dict(verdict="ERROR", reason="eco_loop.py not staged with the chain")
    import importlib.util
    spec = importlib.util.spec_from_file_location("eco_loop", tool)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    res = mod.run_loop(kit, record, runner=runner, mem=mem, cpus=threads, run=run, tools=tool.parent)
    res["summary"] = mod.summary(res)
    retry = eco_error_retry(kit, res)
    if retry is not None:
        # COORD 11-22 ruling (3) (NEARMISS-ECO-R1): a late ECO that ends in a TOOL ERROR after an attempt retries ONCE; a kit
        # with no 5_2_route.odb seeds the retry from 5_1_grt.odb (the 6_final seed carries FILLER cells that fail DPL-0033 at
        # the incremental GRT: slw_fe_v1__clfe325744__cl08d14f0d 11-18 and 11-22)
        print(f"LATE_ECO_RETRY {res.get('verdict')}: {str(res.get('reason'))[:200]} -> once more, from {retry or 'the default seed'}", flush=True)
        first = res
        res = mod.run_loop(kit, record, root=str(Path(kit) / ("eco_retry_" + str(time.time_ns()))), runner=runner, mem=mem,
                           cpus=threads, run=run, tools=tool.parent, from_mode=retry)
        res["summary"] = mod.summary(res)
        res["error_retry"] = dict(first_verdict=first.get("verdict"), first_reason=first.get("reason"), first_root=first.get("root"),
                                  from_mode=retry or "default")
    return res


def eco_error_retry(kit, res):
    """-> None (no retry) or the retry's from_mode: 'grt' when the kit has a 5_1_grt.odb but no 5_2_route.odb, else '' (default seed)"""
    if not isinstance(res, dict) or res.get("verdict") != "ERROR" or not res.get("iterations"):
        return None
    base = list(Path(kit).glob("run/results/asap7/*/base"))
    has_route = any((b / "5_2_route.odb").is_file() for b in base)
    has_grt = any((b / "5_1_grt.odb").is_file() for b in base)
    return "grt" if has_grt and not has_route else ""


def eco_receipt(res):
    out = {k: res.get(k) for k in LATE_ECO_KEYS if k in res}
    out["summary"] = res.get("summary", "")
    out["record"] = str(Path(res["root"]) / "eco_loop.json") if res.get("root") and res.get("iterations") else None
    out["iterations"] = [{k: it.get(k) for k in ("n", "mode", "variant", "status", "reason", "metrics", "wall_s",
                                                 "commands", "signoff", "base")} for it in res.get("iterations") or []]
    return out


KFR = "/srv/opentallas-scratch2/claude/rt/current/tools/autopilot/kit_flow_refresh.py"


def flow_refresh(kit, goal, script=KFR, bundle=None):
    """TOOLS-DECOUPLE class fix (COORD 11-18): before the physical runner, the kit's verbatim copies of main flow scripts are replaced by
    the current versions (record KIT/flow_refresh.jsonl), so a fix on main reaches every stage this job has not run yet.
    FABLE-FLOW-1000 A: the job is sealed (bwrap: rt/current is not visible), so the refresher, the flow blob index and the current
    scripts come from the admission bundle this chain runs from (die_plan/__flow__); rt/current only when the bundle has none.
    A skip prints one KIT_FLOW_REFRESH SKIPPED line.  OT_FLOW_REFRESH=0 or KIT/.no_flow_refresh turns it off.  -> the refresher exit code:
    75 = FLOW-REFRESH-PARTIAL (all or nothing: nothing was changed, the caller defers the stage)."""
    b = Path(bundle) if bundle else Path(__file__).resolve().parent
    fl = b / "die_plan" / "__flow__"
    if os.environ.get("OT_FLOW_REFRESH", "1") == "0":
        print("KIT_FLOW_REFRESH SKIPPED: OT_FLOW_REFRESH=0", flush=True)
        return None
    if (fl / "kit_flow_refresh.py").is_file() and (fl / "flow_blobs.json").is_file():
        argv = [sys.executable, "-I", str(fl / "kit_flow_refresh.py"), "--kit", str(kit), "--stage", str(goal),
                "--index", str(fl / "flow_blobs.json"), "--src", f"tools/die_plan={b / 'die_plan'}",
                "--src", f"physical/common_flow={fl / 'common_flow'}", "--src", f"tools/autopilot={fl}", "--rt", str(b)]
    elif os.path.isfile(script):
        argv = [sys.executable, "-I", script, "--kit", str(kit), "--stage", str(goal)]
    else:
        print(f"KIT_FLOW_REFRESH SKIPPED: no refresher in the admission bundle {fl} and {script} is not visible in this job", flush=True)
        return None
    try:
        return subprocess.call(argv, timeout=600)
    except Exception as e:                                      # noqa: BLE001
        print(f"KIT_FLOW_REFRESH skipped: {type(e).__name__}: {e}", flush=True)
        return None


def runner_override(kit, since=0.0):
    """kit_flow_refresh.runner_override without importing it (the refresher may come from the bundle): the last flow_refresh.jsonl
    record's runner_override, when that file exists and was written by this refresh"""
    try:
        lines = (Path(kit) / "flow_refresh.jsonl").read_text().splitlines()
        alt = (json.loads(lines[-1]) if lines else {}).get("runner_override")
    except (OSError, ValueError):
        return None
    return alt if alt and os.path.isfile(alt) and os.path.getmtime(alt) >= since - 5 else None


def _sha(path):
    import hashlib
    try:
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:12]
    except OSError:
        return "-"


def run_bound_rt(kit):
    """RUN-BIND (TOOL-RELEASE 11-29): the rt sha12 K/.rt_pin_run.json binds this run to (kit_flow_refresh writes it at the run's first stage), else ''"""
    try:
        b = json.loads((Path(kit) / ".rt_pin_run.json").read_text())
        s = str(b.get("sha12") or "")
        return s if re.fullmatch(r"[0-9a-f]{12}", s) and os.environ.get("OT_RT_RUN_BIND", "1") != "0" else ""
    except (OSError, ValueError, AttributeError):
        return ""


def signoff_tool_source(bundle=None, kit=None):
    """-> (die_plan dir, label): the run's bound rt snapshot (RUN-BIND) when visible, rt/current when visible, else the admission bundle this
    chain runs from (die_plan/), else None.  A bound run whose snapshot is not visible keeps the kit's copy (None, 'run bound ...')."""
    bound = run_bound_rt(kit) if kit else ""
    if bound:
        bd = Path(RT_ROOT) / bound / "tools" / "die_plan"
        if (bd / "signoff.py").is_file():
            return bd, f"rt {bound} (run bound)"
        b = Path(bundle) if bundle else Path(__file__).resolve().parent
        try:
            bsha = str(json.loads((b / "die_plan" / "__flow__" / "flow_blobs.json").read_text()).get("sha") or "")[:12]
        except (OSError, ValueError, AttributeError):
            bsha = ""
        if bsha == bound and (b / "die_plan" / "signoff.py").is_file():
            return b / "die_plan", "admission bundle " + b.name[:20] + " (run bound)"
        return None, f"run bound to rt {bound}, not visible here: the kit keeps that run's signoff family"
    cur = Path(RT_ROOT) / "current" / "tools" / "die_plan"
    if (cur / "signoff.py").is_file():
        return cur.resolve(), "rt " + os.path.basename(os.path.realpath(Path(RT_ROOT) / "current"))
    b = Path(bundle) if bundle else Path(__file__).resolve().parent
    if (b / "die_plan" / "signoff.py").is_file():
        return b / "die_plan", "admission bundle " + b.name[:20]
    return None, "no rt/current and no admission bundle die_plan"


def stage_signoff_tool(kit, bundle=None, source=None):
    """FABLE-CLOSURE 1935 lever 5 (COORD 11-18): the sign-off (the runner's signoff.py run, the chain's fallback run, and so every
    route / finish verdict) uses the CURRENT signoff.py family, not the kit's gen-time copy (hc0: kit copy vs rt differed by 11 ps TT,
    8.6 ps hold).  kit_flow_refresh replaces only verbatim main copies inside its blob window; this stages the whole SIGNOFF_BUNDLE
    (signoff.py bundle, so the family stays API-consistent) from rt/current or the admission bundle into a temp dir, then copy +
    rename into the kit.  One SIGNOFF_TOOL line + KIT/signoff_tool.jsonl name the sha used.  Opt-out: KIT/.keep_kit_signoff."""
    kit = Path(kit)
    if (kit / ".keep_kit_signoff").exists() or os.environ.get("OT_SIGNOFF_FROM_RT", "1") == "0":
        print(f"SIGNOFF_TOOL KIT copy kept (opt-out): signoff.py {_sha(kit / 'signoff.py')}", flush=True)
        return None
    src, label = (Path(source), "given") if source else signoff_tool_source(bundle, kit)
    if src is None:
        print(f"SIGNOFF_TOOL SKIPPED ({label}): kit copy signoff.py {_sha(kit / 'signoff.py')}", flush=True)
        return None
    old = _sha(kit / "signoff.py")
    tmp = Path(tempfile.mkdtemp(prefix=".so_stage.", dir=str(kit)))
    try:
        command = [sys.executable, "-I", str(src / "signoff.py"), "bundle", str(tmp)]
        pin_helper = "native_pin_contract.py"
        # The staging directory is empty. Forward the existing pin audit's
        # missing dependency without replacing a kit-provided audit or helper.
        if (kit / "pin_audit.py").is_file() and not (kit / pin_helper).is_file() and (src / pin_helper).is_file():
            command.extend(("--with", pin_helper))
        r = subprocess.run(command,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=300)
        if r.returncode:
            print(f"SIGNOFF_TOOL SKIPPED (bundle from {src} rc {r.returncode}: {r.stderr.strip()[-200:]}): kit copy signoff.py {old}", flush=True)
            return None
        names = []
        for f in sorted(tmp.iterdir()):
            if not f.is_file():
                continue
            t = kit / f.name
            if t.is_file() and t.read_bytes() == f.read_bytes():
                continue
            os.replace(f, t)
            names.append(f.name)
        # Legacy kits lack the generator's native nominal libraries. The
        # sign-off bundle carries their replacements in a subdirectory.
        nominal = tmp / "nomcap_libs"
        target = kit / "nomcap_libs"
        if (nominal / "MANIFEST.json").is_file() and not (kit / "nomcap" / "MANIFEST.json").is_file():
            if not target.exists() and not target.is_symlink():
                os.replace(nominal, target)
                names.append(nominal.name)
            elif target.is_dir() and not target.is_symlink():
                # Complete an interrupted copy with the manifest published last.
                for member in sorted(nominal.iterdir(), key=lambda p: (p.name == "MANIFEST.json", p.name)):
                    if not member.is_file():
                        continue
                    existing = target / member.name
                    if existing.is_file() and existing.read_bytes() == member.read_bytes():
                        continue
                    os.replace(member, existing)
                    names.append(str(existing.relative_to(kit)))
        # KIT_NOT_SELF_CONTAINED 12-22: the bundle carries the supply-join receipts of the die PG flow (signoff.copy_signoff_bundle); a kit copied
        # before that has none and its flow ends at "no supply-join receipt".  A receipt the kit already holds (same or other bytes) is the kit's own and stays.
        for member in sorted((tmp / "supply_join").glob("*.json")) if (tmp / "supply_join").is_dir() else ():
            existing = kit / "supply_join" / member.name
            if existing.exists():
                continue
            existing.parent.mkdir(exist_ok=True)
            os.replace(member, existing)
            names.append(str(existing.relative_to(kit)))
        rec = {"t": time.strftime("%Y-%m-%d %H:%M:%S %Z"), "source": str(src), "label": label, "signoff_py": _sha(kit / "signoff.py"),
               "kit_copy_was": old, "replaced": names}
        with open(kit / "signoff_tool.jsonl", "a") as fh:
            fh.write(json.dumps(rec) + "\n")
        print(f"SIGNOFF_TOOL {label}: signoff.py {rec['signoff_py']} (kit copy was {old}); replaced {len(names)}: {' '.join(names)}", flush=True)
        return rec
    except (OSError, subprocess.SubprocessError) as e:
        print(f"SIGNOFF_TOOL SKIPPED ({type(e).__name__}: {e}): kit copy signoff.py {old}", flush=True)
        return None
    finally:
        import shutil
        shutil.rmtree(tmp, ignore_errors=True)


def current_review_allows(review, kit=None):
    """The canonical reviewer may withdraw a GOOD while a route waits for admission."""
    hub = review.get("review_hub")
    if not hub:
        return True
    ident = review.get("request_id")
    if (not isinstance(hub, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", hub)
            or not isinstance(ident, str) or not re.fullmatch(r"[0-9a-f]{64}", ident)):
        return False
    directory = f"coord/autopilot/private_visual_requests/{ident}"
    # The physical host may differ from the controller. Always read its canonical hub.
    cmd = (f"cat -- \"$HOME/{directory}/visual_request.json\"; printf '\\n'; "
           f"cat -- \"$HOME/{directory}/visual_review.json\"")
    argv = ["ssh", "-n", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=5",
            "hub" if hub == "localhost" else hub, cmd]
    try:
        result = subprocess.run(argv, capture_output=True, text=True, check=True, timeout=15)
        reader = json.JSONDecoder()
        request, offset = reader.raw_decode(result.stdout.lstrip())
        approval = json.loads(result.stdout.lstrip()[offset:])
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        # only a hub that cannot be reached at all (ssh status 255 / timeout): the copy the reviewer side delivered into the kit
        unreachable = getattr(exc, "returncode", None) == 255 or isinstance(exc, (OSError, subprocess.TimeoutExpired))
        copy = delivered_review(kit, hub, ident) if unreachable else None
        if not copy:
            return False
        request, approval = copy
        print(f"REVIEWED_PLACE_DELIVERED_COPY {ident} (hub {hub} unreachable)", flush=True)
    fields = ("die", "item", "attempt", "kit", "stage_fingerprint", "odb_sha256")
    return (isinstance(request, dict) and isinstance(approval, dict)
            and request.get("schema") == "placement-visual-request.v1"
            and request.get("request_id") == ident and request.get("odb") == review["odb"]
            and request.get("odb_sha256") == review["odb_sha256"]
            and approval.get("schema") == "placement-visual-review.v1"
            and approval.get("verdict") == "GOOD"
            and all(request.get(name) and request.get(name) == approval.get(name) for name in fields))


def delivered_review(kit, hub, ident, now=None):
    """(request, review) of KIT/visual_review.delivered.json when unaltered, fresh and of this request, else None
    (same rules as private_place_review.delivered, which the sealed admission bundle does not carry)"""
    try:
        doc = json.loads((Path(kit) / "visual_review.delivered.json").read_text())
        request, review, at = doc["request"], doc["review"], doc["delivered_at"]
        now = time.time() if now is None else now
        if (doc["schema"] != "placement-visual-delivery.v1" or doc["request_id"] != ident or doc["hub"] != hub
                or doc["review_sha256"] != hashlib.sha256(json.dumps(review, sort_keys=True).encode()).hexdigest()
                or not -300 <= now - at <= 7200):
            return None
    except (OSError, ValueError, KeyError, TypeError):
        return None
    return request, review


def gate_resume_file(kit):
    """The kit_resume.py the reviewed-resume gate runs: the launching tool's copy, else the kit's.  The launching tool is a git tree
    (beside this script) or the admission bundle, which carries it at die_plan/__flow__/ (stage_admission_tools).  P-RESUME-GATE-INERT 11-29:
    only the first place was searched, so in every real chain the kit's old copy still ran and refused on .rt_pin_run.json.
    OT_KIT_RESUME_FROM_KIT=1 takes the kit's copy."""
    here = Path(__file__).resolve()
    if os.environ.get("OT_KIT_RESUME_FROM_KIT") != "1":
        for mine in (here.with_name("kit_resume.py"), here.parent / "die_plan/__flow__/kit_resume.py"):
            if mine.is_file():
                return mine
    return Path(kit) / "kit_resume.py"


def prepare_reviewed_place(kit, runner, goal, review):
    """Fail closed after tool refresh if ORFS would start before the reviewed placement."""
    paths = list(kit.glob("run/results/asap7/*/base/3_place.odb"))
    if len(paths) != 1 or str(paths[0].relative_to(kit)) != review["odb"] or not paths[0].stat().st_size:
        raise ValueError("review does not name the kit's unique nonempty detailed placement")
    before = paths[0].stat()
    with paths[0].open("rb") as placed:
        if hashlib.file_digest(placed, "sha256").hexdigest() != review["odb_sha256"]:
            raise ValueError("reviewed detailed placement bytes changed")
    if "OT_STAGE_RESUME_V1" not in Path(runner).read_text(errors="replace"):
        raise ValueError("runner cannot resume from the reviewed stage")
    # P-RESUME-GATE-FROM-LAUNCHER 11-29 (COORD, TOOL-STAGEBAL refusal post): the stale-placement check is a GATE of the launching tool, not of the run's pinned design.
    # Under RUN-BIND a kit placed on an old rt carries that rt's kit_resume.py, so a fix of the check (a48a2778ccc .rt_pin_run.json, the wider stamp set) never reached
    # runs in flight and every reviewed kit placed before it was refused on resume.  The check now runs from the copy beside this script (the launching tool: the
    # admission bundle of the driver, rt/current); the kit's own copy is the fallback when that one is absent.  OT_KIT_RESUME_FROM_KIT=1 restores the old behaviour.
    src = gate_resume_file(kit)
    print(f"REVIEWED_RESUME_GATE {src}", flush=True)
    helper = importlib.util.spec_from_file_location("kit_resume", src)
    if not helper or not helper.loader:
        raise ValueError("stock stage resume helper is missing")
    kr = importlib.util.module_from_spec(helper)
    helper.loader.exec_module(kr)
    prev = load(kit / "resume.json")
    why = {}
    plan = kr.auto_plan(str(kit), goal, why_out=why, prior=prev) or {}
    if plan.get("start") not in ("cts", "grt", "route") or "place" not in plan.get("reused_steps", ()):
        raise ValueError("stock resume cannot reuse the reviewed detailed placement (" + str(why.get("why") or "no reusable place step")[:300]
                         + "); the placement is stale for this kit: rebuild it with kit_wave.py private-spec DIE ITEM --resume-from ATTEMPT_DIR "
                           "--restart-at place (add --probe-only for a cts/grt probe)")
    if not current_review_allows(review, kit):
        raise ValueError("canonical exact placement approval is missing, rejected or changed")
    after = paths[0].stat()
    if (before.st_ino, before.st_size, before.st_mtime_ns) != (after.st_ino, after.st_size, after.st_mtime_ns):
        raise ValueError("reviewed placement changed during admission")
    # The runner sees this exact plan. Disable its permissive auto-plan fallback on reviewed continuations.
    with tempfile.NamedTemporaryFile("w", dir=kit, prefix=".reviewed-resume-", delete=False) as f:
        temp = Path(f.name)
        json.dump(plan, f, indent=1)
    try:
        temp.replace(kit / "resume.json")
    finally:
        temp.unlink(missing_ok=True)


KIT_PLAN_FILE = "kit_plan.json"      # the plan this kit was generated from (kit_wave copies it at gen; kit_resume never counts it as an input)


def kit_toolcheck(kit, run=subprocess.call):
    """FLOW-RESUME 12-06: the kit's own (refreshed) kit_resume.py toolcheck: a sign-off bundle member signoff.py imports at module level and the kit
    lacks is copied from the run's rt snapshot, for EVERY goal (the post-CTS gate imports signoff.py under cts / grt too).  -> 0, or 15 when one is
    missing and cannot be found (KIT_TOOLS_MISSING printed); a kit_resume.py without the command = 0"""
    tool = Path(kit) / "kit_resume.py"
    try:
        if not tool.is_file() or '"toolcheck"' not in tool.read_text(errors="replace"):
            return 0
    except OSError:
        return 0
    return 15 if run([sys.executable, "-I", str(tool), "toolcheck", str(kit)]) == 15 else 0


def route_reuse_stale(kit, run=subprocess.run):
    """FLOW-RESUME 12-06: after a runner that reused the detail route (resume.json route_reuse): '' or why the reused route is stale (routed again is
    fine and reported as such by the tool; a CTS / GRT database rewritten UNDER the reused route is not).  K/.resume_from = route is written so the
    next resume routes from the new GRT database"""
    kit = Path(kit)
    tool = kit / "kit_resume.py"
    if not load(kit / "resume.json").get("route_reuse") or not tool.is_file():
        return ""
    try:
        r = run([sys.executable, "-I", str(tool), "route-verify", str(kit)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=600)
    except (OSError, subprocess.SubprocessError):
        return ""
    if r.returncode != 4:
        return ""
    try:
        bad = json.loads(r.stdout.split("KW_ROUTE_REUSE_VERIFY ", 1)[1].splitlines()[0]).get("bad") or []
    except (IndexError, ValueError):
        bad = ["route-verify exit 4"]
    upstream = [b for b in bad if "rewritten under the reused route" in b]
    if not upstream:
        return ""                                      # the route itself was redone in this run: a fresh route, nothing stale
    try:
        (kit / ".resume_from").write_text("route\n")
    except OSError:
        pass
    return "; ".join(upstream)


def kit_image(kit):
    try:
        line = (Path(kit) / "orfs_image").read_text().splitlines()[0].strip()
    except (OSError, IndexError):
        line = ""
    return os.environ.get("OT_KIT_ORFS_IMAGE") or line or "openroad/orfs:asap7lock"


def merged_drc_rerun(kit, mem, run=subprocess.call):
    """FLOW-RESUME 12-06 (sign-off chain: STA -> signoff.py -> merged DRC -> export, resumed without a route): the runner's in-flow merged-DRC step,
    run again when the kit ships merged_gds_drc.py and holds no VERDICT of it (never run, or verdict ERROR = an input / tool problem such as a
    core GDS that was not reachable then).  A PASS or FAIL verdict is a result and stays.  The earlier output dir is kept beside the new one.
    -> None (nothing to do) or the tool's exit code"""
    kit = Path(kit)
    tool, d = kit / "merged_gds_drc.py", kit / "merged_gds_drc"
    if not tool.is_file() or load(d / "verdict.json").get("verdict") in ("PASS", "FAIL"):
        return None
    if d.exists():
        os.replace(d, kit / ("merged_gds_drc.prev_" + str(time.time_ns())))
    rc = run([sys.executable, "-I", str(tool), "kit", "--kit", str(kit), "--image", kit_image(kit), "--mem-gb", str(mem)])
    v = load(d / "verdict.json")
    shown = v.get("verdict") or "no verdict"
    if shown not in ("PASS", "FAIL"):          # an ERROR is an input / tool problem (e.g. a core GDS that is not reachable): stage 3 did NOT RUN
        shown = f"NOT RUN (stage 3 pending: {'; '.join(map(str, v.get('problems') or [])) or shown}"[:300] + ")"
    print(f"MERGED_GDS_DRC rc {rc} ({d / 'verdict.json'}: {shown}; signoff-only resume)", flush=True)
    return rc


def signoff_only_command(kit, out):
    """the runner's own sign-off call (run_kit.sh tail) on the kit's existing final database: same image, corners and flow tag"""
    kit = Path(kit)
    image, tag = "openroad/orfs:asap7lock", ""
    for name in ("orfs_image", "flow_tag"):
        try:
            line = (kit / name).read_text().splitlines()[0].strip()
        except (OSError, IndexError):
            line = ""
        if name == "orfs_image" and line:
            image = line
        elif name == "flow_tag":
            tag = line
    image = os.environ.get("OT_KIT_ORFS_IMAGE") or image
    return ([sys.executable, "-I", str(kit / "signoff.py"), "run", "--run-dir", str(kit / "run"), "--kit", str(kit), "--out", str(out),
             "--image", image, "--corners", "tt,ff"] + (["--flow-tag", tag] if tag else []))


def stage1_kit(kit, environ=None):
    """STAGE1-PROFILE 12-06: the kit was generated for stage 1 (K/stage, written by gen_phys; run_kit.sh then routes without timing repair and
    writes K/stage1*/signoff.json instead of the timing sign-off).  env OT_STAGE = 2 | 3 or K/stage = 2 | 3 is the full chain.  A kit from
    before the profile has no K/stage and keeps the full chain."""
    v = str((os.environ if environ is None else environ).get("OT_STAGE") or "").strip()
    try:
        f = (Path(kit) / "stage").read_text().split()[0]
    except (OSError, IndexError):
        return False
    return (v or f) not in ("2", "3")


def kit_signoff_bind_advisory(kit):
    """OWNER 12-06 stages: in stage 1 a failed sign-off binding is one advisory line, never a stop (S81 serdes kits generated by an older
    gen_phys were refused before place for a netlist-alias step that only the timing sign-off uses).  No sibling import: the admission
    bundle runs this file flat, without tools/die_plan beside it."""
    v = str(os.environ.get("OT_STAGE") or "").strip()
    if not v:
        try:
            v = (Path(kit) / "stage").read_text().split()[0]
        except (OSError, IndexError):
            v = "1"
    strict = str(os.environ.get("OT_STAGE1_STRICT") or "").strip()
    if v in ("2", "3") or strict == "1" or "KIT_SIGNOFF_BIND" in strict:
        return False
    print("STAGE1-ADVISORY KIT_SIGNOFF_BIND: check failed, see kit_signoff_bind_*.json (sign-off binding is stage 2 / 3 input)", flush=True)
    return True


@contextmanager
def stage1_admission_runner(kit, runner, goal):
    """Apply the live route-only GRT adapter to an older stage-aware runner."""
    if goal not in ("route", "finish") or not stage1_kit(kit):
        yield runner
        return
    original = Path(runner)
    try:
        source = original.read_text()
    except (OSError, UnicodeError):
        yield runner
        return
    if "OT_S1" not in source:
        yield runner
        return
    here = Path(__file__).resolve().parent
    helper = here / "stage1_resume.py"
    if not helper.is_file():
        helper = here / "die_plan" / "__flow__" / "stage1_resume.py"
    if not helper.is_file():
        yield runner
        return
    spec = importlib.util.spec_from_file_location("stage1_resume", helper)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    patched, _, fatal = module.stage1_runner(source)
    if fatal or patched == source:
        yield runner
        return
    # Keep the same directory so generated relative paths retain their meaning.
    with tempfile.NamedTemporaryFile(mode="w", dir=original.parent, prefix=".stage1-admission-", suffix=".sh") as out:
        out.write(patched)
        out.flush()
        print(f"STAGE1-ADMISSION using current route-only GRT adapter for {original}", flush=True)
        yield out.name


def counted_sha(unit, given=None):
    """the database STAGE1-TALLY counts for this unit: a sha256, "none" (no counted row), or None when neither can be known.  A sealed
    job cannot see the tally: its launcher passes `--counted-db SHA|none` (or env OT_COUNTED_DB); ambiguity is unknown too"""
    given = given or os.environ.get("OT_COUNTED_DB")
    if given:
        return given.strip().lower() if re.fullmatch(r"(?i)none|[0-9a-f]{12,64}", given.strip()) else None
    for d in (Path(__file__).resolve().parent / "die_plan", Path(__file__).resolve().parent.parent / "die_plan"):
        if (d / "counted_db.py").is_file():
            sys.path.insert(0, str(d))
            break
    try:
        import counted_db
        got = sorted({v[0] for (_die, u), v in counted_db.table().items() if u == unit})
    except Exception:                                           # noqa: BLE001  resolver / table not visible
        return None
    return got[0] if len(got) == 1 else (None if got else "none")


def records_of_database(kit, records, counted=counted_sha):
    """R26 C5: older records are used only when they are of THE database, never just the newest file.
    -> (records, wanted sha or None, how): how = "counted" | "FALLBACK no counted row: current routed database" | "UNKNOWN ..." """
    want, how = counted(Path(kit).name), "counted"
    if want is None:
        return [], None, "UNKNOWN: the count table is not visible here and no --counted-db was given"
    if want == "none":
        how = "FALLBACK no counted row: current routed database"
        odbs = list(Path(kit).glob("run/results/asap7/*/base/6_final.odb"))
        want = _sha(odbs[0]) if len(odbs) == 1 else "-"          # 12 hex digits
        if want == "-":
            return [], None, how + " (no unique 6_final.odb)"
    shas = [str((load(p).get("inputs") or {}).get("odb_sha256") or "") for p in records]
    if how != "counted" and records and not any(shas):          # records of a tool that did not name its database
        return records, want, how + " (records name no database)"
    return [p for p, got in zip(records, shas) if got and (got.startswith(want) or want.startswith(got))], want, how


def stage1_finish(kit, started, receipt, done, run=subprocess.call):
    """the chain end of a stage-1 kit: the runner's stage-1 record, else (a runner that stopped before it) one made here from the routed
    database by the same call.  ROUTED = exit 0; no timing sign-off, no routed LEC (stage 2 / 3)."""
    kit = Path(kit)
    recs = [p for p in kit.glob("stage1*/signoff.json") if p.stat().st_mtime >= started - 2]
    if not recs:
        bases = [p.parent for p in kit.glob("run/results/asap7/*/base/6_final.odb")]
        if len(bases) != 1 or not (kit / "signoff.py").is_file():
            return done(3, "ROUTE_MISSING", "stage 1: no unique routed 6_final.odb and staged signoff tool")
        so = kit / ("stage1_autopilot_" + str(time.time_ns()))
        code = run([sys.executable, str(kit / "signoff.py"), "stage1", "--base", str(bases[0]), "--kit", str(kit), "--out", str(so)],
                   env=dict(os.environ, SIGNOFF_DOCKER=os.environ.get("SIGNOFF_DOCKER", "docker")))
        receipt["stage1_exit"] = code
        recs = [so / "signoff.json"]
        if not recs[0].is_file():
            return done(code or 3, "STAGE1_RECORD_MISSING", "stage 1: the short scan + PG record tool wrote no record")
    so = max(recs, key=lambda p: p.stat().st_mtime)
    rec = load(so)
    receipt.update(stage=1, profile="stage1", signoff=str(so), tier=rec.get("tier"))
    if rec.get("tier") == "ROUTED":
        return done(0, "ROUTED", "stage 1 complete: detail route, short scan 0, PG connectivity PASS, record spooled for the tier ROUTED export; "
                    "timing is stage 2, LEC / merged DRC stage 3 (not run)")
    return done(1, "NOT_ROUTED", "stage 1: " + "; ".join(str(r) for r in (rec.get("reasons") or [])[:4]))


def continue_kit(kit, runner, goal, mem, threads, run=subprocess.call, preflight=None, proof_only=False, lec=None,
                 late=True, eco_loop=late_eco, plan_dir=None, refresh=flow_refresh, so_tool=stage_signoff_tool,
                 preflight_only=False, reviewed_place=None, signoff_only=False, toolcheck=kit_toolcheck, reuse_check=route_reuse_stale,
                 counted_db_arg=None):
    kit = Path(kit).resolve()
    started = time.time()
    if signoff_only and goal in ("cts", "grt"):
        print(f"SIGNOFF-ONLY refused: goal {goal} is a diagnostic, it has no sign-off", flush=True)
        return 3
    prior = {str(p): (p.stat().st_mtime_ns, p.stat().st_size)
             for p in kit.glob("signoff*/signoff.json")}
    preflight = Path(preflight) if preflight else kit / "kit_preflight.py"
    if not preflight.is_file() and preflight != kit / "kit_preflight.py":
        print("KIT_PREFLIGHT FAIL: staged source tool missing", flush=True)
        return 3
    if preflight.is_file():
        # KW-FIX-44 11-10 (DIE-KV-97): this run has no plan dir, so the plan-reading contract checks (macro_pin_grid
        # ...) FAIL 'no plan contents (pass --plan-dir)'; it then overwrote KIT/preflight.json, the gen-time --plan-dir
        # verdict.  Its own receipt is kept; KIT/preflight.json stays the gen-time one.
        # P-PREFLIGHT-NOPLAN-RC3 11-29 (SHARED-LAUNCH, FABLE-FLOW-0447 1.17): the plan-less chain run printed 'KIT_PREFLIGHT SKIP macro_channels /
        # macro_pin_grid / ... no plan contents' and 'SKIP SEAT-ORIENT-PREFLIGHT no plan'.  The kit carries the plan it was generated from
        # (KIT_PLAN_FILE, copied by the wave at gen); the chain hands exactly that file to the preflight (--plan), so no check is skipped.
        tool_txt = preflight.read_text(errors="replace")
        kit_plan = kit / KIT_PLAN_FILE
        if plan_dir:
            extra = ["--plan-dir", str(plan_dir)]
        else:
            extra = ["--no-emit"] if (kit / "preflight.json").is_file() and "--no-emit" in tool_txt else []
            if kit_plan.is_file() and "'--plan'" in tool_txt:
                extra += ["--plan", str(kit_plan)]
        rc = run([sys.executable, str(preflight), str(kit), "--out",
                  str(kit / ("preflight_autopilot_" + str(time.time_ns()) + ".json"))] + extra)
        if rc and minimal():
            # R-MINIMAL: kit preflight (R-CAP / reach / core-tap / street) is ADVISORY -- reported, never blocks
            print(f"KIT_PREFLIGHT ADVISORY: preflight exit {rc} (R-MINIMAL: not blocking)", flush=True)
            rc = 0
        if rc:
            print("KIT_PREFLIGHT FAIL: autopilot stopped before physical runner", flush=True)
            return rc
    # KIT-BIND 12-06: sign-off binding (FF binding files, merged-DRC modules, alias step, view shas, finish-script excludes): fail closed, also
    # under R-MINIMAL (a kit without them signs with ff_ref_missing / merged_gds_drc NOT RUN / no merged check at all)
    _bind = next((c for c in ([preflight.parent / "kit_signoff_bind.py"] if preflight.is_file() else []) + [kit / "kit_signoff_bind.py"]
                  if c.is_file()), None)
    if _bind is None:
        print("KIT_SIGNOFF_BIND NA (no kit_signoff_bind.py in this runtime)", flush=True)
    else:
        _rc = run([sys.executable, "-I", str(_bind), str(kit), "--out", str(kit / ("kit_signoff_bind_" + str(time.time_ns()) + ".json"))])
        if _rc and kit_signoff_bind_advisory(kit):
            _rc = 0
        if _rc:
            print("KIT_SIGNOFF_BIND FAIL: autopilot stopped before physical runner", flush=True)
            return _rc
    if preflight_only:
        # PREFLIGHT-EARLY-1122 (COORD 21:0x, HEAD w13): kit_wave runs this exact route-chain preflight at gen, before place
        print(f"KIT_PREFLIGHT ROUTE-CHAIN {'PASS' if preflight.is_file() else 'NA (no kit_preflight.py)'}: preflight-only, no runner", flush=True)
        return 0
    if not proof_only and refresh:
        t_ref = time.time()
        frc = refresh(kit, goal)
        if frc == 75:
            # FLOW-PROC-A (FABLE-FLOW-0800 e): the all-or-nothing flow refresh could not write every file (it printed the
            # KIT_FLOW_REFRESH FAIL FLOW-REFRESH-PARTIAL line, the kit is unchanged): defer the stage, never run it on mixed flow files
            print("FLOW-REFRESH-PARTIAL: stage deferred before the physical runner (autopilot class CRASH infra-flow-refresh)", flush=True)
            return 75
        alt = runner_override(kit, t_ref)
        if alt and alt != str(runner):
            print(f"KIT_FLOW_REFRESH runner override: {runner} is read-only in this job; running the refreshed copy {alt}", flush=True)
            runner = alt
    if not proof_only and so_tool and goal not in ("cts", "grt"):
        so_tool(kit)
    if not proof_only and toolcheck and toolcheck(kit) == 15:      # its own subprocess: the injected runner counts physical steps only
        print("KIT_TOOLS_MISSING: autopilot stopped before physical runner (every stage database is kept)", flush=True)
        return 15
    runner_env = []
    if not proof_only and reviewed_place is not None:
        try:
            prepare_reviewed_place(kit, runner, goal, reviewed_place)
        except (OSError, TypeError, ValueError, KeyError) as exc:
            print(f"REVIEWED PLACE REFUSED: {exc}; physical runner not started", flush=True)
            return 3
        runner_env = ["env", "OT_RESUME=0"]
    if signoff_only:
        # FLOW-RESUME 12-06 (OWNER: "resumed from the failure point, rather than doing again from scratch"): the route and finish of this kit are done
        # and the earlier sign-off step ended on a tool / infra cause.  No runner, no route: a NEW sign-off record on the existing final database
        # (the same call as the runner's tail), then the gates and the routed LEC as always.  Earlier records stay where they are.
        print(f"SIGNOFF-ONLY {kit}: physical runner not started; sign-off re-run on the existing routed database", flush=True)
        merged_drc_rerun(kit, mem, run)
    rc = 0
    if not (proof_only or signoff_only):
        with stage1_admission_runner(kit, runner, goal) as active_runner:
            rc = run(runner_env + ["bash", active_runner, str(kit), goal, str(mem), str(threads)])
    if goal in ("cts", "grt"):
        return rc
    receipt = {"started": started, "runner_exit": rc, "goal": goal,
               "verdict": "INCOMPLETE", "proof_only": proof_only, "mem_gb": mem}
    if signoff_only:
        receipt["signoff_only"] = True
    out = kit / ("autopilot_chain_" + str(time.time_ns()) + ".json")

    def done(code, verdict, reason):
        eco = receipt.get("eco") or {}
        if eco.get("summary") and verdict != "PASS":
            # the FAIL evidence names the late-ECO result (class table: "late-ECO exhausted")
            reason = f"{reason}; {eco['summary']}"
        receipt.update(verdict=verdict, reason=reason, finished=time.time())
        out.write_text(json.dumps(receipt, indent=1) + "\n")
        return code

    records = [p for p in kit.glob("signoff*/signoff.json")
               if proof_only or prior.get(str(p)) != (p.stat().st_mtime_ns, p.stat().st_size)]
    if signoff_only:
        records = []                                     # always a fresh record: the earlier one is the tool failure being resumed
    if proof_only and records:
        records, want, how = records_of_database(kit, records, counted=lambda u: counted_sha(u, counted_db_arg))
        receipt["record_selection"] = dict(rule=how, database=want)
        if not records:
            return done(3, "SIGNOFF_MISSING", "proof-only: no sign-off record chosen (%s; database %s)" % (how, str(want)[:16]))
    stale = "" if (proof_only or signoff_only or not reuse_check) else reuse_check(kit)
    if stale:
        receipt["route_reuse_stale"] = stale
        return done(1, "ROUTE_REUSE_STALE", "the reused detail route sits on a database this run rewrote (" + stale + "); "
                    "K/.resume_from = route is set: the next resume routes again from the new GRT database")
    # KW-ECO-1 (OWNER 11-01 20:0x): a routed sign-off that fails only TIMING / DRV / small DRC is repaired on its own
    # routed DB (one ECO iteration on a real near miss, OWNER 11-07; eco_loop.py) BEFORE it is reported as a failure; sign-off + routed LEC unchanged.
    if records and not proof_only and rc in (0, 1) and late_eco_enabled(kit, late):
        latest = max(records, key=lambda p: p.stat().st_mtime)
        if not signed(load(latest)):
            res = eco_loop(kit, latest, runner, mem, threads, run=run) or {}
            receipt["eco"] = eco_receipt(res)
            best = res.get("best") or {}
            if res.get("verdict") == "PASS" and best.get("signoff"):
                link = kit / ("signoff_eco_" + str(time.time_ns()))
                os.symlink(Path(best["signoff"]).parent, link)
                records = [link / "signoff.json"]
                rc = 0 if signed(load(records[0])) else 1
                receipt["eco"]["signoff_link"] = str(link)
    # signoff.py returns 1 for local-PASS-needs-parent. It is a valid
    # provisional result, so prove the route while preserving WAIT-PARENT.
    pending_parent = (rc == 1 and records and
                      load(max(records, key=lambda p: p.stat().st_mtime)).get("verdict") == "LOCAL_PASS_NEEDS_PARENT")
    if rc == 1 and records and minimal() and signed(load(max(records, key=lambda p: p.stat().st_mtime))):
        # R-MINIMAL: the kit's own (frozen, legacy) signoff.py said NOT SIGNED / NEEDS_PARENT on an advisory gate
        rc, pending_parent = 0, False
    if rc and not pending_parent:
        return done(rc, "RUNNER_FAIL", "physical runner did not complete")
    if not records and not proof_only and not signoff_only and stage1_kit(kit):
        return stage1_finish(kit, started, receipt, done, run)          # STAGE1-PROFILE: route + record + export; nothing later gates it
    if proof_only and not records:
        return done(3, "SIGNOFF_MISSING", "proof-only requires an existing physical signoff record")
    if not records:
        # Recover the historical route-only runner gap without routing again.
        # Only an actual final ODB+SPEF is sufficient for per-corner sign-off.
        bases = [p.parent for p in kit.glob("run/results/asap7/*/base/6_final.odb")
                 if (p.parent / "6_final.spef").is_file()]
        if len(bases) != 1 or not (kit / "signoff.py").is_file():
            return done(3, "SIGNOFF_MISSING", "no unique final ODB/SPEF and staged signoff tool")
        so = kit / ("signoff_autopilot_" + str(time.time_ns()))
        # a sealed job has no_new_privileges: signoff.py's "sudo docker" default left no scan report (75 S81 rows, 12-08)
        code = run(signoff_only_command(kit, so) if signoff_only else
                   [sys.executable, str(kit / "signoff.py"), "run", "--base", str(bases[0]), "--kit", str(kit), "--out", str(so)],
                   env=dict(os.environ, SIGNOFF_DOCKER=os.environ.get("SIGNOFF_DOCKER", "docker")))
        if signoff_only:
            receipt["signoff_exit"] = code
        records = [so / "signoff.json"]
        if code and not records[0].is_file():
            return done(code, "SIGNOFF_MISSING", "signoff tool failed without a record")
    so = max(records, key=lambda p: p.stat().st_mtime)
    physical = load(so)
    receipt["signoff"] = str(so)
    if not signed(physical):
        return done(1, "NOT_SIGNED", "physical signoff did not pass" + (
            " (R-MINIMAL: " + "; ".join(_profile_module().judge(physical)["reasons"]) + ")" if minimal() else ""))
    gates = signoff_gates(physical)
    receipt["gates"] = gates
    if minimal():
        j = _profile_module().judge(physical)
        receipt.update(profile="minimal", advisories=j["advisories"], achieved_period_ps=j["achieved_period_ps"],
                       legacy_strict_verdict=physical.get("verdict"))
    bad = sorted(k for k, v in gates.items() if v != "PASS")
    if bad:
        # an older frozen kit signoff.py can say SIGNED without running a gate (AUTOPILOT-SIGNOFF-2)
        return done(1, "NOT_SIGNED", "signoff gates not PASS: " + ", ".join(f"{k}={gates[k]}" for k in bad))
    base = Path((physical.get("inputs") or {}).get("base", ""))
    netlist = base / "6_final.v"
    # FLOW-LECGATE-R1 11-21: routed LEC is a BINDING sign-off gate under R-MINIMAL too (DRC 0, TT >= -42, FF hold >= 0, bind, LEC).
    # It was ADVISORY/async: sle_fe_v1 cl8210183c was recorded PASS + exported with no LEC run.  No async/advisory bypass.
    tool = Path(lec) if lec else kit / "lec.py"
    receipt["lec_tool"] = str(tool)
    if not netlist.is_file() or not tool.is_file():
        return done(3, "LEC_MISSING", "routed 6_final.v and the staged current lec.py required")
    proof = kit / ("lec_routed_autopilot_" + str(time.time_ns()))
    env = dict(os.environ, OT_LEC_SUPERSET_VEC="1")
    code = run([sys.executable, str(tool), str(kit), "--netlist", str(netlist),
                "--out", str(proof), "--mem", str(mem), "--jobs", str(threads)], env=env)
    result = load(proof / "lec.json")
    sv = result.get("superset_vec") or {}
    receipt.update(netlist=str(netlist), lec=str(proof / "lec.json"),
                   lec_verdict=result.get("verdict"), lec_exit=code, lec_all_shown=sv.get("all_shown"))
    if code in (137, -9) or "out of memory" in str(result.get("reason", "")).lower():
        return done(code or 137, "LEC_OOM", f"routed proof stopped in {mem} GB; route kept; re-admit --proof-only at measured memory")
    if code or result.get("verdict") != "EQUIVALENT":
        return done(code or 1, "LEC_FAIL", "routed LEC must be EQUIVALENT with exit 0")
    if sv.get("all_shown") is not True:
        return done(1, "LEC_FAIL", "routed LEC superset check: all_shown must be true (OT_LEC_SUPERSET_VEC=1)")
    stale = proof_stale(proof, base)
    if stale:
        # stale-log lesson 10-27: a proof older than the routed netlist it names is not a proof of this route
        return done(1, "LEC_FAIL", stale)
    receipt["gates"]["routed_lec"] = "PASS"
    return done(0, "PASS", "physical signoff and routed LEC complete")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--proof-only", action="store_true", help="resume proof of an existing signed route, never reroute")
    ap.add_argument("--signoff-only", action="store_true",
                    help="FLOW-RESUME: re-run the sign-off (then gates + routed LEC) on the kit's existing final database; no runner, never reroute")
    ap.add_argument("--counted-db", help="--proof-only in a sealed job: the counted database sha256 from STAGE1-TALLY, or 'none' (no counted row)")
    ap.add_argument("--preflight", help="separately staged shared tool, including its source helpers")
    ap.add_argument("--lec", help="separately staged current main lec.py (routed proof); default KIT/lec.py")
    ap.add_argument("--no-late-eco", action="store_true", help="KW-ECO-1 opt-out: no late-stage ECO loop on a NOT SIGNED route")
    ap.add_argument("--plan-dir", help="plan dir for the kit preflight's plan-reading contract checks (optional)")
    ap.add_argument("--reviewed-place", type=json.loads, help="placement checkpoint identity required at route admission")
    ap.add_argument("--preflight-only", action="store_true",
                    help="PREFLIGHT-EARLY-1122: run only the chain's kit preflight (same tool and args as the route chain), then exit")
    ap.add_argument("runner")
    ap.add_argument("kit")
    ap.add_argument("goal")
    ap.add_argument("mem", type=int)
    ap.add_argument("threads", type=int)
    a = ap.parse_args()
    return continue_kit(a.kit, a.runner, a.goal, a.mem, a.threads, preflight=a.preflight, proof_only=a.proof_only, lec=a.lec,
                        late=not a.no_late_eco, plan_dir=a.plan_dir, preflight_only=a.preflight_only, reviewed_place=a.reviewed_place,
                        signoff_only=a.signoff_only, counted_db_arg=a.counted_db)


if __name__ == "__main__":
    sys.exit(main())
