import os, re, sys, shutil, difflib, hashlib, subprocess, tempfile, textwrap
SRC = "/srv/opentallas-scratch2/claude/rt/current/tools/autopilot/noprog_watchdog.py"
W = "/dev/shm/ff-render"
shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
old = open(SRC).read()
print("base: rt/current", os.path.basename(os.path.realpath("/srv/opentallas-scratch2/claude/rt/current")), "noprog_watchdog.py sha256[:16]", hashlib.sha256(old.encode()).hexdigest()[:16], "lines", old.count("\n"))
anchor = "def smell_render(work, kit, stage, image, rid, summary, now=None, popen=None, tools_roots=None, odb=None, tag=\"smell_review\", nice=False, snapshot=False):"
helper = '''RENDER_MIN_AVAIL_GB = float(os.environ.get("NOPROG_RENDER_MIN_AVAIL_GB", "150"))      # FLEET-FIX R87: a review render is optional; below this MemAvailable it only queues behind real work
RENDER_OFF_FILE = os.path.expanduser(os.environ.get("NOPROG_RENDER_OFF_FILE", "~/.config/noprog/render_off"))   # present on a starved host = no renders launched from it


def render_skip_reason(work, mem_avail_gb=None, off_file=None, min_avail_gb=None):
    """FLEET-FIX R87: why a smell/vis review render is NOT launched ('' = launch).  A render is a visual review, not part of any sign-off.  (1) the kit (or an ancestor up to 4 levels,
    never past the lane dir) holds a DO_NOT_COUNT marker: a measurement arm nobody reviews by picture; (2) this host has the off file (a starved host: intel2, epyc7, epyc8 today);
    (3) MemAvailable is under NOPROG_RENDER_MIN_AVAIL_GB (default 150): the render would wait for memory for hours (37 clients waited 1-13 h on 12-20).  The SMELL text, the
    SMELL.tsv row and the post still go out; only the picture is skipped."""
    d = os.path.abspath(work or "")
    for _ in range(5):
        if d and os.path.exists(os.path.join(d, "DO_NOT_COUNT")):
            return "DO_NOT_COUNT arm: " + os.path.join(d, "DO_NOT_COUNT")
        parent = os.path.dirname(d)
        if parent == d or os.path.basename(os.path.dirname(parent)) == "claude":      # d is a lane dir child: stop at the lane dir
            break
        d = parent
    if os.path.exists(off_file or RENDER_OFF_FILE):
        return "render off on this host: " + (off_file or RENDER_OFF_FILE)
    if mem_avail_gb is None:
        try:
            mem_avail_gb = int(next(l for l in open("/proc/meminfo") if l.startswith("MemAvailable")).split()[1]) / 2**20
        except (OSError, StopIteration, ValueError):
            mem_avail_gb = None
    lim = RENDER_MIN_AVAIL_GB if min_avail_gb is None else min_avail_gb
    if mem_avail_gb is not None and mem_avail_gb < lim:
        return f"MemAvailable {mem_avail_gb:.0f} GB < {lim:g} GB"
    return ""


'''
gate = '''    skip = render_skip_reason(work)
    if skip:
        return f"render-skipped: {skip}", ""
'''
assert old.count(anchor) == 1
new = old.replace(anchor, helper + anchor)
a2 = '''    odb = odb or find_current_odb(work or "")
    if not odb:
        return "no-odb-yet", ""
    bad = host_unfit()'''
assert new.count(a2) == 1
new = new.replace(a2, '''    odb = odb or find_current_odb(work or "")
    if not odb:
        return "no-odb-yet", ""
''' + gate + '''    bad = host_unfit()''')
open(W + "/noprog_watchdog.py", "w").write(new)
diff = list(difflib.unified_diff(old.splitlines(True), new.splitlines(True), "noprog_watchdog.py.before", "noprog_watchdog.py.after", n=2))
print("".join(diff))
print("DIFF lines:", len(diff))
# TESTS on the copy
sys.path.insert(0, W)
for m in ("detach",):
    pass
