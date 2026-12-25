#!/usr/bin/env python3
"""route_opts.py: the three pin-access options of a unit's own DETAILED_ROUTE_ARGS (config.mk), for the ECO routes.

The original route of a unit may have run detailed_route with `-via_in_pin_bottom_layer M2 -min_access_points 6` (S81-DSDV-LIVE t6,
config.mk line 188); the repair route (hold_eco_internal_route.tcl) calls pin_access / detailed_route without them and then fails
with DRT-1231 (no access point) on pins the original route could reach.  Only these three options are taken over (WHITELIST); the end
iteration, the report step, the output files and every other option stay as the repair route has them.

  route_opts.py CONFIG_MK     prints the option string ("-via_in_pin_bottom_layer M2 -min_access_points 6"), nothing when the config
                              has no such option or does not exist; exit 2 when the file exists but cannot be read or an option value
                              is not usable (never a guess).
No config or no such option: nothing printed, the route command is byte-identical to the one without this module.
"""
import re
import sys

WHITELIST = {"-via_in_pin_bottom_layer": r"M[0-9]+", "-via_in_pin_top_layer": r"M[0-9]+", "-min_access_points": r"[0-9]+"}
_ASSIGN = re.compile(r"^\s*(?:override\s+)?(?:export\s+)?DETAILED_ROUTE_ARGS\s*(\+=|:=|\?=|=)\s*(.*?)\s*$")


def detailed_route_args(config_text):
    """the final value of DETAILED_ROUTE_ARGS: '=' ':=' replace, '?=' only when still unset, '+=' appends; None when never assigned"""
    val = None
    for ln in config_text.splitlines():
        m = _ASSIGN.match(ln.split("#", 1)[0])
        if not m:
            continue
        op, rhs = m.groups()
        if op == "+=":
            val = ((val + " ") if val else "") + rhs
        elif op == "?=":
            val = rhs if val is None else val
        else:
            val = rhs
    return val


def route_options(config_text):
    """-> list of tokens ['-via_in_pin_bottom_layer', 'M2', '-min_access_points', '6'] in the order of the config; ValueError on an
    option of the whitelist without a usable value (Make variable, wrong shape)"""
    val = detailed_route_args(config_text)
    if not val:
        return []
    toks = val.split()
    out = []
    i = 0
    while i < len(toks):
        t = toks[i]
        if t in WHITELIST:
            if i + 1 >= len(toks) or not re.fullmatch(WHITELIST[t], toks[i + 1]):
                raise ValueError("DETAILED_ROUTE_ARGS: option %s has no usable value (%r)" % (t, toks[i + 1] if i + 1 < len(toks) else None))
            out += [t, toks[i + 1]]
            i += 2
        else:
            i += 1          # every other option (and its value) stays the repair route's own
    return out


def options_for_config(path):
    """config path -> option tokens; [] when the path does not exist; OSError/ValueError when the file is given but unusable"""
    from pathlib import Path
    p = Path(path)
    if not p.exists():
        return []
    return route_options(p.read_text(errors="strict"))


def main(argv):
    if len(argv) != 2:
        print("usage: route_opts.py CONFIG_MK", file=sys.stderr)
        return 2
    try:
        toks = options_for_config(argv[1])
    except (OSError, ValueError, UnicodeDecodeError) as e:
        print("route_opts: %s: %s" % (argv[1], e), file=sys.stderr)
        return 2
    if toks:
        print(" ".join(toks))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
