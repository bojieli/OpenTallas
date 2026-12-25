"""clock.core_input_lockup on the RTL text a bind really wrote (su_l0, 12-25: a requested lockup vanished with rc 0).

bind.py puts the lockup latch on the inputs of the as-built LEAVES.  A hard core that is an explicit post-bind group
(bound_groups.py: qfd_qc_su_lane_w_l<n> = five leaves, cut out of the finished partition text) is no as-built leaf: a row
{"qfd_qc_su_lane_w_l0": ["c_i"]} matched nothing, no latch was written and nothing said so.

  emit_group()   ot_dp_lk #(.W(n)) u_lk_nk_<inst>_c_i between the frame nets and the group's c_i pin: same cell, names and
                 clock as on a leaf input, 0 cycles.  latch_except (port or bits) and no_latch are honoured; pipe registers
                 and HB4 pads are not available on a group input and are refused, never dropped.
  audit()        reads the finished type files: every bit of every listed port of every listed module must come out of the
                 cells the plan asks for (pipe register, latch, or the declared exception); a missing one is a bind error.
"""
import re

import qc_su_lane_cut as C

GROUP_PORT = "c_i"
_HEAD = re.compile(r"^    (?P<module>[A-Za-z_]\w*)(?: #\((?P<params>.*)\))? (?P<inst>[A-Za-z_]\w*) \(", re.M)
_DECL = re.compile(r"^\s*(?:\(\*.*?\*\)\s*)*(?:(?:input|output)\s+)?wire\s+(?:\[(\d+):0\]\s*)?([A-Za-z_][^;\[\]()]*)", re.M)
_ASSIGN = re.compile(r"^\s*assign (\w+) = (.+?);", re.M)


class LockupError(ValueError):
    pass


def _balanced(text, start):
    """index just after the ')' that closes the '(' at text[start]"""
    depth = 0
    for m in re.compile(r"[()]").finditer(text, start):
        depth += 1 if m[0] == "(" else -1
        if depth == 0:
            return m.end()
    raise LockupError("unbalanced instance text")


def _ports(body):
    """{port: expression} of the named connections in `body` (the text between the instance's parentheses)"""
    out, at = {}, 0
    while True:
        m = re.compile(r"\.(\w+)\(").search(body, at)
        if not m:
            return out
        at = _balanced(body, m.end() - 1)
        if m[1] in out:
            raise LockupError(f"port {m[1]} connected twice")
        out[m[1]] = body[m.end():at - 1]


def instances(text):
    """[(module, params, inst, {port: expr})] in the layout bind.py writes (4 blanks, named connections)"""
    text = re.sub(r"//[^\n]*", "", text)
    return [(m["module"], m["params"] or "", m["inst"], _ports(text[m.end():_balanced(text, m.end() - 1) - 1]))
            for m in _HEAD.finditer(text)]


def _nets(text):
    """-> ({net: width}, {nets declared with a range}); forms: attributes, `wire a, b;`, `wire a = x;`, ports"""
    w, vec = {"clk": 1, "rst_n": 1}, set()
    for hi, names in _DECL.findall(re.sub(r"//[^\n]*", "", text)):
        for n in re.findall(r"[A-Za-z_]\w*", names.split("=")[0]):
            w[n] = int(hi) + 1 if hi else 1
            if hi:
                vec.add(n)
    return w, vec


