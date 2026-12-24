#!/usr/bin/env python3
"""gen_cleaner.py: remove a kit_wave `<work>/gen` copy that is only a duplicate (PLACE host / hub relay copy, ~2.5 GB each) when it is safe.

PR #1143 stopped kit_wave from cleaning these copies after place; this tool is the later, slower cleaner.  DRY RUN by default (table, nothing deleted);
`--apply` deletes exactly the rows decided DELETE, through `ot-delete` only (it skips trees live ot-run clients use; that is reported as KEPT).

A copy is a candidate only when ALL hold (fail closed: any doubt = keep):
  (a) COPYBACK PROVEN: every 3_place.odb of the copy (`<work>/gen/*/run/results/asap7/*/base/3_place.odb`) is on the gen host (the destination: the
      one place the records / enqueue / route name) with the same sha256 and size > 64 KiB: kit_wave.copyback_verdict, the same function the place stage uses.
      A copy with no 3_place.odb proves nothing and stays.
  (b) PAST ROUTE OR SUPERSEDED: the gen host's copy holds 5_2_route.odb / 5_route.odb / 6_final.odb for a kit of the work dir (past detail route), OR the
      kit_wave state holds a NEWER attempt for the same die+item (other work dir) that finished at least the same stage (item `stage` + `status`; at least placement).  (Signals that exist; there is no per-unit "done" record.)
  (c) OLD: the newest FILE inside `<work>/gen` is older than --min-age-h (24) hours.
  (d) TWIN: every *.odb / *.odb.zst / *.def / *.spef above 1 MiB inside gen/ has a same-sha256, same-size file at the same relative path on the gen host.
  (e) NOT IN USE: no .keep / KEEP-TREE at, above or below it; no paths.d (ot_input_holder) or ot_lease line equal to, above or below it; no process with cwd / open
      file / command-line path in the work dir (/proc scan of the host); a check that cannot run keeps the copy.
  plus: the attempt is not RUNNING / LAUNCHING / ENQUEUED / RETRY-INFRA / ROUTE-HELD in the state; the copy is not on the gen host itself; `<work>/.kit_claim/owner`, when present,
  names this attempt's dir; the path is exactly `<root>/.../gen` below a configured scratch root and `gen/run_kit.sh` exists (the kit_wave layout).
Records come from the kit_wave state (items: dir, die, item, status, stage, started) and each attempt's spec.json (gen_host, work, hub, hosts).
Hosts: ssh BatchMode with a per-host timeout; a failing host is reported and never stops the others."""
import argparse, json, os, re, shlex, socket, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_ROOTS = ("/srv/opentallas-scratch", "/srv/opentallas-scratch2", "/srv/opentallas-scratch3")
WORK_RE = re.compile(r"^/[A-Za-z0-9_.@%+=,/-]+$")
BUSY = {"RUNNING", "LAUNCHING", "ENQUEUED", "RETRY-INFRA", "ROUTE-HELD"}      # these attempts run (again): their copies are in use
BIG = 1 << 20                                                      # files above 1 MiB of these kinds need a twin on the proof host
TWIN_NAMES = ("*.odb", "*.odb.zst", "*.def", "*.spef")
# state item `stage` = the stage the attempt last reached (a FAIL names the stage it failed in); only these say placement finished
STAGE_RANK = {"place": 1, "geom": 2, "geom_run": 2}
DONE_OK = {"PASS", "ENQUEUED"}                                     # status of an attempt that completed the stage it names

