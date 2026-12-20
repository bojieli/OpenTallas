#!/bin/bash
# FLEET-FIX R88 Q42: runs the 5 tests and 5 mutations of the post.sh coalescing patch on a COPY (temp COORD_DIR under /dev/shm, stub coord-commit.sh).
# Reads ~/coord/bin/post.sh (base sha256[:16] 7a2e6235ac1e3c07) read-only; writes nothing outside /dev/shm (set DIFF_OUT=<file> to also write the diff).
exec python3 -I - "$@" <<'PYEOF'
import os, re, sys, shutil, difflib, subprocess, tempfile, time, hashlib
SRC = os.path.expanduser("~/coord/bin/post.sh")
old = open(SRC).read()
print("base ~/coord/bin/post.sh sha256[:16]", hashlib.sha256(old.encode()).hexdigest()[:16], "lines", old.count("\n"))
anchor = '''if [ "$auto" = 1 ]; then
  nf="lanes/posts/$lane.md"'''
assert old.count(anchor) == 1
block = r'''# FLEET-FIX R88 Q42: opt-in coalescing of repeated status posts.  lanes/POST-COALESCE.tsv rows "LANE<TAB>ERE<TAB>SECONDS": a post to LANE whose first line matches ERE is
# a repeat when its digit-normalised body (stamp removed, every digit run -> 0) equals the last one sent for the same LANE + matched text and fewer than SECONDS passed:
# it is not written (exit 0, one line on stderr), only counted.  The next post that goes out says "[repeated N times since HH:MM]".  No row = no change in behaviour.
_ct="$C/lanes/POST-COALESCE.tsv"
if [ -f "$_ct" ] && [ "$auto" != 1 ]; then
  _l1=$(printf '%s\n' "$body" | head -1)
  while IFS=$'\t' read -r _cl _ce _cs _rest; do
    [ -n "$_cl" ] && [ "${_cl#\#}" = "$_cl" ] && [ "$_cl" = "$lane" ] || continue
    _m=$(printf '%s\n' "$_l1" | grep -oE -m1 "$_ce" | head -1) || true
    [ -n "$_m" ] || continue
    _cd="${POST_COALESCE_DIR:-$HOME/.local/state/post-coalesce}"; mkdir -p "$_cd"
    _st="$_cd/$(printf '%s' "$lane|$_m" | sha256sum | cut -c1-20)"
    _nb=$(printf '%s\n' "$body" | sed '1s/^- [0-9-]\{10\} [0-9:]\{5\} [A-Z]* //' | sed 's/[0-9][0-9]*/0/g' | sha256sum | cut -c1-20)
    _now=$(date +%s); _oh=""; _ot=0; _on=0; _os=0
    [ -f "$_st" ] && { read -r _oh _ot _on _os < "$_st" || true; }
    if [ "$_oh" = "$_nb" ] && [ $((_now - ${_ot:-0})) -lt "${_cs:-3600}" ]; then
      echo "$_oh $_ot $(( ${_on:-0} + 1 )) $([ "${_on:-0}" = 0 ] && echo "$_now" || echo "$_os")" > "$_st"
      echo "post.sh: coalesced (same normalised post as the one sent $(( _now - _ot )) s ago; $(( ${_on:-0} + 1 )) suppressed)" >&2
      exit 0
    fi
    if [ "${_on:-0}" -gt 0 ]; then
      body=$(printf '%s\n' "$body" | awk -v n="$_on" -v t="$(date -d "@$_os" '+%H:%M')" 'NR==1{print $0 " [repeated " n " times since " t "]"; next} {print}')
    fi
    echo "$_nb $_now 0 0" > "$_st"
    break
  done < "$_ct"
fi
'''
new = old.replace(anchor, block + anchor)
diff = list(difflib.unified_diff(old.splitlines(True), new.splitlines(True), "post.sh.before", "post.sh.after", n=2))
print("".join(diff)); print("DIFF lines", len(diff))
# ---- tests on a temp COORD
def mk(code):
    T = tempfile.mkdtemp(prefix="ffq4-", dir="/dev/shm")
    os.makedirs(T + "/bin"); os.makedirs(T + "/lanes/posts"); os.makedirs(T + "/state")
    open(T + "/bin/post.sh", "w").write(code); os.chmod(T + "/bin/post.sh", 0o755)
    open(T + "/bin/coord-commit.sh", "w").write("#!/bin/bash\necho \"commit $*\" >> $COORD_DIR/commits.log\n"); os.chmod(T + "/bin/coord-commit.sh", 0o755)
    open(T + "/lanes/POST-COALESCE.tsv", "w").write("# lane\tere\tseconds\nSWEEP\t\\] HOURLY;\t3600\nCOORD\tfleet-watch ALERT [a-z0-9]+:\t3600\n")
    return T
