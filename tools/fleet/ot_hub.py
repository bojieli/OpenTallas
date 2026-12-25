#!/usr/bin/env python3
"""ot_hub: the ONE place that says which machine is the coordination hub and which machines are build hosts.
COORD-MOVE 12-06 (OWNER: "move the coordination to localhost."): until now "the hub" and "the build host intel2" were the same machine and
tools spelled that as the literal "intel2" (or "localhost") meaning "this machine".  After the move the hub is a machine that takes no heavy
job, and intel2 is an ordinary build host reached over ssh.

  name()         the hub's name: $OT_HUB_NAME, else the first word of ~/.config/ot-hub/name, else "intel2" (the old hub: no change there).
  build_hosts()  every build host by ssh alias, intel2 included: $OT_BUILD_HOSTS, else ~/.config/ot-hub/build_hosts, else DEFAULT_BUILD_HOSTS.
  is_local(h)    h is the machine this process runs on: "localhost" or the hub name (a tool that is not hub-side passes its own name).
  is_build_host()  the hub itself takes heavy jobs (true only while the hub is one of build_hosts()).
  client_hosts() machines that run ot-run clients: the build hosts plus the hub when it is not one of them.
  argv(h, cmd)   the command line that runs shell text cmd on h (bash -c here, ssh there).
A test run never reads the machine's files (PYTEST_CURRENT_TEST).  Stdlib only."""
import os

DEFAULT_HUB = "intel2"
DEFAULT_BUILD_HOSTS = ["intel2", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3"]
CONF_DIR = "~/.config/ot-hub"
SSH = ["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", "-o", "ControlPath=none"]


def _conf(name):
    if "PYTEST_CURRENT_TEST" in os.environ:
        return ""
    try:
        with open(os.path.expanduser(os.path.join(CONF_DIR, name))) as f:
            return " ".join(ln.split("#", 1)[0] for ln in f.read().splitlines()).strip()
    except OSError:
        return ""


def name():
    v = (os.environ.get("OT_HUB_NAME") or "").strip() or _conf("name")
    return v.split()[0] if v else DEFAULT_HUB


def build_hosts():
    v = (os.environ.get("OT_BUILD_HOSTS") or "").strip() or _conf("build_hosts")
    hs = [h for h in v.replace(",", " ").split() if h] if v else list(DEFAULT_BUILD_HOSTS)
    return list(dict.fromkeys(hs))


def is_local(host, me=None):
    return host in ("localhost", me or name())


def is_build_host():
    return name() in build_hosts()


def client_hosts():
    hs = build_hosts()
    return hs if name() in hs else hs + [name()]


def argv(host, cmd, me=None, ssh=None):
    return ["bash", "-c", cmd] if is_local(host, me) else list(ssh or SSH) + [host, cmd]


if __name__ == "__main__":
    print("hub %s (%s)  build hosts %s" % (name(), "build host" if is_build_host() else "coordination only", " ".join(build_hosts())))