PROBE = r'''[ -d /proc/self ] && echo "KC_PROCOK"
find /proc/[0-9]*/cwd /proc/[0-9]*/fd -maxdepth 1 -type l -lname '/srv/*' -printf 'KC_PROC %l\n' 2>/dev/null | sort -u
cat /proc/[0-9]*/cmdline 2>/dev/null | tr '\0' '\n' | grep -ao '/srv/[^[:space:]:=;&|"'"'"']*' | sort -u | sed 's/^/KC_PROC /'
H="${OT_INPUT_HOLDER_DIR:-$HOME/.local/state/ot-input-holder/paths.d}"
if [ -d "$H" ]; then echo "KC_HOLDOK"; cat "$H"/*.txt 2>/dev/null | sed -e 's/\t.*//' -e 's/[[:space:]]*$//' -e '/^#/d' -e '/^$/d' | sed 's/^/KC_HOLD /'; fi
LD="${OT_LEASE_DIR:-$HOME/.local/state/ot-leases}"
[ -d "$LD" ] && grep -ho '"path": *"[^"]*"' "$LD"/*.json 2>/dev/null | sed -e 's/^"path": *"//' -e 's/"$//' | sed 's/^/KC_HOLD /'
while IFS= read -r W; do
 g="$W/gen"; [ -d "$g" ] || continue
 echo "KC_BEGIN $W"
 [ -f "$g/run_kit.sh" ] && echo "KC_LAYOUT 1"
 echo "KC_MTIME $(find "$g" -type f -printf '%T@\n' 2>/dev/null | sort -n | tail -1)"
 echo "KC_SIZE $(du -sb "$g" 2>/dev/null | cut -f1)"
 echo "KC_CLAIM $(cat "$W/.kit_claim/owner" 2>/dev/null)"
 d="$g"; while [ "$d" != "/" ] && [ -n "$d" ]; do for m in .keep KEEP-TREE; do [ -e "$d/$m" ] && echo "KC_KEEP $d/$m"; done; d=$(dirname "$d"); done
 find "$g" \( -name .keep -o -name KEEP-TREE \) -print -quit 2>/dev/null | sed 's/^/KC_KEEP /'
 find "$g" -type f -size +1048576c \( -name '*.odb' -o -name '*.odb.zst' -o -name '*.def' -o -name '*.spef' \) -print0 2>/dev/null | while IFS= read -r -d '' f; do echo "KC_FILE $(sha256sum "$f" | cut -d' ' -f1) $(stat -c %s "$f") ${f#"$g"/}"; done
 for f in "$g"/*/run/results/asap7/*/base/3_place.odb; do [ -f "$f" ] && sha256sum "$f" && echo "SIZE $(stat -c %s "$f") $f"; done
 for f in "$g"/*/run/results/asap7/*/base/5_2_route.odb "$g"/*/run/results/asap7/*/base/5_route.odb "$g"/*/run/results/asap7/*/base/6_final.odb; do [ -s "$f" ] && echo "KC_ROUTE $f"; done
 echo "KC_END"
done; true'''


def load_kit_wave():
    """the place stage's own proof function; None when it cannot be imported (then no proof exists and everything is kept)"""
    try:
        sys.path.insert(0, str(HERE))
        import kit_wave
        return kit_wave
    except Exception:                                    # noqa: BLE001
        return None
    finally:
        if sys.path and sys.path[0] == str(HERE):
            sys.path.pop(0)


def parse_probe(txt):
    """probe output -> {work: {layout, mtime, size, claim, proof_txt, route}}"""
    out, cur = {}, None
    glob = {"procok": False, "holdok": False, "proc": set(), "hold": set()}
    for ln in (txt or "").splitlines():
        if ln.startswith("KC_BEGIN "):
            cur = out.setdefault(ln[9:].strip(), {"layout": False, "mtime": None, "size": None, "claim": "", "proof": [], "route": [], "files": {}, "keep": []})
        elif cur is None:
            if ln == "KC_PROCOK":
                glob["procok"] = True
            elif ln == "KC_HOLDOK":
                glob["holdok"] = True
            elif ln.startswith("KC_PROC "):
                glob["proc"].add(ln[8:].strip())
            elif ln.startswith("KC_HOLD "):
                glob["hold"].add(ln[8:].strip())
            continue
        elif ln == "KC_END":
            cur = None
        elif ln.startswith("KC_LAYOUT"):
            cur["layout"] = True
        elif ln.startswith("KC_MTIME"):
            try:
                cur["mtime"] = float(ln.split()[1])
            except (IndexError, ValueError):
                pass
        elif ln.startswith("KC_SIZE"):
            try:
                cur["size"] = int(ln.split()[1])
            except (IndexError, ValueError):
                pass
        elif ln.startswith("KC_CLAIM"):
            cur["claim"] = ln[8:].strip()
        elif ln.startswith("KC_KEEP "):
            cur["keep"].append(ln[8:].strip())
        elif ln.startswith("KC_FILE "):
            f = ln[8:].split(" ", 2)
            if len(f) == 3 and f[1].isdigit():
                cur["files"][f[2]] = (f[0], int(f[1]))
        elif ln.startswith("KC_ROUTE "):
            cur["route"].append(ln[9:].strip())
        else:
            cur["proof"].append(ln)
    for v in out.values():
        v["proof"] = "\n".join(v["proof"])
    return out, glob


