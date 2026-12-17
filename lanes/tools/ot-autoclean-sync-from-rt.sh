#!/bin/bash
# OPS-SUPPORT-R1 11-23: the autoclean push distributes the files next to the script it runs, so keep that dir equal to the committed
# tools in intel2 rt/current (tools/fleet).  Fetch to a staging dir, syntax-check, then replace each file atomically (mode 0644:
# a read-only file broke the later pushes on epyc7/epyc10).  Fetch and validation failures leave the installed copy untouched.
set -u
D=$HOME/.local/share/ot-autoclean-auto; S=$(mktemp -d); trap 'rm -rf "$S"' EXIT
# Stage all guard siblings before installing either importer. Check the
# staged bundle in isolation so a missing dependency leaves the old one intact.
files=(not_record.py ot_marker.py ot_lease.py ot_delete_guard.py wt-reaper.py ot-autoclean.py)
R=/srv/opentallas-scratch2/claude/rt/current/tools/fleet
for f in "${files[@]}"; do
  scp -q -o BatchMode=yes -o ControlPath=none -o ConnectTimeout=20 intel2:$R/$f "$S/$f" || { echo "sync: fetch $f failed, keeping installed copy"; exit 0; }
  python3 -I -c "import ast,sys;ast.parse(open(sys.argv[1]).read())" "$S/$f" || { echo "sync: $f does not parse, keeping installed copy"; exit 0; }
done
python3 -I -c 'import runpy,sys;sys.exit(runpy.run_path(sys.argv[1])["_dg"] is None)' "$S/ot-autoclean.py" || { echo "sync: staged ot-autoclean.py import failed, keeping installed copy"; exit 1; }
n=0
for f in "${files[@]}"; do
  cmp -s "$S/$f" "$D/$f" && continue
  cp -p "$D/$f" "$D/$f.bak-rtsync" 2>/dev/null; install -m 0644 "$S/$f" "$D/$f.new" && mv -f "$D/$f.new" "$D/$f" && n=$((n+1)) || { echo "sync: install $f failed" >&2; exit 1; }
done
echo "sync: $n file(s) updated from rt/current ($(sha256sum "$D/ot-autoclean.py" | cut -c1-12))"
