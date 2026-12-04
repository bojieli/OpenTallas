#!/bin/bash
# Entry point of the die integration compiler (DIECOMP 12-03).  Installs the timer; launching stays off until autoloop.json "auto" names a family.
# Hub (intel2): install the AUTOLOOP enqueue user timer.  The unit runs the tool from rt/current (follows main); each tick
# keeps lanes/AUTOLOOP.tsv and AUTOLOOP-DRY.tsv; it launches only families named in autopilot/autoloop.json "auto".
# Revert: systemctl --user disable --now autoloop-enqueue.timer.  Stop new launches only: touch ~/coord/autopilot/autoloop.stop
set -e
D=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
mkdir -p ~/.config/systemd/user ~/.local/state/autoloop/logs ~/coord/autopilot/autoloop
for f in autoloop-enqueue.service autoloop-enqueue.timer; do cp "$D/systemd/$f" ~/.config/systemd/user/$f.new; mv ~/.config/systemd/user/$f.new ~/.config/systemd/user/$f; done
systemctl --user daemon-reload
systemctl --user enable --now autoloop-enqueue.timer
systemctl --user list-timers autoloop-enqueue.timer --no-pager
