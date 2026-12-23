# tapremap.py IN OUT TYPE BASE [--anchor-y=low|high] : after outline growth the R4 tap grid is regenerated
# (row-major, nx x ny). Remap every tap index reference in the type's clock block.
# x: columns scale proportionally (unchanged behaviour). y: rows follow their distance to the anchored y edge
# (extend mode: old rows keep that distance); rows beyond the old ones are new and get no mapped tap.
import json, sys, re, math, os

RT = "/srv/opentallas-scratch2/claude/rt/74a47b46d653"
SKIP = {"note", "module", "base_type", "type", "inst", "name_note"}
PAT = re.compile(r"^(clk_t|rst_n_t)(\d+)$")


def is_explicit(ck):
    """Pure explicit-table types (taps.py explicit_tap_sites): the table keeps its own order through growth, so renumbering breaks the
    validator. tap_mode "grid+explicit" (grid plus a table of explicit extras, e.g. svc_pvso_entry__t1) is grid mode and is remapped."""
    return ck.get("tap_mode") == "explicit" or ck.get("child_root_taps") is not None


def grid(W, H, pitch):
    return max(1, math.ceil(W / pitch - 1e-9)), max(1, math.ceil(H / pitch - 1e-9))


def row_map(ny0, ny1, H0, H1, anchor_y="low"):
    """old row j -> new row; identity when ny0==ny1. Monotone, injective, nearest to the same distance from the anchored edge."""
    if ny0 == ny1:
        return list(range(ny0))
    assert ny1 > ny0, "shrinking tap rows is not supported (%d -> %d)" % (ny0, ny1)
    assert anchor_y in ("low", "high"), anchor_y
    out = [0] * ny0
    prev = -1
    for r in range(ny0):                     # r = row counted from the anchored edge
        d = (r + 0.5) * H0 / ny0             # distance of the old row centre to the anchored edge
        r1 = max(prev + 1, min(ny1 - (ny0 - r), int(round(d / (H1 / ny1) - 0.5))))
        prev = r1
        out[r if anchor_y == "low" else ny0 - 1 - r] = r1 if anchor_y == "low" else ny1 - 1 - r1
    return out


def build_idx(nx0, ny0, nx1, ny1, H0, H1, nadd, anchor_y="low"):
    assert nx1 >= nx0, "shrinking tap columns is not supported (%d -> %d)" % (nx0, nx1)
    rows = row_map(ny0, ny1, H0, H1, anchor_y)
    g0, g1 = nx0 * ny0, nx1 * ny1
    idx = {}
    for j in range(ny0):
        prev = -1
        for i in range(nx0):
            c = 0 if i == 0 else ((i + 0.5) / nx0) * nx1 - 0.5
            i1 = max(prev + 1, min(nx1 - (nx0 - i), int(round(c))))
            prev = i1
            idx[j * nx0 + i] = rows[j] * nx1 + i1
    for m in range(nadd + 20):
        idx[g0 + m] = g1 + m
    return idx


def remap(node, idx, cnt):
    def mp(k):
        cnt[0] += 1
        return idx.get(k, k)

    def conv(s):
        if s == "clk":
            k = mp(0)
            return "clk" if k == 0 else f"clk_t{k}"
        m = PAT.match(s)
        if m:
            k = mp(int(m.group(2)))
            if m.group(1) == "clk_t" and k == 0:
                return "clk"
            return m.group(1) + str(k)
        return s

    def walk(o, key, path):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == "tap" and isinstance(v, int) and not isinstance(v, bool) and "landing_contract" in path:
                    o[k] = mp(v)
                    continue
                o[k] = walk(v, k, path + "/" + k)
            return o
        if isinstance(o, list):
            return [walk(v, key, path) for v in o]
        if isinstance(o, str) and key not in SKIP:
            return conv(o)
        return o
    return walk(node, "clock", "/clock")


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    opts = dict(a[2:].split("=", 1) for a in argv if a.startswith("--") and "=" in a)
    inp, out, tn, base = args[:4]
    anchor_y = opts.get("anchor-y", "low")
    raw = json.load(open(inp))
    t = raw["partition_types"][tn]
    ck = t["clock"]
    B = json.load(open(base))["partition_types"][tn]
    W0, H0 = B["outline_um"]
    W1, H1 = t["outline_um"]
    if is_explicit(ck) or is_explicit(B.get("clock", {})):
        sys.exit(f"tapremap: {tn} is an explicit-table type (tap_mode explicit / child_root_taps); "
                 "its table keeps its order through growth and must not be renumbered. Nothing written.")
    pitch = float(ck.get("tap_pitch_um", 400.0))
    nx0, ny0 = grid(W0, H0, pitch)
    nx1, ny1 = grid(W1, H1, pitch)
    nadd = len(B["clock"].get("added_taps", []) or [])
    idx = build_idx(nx0, ny0, nx1, ny1, H0, H1, nadd, anchor_y)
    cnt = [0]
    t["clock"] = remap(ck, idx, cnt)
    new_rows = sorted(set(range(nx1 * ny1)) - set(idx[k] for k in range(nx0 * ny0)))
    print(tn, "grid", nx0, "x", ny0, "->", nx1, "x", ny1, "mapped refs", cnt[0], "new grid cells (no tap)", len(new_rows))
    json.dump(raw, open(out, "w"), sort_keys=True, indent=1)


if __name__ == "__main__":
    main(sys.argv[1:])
