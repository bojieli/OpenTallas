#!/usr/bin/env python3
"""kv_pvalign_tables.py BIND_DIR OUT.json   (KV-PVALIGN 12-06) -- the V / header table of rows_kv_pvalign.py, derived from a bind.

The pv pair receiver (ot_qwen_tp8_pv_wide_pair) needs, for every bank slice (pair k, column c, bank b) and every 128-b half of its
pv2 input, the V word to arrive exactly when the bank's command takes it:
    skew = (bound depth of the bank command + the vport header depth at the pair control) - (bound depth of the V half)
with every declared input pipe (bind_core_input_pipe.json) counted.  skew > 0: the V half needs `skew` more register stages
(a relay_depth sink row); skew < 0: the V half is LATE, which a pad cannot fix: the header of that vport is lengthened by
H = max(-skew) (relay_depth sink rows on the pair control header pins, which the vport boot word DQ absorbs) and every half of that
vport gets +H.  The 4 late halves of vport_WN_3 (6 late in the live binds) give H = 5.  Inputs only bind_sinks.json and
bind_core_input_pipe.json; the output records their sha256.  Not a physical or functional proof: the receiver benches are.
half_skews() is also the lane model of kv_pv_receiver_regen.py (elastic front sizing).
"""
import collections, hashlib, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_files as BF  # noqa: E402  (plain, .zst or .gz)

SINK = re.compile(r"^(.*)\.(\w+)\[(\d+)\]$")
NATIVE = re.compile(r"^(native_composite_pv_[NS]_\d+e?_pvg\d+_p\d+)\.(s[01])__(\w+)$")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _strip(x):
    return re.sub(r"\[\d+\]$", "", x)


def depths(sinks, pipes):
    """-> (slice map (native leaf, sK) -> (pair, column, bank), command depth per slice, header depth per (pair, vport))
    every depth = bound stages + declared input pipe of that sink bit"""
    def depth(key, d):
        return d[2] + pipes.get(key, pipes.get(_strip(key), 0))
    slc = {}
    for key, d in sinks.items():
        m = SINK.match(key)
        if not m or d[0] != "pin":
            continue
        j = re.match(r"^pvw_(\d)__u_s(\d+)_j$", m[1])
        if j and m[2].startswith("ts") and m[2][2:].isdigit():
            src, port = _strip(d[1]).rsplit(".", 1)
            s = NATIVE.match(src + "." + port)
            if s and s[3] == "ts":
                slc[(s[1], s[2])] = (int(j[1]), int(j[2]), 2 * int(m[2][2:]) + int(m[3]) // 512)
    cmd, hdr = {}, {}
    for key, d in sinks.items():
        m = SINK.match(key)
        if not m or d[0] != "pin":
            continue
        n = NATIVE.match(m[1] + "." + m[2])
        if n and n[3] == "bc":
            cmd.setdefault(slc[(n[1], n[2])], set()).add(depth(key, d))
        c = re.match(r"^pvw_(\d)__u_ctl$", m[1])
        if c and m[2] in ("in_t", "in_valid", "in_epoch"):
            hdr.setdefault((int(c[1]), _strip(d[1]).split(".")[0]), set()).add(depth(key, d))
    for name, tab in (("command", cmd), ("header", hdr)):
        bad = {k: v for k, v in tab.items() if len(v) != 1}
        if bad:
            raise SystemExit(f"{name} depths not uniform per slice / vport: {list(bad.items())[:3]}")
    return slc, {k: next(iter(v)) for k, v in cmd.items()}, {k: next(iter(v)) for k, v in hdr.items()}, depth


def half_skews(sinks, pipes):
    """-> [{sink, port, lo, skew, vport, pair, col, bank, src_pipe}] per 128-b pv2 half; skew = command + header - V depth
    (declared pipes counted); sinks: {"<leaf>.<port>[i]": ["pin", "<src leaf>.<port>[j]", stages, glue]|...}"""
    slc, cmd, hdr, depth = depths(sinks, pipes)
    out = []
    for key, d in sorted(sinks.items()):
        m = SINK.match(key)
        if not m or d[0] != "pin" or int(m[3]) % 128:
            continue
        n = NATIVE.match(m[1] + "." + m[2])
        if not (n and n[3] == "pv2"):
            continue
        k, c, b = slc[(n[1], n[2])]
        v = _strip(d[1]).split(".")[0]
        out.append(dict(sink=n[1], port=f"{n[2]}__pv2", lo=int(m[3]), skew=cmd[(k, c, b)] + hdr[(k, v)] - depth(key, d), vport=v,
                        pair=k, col=c, bank=b, src_pipe=pipes.get(key, pipes.get(f"{m[1]}.{m[2]}", 0))))
    return out


def derive(sinks, pipes):
    halves = half_skews(sinks, pipes)
    need = collections.defaultdict(int)                  # (pair, vport) -> header lengthening
    for h in halves:
        if h["skew"] < 0:
            need[(h["pair"], h["vport"])] = max(need[(h["pair"], h["vport"])], -h["skew"])
    rows = []
    for h in halves:
        add = h["skew"] + need.get((h["pair"], h["vport"]), 0)
        if add or h["src_pipe"]:
            rows.append(dict(sink=h["sink"], port=h["port"], lo=h["lo"], add=add, vport=h["vport"], src_pipe=h["src_pipe"]))
    hdr_rows = []
    for (k, v), D in sorted(need.items()):
        ports = collections.defaultdict(list)
        for key, d in sinks.items():
            m = SINK.match(key)
            if d[0] == "pin" and m and m[1] == f"pvw_{k}__u_ctl" and m[2] in ("in_t", "in_valid", "in_epoch") and _strip(d[1]).split(".")[0] == v:
                ports[m[2]].append(int(m[3]))
        hdr_rows.append(dict(pair=k, vport=v, D=D, inst=f"pv{'N' if k else 'S'}__u_ctl",
                             ports={p: [min(x), max(x), len(x)] for p, x in ports.items()}))
        for p, x in ports.items():
            assert max(x) - min(x) + 1 == len(x), (v, p)
    return dict(schema="opentallas.kv_pvalign.tables.v1", v_rows=rows, hdr=hdr_rows)


def main(argv):
    b = Path(argv[1])
    sinks = BF.load(b / "bind_sinks.json")
    pf = b / "bind_core_input_pipe.json"
    pipes = json.loads(pf.read_text()) if pf.is_file() else {}
    halves = half_skews(sinks, pipes)
    print(f"kv_pvalign_tables: {len({(h['sink'], h['port']) for h in halves})} banks, {len(halves)} V half words")
    if not halves:
        raise SystemExit(f"{b}: no PV bank with a V word in bind_sinks.json (banks 0, words 0): no table written")
    t = derive(sinks, pipes)
    t["bind"] = dict(dir=str(b), bind_sinks_sha256=BF.sha256(b / "bind_sinks.json"), core_input_pipe_sha256=sha(pf) if pf.is_file() else None)
    Path(argv[2]).write_text(json.dumps(t, indent=0) + "\n")
    print(f"kv_pvalign_tables: {len(t['v_rows'])} V rows, header rows {[(h['vport'], h['D']) for h in t['hdr']]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
