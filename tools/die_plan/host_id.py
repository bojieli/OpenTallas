"""host_ids(): the uid:gid the docker daemon (host user namespace) sees for this process.

Under `unshare -r` (the merge gate) os.getuid()/os.getgid() are 0 although the files this process owns belong to an outer
host id.  A container started with `-u 0:0` (or one that does `chown $HUID`) then creates root-owned files this process cannot
write or read.  host_ids() translates through /proc/self/{uid,gid}_map.

Behaviour:
  * no user namespace (identity map `0 0 4294967295`, or a map that does not move the id): the ids are os.getuid()/os.getgid()
    unchanged, so production is byte-identical to the old `os.getuid()`;
  * `unshare -r` style map (`0 <host-uid> 1`): inside id 0 -> <host-uid>;
  * map files unreadable or empty (no /proc): the inside ids, as before;
  * an inside id that no map line covers: HostIdError (a container run as such an id could not own files on the host).
"""
import os
from pathlib import Path


class HostIdError(RuntimeError):
    pass


def translate(inside, map_text, kind="uid"):
    """map_text: contents of a uid_map/gid_map file; returns the outer id for `inside`"""
    seen = False
    for line in map_text.splitlines():
        f = line.split()
        if not f:
            continue
        a, b, n = (int(x) for x in f[:3])
        seen = True
        if a <= inside < a + n:
            return b + (inside - a)
    if not seen:
        return inside
    raise HostIdError(f"{kind} {inside} is not mapped in this user namespace; no host {kind} to run a container as")


def host_ids(uid=None, gid=None, proc="/proc/self"):
    uid = os.getuid() if uid is None else uid
    gid = os.getgid() if gid is None else gid
    out = []
    for v, kind in ((uid, "uid"), (gid, "gid")):
        try:
            text = (Path(proc) / f"{kind}_map").read_text()
        except OSError:
            text = ""
        out.append(translate(v, text, kind))
    return out[0], out[1]
