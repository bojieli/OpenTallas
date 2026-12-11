#!/bin/bash
# usage: post.sh LANE "TAG [LANE -> TO; cc ...] text" [more files to commit ...]     (REPO-STATE-1 11-14)
# Appends one post to lanes/posts/<LANE>.md (the lane's own file; no other lane writes it) and commits it with
# coord-commit.sh, which also appends it to the lanes/COORD-REVIEW-QUEUE.md view (tools/queue_view.py) in the same commit.
# The text gets a "- YYYY-MM-DD HH:MM PST " prefix unless it already starts with "- 20". Multi-line text: continuation
# lines are indented two spaces. Extra args are other files of this lane (handoff, lane log) to commit together.
# The old path (append to lanes/COORD-REVIEW-QUEUE.md + coord-commit.sh) still works; the view dedups.
set -e
C=${COORD_DIR:-/home/ubuntu/coord}
lane="$1"; text="$2"; shift 2 || { echo "usage: post.sh LANE TEXT [files]" >&2; exit 2; }
[[ "$lane" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]] || { echo "bad lane name: $lane" >&2; exit 2; }
[ -n "$text" ] || { echo "empty post" >&2; exit 2; }
# FLOW-FLEET-R2 S1 11-22: a post that is not valid UTF-8 (one 0x94 byte made every autopilot tick skip hold recompile / tree switch / UNBLOCK / LOOP-GAPS for ~1 h) is refused here
_g="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/utf8_guard.py"
if [ -f "$_g" ]; then printf '%s' "$text" | python3 -I "$_g" --text || { echo "post.sh: refused, fix the text (invalid UTF-8)" >&2; exit 1; }; fi
mkdir -p "$C/lanes/posts"
# FLOW-FIX-0100 (FABLE-FLOW-2350 b): one resolve_lane() with case folding (tools/post_redirect.py --resolve): a lowercase twin of an existing lane file is the same lane
if [ -f "$C/tools/post_redirect.py" ]; then
  canon=$(python3 -I "$C/tools/post_redirect.py" --resolve "$lane" "$C" 2>/dev/null) && [[ "$canon" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]] && lane="$canon"
