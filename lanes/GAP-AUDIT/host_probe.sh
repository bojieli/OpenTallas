#!/bin/bash
# gap-audit host probe (read-only, light). $GAPLIST: file of candidate kit dirs, one per line. stdout: TSV facts.
# H host facts | C container | P heavy process | K kit dir facts (exists, stage files, newest log, last line, error line)
export LC_ALL=C
now=$(date +%s)
echo -e "H\t$(hostname)\t$now\t$(cut -d' ' -f1-3 /proc/loadavg)\t$(nproc)\t$(awk '/MemAvailable/{a=$2}/SwapFree/{s=$2}END{printf "%d\t%d",a/1048576,s/1048576}' /proc/meminfo)"
ids=$(timeout 60 docker ps -q 2>/dev/null)
[ -n "$ids" ] && timeout 120 docker inspect --format 'C{{"\t"}}{{slice .Id 0 12}}{{"\t"}}{{.Name}}{{"\t"}}{{.State.Paused}}{{"\t"}}{{.State.StartedAt}}{{"\t"}}{{range .Mounts}}{{.Source}}>{{.Destination}} {{end}}{{"\t"}}{{.Path}} {{range .Args}}{{.}} {{end}}' $ids 2>/dev/null | tr -d '\r' | tr '\n' ' ' | sed 's/ C\t/\nC\t/g' | cut -c1-1800 > /tmp/.gap_c.$$
cat /tmp/.gap_c.$$ 2>/dev/null; echo
declare -A seen
kit() { # $1 dir $2 tag
  local d="$1"; [ -n "${seen[$d]}" ] && return; seen[$d]=1
  case "$d" in /*/*/*/*/*) ;; *) echo -e "K\t$d\tSHALLOW"; return;; esac   # never scan a whole scratch root / lane root
  if [ ! -d "$d" ]; then echo -e "K\t$d\tGONE"; return; fi
  local lst; lst=$(timeout 25 find "$d" -maxdepth 7 \( -name '*.log' -o -name '*.odb' -o -name '1_synth.v' -o -name '1_2_yosys.v' -o -name '*.gds' -o -name 'config.mk' \) -printf '%T@\t%s\t%p\n' 2>/dev/null | sort -rn | head -400)
  local odbs; odbs=$(echo "$lst" | awk -F'\t' '$3~/\.(odb|v)$/ && $3!~/\/(cores|macros|abstracts?|views?|lib|lef)\//{n=split($3,a,"/"); printf "%s@%d ",a[n],$1}' | cut -c1-700)
  local nl; nl=$(echo "$lst" | awk -F'\t' '$3~/\.log$/ && $3!~/(stage_odb_cap|watch|keep)[^\/]*\.log$/{print; exit}'); [ -z "$nl" ] && nl=$(echo "$lst" | awk -F'\t' '$3~/\.log$/{print; exit}')   # GRT-TOOLING: STAGE-CAP watcher notes ("parent gone") are not the unit's last log
  local lf lt last err des
  lf=$(echo "$nl" | cut -f3); lt=$(echo "$nl" | cut -f1 | cut -d. -f1)
  if [ -n "$lf" ]; then
    last=$(tail -c 3000 "$lf" 2>/dev/null | tr -d '\000' | grep -v '^[[:space:]]*$' | tail -1 | tr '\t' ' ' | cut -c1-220)
    err=$(tail -c 60000 "$lf" 2>/dev/null | tr -d '\000' | grep -a -E '\[ERROR|^Error|Error:|Killed|Terminated|Traceback|Segmentation|No such file|cannot|FAIL' | tail -1 | tr '\t' ' ' | cut -c1-260)
  fi
  local cfg; cfg=$(echo "$lst" | awk -F'\t' '$3~/config\.mk$/{print $3}' | tail -1)
  [ -n "$cfg" ] && des=$(grep -m1 -h -E '^(export +)?DESIGN_NAME' "$cfg" 2>/dev/null | sed 's/.*= *//' | tr -d ' ')
  local nij nit=""; nij=$(timeout 10 find "$d" -maxdepth 7 -name NEXT_ITERATION.json -printf '%T@\t%p\n' 2>/dev/null | sort -rn | head -1 | cut -f2)
  [ -n "$nij" ] && nit=$(tr -d '\n' < "$nij" 2>/dev/null | grep -a -o -E '"(rule|overflow|cong_class|fix)": *("[^"]*"|[0-9]+)' | head -4 | tr -d '" ' | tr '\n' ' ' | cut -c1-160)
  # K7 12-18 (R84): the congestion report behind `overflow` is truncated at 10000 markers per direction; its sum is then a LOWER BOUND (KV v3 178,097 was really 2,158,137).  cong.report_capped says so; gap_audit.py prints it.
  [ -n "$nit" ] && nit="$nit$(tr -d '\n' < "$nij" 2>/dev/null | grep -a -o -E '"report_capped": *(true|false)' | head -1 | tr -d '" ')"
  # (#349 review) `report_capped` belongs to the congestion REPORT; cong_total is that report's own sum, so gap_audit can tell an overflow taken from it from one taken from the log
  [ -n "$nit" ] && nit="$nit $(tr -d '\n' < "$nij" 2>/dev/null | grep -a -o -E '"cong": *\{ *"schema": *"[^"]*", *"total": *[0-9]+' | grep -o -E '[0-9]+$' | head -1 | sed 's/^/cong_total:/')"
  local rl gst=""; rl=$(echo "$lst" | awk -F'\t' '$3~/\/run_[a-z0-9_]*\.log$/{print $3; exit}'); [ -z "$rl" ] && rl=$(echo "$lst" | awk -F'\t' '$3~/\.log$/ && $3!~/stage_odb_cap|watch|keep/{print $3; exit}')
  [ -n "$rl" ] && gst=$(tail -c 4000 "$rl" 2>/dev/null | tr -d '\000' | grep -v '^[[:space:]]*$' | tail -5 | grep -a -E 'OT_GRT_STOP|GRT-0116|OT_GRT_OVERFLOW_ABORT' | tail -1 | tr '\t' ' ' | cut -c1-200)
  local fm=""; fm=$(ls -t "$d"/FAIL_* 2>/dev/null | head -1); [ -n "$fm" ] && fm="$(basename "$fm"): $(head -c 400 "$fm" 2>/dev/null | tr -d '\000' | tr '\t\n' '  ' | sed 's/ *$//' | cut -c1-200)"   # GRT-TOOLING: top-level FAIL_* marker (newest) = first blocker
  echo -e "K\t$d\tOK\t$des\t$odbs\t$lf\t$lt\t$last\t$err\t$nit\t$gst\t$fm"
}
ps -eo pid,stat,etimes,times,nlwp,rss,comm,args --no-headers | awk '$7~/^(openroad|yosys|klayout|yosys-abc|abc|eqy|magic|netgen)$/' | while read -r pid stat et ct nl rss comm args; do
  cid=$(grep -a -o -m1 -E 'docker[-/][0-9a-f]{12}' /proc/$pid/cgroup 2>/dev/null | head -1 | sed 's/docker[-\/]//')
  echo -e "P\t$pid\t$stat\t$et\t$ct\t$nl\t$rss\t$comm\t$cid\t$(echo "$args" | tr '\t' ' ' | cut -c1-420)"
done
{ cut -f6 /tmp/.gap_c.$$ 2>/dev/null | tr ' ' '\n' | grep -a -E '^/(srv|dev/shm|home)[^>]*>' | grep -a -v -E '>/(OpenROAD|usr|etc|opt|platforms)' | sed 's/>.*//' ; cat "$GAPLIST" 2>/dev/null; } | awk 'NF&&!s[$0]++' | head -1500 | while read -r d; do kit "$d" </dev/null; done
rm -f /tmp/.gap_c.$$ "$GAPLIST"
echo -e "E\t$(hostname)\t$(( $(date +%s) - now ))"