def emit_group(plan, tn, hc, frame):
    """-> (frame text, record or None).  Nothing requested for this group in this type: the text is returned unchanged."""
    import bind as B
    module, inst = hc["module"], hc["inst"]
    asked = B.core_input_lockup(plan, tn, module)
    if not asked:
        return frame, None
    where = f"core_input_lockup {tn}/{inst} ({module})"
    other = sorted(set(asked) - {GROUP_PORT})
    if other:
        raise LockupError(f"{where}: port(s) {other} cannot carry a lockup on a grouped core (only {GROUP_PORT})")
    if B.core_input_pipe(plan, tn, module, GROUP_PORT):
        raise LockupError(f"{where}: a pipe register on a grouped core input is not supported; list {GROUP_PORT} in pipe_except")
    if any(int(n or 0) for n in B.core_input_hold_pads(plan, tn, module).values()):
        raise LockupError(f"{where}: latch_except_hb4 pads on a grouped core input are not supported")
    hook = re.compile(r"^    %s %s \((?P<body>[^\n]*)\);" % (re.escape(module), re.escape(inst)), re.M)
    hits = list(hook.finditer(frame))
    if len(hits) != 1:
        raise LockupError(f"{where}: {len(hits)} group instances in the frame, expected 1")
    ports = _ports(hits[0]["body"])
    if GROUP_PORT not in ports or ports.get("clk") != "clk":
        raise LockupError(f"{where}: the group has no {GROUP_PORT} / clk pin")
    widths, vectors = _nets(frame)
    bits = C._expr_bits(ports[GROUP_PORT], widths)
    if any(n == "constant" for n, _ in bits):
        raise LockupError(f"{where}: {GROUP_PORT} has a constant bit")
    n = len(bits)
    skip = B.core_input_latch_except_bits(plan, tn, module, GROUP_PORT)
    if skip and max(skip) >= n:
        raise LockupError(f"{where}: latch_except bit {max(skip)} is outside {GROUP_PORT}[{n - 1}:0]")
    if not B.core_input_latch(plan, tn, module, GROUP_PORT):
        skip = set(range(n))             # no_latch / port-wide latch_except: declared, no latch
    keep = [i for i in range(n) if i not in skip]
    record = dict(inst=inst, module=module, port=GROUP_PORT, width=n, latched=len(keep), excepted=len(skip))
    if not keep:
        return frame, record
    lk = f"lk_{inst}_{GROUP_PORT}"
    if re.search(r"\b%s\b" % lk, frame):
        raise LockupError(f"{where}: net name {lk} is taken")
    sel = [f"{a}[{b}]" if widths[a] > 1 or a in vectors else a for a, b in bits]
    new = list(sel)
    for j, i in enumerate(keep):
        new[i] = f"{lk}[{j}]"
    join = lambda e: "{" + ", ".join(reversed(e)) + "}"   # noqa: E731  LSB-first list -> Verilog concatenation
    old = f".{GROUP_PORT}({ports[GROUP_PORT]})"
    line = hits[0][0].replace(old, f".{GROUP_PORT}({join(new)})")
    text = (f"    wire [{len(keep) - 1}:0] {lk};\n"
            f"    ot_dp_lk #(.W({len(keep)})) u_lk_nk_{inst}_{GROUP_PORT} (.clk(clk), .d({join([sel[i] for i in keep])}), "
            f".q({lk}));  // core_input_lockup (grouped hard core)\n" + line)
    return frame[:hits[0].start()] + text + frame[hits[0].end():], record


def _drivers(insts, widths, text):
    """{net bit: (module, params, inst, source net bit)} of the one-in one-out cells a lockup chain is made of"""
    pins = {"ot_dp_lk": ("d", "q"), "ot_dp_hd": ("a", "y"), "ot_dp_dly": ("d", "q"), "ot_dp_dly_keep": ("d", "q")}
    out = {}
    for module, params, inst, ports in insts:
        if module not in pins:
            continue
        i, o = pins[module]
        try:
            d, q = C._expr_bits(ports[i], widths), C._expr_bits(ports[o], widths)
        except (KeyError, ValueError):
            continue                     # a net form this reader does not know: its loads then have no proven driver
        if len(d) == len(q):
            for a, b in zip(d, q):
                out[b] = (module, params, inst, a)
    for name, expr in _ASSIGN.findall(text):
        try:
            d = C._expr_bits(expr, widths)
        except ValueError:
            continue
        if widths.get(name) == len(d):
            for i, a in enumerate(d):
                out.setdefault((name, i), ("assign", "", name, a))
    return out


def _bit_fault(bit, drv, want_latch, npad, npipe):
    """'' when net `bit` (a core pin) comes out of the requested cells, else what is missing"""
    def step(bit):
        x = drv.get(bit)
        while x and (x[0] == "assign" or (x[0] != "ot_dp_lk" and x[2].startswith(("u_pc_lp_", "lp_")))):
            bit = x[3]                   # core_link_pipe registers sit between the latch and the pin
            x = drv.get(bit)
        return x, bit
    x, bit = step(bit)
    if want_latch:
        if not x or x[0] != "ot_dp_lk" or not x[2].startswith("u_lk_nk_"):
            return "no lockup latch"
        x, bit = step(x[3])
    else:
        if x and x[0] == "ot_dp_lk" and x[2].startswith("u_lk_nk_"):
            return "a latch on a bit declared without one"
        if npad:
            if not x or x[0] != "ot_dp_hd" or not re.search(r"\.N\(%d\)" % npad, x[1]):
                return f"no {npad} x HB4 hold pad"
            x, bit = step(x[3])
    if npipe and (not x or not x[2].startswith("u_pc_nk_") or not re.search(r"\.D\(%d\)" % npipe, x[1])):
        return f"no {npipe}-stage pipe register"
    return ""


