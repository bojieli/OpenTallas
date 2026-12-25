"""Built-in host defaults name every live host (intel3 and epyc14 were missing from several) and no terminated one."""
import os, re
TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIVE = {"intel2", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3"}
SITES = (("fleet/ot_cas.py", r'"OT_CAS_PEERS", "([^"]+)"'), ("auto_owner/stall_watch.py", r"'OT_LIVE_HOSTS', '([^']+)'"),
         ("fleet/ot-gate-once", r'^DEFAULT_HOSTS = "([^"]+)"'))


def test_host_defaults():
    for rel, rx in SITES:
        hosts = re.search(rx, open(os.path.join(TOOLS, rel)).read(), re.M).group(1).split()
        assert set(hosts) == LIVE, (rel, sorted(set(hosts) ^ LIVE))
