"""drc_truth_def: the wire RECT patches of a routed database, read from the DEF the database writes.

The Python wire iterator (dbWirePathItr) does not return RECT patches and dbWireDecoder.getRect cannot be called from Python, so the
geometry dump reads `RECT ( dx1 dy1 dx2 dy2 )` rows of the DEF NETS section instead (offsets from the last point of the path).
Pure text functions: no OpenROAD needed to test them."""
import re

TOKEN = re.compile(r"\(|\)|[^\s()]+")


def parse_net(text):
    """one net's DEF text (from '- name' up to ';') -> [(layer, [x0, y0, x1, y1])] of its RECT patches"""
    t = TOKEN.findall(text)
    out, layer, x, y, i = [], None, 0, 0, 0
    while i < len(t):
        w = t[i]
        if w in ("ROUTED", "NEW", "FIXED", "COVER", "NOSHIELD"):
            i += 1
            if i < len(t) and t[i] == "MASK":
                i += 2
            layer = t[i] if i < len(t) else None
        elif w == "(" and layer:
            j = t.index(")", i)
            v = t[i + 1:j]
            if len(v) >= 2:
                if v[0] != "*":
                    x = int(v[0])
                if v[1] != "*":
                    y = int(v[1])
            i = j
        elif w == "RECT" and layer and i + 1 < len(t) and t[i + 1] == "(":
            j = t.index(")", i)
            a = [int(v) for v in t[i + 2:j]]
            if len(a) == 4:
                out.append((layer, [x + a[0], y + a[1], x + a[2], y + a[3]]))
            i = j
        i += 1
    return out


def parse_def_rects(lines, want):
    """stream of DEF lines -> [(layer, box, net)] of the patches `want(layer, box)` accepts (NETS section only)"""
    out, in_nets, buf, name = [], False, [], None
    for line in lines:
        s = line.strip()
        if not in_nets:
            in_nets = s.startswith("NETS ")
            continue
        if s.startswith("END NETS"):
            break
        if buf or s.startswith("- "):
            if not buf:
                name = s[2:].split()[0]
            buf.append(s)
            if s.endswith(";"):
                if "RECT" in " ".join(buf):
                    for layer, box in parse_net(" ".join(buf)):
                        if want(layer, box):
                            out.append((layer, box, name))
                buf = []
    return out
