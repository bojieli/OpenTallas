#!/bin/bash
# KIT-OPS-6 11-15 (COORD): the die chains ALWAYS run the count-aligned (CA) steps.  proto_die.sh called die_sta_related without --count-align and
# qc_chain_s3r.sh exited before its CA section, so the legacy T/2 landed gate gave false landed failures on HEAD, KV and QC.
# usage: die_chain_ca.sh PROOF_DIR PLAN OUT_DIR [CLOCK_CELL=inv2] [extra die_sta_related args...]
#   (1) landed_phase_ocv  (2) count_align_plan  (3) count_align_bind  (4) die_sta_related --count-align BIND.json
# The die_sta_related run WITHOUT --count-align is kept as the LEGACY T/2 result (sta_legacy/, LEGACY label in CHAIN.log); it never gates.
set -u
PROOF=$1; PLAN=$2; OUT=$3; CC=${4:-inv2}; shift $(( $# > 3 ? 4 : $# ))
HERE=$(cd "$(dirname "$0")" && pwd); T=${CA_TOOLS:-$HERE}; H=$T/../s81_head
mkdir -p "$OUT"; log(){ echo "$1 $(date '+%F %T')" >> "$OUT/CHAIN.log"; }
rc=0; R_OCV=NA; R_PLAN=NA; R_BIND=NA; R_STA=NA; R_LEG=NA; STA_NOTE=""
rm -f "$OUT/sta_ca.verdict.json"
# a real_views.json left by an EARLIER run is not evidence for this one (REAL_VIEWS=0 or a failed step would otherwise read it): only the caller's own (REAL_VIEWS_GIVEN=1) or this run's step may write it
[ "${REAL_VIEWS_GIVEN:-0}" = 1 ] || rm -f "$OUT/real_views/real_views.json"
# CA_REGIONS=regions.json ({part_region}): the OCV rows (and so the plan and the bind) are keyed by the DECLARED region, not the finer partition
PRA=(); [ -n "${CA_REGIONS:-}" ] && PRA=(--part-region "$CA_REGIONS")
python3 -s "$H/landed_phase_ocv.py" "$PLAN" "$PROOF" --tools "$T" --clock-cell "$CC" ${PRA[@]+"${PRA[@]}"} --out "$OUT/landed_phase_ocv.json" > "$OUT/ca_ocv.log" 2>&1; r=$?; R_OCV=$r; log "CA_OCV $r"; [ $r -ne 0 ] && rc=1
# S81-DIE-R3 11-17: a plan that declares the falling-edge ring write (clock.ring_hold.write_edge fall) is timed in that
# form (--ca-write-fall); without it the CA check times the rise-write form the die does not build (S81 D7w: -198.9 / 247
# fail rise-write vs +217.6 / 0 fail fall-write on the same bind)
# S81-CLOCK-WINDOW-1119: the snippet had lost its quotes (a Python SyntaxError hidden by 2>/dev/null), so every chain
# timed the rise-write form; single quotes keep it valid inside the bash double quotes.
WF=$(cd "$T" && python3 -I -c "import json,sys; sys.path.insert(0,'.'); import clock_landings as C; print('--ca-write-fall' if C.ring_write_fall(json.load(open(sys.argv[1]))) else '')" "$PLAN" 2>/dev/null)
# S81-CLOCK-WINDOW-1119: a fall-write plan is also PLANNED (K/DEPTH for lag L + T/2) and BOUND (verify window +T/2)
# in that form; without it the plan picks rise-write K and the gate fails the guard (S81 cw6: 136 hi -304 ps).
WFP=; WFB=; [ -n "$WF" ] && { WFP="--write-fall-plan $PLAN"; WFB="--plan-die $PLAN"; }
# KV-CROSSING-1119 11-20 (COORD): the fall chain plans at --max-depth 16 unless CA_PLAN_ARGS names a depth: a fall write
# needs a window the depth-8 ring does not hold on long start-tree paths (KV pcsink: 26 crossings with no K/DEPTH at 8).
MD=; [ -n "$WF" ] && case " ${CA_PLAN_ARGS:-} " in *" --max-depth "*) ;; *) MD="--max-depth 16";; esac
# Use the same die count frame for planning and binding unless the caller
# supplied the frame (directly or through the count-align STA plan).
FRAME=(--frame-plan "$PLAN")
case " ${CA_PLAN_ARGS:-} " in
  *" --frame-plan "*|*" --frame-plan="*|*" --sta-plan "*|*" --sta-plan="*) FRAME=() ;;
