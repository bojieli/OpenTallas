#!/usr/bin/env python3
"""Image review receipts for a kit's pre-placement plan and physical recipe.

The scheduler writes a request before starting the kit. After looking at the
render, the reviewer records it on the coordination hub and commits the ledger:

  python3 -I plan_visual_review.py REQUEST --image HOST:/path/to/render.png \
      --verdict GOOD --reviewer LANE --finding 'Clear channels and aligned pins'

A BAD or missing receipt never admits a kit. Placement has its own review.
An UNSURE receipt (viewed, but only proxies and no measured sign-off failure or pass) admits a probe-through kit only (OT_PROBE_THROUGH=1 or a
place / geom / cts / grt goal) and never a sign-off kit; a measured final-stage result then decides GOOD or BAD.
"""

import argparse
import fcntl
import fnmatch
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

LEDGER = "lanes/PLAN-VISUAL-REVIEW.tsv"
HEADER = "time\tdie\ttype\tform_sha256\tverdict\timage\timage_sha256\treviewer\tfinding\n"
DIES = frozenset(("s81", "s81_head", "qwen_compute", "qwen_kvsys"))
SHA = re.compile(r"[0-9a-f]{64}\Z")
VERDICTS = ("GOOD", "BAD", "UNSURE")        # SHARED-GATES 11-29 (1.19): UNSURE = viewed, no measured evidence either way; admits probe-through only
# SHARED-CODE 11-28 (COORD 23:20, REVIEW-NOW-QC sle_fw_v2__cl69f5e854): one GOOD plan image stopped matching because the same sidecar was named
# through the tree's post-bind copy (<src>_postbind_<stamp>/...) in one spec and through <src>/ in the next; an rt snapshot path would do the same
# on every rt/current move.  Neither changes what the render draws, so both are normalised out of the form key.
POSTBIND_RE = r"_postbind_[0-9]+/"
RT_PATH_RE = re.compile(r"/srv/opentallas-scratch[0-9]*/claude/rt/(?:current|[0-9a-f]{12})/")
HOST = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*\Z")
PNG = b"\x89PNG\r\n\x1a\n"


def enabled(policy, die, item, kind):
    if die not in DIES or kind != "type":
        return False
    if policy is True:
        return True
    return isinstance(policy, list) and any(
        isinstance(pattern, str) and fnmatch.fnmatchcase(item, pattern) for pattern in policy
    )


def applies(spec):
    return (spec.get("die") in DIES and spec.get("kind", "type") == "type"
            and spec.get("launch_plan_review_required") is True)


