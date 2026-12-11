#!/bin/bash
# autosave_posts.sh -- FLEET 12-10 (COORD, RECORDS-HYGIENE): hourly commit+push of every modified tracked post/journal whose new content
# STARTS WITH its HEAD version (a pure append), so uncommitted appends never live in the shared tree for more than an hour.  Files that are
# edited in place, truncated or deleted are NOT touched; new (untracked) journals and MM files are included (coord-commit.sh also has a size guard).  Uses bin/coord-commit.sh (locks, merge, push).
C=${COORD_DIR:-/home/ubuntu/coord}; cd "$C" || exit 2
S=${COORD_COMMIT:-$C/bin/coord-commit.sh}
list=$(python3 -I - <<'PY'
import subprocess, re
ok = re.compile(r"^(HANDOFF\.md|CODEX-LOG\.md|lanes/[^/]+\.(md|tsv)|lanes/posts(-auto)?/[^/]+\.md|autopilot/[A-Za-z0-9_.-]+\.tsv)$")
st = subprocess.run(["git", "status", "--porcelain", "--untracked-files=normal"], capture_output=True, text=True).stdout.splitlines()
for line in st:
    xy, p = line[:2], line[3:]
    if not ok.match(p):
        continue
    if xy == "??":      # a new journal (MDRC-WITNESS.tsv, MARKS-JOBS.tsv ...): everything in it is an append; skip huge or odd files
        try:
            if 0 < __import__("os").path.getsize(p) <= 2_000_000:
                print(p)
        except OSError:
            pass
        continue
    if "M" not in xy or "D" in xy or "U" in xy:     # M, MM (staged + modified), AM ...: compare the working copy with HEAD
        continue
    old = subprocess.run(["git", "show", "HEAD:" + p], capture_output=True)
    if old.returncode:
        continue
    try:
        new = open(p, "rb").read()
    except OSError:
        continue
    if new != old.stdout and new.startswith(old.stdout):
        print(p)
PY
)
[ -n "$list" ] || exit 0
n=$(echo "$list" | wc -l)
# shellcheck disable=SC2086
bash "$S" "autosave: $n pure-append post/journal file(s) (hourly, FLEET-OPS-R5 12-10)" $list