esac
python3 -s "$T/count_align_plan.py" "$OUT/landed_phase_ocv.json" ${CA_PLAN_ARGS:-} "${FRAME[@]}" $WFP $MD --out "$OUT/count_align_plan.json" > "$OUT/ca_plan.log" 2>&1; r=$?; R_PLAN=$r; log "CA_PLAN $r"; [ $r -ne 0 ] && rc=1
python3 -s "$T/count_align_bind.py" "$OUT/count_align_plan.json" ${CA_BIND_ARGS:-} $WFB --out "$OUT/count_align_bind.json" > "$OUT/ca_bind.log" 2>&1; r=$?; R_BIND=$r; log "CA_BIND $r"; [ $r -ne 0 ] && rc=1
log "CA_WRITE_EDGE ${WF:-rise}"
# REAL-VIEWS-1119 (COORD 11-19): every signed core view (--core-view) and signed type view (--kit) whose pins match this
# plan goes to die_sta_related, so hold is MEASURED on those pairs; unsigned / pin-mismatched blocks stay on the contract
# (reasons in real_views/real_views.json).  Store: REAL_VIEWS_STORE (rec_<die>.json = counter signed records,
# digest_<die>.json = signed-export digest, default ~/.local/state/real-views); REAL_VIEWS=0 turns it off.
rv_resolve(){ # RVTOOLS PLAN OUTDIR -> RVA (args) + RVMSG; never fails the chain (no view = contract)
  RVA=(); RVMSG="REAL_VIEWS off"; [ "${REAL_VIEWS:-1}" = 0 ] && return 0
  if python3 -I "$1/real_views.py" "$2" --out "$3" --store "${REAL_VIEWS_STORE:-$HOME/.local/state/real-views}" \
      ${REAL_VIEWS_FETCH:+--fetch} > "$3.log" 2>&1; then mapfile -t RVA < "$3/args.txt"; RVMSG="REAL_VIEWS $(tail -n 1 "$3.log")"
  else RVMSG="REAL_VIEWS FAILED (see $3.log): contract only"; fi
}
# --kit needs a die_sta_related with the kit register fallback (kit_model reg=); older tool copies get the core views only
rv_for(){ # STA_TOOLS -> RVF (RVA filtered for that die_sta_related)
  local x k=1 r=1; RVF=()
  grep -q "def kit_model(spec, corner, name, reg" "$1/die_sta_related.py" 2>/dev/null || { k=0; RVMSG="$RVMSG | kits SKIPPED for $1 (no kit register fallback)"; }
  grep -q -e "--related-pairs" "$1/die_sta_related.py" 2>/dev/null || r=0
  for x in "${RVA[@]}"; do case $x in --kit=*) [ $k = 1 ] && RVF+=("$x");; --related-pairs=*) [ $r = 1 ] && RVF+=("$x");; *) RVF+=("$x");; esac; done
}
RVF=()
if [ "${REAL_VIEWS_GIVEN:-0}" = 1 ]; then log "REAL_VIEWS passed by caller"
else rt=$T; [ -f "$rt/real_views.py" ] || rt=$HERE; rv_resolve "$rt" "$PLAN" "$OUT/real_views"; rv_for "$T"; log "$RVMSG"; fi
RVJ="$OUT/real_views/real_views.json"; [ -f "$RVJ" ] || RVJ=      # coverage of real views: named in the hold report and the verdict
if [ $rc -eq 0 ]; then
  ( cd "$T" && python3 -s die_sta_related.py "$PROOF" --plan "$PLAN" --out "$OUT/sta_ca" --corner TT --corner FF --core-insertion declared --cppr-lca --clock-cell "$CC" \
      --count-align "$OUT/count_align_bind.json" --count-align-key part $WF "${RVF[@]}" "$@" ) > "$OUT/sta_ca.log" 2>&1
  r=$?; R_STA=$r
  log "STA_CA $r"
  if [ "$r" -eq 0 ]; then
    # measured vs contract hold per pair class (CONTRACT = declared/kit-contract window; MEASURED = both endpoints real views)
    python3 -I "$HERE/real_views.py" report "$OUT/sta_ca" ${RVJ:+--views "$RVJ"} > "$OUT/hold_report.log" 2>&1
    while read -r l; do log "$l"; done < "$OUT/hold_report.log"
  else
    rc=$r
  fi
else STA_NOTE="STA_CA SKIPPED: a CA step failed (ocv $R_OCV plan $R_PLAN bind $R_BIND)"; log "STA_CA SKIPPED (a CA step failed: the legacy result below is NOT a landed verdict)"; fi
( cd "$T" && python3 -s die_sta_related.py "$PROOF" --plan "$PLAN" --out "$OUT/sta_legacy" --corner TT --corner FF --core-insertion declared --cppr-lca --clock-cell "$CC" "${RVF[@]}" "$@" ) > "$OUT/sta_legacy.log" 2>&1
R_LEG=$?; log "STA_LEGACY $R_LEG (LEGACY T/2 landed result: informational only, not the landed gate)"
# DIE-HEAD 12-22 (COORD): machine-readable landed verdict.  PASS = STA_CA ran and returned 0; FAIL = STA_CA ran and failed;
# NOT_PROVEN = STA_CA was skipped (a CA step failed) or did not run.  NOT_PROVEN exits 3 (own code) unless the caller
# switches CA_ALLOW_NOT_PROVEN=1 on purpose (pre-solve run): then exit 0, the verdict file still says NOT_PROVEN.
python3 -I - "$OUT" "$PLAN" "$PROOF" "$R_OCV" "$R_PLAN" "$R_BIND" "$R_STA" "$R_LEG" "$STA_NOTE" "${CA_ALLOW_NOT_PROVEN:-0}" "$HERE" <<'PY'
import hashlib, json, os, sys
out, plan, proof, ocv, cplan, bind, sta, leg, note, allow, here = sys.argv[1:12]
def sha(p):
    try: return hashlib.sha256(open(p, "rb").read()).hexdigest()
    except OSError: return None
