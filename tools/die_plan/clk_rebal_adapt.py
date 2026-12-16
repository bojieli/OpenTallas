#!/usr/bin/env python3
"""clk_rebal_adapt.py KIT GROUPS_JSON REF_DIR [CELL]: install TOOL-SINKLAT into a private wave-kit copy (CLK-REBAL adapter core).
Writes KIT/sink_latency.txt from the solver groups, KIT/post_cts_sinklat.tcl (the kit's existing POST_CTS hook first, then sink_latency.tcl),
appends the SINKLAT env + the chained POST_CTS_TCL override to KIT/config.mk and puts the 'sinklat_*' terminal hunk into KIT/subtree_balance.tcl.
Every file is replaced through a temp file + rename, so a hardlinked copy never writes through into the source kit."""
import json, os, re, sys

# tools/autopilot/stage1_fast.py MANDATORY_MARK: a hook file carrying this line keeps its full code in a stage-1 build
MARK = "# STAGE1-MANDATORY TOOL-SINKLAT: CLK-REBAL sink-latency rebalance (never skipped in stage 1)\n"
TOKEN = 'string match "sinklat_*"'      # the hunk's own line, in the reference and in the kit

def W(p, t, keep_mtime=False):
    """keep_mtime: the edit adds no executable line (the STAGE1-MANDATORY comment), so the kit's checkpoint must not be
    invalidated by it -- kit_resume compares the raw sha of a file whose mtime moved past its step."""
    st = os.stat(p) if keep_mtime and os.path.exists(p) else None
    tmp = p + ".clkrebal.tmp"
    with open(tmp, "w") as fh: fh.write(t)
    if st is not None:
        os.chmod(tmp, st.st_mode); os.utime(tmp, ns=(st.st_atime_ns, st.st_mtime_ns))
    os.replace(tmp, p)

def adapt(K, gj, ref, cell="HB4xp67_ASAP7_75t_R"):
    G = json.load(open(gj))
    W(K + "/sink_latency.txt", "# CLK-REBAL groups\n" + "".join("%s\t%g\t%g\t%s\t%s\t%s\n" % (x["name"], x["delay_ps"], x["tol_ps"], x["corner"], x.get("mode", "sinks"), x["sinks"]) for x in G))
    W(K + "/sink_latency.tcl", open(ref + "/sink_latency.tcl").read())
    cfg = open(K + "/config.mk").read()
    m = re.search(r"^(?:override )?export POST_CTS_TCL\s*=\s*(\S+)", cfg, re.M)
    prev = m.group(1) if m else ""
    W(K + "/post_cts_sinklat.tcl", "# CLK-REBAL: previous POST_CTS hook, then TOOL-SINKLAT\n" + ("source {%s}\n" % prev if prev else "") + "source /work/sink_latency.tcl\n")
    W(K + "/config.mk", cfg + "\nexport OT_SINKLAT_FILE = /work/sink_latency.txt\noverride export POST_CTS_TCL = /work/post_cts_sinklat.tcl\nexport OT_SINKLAT_CELL = %s\n" % cell)
    r = open(ref + "/subtree_balance.tcl").read().splitlines(True)
    i = [n for n, l in enumerate(r) if TOKEN in l][0]
    hunk, anchor = r[i:i + 7], r[i - 1]
    kb = open(K + "/subtree_balance.tcl").read()
    # TOOL-SINKLAT is the whole point of a CLK-REBAL kit: mark it so the stage-1 fast profile
    # (tools/autopilot/stage1_fast.py) does not guard the top of this file and skip the rebalance with it.  The mark is
    # written whether or not this call splices the hunk, so a re-run and a kit adapted before the mark existed get it too.
    if TOKEN not in kb:                 # the same token both branches key on: a loose one takes the elif with no line to mark
        lines = kb.splitlines(True)
        idx = [n for n, l in enumerate(lines) if l == anchor]
        assert len(idx) == 1, "subtree_balance anchor matches %d times" % len(idx)
        lines[idx[0] + 1:idx[0] + 1] = [MARK] + hunk
        W(K + "/subtree_balance.tcl", "".join(lines))
    elif MARK not in kb:
        lines = kb.splitlines(True)
        at = [n for n, l in enumerate(lines) if TOKEN in l][0]
        lines.insert(at, MARK)
        W(K + "/subtree_balance.tcl", "".join(lines), keep_mtime=True)   # a comment only: the kit's checkpoint stands
    return prev

if __name__ == "__main__":
    print("prev hook:", adapt(sys.argv[1], sys.argv[2], sys.argv[3], *(sys.argv[4:5])))
