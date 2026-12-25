# FLEET 12-09: sourced through BASH_ENV by every non-interactive bash of an ot-run job: this rt version's docker shim (fan-out gate, memory caps)
# goes first on PATH, in front of the root-installed copy that ot-heavy puts there.  Idempotent.
_S=/srv/opentallas-scratch2/claude/rt/current/tools/fleet/shim-bin
if [ -x "$_S/docker" ]; then case ":$PATH:" in ":$_S:"*) ;; *) PATH="$_S:$PATH"; export PATH;; esac; fi
unset _S