def file_sha(path, host=None, image=False):
    """Read the designated producer, never a local file shadowing a remote path."""
    if not isinstance(path, str) or not path.startswith("/") or any(c in path for c in "\r\n\t"):
        raise ValueError("expected an absolute file path")
    if not host or host == "localhost":
        with open(path, "rb") as artifact:
            if image and artifact.read(len(PNG)) != PNG:
                raise ValueError("the review image must be a PNG")
            artifact.seek(0)
            digest = hashlib.sha256()
            for chunk in iter(lambda: artifact.read(1024 * 1024), b""):
                digest.update(chunk)
            return digest.hexdigest()
    if not HOST.fullmatch(host):
        raise ValueError("invalid artifact host")
    if image:
        command = "python3 -I -c " + shlex.quote(
            "import hashlib,sys; f=open(sys.argv[1],'rb'); "
            "d=f.read(); assert d.startswith(b'\\x89PNG\\r\\n\\x1a\\n'); print(hashlib.sha256(d).hexdigest())"
        ) + " " + shlex.quote(path)
    else:
        command = "sha256sum -- " + shlex.quote(path)
    result = subprocess.run(
        ["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "-o", "ControlPath=none", host, command],
        check=True, capture_output=True, text=True, timeout=45,
    )
    value = result.stdout.split(maxsplit=1)
    if not value or not SHA.fullmatch(value[0]):
        raise ValueError("invalid artifact digest")
    return value[0]


# G11 (FABLE-INFRA-GAPS, TOOL-CAS): form_v3_sha256, a hermetic content key.  It is sha256 over canonical JSON of what the picture is made from and
# nothing else: no whole-plan sha, no source-tree manifest, no rt sha or rt path, no attempt dir, no host, no tool version.
# What the reviewed render draws (tools/die_plan/plan_lean_render.py type_png, line ~144 on): ONLY P["partition_types"][<type>] -- outline_um, hard_cores,
# clock.taps / added_taps / sink_sites_um, internal_stations, ft_slots, buses (via precheck.reach_findings, adv_ft_outside.type_hits,
# adv_slot_gap.slot_gaps, which all take the type row alone).  Neighbour types and the die-level clock/lanes/latency/ports/reset/budgets sections are not drawn.
# The kit generator (gen_phys) reads more die-level state; the constants below are the widening point: add a key and every v3 key changes.
V3_TYPE_SECTION = "partition_types"          # plan[V3_TYPE_SECTION][item] is hashed whole
V3_PLAN_KEYS = ("schema",)                   # die-level keys hashed whole
V3_DIE_KEYS = ("grid_um", "hold_ff_margin_ps", "layer_budget", "outline_um", "period_ps", "reach_um", "rep_um", "tech")   # plan["die"][k] hashed
V3_PATH_LEN = 4096
_PROBE_SRC = r"""
import hashlib, json, os, sys, tempfile


def canon(x):
    return hashlib.sha256(json.dumps(x, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def probe(req):
    data = open(req["plan"], "rb").read()
    plan_sha = hashlib.sha256(data).hexdigest()
    key = hashlib.sha256((plan_sha + req["constants"]).encode()).hexdigest()
    cache = os.path.join(tempfile.gettempdir(), "ot_pvr_v3_" + key + ".json")     # content-addressed: the plan sha and the key constants name it
    try:
        plan_form = json.load(open(cache))
    except (OSError, ValueError):
        plan = json.loads(data)
        die = plan.get("die") or {}
        plan_form = {"types": {n: canon(t) for n, t in (plan.get(req["section"]) or {}).items()},
                     "die": canon({"plan": {k: plan.get(k) for k in req["plan_keys"]},
                                   "die": {k: die.get(k) for k in req["die_keys"]}})}
        del plan
        try:
            tmp = cache + "." + str(os.getpid()) + ".tmp"
            json.dump(plan_form, open(tmp, "w"))
            os.replace(tmp, cache)
        except OSError:
            pass
    files = {}
    for path in req["paths"]:
        try:
            if os.path.isfile(path):
                h = hashlib.sha256()
                with open(path, "rb") as f:
                    for chunk in iter(lambda: f.read(1 << 20), b""):
                        h.update(chunk)
                files[path] = h.hexdigest()
            else:
                files[path] = None
        except OSError:
            files[path] = None
    return {"plan_sha256": plan_sha, "types": plan_form["types"], "die": plan_form["die"], "files": files}


if __name__ == "__main__":
    print(json.dumps(probe(json.load(sys.stdin))))
"""
_V3_CACHE = {}                 # (producer, plan path) -> {plan_sha256, types, die}: one parse per plan content per process
_V3_FILES = {}                 # (producer, path) -> (digest, time): sidecar digests, kept V3_FILE_TTL_S
V3_FILE_TTL_S = 0.0           # TOOL-CAS-REVIEW B8: sidecar digests are re-read every request (a 300 s window kept an edited sidecar on its old key)


def v3_probe(plan, paths, producer=None, plan_sha=None, now=None):
    """One read of the plan (type row digests, die-level digest) and of every named file, on the producer host.  The P-APPLY-GUARD pass of a
    tick asks this for every pick: when the caller's plan_sha equals the cached parse and every file digest is fresh, no ssh is made."""
    now = time.time() if now is None else now
    host = producer or "localhost"
    cached = _V3_CACHE.get((host, plan))
    fresh = {p: _V3_FILES[(host, p)][0] for p in paths if (host, p) in _V3_FILES and now - _V3_FILES[(host, p)][1] < V3_FILE_TTL_S}
    if cached and plan_sha and cached["plan_sha256"] == plan_sha and len(fresh) == len(set(paths)):
        return dict(cached, files=fresh)
    req = json.dumps({"plan": plan, "paths": sorted(paths), "section": V3_TYPE_SECTION, "plan_keys": list(V3_PLAN_KEYS),
                      "die_keys": list(V3_DIE_KEYS), "constants": repr((V3_TYPE_SECTION, V3_PLAN_KEYS, V3_DIE_KEYS))})
    if not producer or producer == "localhost":
        scope = {"__name__": "pvr_probe"}      # in-process: same source, no child, so a local read cannot be shadowed by a fake
        exec(compile(_PROBE_SRC, "<pvr-probe>", "exec"), scope)
        got = scope["probe"](json.loads(req))
    else:
        if not HOST.fullmatch(producer):
            raise ValueError("invalid artifact host")
        argv = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "-o", "ControlPath=none", producer,
                "python3 -I -c " + shlex.quote(_PROBE_SRC)]
        result = subprocess.run(argv, input=req, check=True, capture_output=True, text=True, timeout=180)
        got = json.loads(result.stdout)
    _V3_CACHE[(host, plan)] = {k: got.get(k) for k in ("plan_sha256", "types", "die")}
    for p, d in (got.get("files") or {}).items():
        _V3_FILES[(host, p)] = (d, now)
    return got