sys.path.insert(0, os.path.dirname(SRC))
import importlib.util
spec = importlib.util.spec_from_file_location("nw", W + "/noprog_watchdog.py"); nw = importlib.util.module_from_spec(spec); spec.loader.exec_module(nw)
T = tempfile.mkdtemp(prefix="ffr-", dir="/dev/shm")
lane = T + "/claude/LANE"; arm = lane + "/ae_arm/gen/unit"; plain = lane + "/plain/gen/unit"
for k in (arm, plain):
    os.makedirs(k + "/run/results/a/b/c")
    open(k + "/run/results/a/b/c/4_1.odb", "w").write("x")
open(arm + "/DO_NOT_COUNT", "w").write("")
def render(work, **kw):
    cap = []
    roots = ["/srv/opentallas-scratch2/claude/rt/current/tools"]
    st, rev = nw.smell_render(work, work, "place", "img", "rid", ["s"], popen=lambda argv, **k: cap.append(argv), tools_roots=roots, odb=work + "/run/results/a/b/c/4_1.odb")
    return st, bool(cap)
# 1 marker skip
st, launched = render(arm); print("T1 DO_NOT_COUNT arm  ->", st, "| launched:", launched)
assert st.startswith("render-skipped: DO_NOT_COUNT") and not launched
# 2 control: plain kit with enough memory (stub MemAvailable) launches
nw.RENDER_MIN_AVAIL_GB = 0.0
st, launched = render(plain); print("T2 plain kit         ->", st, "| launched:", launched)
assert launched and st == "rendering" or st.startswith("host-unfit")
# 3 memory gate
nw.RENDER_MIN_AVAIL_GB = 10 ** 6
st, launched = render(plain); print("T3 MemAvailable gate ->", st, "| launched:", launched)
assert st.startswith("render-skipped: MemAvailable") and not launched
nw.RENDER_MIN_AVAIL_GB = 0.0
# 4 off file
off = T + "/render_off"; open(off, "w").write("")
nw.RENDER_OFF_FILE = off
st, launched = render(plain); print("T4 host off file     ->", st, "| launched:", launched)
assert st.startswith("render-skipped: render off") and not launched
os.unlink(off)
# 5 marker only counts at the kit or up to 4 parents, not a sibling
open(lane + "/ae_arm/DO_NOT_COUNT", "w").write("")
st, launched = render(plain); print("T5 sibling marker     ->", st, "| launched:", launched)
assert launched or st.startswith("host-unfit")
print("ALL TESTS PASS")
# MUTATIONS: each must turn a named test red
def mutate(label, src_old, src_new, test):
    code = new.replace(src_old, src_new)
    assert code != new, label
    p = W + "/mut.py"; open(p, "w").write(code)
    sp = importlib.util.spec_from_file_location("nwm", p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    m.RENDER_MIN_AVAIL_GB = 0.0
    try:
        ok = test(m)
    except Exception as e:
        ok = False
    print("MUTATION %-34s -> %s" % (label, "test RED (guard works)" if not ok else "test still GREEN (INERT)"))
roots = ["/srv/opentallas-scratch2/claude/rt/current/tools"]
def t_marker(m):
    cap = []; st, _ = m.smell_render(arm, arm, "place", "i", "r", ["s"], popen=lambda a, **k: cap.append(a), tools_roots=roots, odb=arm + "/run/results/a/b/c/4_1.odb"); return st.startswith("render-skipped") and not cap
def t_mem(m):
    m.RENDER_MIN_AVAIL_GB = 10 ** 6
    cap = []; st, _ = m.smell_render(plain, plain, "place", "i", "r", ["s"], popen=lambda a, **k: cap.append(a), tools_roots=roots, odb=plain + "/run/results/a/b/c/4_1.odb"); return st.startswith("render-skipped") and not cap
mutate("marker check removed", 'if d and os.path.exists(os.path.join(d, "DO_NOT_COUNT")):', 'if False:', t_marker)
mutate("memory gate removed", "if mem_avail_gb is not None and mem_avail_gb < lim:", "if False:", t_mem)
mutate("gate call removed in smell_render", "    skip = render_skip_reason(work)\n    if skip:\n        return f\"render-skipped: {skip}\", \"\"\n", "", t_marker)
open("/dev/shm/ff-render/patch.diff", "w").write("".join(diff))
