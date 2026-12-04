#!/usr/bin/env python3
"""route_rule: constants of the route binding (SIGNOFF-INTEG A 12-03), shared by route_bind.py and its callers.  Pure python.

The binding is a re-measurement, not a gate (OWNER 12-03: signed off = timing pass, DRC 0, detailed route exported to the web
explorer; a missing or diagnostic-only source never blocks).  A database edited after route gets its DRC measured again; what
cannot be measured leaves the verdict as the router's record gives it, and the sign-off record says so."""
import hashlib
import re

SCHEMA = "opentallas.route_binding.v1"
VERIFIED = ("BOUND-IDENTICAL", "BOUND-GEOMETRY", "BOUND-RECEIPT", "RECHECKED")
FLOW = "FLOW-UNEDITED"                     # the cheap pre-test found the flow's own output: not digested, the router count stands
ITER0 = "RECHECKED-ROUTER-ITER0"           # measured by a router iteration 0 (no router checkpoint to compare with); no receipt;
                                           # REPORT ONLY: it never changes the verdict
WARN = "edited after route, DRC not re-measured"
# POST_DETAIL_ROUTE hooks that only read the database (sha256 of the file).  Every other post-route hook counts as editing: ORFS
# writes 5_2_route.odb after the hooks, while the DRC count in 5_2_route.json was taken before them.
AUDIT_HOOKS = {
    "f08607e60d53c8a58954ba050c437e3331a2b1ab3eb708090cbb3219a55f2c72": "physical/s81_bf_root_phase/check_placement.tcl",
    "a67683bc22d7ea930e1281efc32124ee7b9fa9af980abdbcf662fcdafd4b9d33": "tools/die_plan/core_clock_overpass_audit.tcl",
    "4303011a36908eeec918f96b399a9fe9145563e3b1e71c79673a6099f6e09a7b": "tools/ref_tile/signal_layer_audit.tcl",
    "e46a99392a927e8b086fbd158a7cc92f24e4256c74129c5506dd2e9ba13d65ed": "physical/qwen_corridor_gate/write_def.tcl",
}
PREHOOK = "5_2_route.prehook.odb"
PREHOOK_LINE = re.compile(r"^OT_PREHOOK_ODB sha1 ([0-9a-f]{40}) 5_2_route\.prehook\.odb\s*$", re.M)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()