fi
# FLOW-PROC-B 11-21 (FABLE-FLOW-0800 class b): a post filed under a stood-down lane (ot-run DONE/DIED lines carry the launching lane's name, hand-written
# handoff lines "after stand-down") goes to the live end of its successor chain, with a [filed under] line naming the chain.  POST_NO_RESOLVE=1 keeps the name.
via=""
if [ -f "$C/tools/post_redirect.py" ] && [ "${POST_NO_RESOLVE:-0}" != 1 ]; then
  lv=$(python3 -I "$C/tools/post_redirect.py" --live "$lane" "$C" 2>/dev/null) || lv=""
  live=${lv%%$'\t'*}; chainx=${lv#*$'\t'}
  if [[ "$live" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]] && [ "$live" != "$lane" ]; then
    # POST-SENDER-1129 (P-POST-MISFILED): the post header names its sender ("TAG [SENDER ... -> TO]").  When the lane argument is a stood-down lane that is
    # NOT the sender (a relaunched lane reusing another lane's command), the post is filed under the sender, not down the argument lane's successor chain.
    sender=$(printf '%s\n' "$text" | sed -n '1s/^[^[]\{0,80\}\[\([A-Za-z0-9][A-Za-z0-9._-]*\)[^]]*->.*/\1/p')
    if [ -n "$sender" ] && [ "$sender" != "$lane" ] && [ -f "$C/lanes/posts/$sender.md" ]; then
      lane="$sender"
    else
      via="  [filed under] $live: $lane stood down (chain $chainx)"; lane="$live"
    fi
  fi
fi
f="lanes/posts/$lane.md"
# TABLE-HYGIENE 12-05 (FABLE-REVIEW P25): the automatic ot-run / ot-push-main DONE/DIED/STATE lines go to lanes/posts-auto/<LANE>.md, so the lane's own
# post file holds only what the lane wrote.  The queue view reads both directories (tools/queue_view.py).
AUTO_ERE='^(- 20[0-9]{2}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2} (PST|PDT) )?(DIED|DONE|STATE (WAIT-PLAN-VISUAL|NOT-READY|EXPECTED-FAIL)) \[[^]]+\] (ot-run|ot-push-main) [^ ]+ on [^ ]+: rc='
auto=0
printf '%s\n' "$text" | head -1 | grep -qE "$AUTO_ERE" && auto=1
# FLOW-HEALTH-1 11-15 (FABLE-FLOW-1000 class 10: 48 wrong stamps): the stamp is always the America/Los_Angeles clock.  A hand-written
# leading "- YYYY-MM-DD HH:MM [TZ]" that is more than 10 min off that clock is replaced; bin/pst prints the stamp.
PST=$(TZ=America/Los_Angeles date '+%Y-%m-%d %H:%M %Z')
case "$text" in
  "- 20"*)
    lead=$(printf '%s\n' "$text" | sed -n '1s/^- \([0-9]\{4\}-[0-9][0-9]-[0-9][0-9] [0-9][0-9]:[0-9][0-9]\).*$/\1/p')
    if [ -z "$lead" ] && printf '%s\n' "$text" | head -1 | grep -qE '^- 20[0-9]{2}-[0-9]{2}-[0-9]{2} [0-9x]{2}:[0-9x]{2}'; then
      # TABLE-HYGIENE 12-05 (P23): a placeholder time ("09:3x") is not a stamp; replace it with the hub clock
      text="- $PST$(printf '%s\n' "$text" | sed '1s/^- [0-9-]\{10\} [0-9x:]\{5\}\( \(PST\|PDT\|UTC\|GMT\|CET\|CEST\)\)\{0,1\}//')"
      echo "post.sh: placeholder time replaced with the hub clock $PST" >&2
    fi
    if [ -n "$lead" ]; then
      d=$(( $(date -d "$PST" +%s 2>/dev/null || echo 0) - $(TZ=America/Los_Angeles date -d "$lead" +%s 2>/dev/null || echo 0) ))
      # R42 T15 12-10 (COORD): a stamp LATER than the hub clock by more than 60 s is wrong whatever the poster's clock says (the hub clock rules); an older stamp keeps the 10 min slack
      fut=0; [ $d -lt -60 ] && fut=1
      [ $d -lt 0 ] && d=$((-d))
      if [ "$d" -gt 600 ] || [ "$fut" = 1 ]; then
        text="- $PST$(printf '%s\n' "$text" | sed '1s/^- [0-9-]\{10\} [0-9:]\{5\}\( \(PST\|PDT\|UTC\|GMT\|CET\|CEST\)\)\{0,1\}//')"
        echo "post.sh: stamp '$lead' is ${d}s off the Los Angeles clock; restamped $PST" >&2
      fi
    fi;;
  *) text="- $PST $text";;
esac
# POST-ROUTE-2200 11-20: a post addressed [X -> Y] where Y is stood down (lanes/LANE-STATUS.tsv) also goes to Y's successor chain end.
if [ -f "$C/tools/post_redirect.py" ]; then
  text=$(printf '%s\n' "$text" | python3 -I "$C/tools/post_redirect.py" "$C" 2>/tmp/post-redirect.$$.err) || true
  [ -s /tmp/post-redirect.$$.err ] && cat /tmp/post-redirect.$$.err >&2
  rm -f /tmp/post-redirect.$$.err
fi
[ -z "$via" ] || text=$(printf '%s\n%s\n' "$text" "$via")
# first line as is, later lines indented (so the view keeps them in this post's block)
body=$(printf '%s\n' "$text" | awk 'NR==1{print; next} {sub(/^[ \t]*/, "  "); print}')
if [ "$auto" = 1 ]; then
  nf="lanes/posts/$lane.md"
  if [ ! -e "$C/$nf" ]; then   # the lane stays known (lane resolution, orphan watch) through its narrative file
    : > "$C/$nf"; set -- "$nf" "$@"       # empty: a header line would be copied into the queue view
  else touch "$C/$nf"; fi      # mtime consumers (orphan_watch, park_stale) keep counting a running job as lane activity
  mkdir -p "$C/lanes/posts-auto"; f="lanes/posts-auto/$lane.md"
fi
printf '%s\n' "$body" >> "$C/$f"
tag=$(printf '%s' "$text" | awk 'NR==1{print $5}')
exec /bin/bash "$C/bin/coord-commit.sh" "$lane: $tag post" "$f" "$@"
