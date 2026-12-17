#!/bin/bash
# install_mdrc_retire.sh (OPS-LANE 12-15): the user timer ot-mdrc-retire on THIS build host, from rt/current.  Never on the hub / localhost.
# Undo: systemctl --user disable --now ot-mdrc-retire.timer
set -eu
case "$(hostname -s)" in
  tolerant-swine|ubuntu|intel2|localhost|rtx-pro) echo "install_mdrc_retire: REFUSED on $(hostname -s): build hosts only" >&2; exit 64;;
esac
T=${AC_TOOLS:-/srv/opentallas-scratch2/claude/rt/current/tools/fleet}
[ -f "$T/ot-mdrc-retire.timer" ] && [ -f "$T/ot-mdrc-retire-run.sh" ] || { echo "rt/current has no ot-mdrc-retire units: sync first" >&2; exit 3; }
mkdir -p ~/.config/systemd/user ~/.local/state/ot-mdrc-retire
for f in ot-mdrc-retire.service ot-mdrc-retire.timer; do cp "$T/$f" ~/.config/systemd/user/$f.new && mv -f ~/.config/systemd/user/$f.new ~/.config/systemd/user/$f; done
export XDG_RUNTIME_DIR=/run/user/$(id -u)
systemctl --user daemon-reload
systemctl --user enable --now ot-mdrc-retire.timer
echo "$(hostname -s): timer $(systemctl --user is-active ot-mdrc-retire.timer)"
