#!/usr/bin/env python3
"""drt_end_early.py -- end a running detailed_route after its CURRENT iteration when it sits on a flat low violation plateau, so the
router writes 5_2_route.odb now (and the ECO-route can start) instead of after iteration 60-64, 0-10 h later (P18, 12-05).

TritonRoute's loop (FlexDR::main, OpenROAD 26Q3 6cb3f2b704) re-reads router_cfg_->END_ITERATION before every iteration:
`if (iter_ > router_cfg_->END_ITERATION) break;` followed by the normal end() / DB write.  This tool lowers that one int in the live
process to the running iteration number.  The current iteration finishes; nothing else changes.  It writes only when exactly one
RouterConfiguration is found whose fields all match (defaults at fixed offsets, -threads, -droute_end_iter, -drc_report_iter_step and
the -output_drc path string of THIS run, taken from its own log); any other binary layout is refused.

    sudo -n python3 -I drt_end_early.py --work <kit/work dir on this host> [--apply] [--max-viol 20] [--flat-iters 6] [--flat-h 1.0]

Default is a dry run (decision + located config, no write).  Exit 0 = applied (or dry run would apply), 3 = plateau rule not met,
4 = no / ambiguous process or config (nothing written), 2 = usage."""
import argparse, glob, json, os, re, struct, sys, time

MAX_VIOL, FLAT_ITERS, FLAT_H, MIN_ITER = 20, 6, 1.0, 20
OFF_RPT_STEP, OFF_DRC_FILE, OFF_THREADS, OFF_BATCH = 96, 64, 152, 156
OFF_ACCESS, OFF_CONG, OFF_CLIP, OFF_END = 308, 320, 324, 328
CFG_SIZE = 332
ANCHOR = struct.pack("<4i", 1024, 8, 2000, 500)          # BATCHSIZE BATCHSIZETA MTSAFEDIST DRCSAFEDIST at OFF_BATCH
START_RE = re.compile(r"\[INFO DRT-0195\] Start (\d+)\w* .*iteration")
VIOL_RE = re.compile(r"Completing \d+% with (\d+) violations")
ELAPSED_RE = re.compile(r"elapsed time = (\d+):(\d+):(\d+)")
CMD_RE = re.compile(r"^detailed_route .*", re.M)


def iterations(text):
    """-> [(iteration number, last violation count or None, seconds)] in log order; the last entry is the running iteration"""
    out = []
    for line in text.splitlines():
        m = START_RE.search(line)
        if m:
            out.append([int(m[1]), None, 0])
            continue
        if not out or "DRT-0198" in line:
            continue
        m = VIOL_RE.search(line)
        if m:
            out[-1][1] = int(m[1])
        m = ELAPSED_RE.search(line)
        if m:
            out[-1][2] = max(out[-1][2], 3600 * int(m[1]) + 60 * int(m[2]) + int(m[3]))
    return [tuple(x) for x in out]


def decide(its, log_age_s, max_viol=MAX_VIOL, flat_iters=FLAT_ITERS, flat_h=FLAT_H, min_iter=MIN_ITER):
    """-> (end?, reason, record).  Flat low plateau: the best count is 1..max_viol, no iteration has beaten it for >= flat_iters
    iterations (the one that reached it excluded, the running one included) and >= flat_h hours, and the count now is that low."""
    done = its[:-1]                                   # completed iterations; the running one's partial count is only "now"
    counted = [(i, v, s) for i, v, s in done if v is not None]
    if not counted:
        return False, "no completed iteration with a violation count", {}
    cur = its[-1][0]
    best = min(v for _i, v, _s in counted)
    first = next(k for k, (_i, v, _s) in enumerate(its) if v == best)
    flat_n = len(its) - 1 - first
    hours = (sum(s for _i, _v, s in its[first + 1:]) + max(0.0, log_age_s)) / 3600.0
    now = its[-1][1] if its[-1][1] is not None else counted[-1][1]
    rec = {"iteration": cur, "violations_now": now, "best": best, "best_first_iteration": its[first][0], "flat_iterations": flat_n, "flat_hours": round(hours, 2)}
    if best <= 0 or now <= 0:
        return False, "route is clean: it ends by itself", rec
    if now < best:
        return False, "the running iteration is below the best (%d < %d): still gaining" % (now, best), rec
    if cur < min_iter:
        return False, "iteration %d < %d" % (cur, min_iter), rec
    if now > max_viol:
        return False, "%d violations > %d" % (now, max_viol), rec
    if flat_n < flat_iters:
        return False, "best %d is only %d iterations old (< %d)" % (best, flat_n, flat_iters), rec
    if hours < flat_h:
        return False, "flat %.2f h < %.2f h" % (hours, flat_h), rec
    return True, "flat low plateau: %d violations, best %d since iteration %d (%d iterations, %.1f h)" % (now, best, its[first][0], flat_n, hours), rec