def post(T, lane, text, secs=None):
    env = dict(os.environ, COORD_DIR=T, POST_COALESCE_DIR=T + "/state")
    if secs is not None:
        open(T + "/lanes/POST-COALESCE.tsv", "w").write("SWEEP\t\\] HOURLY;\t%d\nCOORD\tfleet-watch ALERT [a-z0-9]+:\t%d\n" % (secs, secs))
    r = subprocess.run(["bash", T + "/bin/post.sh", lane, text], env=env, capture_output=True, text=True)
    return r
def lines(T, lane):
    p = T + "/lanes/posts/%s.md" % lane
    return open(p).read().splitlines() if os.path.exists(p) else []
def suite(code, label, quiet=False):
    res = {}
    T = mk(code)
    h = "STATUS [SWEEP -> COORD] HOURLY; newest result row 2026-12-20T00:34:48; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['a', 'b']"
    post(T, "SWEEP", h); post(T, "SWEEP", h.replace("00:34:48", "00:56:35").replace("to-run 27", "to-run 26"))
    res["T1 two repeats (only digits differ) -> one line"] = len(lines(T, "SWEEP")) == 1
    post(T, "SWEEP", h.replace("['a', 'b']", "['a', 'b', 'c']"))
    ls = lines(T, "SWEEP")
    res["T2 changed text -> new line with '[repeated 1 times since'"] = len(ls) == 2 and "[repeated 1 times since" in ls[1]
    a = "FLEET fleet-watch ALERT intel2: MEM<100GB. MemAvailable 50 GB"
    post(T, "COORD", a); post(T, "COORD", a.replace("intel2", "epyc7")); post(T, "COORD", a.replace("50", "36"))
    res["T3 per-host key: intel2 once, epyc7 once, intel2 repeat dropped"] = len(lines(T, "COORD")) == 2
    post(T, "COORD", "- 2026-12-20 01:00 PST ordinary post without a matching row")
    post(T, "COORD", "- 2026-12-20 01:00 PST ordinary post without a matching row")
    res["T4 non-matching posts are never coalesced"] = len(lines(T, "COORD")) == 4
    post(T, "SWEEP", h.replace("['a', 'b']", "['z']"), secs=1); time.sleep(2.2)
    post(T, "SWEEP", h.replace("['a', 'b']", "['z']"), secs=1)
    res["T5 same body after the window -> posted again"] = len(lines(T, "SWEEP")) == 4
    shutil.rmtree(T)
    if not quiet:
        for k, v in res.items(): print("  %-62s %s" % (k, "PASS" if v else "FAIL"))
    return res
print("TESTS on the patched copy (temp COORD_DIR, stub coord-commit.sh):")
r = suite(new, "patched")
assert all(r.values()), r
print("MUTATIONS (each must turn a named test red):")
muts = [("compare hash removed (always post)", '[ "$_oh" = "$_nb" ] &&', 'false &&', "T1"),
        ("digit normalisation removed", "sed 's/[0-9][0-9]*/0/g'", "cat", "T1"),
        ("window ignored (suppress forever)", '&& [ $((_now - ${_ot:-0})) -lt "${_cs:-3600}" ]', '', "T5"),
        ("per-host key dropped (lane only)", "$(printf '%s' \"$lane|$_m\"", "$(printf '%s' \"$lane\"", "T3"),
        ("repeat suffix removed", 'print $0 " [repeated " n " times since " t "]"', 'print $0', "T2")]
for lab, a_, b_, tname in muts:
    code = new.replace(a_, b_)
    if code == new: print("  MUTATION %-40s NOT APPLIED" % lab); continue
    rr = suite(code, lab, quiet=True)
    red = [k for k, v in rr.items() if not v]
    print("  MUTATION %-40s -> %s" % (lab, ("RED: " + "; ".join(k[:2] for k in red)) if red else "all green (INERT)"))
open(os.environ.get("DIFF_OUT", "/dev/shm/ffq4-post.diff"), "w").write("".join(diff))
PYEOF