def _path_candidates(value, out):
    """Absolute path strings: the whole string, or the value of KEY=/abs/path."""
    if isinstance(value, dict):
        for item in value.values():
            _path_candidates(item, out)
    elif isinstance(value, list):
        for item in value:
            _path_candidates(item, out)
    elif isinstance(value, str) and len(value) < V3_PATH_LEN and not any(c in value for c in "\r\n\t\0"):
        if value.startswith("/"):
            out.add(value)
        elif "=" in value and "/" not in value.split("=", 1)[0] and value.split("=", 1)[1].startswith("/"):
            out.add(value.split("=", 1)[1])


def _digest_paths(value, digests, plan_sha):
    if isinstance(value, dict):
        return {key: _digest_paths(item, digests, plan_sha) for key, item in value.items()}
    if isinstance(value, list):
        return [_digest_paths(item, digests, plan_sha) for item in value]
    if isinstance(value, str):
        head, tail = "", value
        if not value.startswith("/") and "=" in value:
            head, tail = value.split("=", 1)
            head += "="
        sha = digests.get(tail)
        if sha:
            return head + ("<plan>" if sha == plan_sha else "sha256:" + sha)
    return value


V3_TOOLS = ("die_plan/plan_lean_render.py", "precheck/precheck.py", "die_plan/adv_ft_outside.py", "die_plan/adv_slot_gap.py", "die_plan/schema.py")


def v3_tool_digest():
    """B8: what draws the picture and computes its title (renderer + checkers) is part of the key;  when one is missing here"""
    root = Path(__file__).resolve().parents[1]
    h = hashlib.sha256()
    for rel in V3_TOOLS:
        try:
            h.update(rel.encode() + b"\0" + (root / rel).read_bytes())
        except OSError:
            return ""
    return h.hexdigest()


def form_v3(spec, plan, plan_sha, producer, overlay_sha, raw_recipe, normalize, station=None, floorplan_sha256="", geometry_only=False):
    """-> hex digest, or None when the type is not in the plan or the producer cannot be read.  (v3 key, or with geometry_only the v4 key.)"""
    got = form_v3_v4(spec, plan, plan_sha, producer, overlay_sha, raw_recipe, normalize, station=station, floorplan_sha256=floorplan_sha256)
    return got[1 if geometry_only else 0]


