#!/bin/bash
# autosave_posts.sh -- FLEET 12-10 (COORD, RECORDS-HYGIENE): hourly commit+push of every modified tracked post/journal whose new content
# STARTS WITH its HEAD version (a pure append), so uncommitted appends never live in the shared tree for more than an hour.  Files that are
# edited in place, truncated or deleted are NOT touched (coord-commit.sh also has a size guard).  Uses bin/coord-commit.sh (locks, merge, push).
C=${COORD_DIR:-/home/ubuntu/coord}; cd "$C" || exit 2
S=${COORD_COMMIT:-$C/bin/coord-commit.sh}
list=$(python3 -I - <<'PY'
import subprocess, re
ok = re.compile(r"^(HANDOFF\.md|CODEX-LOG\.md|lanes/[^/]+\.(md|tsv)|lanes/posts(-auto)?/[^/]+\.md|autopilot/[A-Za-z0-9_.-]+\.tsv)$")
st = subprocess.run(["git", "status", "--porcelain", "--untracked-files=no"], capture_output=True, text=True).stdout.splitlines()
for line in st:
    if line[:2].strip() != "M":
        continue
    p = line[3:]
    if not ok.match(p):
        continue
    old = subprocess.run(["git", "show", "HEAD:" + p], capture_output=True).stdout
    try:
        new = open(p, "rb").read()
    except OSError:
        continue
    if new != old and new.startswith(old):
        print(p)
PY
)
[ -n "$list" ] || exit 0
n=$(echo "$list" | wc -l)
# shellcheck disable=SC2086
bash "$S" "autosave: $n pure-append post/journal file(s) (hourly, FLEET-OPS-R5 12-10)" $list
