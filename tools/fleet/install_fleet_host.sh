#!/bin/bash
# install_fleet_host.sh (FLEET-NEW3 2026-10-24): make a fresh fleet host an ot-run target.  Run ON the host as the
# fleet user (ubuntu, passwordless sudo) from a copy of tools/fleet:
#   bash tools/fleet/install_fleet_host.sh [--role coord]
# Idempotent; never stops or signals a running job; helpers are replaced atomically (install -> new inode).
#  1. scratch: /srv/opentallas-scratch (real dir on the host's biggest filesystem, owned by the user) with claude/ and
#     the convenience symlink ~/ot-scratch -> /srv/opentallas-scratch.  An existing mount or directory is kept.
#     FLEET-DISK 2026-10-24 (owner: never use root disks for work): when /srv/opentallas-scratch2 is a separate disk
#     (intel1/intel2/epyc2), all work goes there: /srv/opentallas-scratch2/claude (+ claude/wt/<lane> for server
#     worktrees) is created and /srv/opentallas-scratch/claude becomes a symlink to it (a fresh or empty claude/ is
#     flipped at once; one with content is moved idle-entry by idle-entry by ot-scratch-consolidate --loop, which
#     never touches a dir held by a process or bind-mounted by a running container).  Helpers ot-mvlink,
#     ot-scratch-consolidate, ot-docker-relocate go to /usr/local/bin.  md0-only hosts (localhost/epyc3) are unchanged.
#  2. ot-heavy helpers: /usr/local/bin/{ot-heavy,ot-heavy-reconcile,ot-direct-pending}, /usr/local/lib/ot-heavy/{ot-heavy-exit,bin/docker},
#     then the repo installers for ot-vl-jcap (VL_JCAP_1022), ot-protect-die (DIE_WATCHDOG_1021) and OOMADJ_999_1022.
#  3. earlyoom (install_host_guard.sh arguments), /etc/ot-heavy.conf (coord role: MIN_AVAIL_FRAC=0.15 so the agents on the
#     coordinator keep >= 15 % of RAM), user linger (the systemd --user manager that owns the oth-* scopes survives the
#     ssh session), and a user crontab line running ot-heavy-reconcile every 2 min.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
role=${2:-normal}; [ "${1:-}" = --role ] || role=normal
u=$(id -un)

# 1. scratch
if [ ! -e /srv/opentallas-scratch ]; then
  sudo -n mkdir -p /srv/opentallas-scratch
  sudo -n chown "$u:$u" /srv/opentallas-scratch
fi
sudo -n install -m 0755 "$here/ot-mvlink.sh" /usr/local/bin/ot-mvlink
sudo -n install -m 0755 "$here/ot-scratch-consolidate.sh" /usr/local/bin/ot-scratch-consolidate
sudo -n install -m 0755 "$here/ot-docker-relocate.sh" /usr/local/bin/ot-docker-relocate
S2=/srv/opentallas-scratch2
if [ -d $S2 ] && [ "$(stat -c %d $S2)" != "$(stat -c %d /)" ]; then      # separate scratch disk: never the root fs
  sudo -n chown "$u:$u" $S2
  mkdir -p $S2/claude/wt
  if [ ! -e /srv/opentallas-scratch/claude ] || rmdir /srv/opentallas-scratch/claude 2>/dev/null; then
    ln -sfn $S2/claude /srv/opentallas-scratch/claude
  elif [ ! -L /srv/opentallas-scratch/claude ]; then
    pgrep -f '[o]t-scratch-consolidate --loop' >/dev/null || \
      OT_MVLINK=/usr/local/bin/ot-mvlink nohup setsid /usr/local/bin/ot-scratch-consolidate --loop 600 \
        >> $S2/claude/consolidate.log 2>&1 < /dev/null &
  fi
else
  mkdir -p /srv/opentallas-scratch/claude
fi
[ -e "$HOME/ot-scratch" ] || ln -s /srv/opentallas-scratch "$HOME/ot-scratch"

# 2. helpers
sudo -n install -d -m 0755 /usr/local/lib/ot-heavy /usr/local/lib/ot-heavy/bin
sudo -n install -d -m 1777 /var/tmp/ot-heavy
sudo -n install -m 0755 "$here/ot-direct-pending" /usr/local/bin/ot-direct-pending
sudo -n install -m 0755 "$here/ot-heavy" /usr/local/bin/ot-heavy
sudo -n install -m 0755 "$here/ot-heavy-reconcile" /usr/local/bin/ot-heavy-reconcile
# PR-REVIEW-189 B1: ot-heavy-reconcile imports these two from ITS OWN directory (the script crashed on every call, and ot-heavy fell back to the plain rule,
# when only the single file was installed)
sudo -n install -m 0644 "$here/ot_job_class.py" /usr/local/bin/ot_job_class.py
sudo -n install -m 0644 "$here/ot_admit_ledger.py" /usr/local/bin/ot_admit_ledger.py
sudo -n install -m 0755 "$here/ot-heavy-exit" /usr/local/lib/ot-heavy/ot-heavy-exit
sudo -n install -m 0755 "$here/ot-heavy-docker" /usr/local/lib/ot-heavy/bin/docker
sudo -n python3 "$here/install_vl_jcap.py" "$here/ot-vl-jcap" >/dev/null
sudo -n python3 "$here/install_die_protection.py" >/dev/null
sudo -n python3 "$here/install_oomadj_999.py" >/dev/null

# 2b. KIT-OPS-6 11-15 (FLOW-OTSTORE: 113 ot_store failures): ot-job imports ot_store (and signed_store) from ITS OWN directory, so the three go
# into ~/.local/bin together (atomic install, new inode)
mkdir -p "$HOME/.local/bin"
for f in ot-job ot-job-docker ot_store.py signed_store.py; do install -m 0755 "$here/$f" "$HOME/.local/bin/.$f.new" && mv -f "$HOME/.local/bin/.$f.new" "$HOME/.local/bin/$f"; done

