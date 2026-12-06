#!/usr/bin/env python3 -I
"""ms_guard.py  (LEDGER-INTEG 12-05) idempotent keeper of lanes/posts/MILESTONES.md, run from cron under flock.
1. RESTORE: every line ever seen in the live file (state: ~/.local/state/ms-guard/seen.txt, sha1 per line) that is absent now is
   re-appended unchanged (loss window = uncommitted working-file edits clobbered by reset/checkout/copy-over).  Intentional removals:
   delete the sha from seen.txt first.
2. HARVEST: a milestone line a lane wrote only into its own lanes/posts/<LANE>.md (Codex lanes use 'TS MILESTONE LANE | text') and that
   is not in the file is appended as 'YYYY-MM-DD HH:MM PST | LANE | text | harvested from <post>:<n> (MS-GUARD)'. UTC stamps are
   converted to PST; nothing is rewritten.
3. Prints counts; --check only reports, changes nothing."""
import datetime as dt, hashlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ms_append import append_line

C = os.environ.get("COORD_DIR", os.path.expanduser("~/coord"))
F = os.environ.get("MS_FILE", os.path.join(C, "lanes/posts/MILESTONES.md"))
POSTS = os.environ.get("MS_POSTS", os.path.join(C, "lanes/posts"))
ST = os.environ.get("MS_STATE", os.path.expanduser("~/.local/state/ms-guard/seen.txt"))
TS = r"(\d{4}-\d\d-\d\d)[T ](\d\d:\d\d)(?::\d\d)?(?:\.\d+)?\s*(Z|UTC|PST|PDT|[+-]\d\d:\d\d)?"
P1 = re.compile(r"^(?:-\s*)?" + TS + r"\s*[|]?\s*MILESTONE\b\s*[:|\-]?\s*\[?([A-Za-z0-9][A-Za-z0-9._-]*)\]?\s*[|:\u2014-]?\s*(.*)$")
P2 = re.compile(r"^MILESTONE\s+" + TS + r"\s+([A-Za-z0-9][A-Za-z0-9._-]*)\s*[|:\u2014-]?\s*(.*)$")
P3 = re.compile(r"^(?:-\s*)?" + TS + r"\s*[|]\s*MILESTONE\s*[|]\s*([A-Za-z0-9][A-Za-z0-9._-]*)\s*[|]\s*(.*)$")

def sha(l): return hashlib.sha1(l.encode("utf-8")).hexdigest()
def pst(d, t, z):
    if z in (None, "PST", "PDT"): return "%s %s PST" % (d, t)
    off = 0 if z in ("Z", "UTC") else (1 if z[0] == "+" else -1) * (int(z[1:3]) * 60 + int(z[4:6]))
    base = dt.datetime.strptime(d + " " + t, "%Y-%m-%d %H:%M")
    return (base - dt.timedelta(minutes=off + 480)).strftime("%Y-%m-%d %H:%M PST")

def parse(line):
    for p in (P3, P2, P1):
        m = p.match(line.strip())
        if m:
            g = m.groups()
            d, t, z, lane, body = g
            return pst(d, t, z), lane, body.strip()
    return None

def main():
    check = "--check" in sys.argv
    live = open(F, encoding="utf-8", errors="replace").read().splitlines() if os.path.exists(F) else []
    liveset = {sha(l) for l in live if l.strip()}
    os.makedirs(os.path.dirname(ST), exist_ok=True)
    seen = {}
    if os.path.exists(ST):
        for r in open(ST, encoding="utf-8"):
            h, _, t = r.rstrip("\n").partition("\t"); seen[h] = t
    lost = [(h, t) for h, t in seen.items() if h not in liveset]
    restored = harvested = 0
    for h, t in lost:
        print("LOST", t[:110])
        if not check: append_line(F, t); restored += 1
    blob_l = " ".join(open(F, encoding="utf-8", errors="replace").read().split()).lower() if os.path.exists(F) else ""
    for fn in sorted(os.listdir(POSTS)):
        if not fn.endswith(".md") or fn.startswith("MILESTONES"): continue
        for n, l in enumerate(open(os.path.join(POSTS, fn), encoding="utf-8", errors="replace"), 1):
            r = parse(l)
            if not r or r[0] < "2026-12-05" or r[1] != fn[:-3]: continue   # today's own-lane lines only
            mm = re.match(r"^(?:->|>)[^\]]*\]\s*(.*)$", r[2])
            r0 = r[0]; r = (r[0], r[1], mm.group(1) if mm else r[2])
            if len(r[2]) < 40: continue
            key = " ".join(r[2].split())[:60].lower()
            if key in blob_l or ("%s | %s |" % (r0, r[1])).lower() in blob_l or " launched by " in r[2]: continue
            out = "%s | %s | %s | harvested from lanes/posts/%s:%d (MS-GUARD)" % (r[0], r[1], r[2].replace("\n", " "), fn, n)
            print("HARVEST", out[:130])
            if not check: append_line(F, out); blob_l += " " + " ".join(out.split()).lower(); harvested += 1
    if not check:
        live = open(F, encoding="utf-8", errors="replace").read().splitlines()
        for l in live:
            if l.strip(): seen[sha(l)] = l
        tmp = ST + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            for h, t in seen.items(): f.write("%s\t%s\n" % (h, t))
        os.replace(tmp, ST)
    print("ms-guard: live %d lines, lost %d, restored %d, harvested %d%s" % (len(live), len(lost), restored, harvested, " (check only)" if check else ""))

if __name__ == "__main__": main()