def form_v3_v4(spec, plan, plan_sha, producer, overlay_sha, raw_recipe, normalize, station=None, floorplan_sha256=""):
    """-> (v3, v4) hex digests from ONE read of the plan and the recipe files on the producer (either may be None).

    v3 (B8) includes the renderer / checker sources (v3_tool_digest).  v4 (SHARED-GATES 11-29, TOOL-STAGEBAL "form changed at run time") covers the
    plan's type row, the die-level plan digest, the overlay and the content-digested recipe only: never the renderer / checker sources, which move with
    every rt that touches precheck.py or schema.py, so a receipt made under one rt stopped matching the kit's own request under the next.  The type name
    is part of v4, so one form shared by several types cannot carry one type's verdict to another.  Not in either key: timestamps, hosts, rt paths,
    attempt directories, the source manifest (a sealed tree's hash moves with fork edits)."""
    tools = v3_tool_digest()
    paths = set()
    _path_candidates(raw_recipe, paths)
    try:
        probed = v3_probe(plan, paths, producer, plan_sha=plan_sha)
    except Exception:      # optional key: an unreadable producer (or a test double) leaves the legacy keys alone, never a crash
        return None, None
    if probed.get("plan_sha256") != plan_sha:
        raise ValueError("plan changed while the hermetic review key was made")
    type_digest = (probed.get("types") or {}).get(spec["item"])
    if not type_digest:
        return None, None
    if any(not (probed.get("files") or {}).get(p) for p in paths):   # B8: a directory / unreadable recipe path has no content digest: no v3
        return None, None
    recipe = normalize(_digest_paths(raw_recipe, probed.get("files") or {}, plan_sha))
    if station:
        recipe["reviewed_station_prepare_sha256"] = station["sha256"]
        if spec.get("reviewed_station_stop"):
            recipe["reviewed_station_stop"] = spec["reviewed_station_stop"]
    if floorplan_sha256:
        recipe["place_after_floorplan_sha256"] = floorplan_sha256

    def digest(form):
        return hashlib.sha256(json.dumps(form, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    v3 = digest({"v": 3, "tools": tools, "type": type_digest, "die": probed.get("die"), "overlay_sha256": overlay_sha, "recipe": recipe}) if tools else None
    v4 = digest({"v": 4, "item": spec["item"], "type": type_digest, "die": probed.get("die"), "overlay_sha256": overlay_sha, "recipe": recipe})
    return v3, v4


def request(spec, plan_sha="", producer=None, overlay_sha=None, floorplan_sha256=""):
    """Keep attempt directories, placement hosts, and route-only options out of the key."""
    source_manifest = str(spec.get("src_manifest_hash") or "")
    if spec.get("private") and not SHA.fullmatch(source_manifest):
        raise ValueError("private plan review requires an exact sealed or verified source manifest SHA-256")
    plan = spec["plan"]
    plan_sha = plan_sha or file_sha(plan, producer)
    overlay = spec.get("type_overlay")
    if overlay_sha is None:
        overlay_sha = file_sha(overlay, producer) if overlay else ""
    if not SHA.fullmatch(plan_sha) or (overlay and not SHA.fullmatch(overlay_sha)):
        raise ValueError("invalid plan or overlay digest")
    if overlay_sha and spec.get("type_overlay_sha") and overlay_sha != spec["type_overlay_sha"]:
        raise ValueError("type overlay bytes differ from spec")
    source = str(spec.get("src") or "").rstrip("/")
    postbind = re.compile(re.escape(source) + POSTBIND_RE) if source else None

    def normalize(value, stable=True):
        if isinstance(value, dict):
            return {key: normalize(item, stable) for key, item in value.items()}
        if isinstance(value, list):
            return [normalize(item, stable) for item in value]
        if isinstance(value, str):
            if stable and postbind is not None:
                value = postbind.sub("<src>/", value)
            if stable:
                value = RT_PATH_RE.sub("<rt>/", value)
            if source:
                value = value.replace(source + "/", "<src>/")
        return value

    env = {key: value for key, value in (spec.get("gen_env") or {}).items()
           if key not in ("OT_FLOW_TAG", "OT_PLACE_MAX_FANOUT", "OT_GRT_TRANSITION_MODE")}
    raw_recipe = {
        "env": env, "gen_args": spec.get("gen_args") or [],
        "cland_pinslot": spec.get("cland_pinslot"), "piece_of": spec.get("piece_of"),
        "region_guide_geom": spec.get("region_guide_geom"), "leafslew_form": spec.get("leafslew_form"),
        "relay_bay_re": spec.get("relay_bay_re"), "canonical_topology_prepare": spec.get("canonical_topology_prepare"),
    }
    recipe = normalize(raw_recipe)
    legacy_recipe = normalize(raw_recipe, stable=False)
    if spec.get("reviewed_station_prepare"):
        station = spec["reviewed_station_prepare"]
        if not SHA.fullmatch(station.get("sha256", "")):
            raise ValueError("invalid named station preparation digest")
        for r_ in (recipe, legacy_recipe):
            r_["reviewed_station_prepare_sha256"] = station["sha256"]
            r_["reviewed_station_tools"] = spec["tools_sha"]
            if spec.get("reviewed_station_stop"):
                r_["reviewed_station_stop"] = spec["reviewed_station_stop"]
    if floorplan_sha256:
        if (spec.get("reviewed_station_stop") != "floorplan" or not spec.get("reviewed_station_prepare")
                or not SHA.fullmatch(floorplan_sha256)):
            raise ValueError("expected an exact reviewed station floorplan checkpoint")
        recipe["place_after_floorplan_sha256"] = floorplan_sha256
        legacy_recipe["place_after_floorplan_sha256"] = floorplan_sha256

    def _fp(rec):
        form = {"plan_sha256": plan_sha, "overlay_sha256": overlay_sha, "recipe": rec,
                "source": source_manifest or spec.get("src_sha") or ""}
        return hashlib.sha256(json.dumps(form, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    fingerprint = _fp(recipe)
    legacy = _fp(legacy_recipe)
    v3, v4 = form_v3_v4(spec, plan, plan_sha, producer, overlay_sha, raw_recipe, normalize,
                        station=spec.get("reviewed_station_prepare"), floorplan_sha256=floorplan_sha256)
    return {"die": spec["die"], "item": spec["item"], "plan": plan, "plan_sha256": plan_sha,
            "overlay": overlay, "overlay_sha256": overlay_sha, "gen_host": spec.get("gen_host"),
            "source_manifest_sha256": source_manifest, "form_sha256": fingerprint,
            **({"legacy_form_sha256": legacy} if legacy != fingerprint else {}),
            **({"form_v3_sha256": v3} if v3 else {}), **({"form_v4_sha256": v4} if v4 else {})}


def verdict(text, candidate):
    """The last exact form receipt wins, including a later BAD review."""
    forms = {candidate["form_sha256"], candidate.get("legacy_form_sha256") or candidate["form_sha256"],
             candidate.get("form_v3_sha256") or candidate["form_sha256"], candidate.get("form_v4_sha256") or candidate["form_sha256"]}        # G11: hermetic key   # SHARED-CODE 11-28: receipts made before the
    for line in reversed((text or "").splitlines()):                                                     # stable key keep matching their exact spec
        fields = line.split("\t")
        if (len(fields) == 9 and tuple(fields[1:3]) == (candidate["die"], candidate["item"]) and fields[3] in forms
                and fields[4] in VERDICTS and fields[5]
                and SHA.fullmatch(fields[6]) and fields[7] and fields[8]):
            return fields[4]
    return None


def read_ledger(hub):
    """Use the committed hub copy rather than a possibly stale lane checkout."""
    if hub == "localhost":
        command = ["git", "-C", str(Path.home() / "coord"), "show", f"HEAD:{LEDGER}"]
    elif isinstance(hub, str) and HOST.fullmatch(hub):
        command = ["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "-o", "ControlPath=none",
                   hub, f"git -C ~/coord show HEAD:{LEDGER}"]
    else:
        raise ValueError("invalid coordination hub")
    result = subprocess.run(command, capture_output=True, text=True, timeout=45)
    if result.returncode == 0:
        return result.stdout
    if result.returncode == 128 and (f"path '{LEDGER}' does not exist in 'HEAD'" in result.stderr
                                     or f"path '{LEDGER}' exists on disk, but not in 'HEAD'" in result.stderr):
        return ""
    raise ValueError(f"cannot read committed {LEDGER} from {hub}")


def write_request(path, candidate):
    path = Path(path)
    content = json.dumps(candidate, indent=2) + "\n"
    try:
        if path.read_text() == content:
            return
    except OSError:
        pass
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    tmp.write_text(content)
    os.replace(tmp, path)


def commit_receipt(target, ident):
    """Commit the ledger file alone so `git show HEAD:<ledger>` (read_ledger) sees it. Never pushes, never add -A."""
    target = Path(target)
    git = ["git", "-C", str(target.parent)]

    def run(*argv):
        return subprocess.run(git + list(argv), capture_output=True, text=True, timeout=60)

    if run("rev-parse", "--is-inside-work-tree").stdout.strip() != "true":
        return False
    if run("check-ignore", "-q", "--", target.name).returncode == 0:
        return False
    if run("add", "--", target.name).returncode != 0:
        return False
    if run("diff", "--cached", "--quiet", "--", target.name).returncode == 0:
        return False
    who = []
    if not run("config", "user.name").stdout.strip() or not run("config", "user.email").stdout.strip():
        who = ["-c", "user.name=plan-visual-review", "-c", "user.email=noreply@anthropic.com"]
    done = subprocess.run(git + who + ["commit", "-q", "-m", f"plan visual review receipt {ident}", "--", target.name],
                          capture_output=True, text=True, timeout=60)
    return done.returncode == 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", type=Path)
    parser.add_argument("--image", required=True)
    parser.add_argument("--verdict", choices=VERDICTS, required=True)
    parser.add_argument("--reviewer", required=True)
    parser.add_argument("--finding", required=True)
    parser.add_argument("--coord", type=Path, default=Path.home() / "coord")
    args = parser.parse_args()
    try:
        candidate = json.loads(args.request.read_text())
        if candidate["die"] not in DIES or not SHA.fullmatch(candidate["form_sha256"]):
            raise ValueError("invalid plan review request")
        forms = [f for f in dict.fromkeys((candidate.get("form_v3_sha256"), candidate["form_sha256"], candidate.get("legacy_form_sha256"), candidate.get("form_v4_sha256"))) if f]
        if not all(SHA.fullmatch(f) for f in forms):     # B8: a receipt is written under EVERY key of the request, so a later BAD is seen
            raise ValueError("invalid plan review request")  # whichever key a later request can compute
        form = forms[0]
        producer = candidate.get("gen_host")
        if file_sha(candidate["plan"], producer) != candidate["plan_sha256"]:
            raise ValueError("plan changed since the request was made")
        if candidate.get("overlay") and file_sha(candidate["overlay"], producer) != candidate["overlay_sha256"]:
            raise ValueError("type overlay changed since the request was made")
        host, path = args.image.split(":", 1) if not args.image.startswith("/") else ("", args.image)
        image_sha = file_sha(path, host, image=True)
        fields = (datetime.now().astimezone().isoformat(timespec="seconds"), candidate["die"],
                  candidate["item"], form, args.verdict, args.image,
                  image_sha, args.reviewer, args.finding)
        if any(not value.strip() or any(c in value for c in "\r\n\t") for value in fields):
            raise ValueError("receipt fields must be single-line and nonempty")
        target = args.coord / LEDGER
        with target.open("a+") as ledger:
            fcntl.flock(ledger, fcntl.LOCK_EX)
            if ledger.tell() == 0:
                ledger.write(HEADER)
            for f in forms:                                # one line per key (B8), same verdict, image and reviewer
                ledger.write("\t".join((fields[0], fields[1], fields[2], f) + fields[4:]) + "\n")
        committed = commit_receipt(target, f"{candidate['die']}/{candidate['item']}/{form[:12]}")
        print(f"{args.verdict} {candidate['die']}/{candidate['item']} {form}: {target}" + (" committed" if committed else ""))
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        parser.exit(1, f"plan-visual-review: {exc}\n")


if __name__ == "__main__":
    main()