def run_params(logtext):
    """the values this run's router must hold, from the detailed_route command echoed in its own log -> dict or None"""
    cmds = CMD_RE.findall(logtext)
    if not cmds:
        return None
    a = cmds[-1].split()
    opt = lambda k: a[a.index(k) + 1] if k in a and a.index(k) + 1 < len(a) else None
    drc, end, step = opt("-output_drc"), opt("-droute_end_iter"), opt("-drc_report_iter_step")
    if drc is None or end is None:
        return None
    return {"drc_file": drc.strip("{}\""), "end_iter": int(end), "report_step": int(step or 0)}


def match_config(blob, read, want):
    """blob = CFG_SIZE bytes of a candidate base; read(addr, n) -> bytes.  True only when every checked field matches this run."""
    if len(blob) < CFG_SIZE:
        return False
    i = lambda off: struct.unpack_from("<i", blob, off)[0]
    if blob[OFF_BATCH:OFF_BATCH + 16] != ANCHOR or i(OFF_THREADS) != want["threads"]:
        return False
    if struct.unpack_from("<3i", blob, OFF_ACCESS) != (3, 3, 10) or abs(struct.unpack_from("<f", blob, OFF_CONG)[0] - 0.4) > 1e-6 or i(OFF_CLIP) != 18:
        return False
    if i(OFF_RPT_STEP) != want["report_step"] or i(OFF_END) != want["end_iter"]:
        return False
    ptr, size = struct.unpack_from("<QQ", blob, OFF_DRC_FILE)
    path = want["drc_file"].encode()
    return size == len(path) and read(ptr, size) == path


def find_configs(regions, read, want, chunk=1 << 24):
    """regions [(start, end, name)] -> verified base addresses.  [heap] first; stops after the first region group that yields a match."""
    heap = [r for r in regions if r[2] == "[heap]"]
    for group in (heap, [r for r in regions if r[2] != "[heap]"]):
        hits = []
        for lo, hi, _n in group:
            pos = lo
            while pos < hi:
                data = read(pos, min(chunk + CFG_SIZE, hi - pos))
                k = data.find(ANCHOR) if data else -1
                while 0 <= k:
                    base = pos + k - OFF_BATCH
                    if k < chunk + OFF_BATCH and base >= lo and match_config(read(base, CFG_SIZE), read, want) and base not in hits:
                        hits.append(base)
                    k = data.find(ANCHOR, k + 1)
                pos += chunk
        if hits:
            return hits
    return []


def find_router(work, proc="/proc"):
    """openroad detail_route processes whose /work is this directory -> [(pid, threads)]"""
    st, out = os.stat(work), []
    for d in glob.glob(proc + "/[0-9]*"):
        try:
            argv = open(d + "/cmdline", "rb").read().split(b"\0")
            if not argv or os.path.basename(argv[0]) != b"openroad" or not any(x.endswith(b"detail_route.tcl") for x in argv):
                continue
            seen = [d + "/root/work", d + "/cwd"]
            if not any(os.path.exists(p) and os.path.samestat(os.stat(p), st) for p in seen) and os.path.realpath(work).encode() not in b" ".join(argv):
                continue
            out.append((int(os.path.basename(d)), int(argv[argv.index(b"-threads") + 1])))
        except (OSError, ValueError, IndexError):
            continue
    return out


