"""One-bit bus port names in a generated SDC (SIGN-S81 1224, PR4 class A).

OpenROAD names the port of a one-bit VECTOR `input [0:0] ck` "ck[0]"; a scalar `input ck` stays "ck".  The kit generators
wrote the bus name whole (`get_ports {ck}`), which matches no port of the database (sdc_lint written: "get_ports ck: matches
no port"; OpenSTA warns the same and drops the constraint).  `bit0_get_ports` rewrites exactly the bare tokens of a given
one-bit-vector set inside `get_ports` lists to `X[0]`; scalar ports, bit selects, wildcards and comments stay untouched, and an
empty set returns the text byte-identical.  The set itself comes from the kit RTL (gen_phys) or the plan pin table (legacy) and is
restricted by the callers to CLOCK ports: sdc_lint judges data buses by bus name (a per-bit `X[0]` input delay trips its per-bit
rules: '-min only', 'relaxes its bus-level -min'), and the database port lists carry bus-whole data names but `X[0]` clock names."""
import re

_BRACED = re.compile(r"(get_ports\s+)\{([^}]*)\}")
_BARE = re.compile(r"(get_ports\s+)([A-Za-z_][A-Za-z_0-9$]*)(?=[\s\]])")


def one_bit_vectors(pin_names):
    """plan / database pin names ('ck[0]', 'a[0]', 'a[1]', 'rst') -> {'ck'}: bases whose ONLY bit is [0]."""
    names = set(pin_names)
    bits = {}
    for n in names:
        m = re.fullmatch(r"(.+)\[(\d+)\]", n)
        if m:
            bits.setdefault(m.group(1), set()).add(int(m.group(2)))
    return frozenset(b for b, s in bits.items() if s == {0} and b not in names)


def bit0_get_ports(text, bit0):
    """text with every bare one-bit-vector token of a get_ports list rewritten to X[0]; identity when bit0 is empty."""
    if not bit0:
        return text
    bit0 = frozenset(bit0)

    def braced(m):
        return m.group(1) + "{" + " ".join(t + "[0]" if t in bit0 else t for t in m.group(2).split()) + "}"

    out = []
    for line in text.splitlines(keepends=True):
        if line.lstrip().startswith("#"):          # comments carry tags other tools parse (OT_FWD_RING_INPUTS ..): never touched
            out.append(line)
            continue
        line = _BRACED.sub(braced, line)
        # an unbraced X[0] would be a Tcl command substitution: the rewritten bare token is always braced
        line = _BARE.sub(lambda m: m.group(1) + ("{" + m.group(2) + "[0]}" if m.group(2) in bit0 else m.group(2)), line)
        out.append(line)
    return "".join(out)