class Runner:
    def __init__(self, local_names, ssh_cmd, timeout):
        self.local, self.ssh, self.timeout = set(local_names), ssh_cmd, timeout

    def run(self, host, script, stdin=""):
        """(rc, text); rc 124 on timeout, 255 on spawn failure"""
        cmd = ["bash", "-c", script] if host in self.local else self.ssh + [host, "bash -c " + shlex.quote(script)]
        try:
            p = subprocess.run(cmd, input=stdin, capture_output=True, text=True, timeout=self.timeout)
            return p.returncode, p.stdout + (("\n" + p.stderr) if p.returncode else "")
        except subprocess.TimeoutExpired:
            return 124, f"timeout after {self.timeout}s"
        except OSError as e:
            return 255, f"{type(e).__name__}: {e}"


def records(state_path, roots):
    """candidate records from the kit_wave state: one per attempt with a spec.json naming gen_host / work"""
    items = json.loads(Path(state_path).read_text()).get("items", {})
    recs = []
    for key, r in items.items():
        d = str(r.get("dir") or "")
        sp = {}
        try:
            sp = json.loads((Path(d) / "spec.json").read_text()) if d else {}
        except (OSError, ValueError):
            pass
        try:                                             # where PLACE really ran (kit_wave res["ran_on"]) joins the spec's host list
            ran = str(json.loads((Path(d) / "result.json").read_text()).get("ran_on") or "") if d else ""
        except (OSError, ValueError, AttributeError):
            ran = ""
        if ran and ran not in (sp.get("hosts") or []):
            sp = dict(sp, hosts=list(sp.get("hosts") or []) + [ran])
        recs.append({"key": key, "die": r.get("die"), "item": r.get("item"), "status": r.get("status"), "stage": r.get("stage"), "started": float(r.get("started") or 0),
                     "dir": d, "work": sp.get("work") or "", "gen_host": sp.get("gen_host") or "", "hub": sp.get("hub") or "",
                     "hosts": list(sp.get("hosts") or [])})
    return recs


def stage_done(r):
    """rank of the stage attempt r COMPLETED (0 = none known): the item's `stage` is where it ended; at that stage it counts only when PASS / ENQUEUED,
    a FAIL / CANCELLED in a stage did not finish it (a later one finished the stages before)"""
    rk = STAGE_RANK.get(r.get("stage") or "", 0)
    if rk == 0:
        return 0
    return rk if r.get("status") in DONE_OK else rk - 1


def superseded_by(rec, recs):
    """a newer attempt of the same die+item in another work dir that finished AT LEAST the stage this copy's attempt finished (and at least placement:
    the copy holds a proven placed kit); one that never got as far as a placement does not supersede"""
    need = max(stage_done(rec), STAGE_RANK["place"])
    for o in recs:
        if (o["die"], o["item"]) == (rec["die"], rec["item"]) and o["started"] > rec["started"] and o["dir"] != rec["dir"] and o["work"] and o["work"] != rec["work"] \
                and stage_done(o) >= need:
            return o["dir"]
    return ""


def related(entry, path):
    """a hold / lease / process path that is the copy, below it, or above it"""
    return entry == path or entry.startswith(path + "/") or path.startswith(entry.rstrip("/") + "/")


def twin_gap(copy, dst):
    """'' when every big odb / def / spef of the copy has a same-sha, same-size twin on the proof host at the same relative path; else the first offenders"""
    bad = []
    for rel, (sha, size) in sorted(copy["files"].items()):
        t = dst["files"].get(rel)
        if t is None:
            bad.append(f"{rel} (no twin)")
        elif t != (sha, size):
            bad.append(f"{rel} (differs)")
    return ", ".join(bad[:3]) + (f" +{len(bad) - 3} more" if len(bad) > 3 else "")


def path_ok(work, roots):
    """the exact kit_wave layout: <root>/<one or more dirs>, no dot-dot, safe characters; the candidate is <work>/gen, never a parent"""
    if not WORK_RE.match(work or "") or ".." in work.split("/") or "//" in work:
        return False
    return any(work.startswith(r.rstrip("/") + "/") and work != r.rstrip("/") for r in roots)


