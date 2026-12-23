# host-shims: files installed by hand on build hosts (not deployed by rt)

`systemd-run` -> `~/.local/bin/systemd-run` on every build host (FLEET 12-09, COORD).  It is a copy of what runs on the hosts (md5 9bc9c4aeb7ea on epyc8/epyc7/epyc9/intel3 at 12-23);
changing this file does not change a host: install by hand (new file + rename, old one kept as `.bak-<date>`).

Why it exists: a host whose `systemd --user` manager started before ubuntu joined group docker (epyc8 and epyc9 at 12-23: manager groups `27 1000`) gives units no docker
access; the shim runs the unit's command through `sg docker -c`.  Side effect, measured 12-23 (TOOLFIX): the unit's PRIMARY gid is 109 (docker), so files it creates get group
docker and `bwrap --unshare-user` (row_gate_cow) fails with Errno 75 unless the tree's gid is the process gid (row_gate_cow.gid_wrap stops with a clear message).
A nested `sg <login group>` would give gid 1000 but the unit then loses docker in service form (no supplementary docker group) -> not done.  Real fix: a new user manager
on those hosts (kills running units).