tree = next((p for p in (os.path.join(proof, "tree.json"), os.path.join(proof, "clock", "tree.json")) if os.path.exists(p)), None)
if sta == "NA": v, why = "NOT_PROVEN", note or "STA_CA did not run"
elif sta == "0": v, why = "PASS", "die_sta_related --count-align returned 0"
else: v, why = "FAIL", f"die_sta_related --count-align returned {sta}"
d = dict(schema="ot_sta_ca_verdict/1", verdict=v, reason=why, allow_not_proven=allow == "1",
         step_rc=dict(landed_phase_ocv=ocv, count_align_plan=cplan, count_align_bind=bind, sta_ca=sta, sta_legacy=leg),
         sha256=dict(plan=sha(plan), tree=sha(tree) if tree else None, tree_path=tree, bind=sha(os.path.join(out, "count_align_bind.json")),
                     count_align_plan=sha(os.path.join(out, "count_align_plan.json"))))
# the count_align_plan document must be readable and typed (object, summary object, start_tree object, start_solved object or absent);
# a run asked for --start-solved (CA_PLAN_ARGS) must have its document name the solved input.  Anything else cannot be a PASS.
import shlex
asked = any(t == "--start-solved" or t.startswith("--start-solved=") for t in shlex.split(os.environ.get("CA_PLAN_ARGS", "")))
bad, ss = None, None
try:
    doc = json.load(open(os.path.join(out, "count_align_plan.json")))
    if not isinstance(doc, dict) or not isinstance(doc.get("summary"), dict): bad = "the count_align_plan document is empty or not an object with a summary"
    else:
        st = doc["summary"].get("start_tree")
        if st is not None and not isinstance(st, dict): bad = "count_align_plan summary.start_tree is not an object"
        else:
            ss = (st or {}).get("start_solved")
            if ss is not None and not isinstance(ss, dict): bad = "count_align_plan start_solved is not an object"
            elif asked and ss is None: bad = "the run was given --start-solved but the count_align_plan document names no solved START input"
except (OSError, ValueError) as e:
    bad = f"the count_align_plan document is unreadable ({type(e).__name__})"
d["start_solved"] = ss if isinstance(ss, dict) else None   # --start-solved: the solved START input is named in the verdict by path and sha (None = pre-solve geometry)
if bad and d["verdict"] == "PASS":
    d["verdict"], d["reason"] = "NOT_PROVEN", bad
ss = d.get("start_solved")
if d["verdict"] == "PASS" and ss is not None and not (ss.get("stages_recorded_by_build") is True and ss.get("stages_sha256")):
    # a solved START input that is only a file pair (legs + stages vouching for each other) never makes a PASS
    d["verdict"], d["reason"] = "NOT_PROVEN", "the solved START input is not backed by a stages sha recorded by the build"
# real-view coverage: a PASS is PASS only when every core and type of the die was timed on a real (signed, pin-matched) view; else PASS_CONTRACT
# (the chain goes on, it proves less).  No real_views.json (REAL_VIEWS off / failed) = nothing known to be real.
sys.path.insert(0, here)
try:
    import real_views as _RV
    cov = _RV.coverage(json.load(open(os.path.join(out, "real_views", "real_views.json"))))
except (OSError, ValueError, ImportError, AttributeError):
    cov = None
d["coverage"] = cov
if d["verdict"] == "PASS" and not (cov and cov["complete"]):
    d["verdict"] = "PASS_CONTRACT"
    d["reason"] = (d["reason"] + "; " if d["reason"] else "") + ("no real_views.json: no core or type is known to be on a real view" if cov is None else
        f"not every view is real: cores {cov['cores_real']}/{cov['cores']}, types {cov['types_real']}/{cov['types']}")
tmp = os.path.join(out, "sta_ca.verdict.json.tmp"); open(tmp, "w").write(json.dumps(d, indent=1) + "\n"); os.replace(tmp, os.path.join(out, "sta_ca.verdict.json"))
print("STA_CA_VERDICT", d["verdict"], d["reason"])
PY
V=$(python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1]))["verdict"])' "$OUT/sta_ca.verdict.json" 2>/dev/null || echo NOT_PROVEN)
log "STA_CA_VERDICT $V"
if [ "$V" = NOT_PROVEN ]; then
  if [ "${CA_ALLOW_NOT_PROVEN:-0}" = 1 ]; then log "STA_CA_VERDICT NOT_PROVEN continues by explicit CA_ALLOW_NOT_PROVEN=1 (verdict file unchanged)"; exit 0; fi
  exit 3
fi
exit $rc