def decide(rec, host, copy, dst, recs, kw, roots, min_age_s, now, glob=None):
    """-> (decision, reason, proof, route); decision DELETE or KEEP.  Every doubt keeps."""
    work = rec["work"]
    proof, route = "unchecked", "unknown"
    if not path_ok(work, roots):
        return "KEEP", f"path outside the configured scratch roots or not a plain absolute path: {work!r}", proof, route
    if host == rec["gen_host"]:
        return "KEEP", "this is the gen host: the authoritative copy", proof, route
    if rec["status"] in BUSY:
        return "KEEP", f"attempt status {rec['status']}", proof, route
    sib = next((o for o in recs if o is not rec and o["status"] in BUSY and o["work"] and o["dir"] != rec["dir"] and related(o["work"], work)), None)
    if sib:
        return "KEEP", f"sibling attempt {sib['dir']} of this work dir is {sib['status']}", proof, route
    if copy is None:
        return "KEEP", "no gen dir on host", proof, route
    if not copy["layout"]:
        return "KEEP", "not the kit_wave gen layout (no gen/run_kit.sh)", proof, route
    if copy["claim"] and rec["dir"] not in copy["claim"]:
        return "KEEP", f"kit claimed by another spec dir: {copy['claim'][:80]}", proof, route
    # in use: keep markers, holder lists, leases, processes (nothing can be checked => keep)
    gen = work + "/gen"
    if copy["keep"]:
        return "KEEP", f"keep marker: {copy['keep'][0]}", proof, route
    if glob is None or not glob["holdok"]:
        return "KEEP", "holder list (paths.d) unreadable on the host: cannot check holds", proof, route
    h = next((e for e in sorted(glob["hold"]) if related(e, gen)), "")
    if h:
        return "KEEP", f"held by a paths.d / lease line: {h}", proof, route
    if not glob["procok"]:
        return "KEEP", "process scan (/proc) could not run on the host", proof, route
    pr = next((e for e in sorted(glob["proc"]) if e == work or e.startswith(work + "/")), "")
    if pr:
        return "KEEP", f"a process uses it (cwd / open file / command line): {pr[:120]}", proof, route
    # (a) proof
    if kw is None:
        proof = "kit_wave not importable"
    elif dst is None:
        proof = "gen host copy unreadable or missing"
    else:
        proof = kw.copyback_verdict(copy["proof"], dst["proof"]) or "OK"
    if proof == "OK":
        gap = twin_gap(copy, dst)
        if gap:
            proof = "twin missing / differs"
            return "KEEP", f"big file without an identical twin on the gen host: {gap}", proof, route
    if proof != "OK":
        return "KEEP", f"copyback not proven: {proof}", proof, route
    # (b) past route or superseded
    sup = superseded_by(rec, recs)
    if dst["route"]:
        route = "past-route"
    elif sup:
        route = "superseded"
    else:
        route = "not-past-route"
    if route == "not-past-route":
        return "KEEP", "not past detail route (no 5_2_route/5_route/6_final odb on the gen host) and no newer attempt of the unit", proof, route
    # (c) age
    if copy["mtime"] is None:
        return "KEEP", "newest-file mtime unknown", proof, route
    if now - copy["mtime"] < min_age_s:
        return "KEEP", f"too young ({(now - copy['mtime']) / 3600:.1f} h < {min_age_s / 3600:g} h)", proof, route
    return "DELETE", f"proof OK, {route}, age {(now - copy['mtime']) / 3600:.1f} h", proof, route


def fmt_table(rows):
    cols = ["path", "host", "size", "age_h", "proof", "route", "decision", "reason"]
    lines = ["\t".join(cols)]
    for r in rows:
        lines.append("\t".join(str(r.get(c, "")) for c in cols))
    return "\n".join(lines)


