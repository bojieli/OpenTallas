#!/bin/bash
# launch_chain_cap.sh CHAINDIR [command ... CHAINDIR/go.sh ...]   (FLEET-OPS-R5 12-11, COORD decision; a copy of KV-AREA-HUB's launch_chain.sh guard + capture)
# Same guard as launch_chain.sh (chain_lint.py parent guard; no EX_STOP*/STOP_AFTER/PRE_ONLY in go.sh unless ALLOW_SWITCH=1).  Then it writes CHAINDIR/go_cap.sh, a wrapper
# that runs go.sh and tees stdout+stderr into CHAINDIR/out/logs/chain.<epoch>.<pid>.out (append-only, one new file per launch, never overwritten, rc kept).  Launch go_cap.sh
# instead of go.sh; or pass the whole launch command and every argument that is CHAINDIR/go.sh (or ends in /go.sh) is replaced by go_cap.sh and the command is exec'd.
# Reason: the first launch of a chain failed twice on epyc10 and the retry overwrote the logs; the errno line was lost.
set -e
D=$(cd "$1" && pwd); shift
C=${CHAIN_C:-/srv/opentallas-scratch2/claude/KV-AREA/hgiland/c5land}
python3 -I "${CHAIN_LINT:-$C/chain_lint.py}" "$D/exchain_x.py"
if [ "${ALLOW_SWITCH:-0}" != 1 ] && grep -qE "EX_STOP|STOP_AFTER|PRE_ONLY" "$D/go.sh"; then echo "launch_chain: go.sh carries a stop switch ($(grep -oE 'EX_[A-Z_]*(STOP|ONLY)[A-Z_]*' "$D/go.sh" | tr '\n' ' ')): set ALLOW_SWITCH=1 only for a test run" >&2; exit 2; fi
echo "launch_chain: guard OK ($D)"
cat > "$D/go_cap.sh.tmp" <<'EOT'
#!/bin/bash
# written by launch_chain_cap.sh: go.sh with stdout+stderr captured in out/logs/chain.<epoch>.<pid>.out (never overwritten)
D=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$D/out/logs"
L="$D/out/logs/chain.$(date +%s).$$.out"
echo "# chain launch $(date -u +%FT%TZ) host $(hostname -s) pid $$ args: $*" >> "$L"
set -o pipefail
bash "$D/go.sh" "$@" 2>&1 | tee -a "$L"
rc=${PIPESTATUS[0]}
echo "# chain exit rc=$rc $(date -u +%FT%TZ)" >> "$L"
exit $rc
EOT
chmod +x "$D/go_cap.sh.tmp"; mv "$D/go_cap.sh.tmp" "$D/go_cap.sh"
echo "launch_chain: capture wrapper $D/go_cap.sh (log out/logs/chain.<epoch>.<pid>.out)"
if [ $# -gt 0 ]; then
  args=()
  for a in "$@"; do case "$a" in "$D/go.sh"|*/go.sh) args+=("$D/go_cap.sh");; *) args+=("$a");; esac; done
  exec "${args[@]}"
fi