# 3. host guard, config, linger, cron
# 12-07 (epyc14): kit generation runs `python3 -I` on the host, so these come from apt (a --user install is invisible to -I)
HOST_PKGS="python3-numpy python3-matplotlib python3-pil python3-lxml python3-sympy python3-yaml python3-jinja2 python3-jsonschema python3-pip python3-venv python3-dev g++ rsync zstd strace tcl-dev tk-dev zlib1g-dev libboost-all-dev libeigen3-dev libffi-dev libfl-dev libgmock-dev libgmp-dev libgoogle-perftools-dev libgtest-dev libmpfr-dev libreadline-dev"
dpkg -s $HOST_PKGS >/dev/null 2>&1 || sudo -n env DEBIAN_FRONTEND=noninteractive apt-get install -y -q $HOST_PKGS >/dev/null
python3 -I -c "import numpy, matplotlib, PIL, lxml, sympy" || { echo "install_fleet_host: host python packages missing" >&2; exit 1; }
command -v earlyoom >/dev/null || sudo -n env DEBIAN_FRONTEND=noninteractive apt-get install -y -q earlyoom >/dev/null
echo 'EARLYOOM_ARGS="-m 3,2 -s 100,100 -r 300 -n --prefer ^(verilator_bin|verilator_bin_dbg|cc1plus|cc1|g\+\+|c\+\+|clang\+\+|ld|yosys|yosys-abc)$ --avoid ^(sshd|systemd|systemd-journal|dockerd|containerd|containerd-shim.*|sudo|bash)$"' \
  | sudo -n tee /etc/default/earlyoom >/dev/null
sudo -n systemctl enable earlyoom >/dev/null 2>&1
sudo -n systemctl restart earlyoom
# 3a. FLEET-EPYC7-R1 11-22: cap dirty pages on the docker data-root disk (4 GiB strict) at every boot; overlay umount syncfs
# behind ~100 GB dirty blocked dockerd 2 h on epyc7.  Background writeback from 1 GiB (sysctl.d).
sudo -n install -m 0755 "$here/ot-docker-bdi-cap" /usr/local/sbin/ot-docker-bdi-cap
sudo -n install -m 0644 "$here/systemd/ot-docker-bdi-cap.service" /etc/systemd/system/ot-docker-bdi-cap.service
sudo -n install -m 0644 "$here/90-ot-dirty.conf" /etc/sysctl.d/90-ot-dirty.conf
sudo -n systemctl daemon-reload
sudo -n systemctl enable ot-docker-bdi-cap.service >/dev/null 2>&1
sudo -n systemctl restart ot-docker-bdi-cap.service || echo "install_fleet_host: ot-docker-bdi-cap failed (docker root disk not found)" >&2
sudo -n sysctl -q -p /etc/sysctl.d/90-ot-dirty.conf
if [ ! -f /etc/ot-heavy.conf ]; then
  { echo "# ot-heavy admission factors (see ot-heavy-reconcile header); FLEET-NEW3 2026-10-24"
    if [ "$role" = coord ]; then echo "MIN_AVAIL_FRAC=0.15"; fi
    # ADMIT-TUNE-1 11-14 (OWNER: remove conservative limits): one check, MemAvailable - 16 GB >= class measured RSS (16 GB unknown);
    # no load gate/cap, fresh window or short pool.  Revert: SIMPLE_ADMIT=0 and delete the other lines.
    # OWNER 12-03 "free memory is the only admission criterion": every non-memory gate off on a new host too
    echo "SIMPLE_ADMIT=1"; echo "INV_HEADROOM_GB=16"; echo "LOAD_GATE_FACTOR=0"; echo "LOAD_CAP_FACTOR=0"
    echo "THREAD_CAP_FACTOR=0"; echo "CPU_CHARGE=0"; echo "SMALL_JOB_MAX=1000"; echo "IO_GATE_SOME=0"
    echo "LOAD_FRESH_S=0"; echo "YOUNG_S=0"; echo "OT_HEAVY_SHORT_POOL=0"; } | sudo -n tee /etc/ot-heavy.conf >/dev/null
fi
sudo -n loginctl enable-linger "$u"
line='*/2 * * * * /usr/local/bin/ot-heavy-reconcile >/dev/null 2>&1'
{ crontab -l 2>/dev/null | grep -vF '/usr/local/bin/ot-heavy-reconcile' || true; echo "$line"; } | crontab -
echo "FLEET_HOST_OK $(hostname) role=$role scratch=$(df -BG --output=avail /srv/opentallas-scratch/claude/ | tail -1 | tr -d ' ') free" \
  "earlyoom=$(systemctl is-active earlyoom) die-protection=$(systemctl is-active ot-die-protection 2>/dev/null)" \
  "linger=$(loginctl show-user "$u" -p Linger --value) reconcile=$(/usr/local/bin/ot-heavy-reconcile --free / | head -c 80)"
# FAIRSHARE-1207 (OWNER 12-06 "cap running jobs to 2x threads, pause don't kill"): every build host runs the thread-cap controller
python3 -I "$here/ot_fairshare.py" install || echo "install_fleet_host: ot-fairshare NOT installed: run tools/fleet/ot_fairshare.py install" >&2
# STORE-GC-HOURLY-1120: every host collects its ot-store hourly (by reference, 24 h record age-out, signed records pinned); the units come from rt/current, so run after the first rt sync
bash "$here/install_store_gc.sh" || echo "install_fleet_host: store GC timer NOT installed (rt/current not synced yet): run tools/fleet/install_store_gc.sh after the first sync" >&2