def audit_type(plan, tn, text, hard_cores=()):
    """[error] of one finished type file"""
    import bind as B
    cfg = ((plan or {}).get("clock") or {}).get("core_input_lockup") or {}
    asked = {m: B.core_input_lockup(plan, tn, m) for m in cfg.get("modules") or {}}
    asked = {m: p for m, p in asked.items() if p}
    if not asked:
        return []
    insts = instances(text)
    found = [x for x in insts if x[0] in asked]
    planned = [h for h in hard_cores or [] if h.get("module") in asked]
    errors = []
    if len(found) < len(planned):
        errors.append(f"LOCKUP_NOT_EMITTED {tn}: the plan asks for core_input_lockup on {len(planned)} hard core(s) "
                      f"({', '.join(sorted({h['module'] for h in planned}))}), the bound RTL holds {len(found)} instance(s) of a "
                      f"listed module ({', '.join(sorted(asked))}): key the row on the module the RTL instantiates")
    if not found:
        return errors
    widths, _vec = _nets(text)
    drv = _drivers(insts, widths, re.sub(r"//[^\n]*", "", text))
    for module, _p, inst, ports in found:
        for port in asked[module]:
            if port not in ports:
                errors.append(f"LOCKUP_NOT_EMITTED {tn}: {inst} ({module}) has no connected input {port}")
                continue
            try:
                bits = C._expr_bits(ports[port], widths)
            except ValueError as exc:
                errors.append(f"LOCKUP_NOT_EMITTED {tn}: {inst}.{port}: cannot read the connection ({exc})")
                continue
            whole = B.core_input_latch(plan, tn, module, port)
            skip = B.core_input_latch_except_bits(plan, tn, module, port) if whole else set(range(len(bits)))
            npipe = B.core_input_pipe(plan, tn, module, port) or 0
            bad = {}
            for i, bit in enumerate(bits):
                why = _bit_fault(bit, drv, i not in skip, B.core_input_latch_except_hb4(plan, tn, module, port, i), npipe)
                if why:
                    bad.setdefault(why, []).append(i)
            for why, idx in sorted(bad.items()):
                errors.append(f"LOCKUP_NOT_EMITTED {tn}: {inst}.{port}: {len(idx)} of {len(bits)} bits: {why} "
                              f"(first bit {idx[0]}, plan clock.core_input_lockup.modules.{module})")
    return errors


def audit(plan, tn, path, hard_cores=()):
    """audit_type on the finished file; an absent plan key reads nothing"""
    if not ((plan or {}).get("clock") or {}).get("core_input_lockup"):
        return []
    try:
        with open(path) as f:
            return audit_type(plan, tn, f.read(), hard_cores)
    except (OSError, LockupError) as exc:
        return [f"LOCKUP_NOT_EMITTED {tn}: the bound RTL cannot be checked: {exc}"]


def unmatched(plan, seen, full):
    """A module row that no hard core of the plan and no bound leaf answers to (a typing error, a renamed core) is an error.
    A plan name whose cores are bound under another module name stays legal (qfd_tile_nk_a0c is bound as
    qfd_tile_nk_rp2_romleaf_rr): audit_type compares their number.  A scoped bind sees only some leaves: nothing is judged."""
    cfg = ((plan or {}).get("clock") or {}).get("core_input_lockup") or {}
    if not cfg or not full:
        return []
    known = set(seen) | {h.get("module") for t in (plan.get("partition_types") or {}).values() for h in t.get("hard_cores") or []}
    return [f"LOCKUP_NO_MATCH {m}: clock.core_input_lockup.modules names no hard core of the plan and no bound leaf module"
            for m in sorted(cfg.get("modules") or {}) if m not in known]