def applied_before(work, procs):
    """the record of an earlier apply on THIS router process (drt_end_early.json, same pid) or None"""
    try:
        with open(os.path.join(work, "drt_end_early.json")) as f:
            r = json.load(f)
    except (OSError, ValueError):
        return None
    return r if r.get("applied") and len(procs) == 1 and r.get("pid") == procs[0][0] else None


def maps(pid):
    out = []
    for line in open("/proc/%d/maps" % pid):
        f = line.split()
        name = f[5] if len(f) > 5 else ""
        if f[1].startswith("rw") and (name in ("", "[heap]") or name.startswith("[anon")):
            lo, hi = (int(x, 16) for x in f[0].split("-"))
            out.append((lo, hi, name))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--work", required=True)
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--max-viol", type=int, default=MAX_VIOL)
    ap.add_argument("--flat-iters", type=int, default=FLAT_ITERS)
    ap.add_argument("--flat-h", type=float, default=FLAT_H)
    ap.add_argument("--min-iter", type=int, default=MIN_ITER)
    a = ap.parse_args(argv)
    logs = sorted(glob.glob(os.path.join(a.work, "run/logs/asap7/*/base/5_2_route*.log")), key=os.path.getmtime)
    if not logs:
        print("no 5_2_route log under %s" % a.work)
        return 4
    text = open(logs[-1], errors="replace").read()
    ok, why, rec = decide(iterations(text), time.time() - os.path.getmtime(logs[-1]), a.max_viol, a.flat_iters, a.flat_h, a.min_iter)
    rec.update(work=os.path.abspath(a.work), log=logs[-1], reason=why)
    if not ok:
        print("KEEP %s :: %s" % (why, json.dumps(rec)))
        return 3
    want, procs = run_params(text), find_router(a.work)
    prior = applied_before(a.work, procs)
    if prior:                                          # idempotent: a later pass (and the hub that missed the first one) still sees it as applied
        print("APPLIED earlier %s" % json.dumps(prior))
        return 0
    if want is None or len(procs) != 1:
        print("REFUSE: run command %s, %d detail_route processes on this work dir: nothing written" % ("read" if want else "not in log", len(procs)))
        return 4
    pid, want["threads"] = procs[0]
    fd = os.open("/proc/%d/mem" % pid, os.O_RDWR if a.apply else os.O_RDONLY)

    def read(addr, n):
        try:
            return os.pread(fd, n, addr)
        except (OSError, OverflowError):
            return b""

    hits = find_configs(maps(pid), read, want)
    if len(hits) != 1:
        print("REFUSE: %d RouterConfiguration matches in pid %d (need exactly 1): nothing written" % (len(hits), pid))
        return 4
    new = rec["iteration"]
    if new >= want["end_iter"]:
        print("KEEP iteration %d is already the last" % new)
        return 3
    rec.update(pid=pid, address=hex(hits[0] + OFF_END), end_iter_was=want["end_iter"], end_iter_now=new, applied=bool(a.apply), t=int(time.time()))
    if a.apply:
        os.pwrite(fd, struct.pack("<i", new), hits[0] + OFF_END)
        if struct.unpack("<i", read(hits[0] + OFF_END, 4))[0] != new:
            print("REFUSE: read-back differs")
            return 4
        out = os.path.join(a.work, "drt_end_early.json")
        with open(out, "w") as f:
            json.dump(rec, f, indent=1)
        s = os.stat(a.work)
        os.chown(out, s.st_uid, s.st_gid)
    print("%s %s" % ("APPLIED" if a.apply else "DRY-RUN would apply", json.dumps(rec)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