def main(argv=None, kw=None, now=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--state", default=str(Path(os.environ.get("AP_DIR", Path.home() / "coord" / "autopilot")) / "kit_wave_state.json"))
    ap.add_argument("--root", action="append", help="scratch root (repeatable); default the three /srv/opentallas-scratch*")
    ap.add_argument("--host", action="append", help="only these hosts hold copies to consider (repeatable); default every host a spec names")
    ap.add_argument("--local-name", action="append", help="host names run locally instead of over ssh (default localhost and this machine's short name)")
    ap.add_argument("--min-age-h", type=float, default=24.0)
    ap.add_argument("--host-timeout", type=int, default=1800)
    ap.add_argument("--ssh-cmd", default="ssh -o BatchMode=yes -o ConnectTimeout=20 -o ControlPath=none")
    ap.add_argument("--ot-delete", default="ot-delete")
    ap.add_argument("--json", metavar="FILE")
    ap.add_argument("--apply", action="store_true", help="delete the DELETE rows (default: dry run)")
    a = ap.parse_args(argv)
    roots = a.root or list(DEFAULT_ROOTS)
    now = time.time() if now is None else now
    kw = kw if kw is not None else load_kit_wave()
    local = set(a.local_name or []) | {"localhost", socket.gethostname().split(".")[0]}
    rn = Runner(local, shlex.split(a.ssh_cmd), a.host_timeout)
    recs = records(a.state, roots)
    errors, rows = {}, []
    # who to look at: attempts older than the age gate, with a work dir and gen host; copies live on the hub and the spec's hosts
    cand = [r for r in recs if r["work"] and r["gen_host"] and now - r["started"] >= a.min_age_h * 3600]
    by_host = {}
    for r in cand:
        for h in sorted(({r["hub"], *r["hosts"]} - {"", r["gen_host"]})):
            if a.host is None or h in a.host:
                by_host.setdefault(h, []).append(r)
    probes, globs = {}, {}                              # (host, work) -> probe dict; host -> process / holder facts
    need_dst = {}

    def probe(host, works):
        rc, txt = rn.run(host, PROBE, "\n".join(sorted(works)) + "\n")
        if rc:
            errors[host] = f"rc {rc}: {txt.strip()[-300:]}"
            return None
        return parse_probe(txt)

    for h, rs in sorted(by_host.items()):
        pr = probe(h, {r["work"] for r in rs if path_ok(r["work"], roots)})
        if pr is None:
            continue
        pr, globs[h] = pr
        for r in rs:
            c = pr.get(r["work"])
            if c is not None:
                probes[(h, r["work"])] = c
                need_dst.setdefault(r["gen_host"], set()).add(r["work"])
    dsts = {}
    for g, works in sorted(need_dst.items()):
        pr = probe(g, works)
        if pr is not None:
            dsts[g] = pr[0]
    for (h, work), c in sorted(probes.items()):
        for r in [x for x in by_host[h] if x["work"] == work][:1]:
            dec, why, proof, route = decide(r, h, c, (dsts.get(r["gen_host"]) or {}).get(work), recs, kw, roots, a.min_age_h * 3600, now, globs.get(h))
            rows.append({"path": f"{work}/gen", "host": h, "size": c["size"], "age_h": round((now - c["mtime"]) / 3600, 1) if c["mtime"] else None,
                         "proof": proof[:60], "route": route, "decision": dec, "reason": why, "gen_host": r["gen_host"], "attempt": r["dir"]})
    print(fmt_table(rows))
    for h, e in sorted(errors.items()):
        print(f"HOST-ERROR {h}: {e}", file=sys.stderr)
    dele = [r for r in rows if r["decision"] == "DELETE"]
    print(f"\n{len(rows)} copies, {len(dele)} DELETE, {len(errors)} host errors; mode {'APPLY' if a.apply else 'DRY RUN (nothing deleted)'}")
    if a.apply:
        for r in dele:
            q = shlex.quote(r["path"])
            rc, txt = rn.run(r["host"], f"{shlex.quote(a.ot_delete)} -- {q}; test ! -e {q} && echo KC_GONE")
            if rc == 0 and f"DELETED {r['path']}" in txt and "KC_GONE" in txt:
                r["decision"], r["applied"] = "DELETED", True
            else:
                r["decision"], r["applied"] = "KEPT", False
                r["reason"] = "ot-delete did not delete: " + (txt.strip().replace("\n", " | ")[-300:] or f"rc {rc}")
            print(f"{r['decision']} {r['host']}:{r['path']} {r['reason'][:200]}")
    if a.json:
        Path(a.json).write_text(json.dumps({"apply": a.apply, "rows": rows, "host_errors": errors}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
