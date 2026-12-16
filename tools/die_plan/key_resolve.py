#!/usr/bin/env python3
"""KEY-RESOLVE (OWNER 11-29, BLK-S81-NOROUTE): every placement key of a generated kit must resolve to a real instance of the
kit's ELABORATED netlist, checked per type at kit generation, on every die.

Why: a plan key (seat, tap, station, region) that names an instance a later RTL / kit event renamed or removed does nothing at
place.  seat_match judges the SOURCE TEXT and cannot say "absent" for a key into a child module (UNKNOWN fails the kit:
S81 col_h10_r1 u_u_y_xb_5_0.u, KV kv3_hg u_q0.u_rst_pin_relay_rst_n[0].g_r.r[0..2]).  This check walks the yosys elaboration of the
kit (parameters, generate branches and ifdefs resolved), so an answer is exact.

Names are matched the way the place hook matches them (kit_istations rs_place_all): as written, with the top wrapper instance
left off, '/' = '.', generate scopes and the image-flat u_lfN_ prefix ignored (rs_norm), an instance key seating its registers.

Verdict per key:
  OK        names a register / net / instance / scope of the elaborated design
  RENAMED   not there as written, but exactly one name differs only by a rename rule (bracket form i vs _i, kit relay-depth
            _k<n>_): the key is rewritten
  ABSENT    no such name and no unique rename (or inside a hard macro of the kit, which has nothing to place): the seat is DROPPED
            from the kit's istations.tcl, and reported
  UNJUDGED  the path enters a black box that is not a hard macro of the kit, or no elaboration: left as it was
Seats are rewritten.  Taps, station patterns and region patterns are REPORT-ONLY (loud lines): this tool never removes a clock
tap, a station or a region.

  key_resolve.py --kit KIT_DIR [--json ELAB.json] [--apply]      report (and rewrite istations*.tcl with --apply)
Writes KIT/key_resolve.json.
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ELAB_NAMES = ("gen_lint_hier.json", "kit_assembly_elaborated.json")
RECEIPT = "key_resolve.json"


def norm(name):
    """kit_istations rs_norm plus unnamed generate blocks"""
    n = name.replace("/", ".")
    n = re.sub(r"^(u_u_)lf[0-9]+_u_", r"\1", n)
    return re.sub(r"\.(?:g_[A-Za-z0-9_]*|genblk[0-9]+)(?:\[[0-9]+\])?(?=\.)", "", n)


def loose(name):
    """rename rules: index spelling [i] / _i_ and the kit relay-depth stage name _k<k>_<s>"""
    n = re.sub(r"\[([0-9]+)\]", r"_\1", norm(name))
    return re.sub(r"_k([0-9]+)_([0-9]+)(?=\.|$)", r"_\1_\2", n)


def strip_wrappers(wrappers, names):
    """names plus every name with a leading wrapper instance taken off, wrappers in order.

    Same result as, for each wrapper w in order, adding s[len(w)+1:] for every s
    that starts with "w." at that time. A flat top has tens of thousands of top
    instances (kv3_pv_v2ne: 58283 x 339644 names), so that loop took about
    100 min at gen_lint. Here each name is indexed under every dot-bounded
    prefix of it that is a wrapper still to run (a wrapper name may itself hold
    a dot, as in a partly flattened design), so the cost is linear in the total
    length of the names.
    """
    out = set(names)
    todo = set(wrappers)
    by_wrapper = {}

    def index(s):
        i = s.find(".")
        while i >= 0:
            if s[:i] in todo:
                by_wrapper.setdefault(s[:i], []).append(s)
            i = s.find(".", i + 1)

    for s in out:
        index(s)
    for w in wrappers:
        if w not in todo:
            continue
        todo.discard(w)                   # a name gained later that starts with "w." is not stripped again
        for s in by_wrapper.pop(w, ()):
            t = s[len(w) + 1:]
            if t in out:                  # already indexed when it was first added
                continue
            out.add(t)
            index(t)
    return out


class Design:
    """the elaborated design as yosys write_json writes it, hierarchical or flattened"""

    def __init__(self, data, macros=()):
        self.macros = set(macros)          # modules the kit places as hard macros (a LEF view): their inside is not in this netlist
        self.mods = data.get("modules") or {}
        tops = [m for m, v in self.mods.items() if int(str((v.get("attributes") or {}).get("top", "0")), 2)]
        self.top = tops[0] if tops else max(self.mods, key=lambda m: len(self.mods[m].get("cells") or {}), default=None)
        self._names = None

    def blackbox(self, mod):
        m = self.mods.get(mod)
        if m is None:
            return True
        a = m.get("attributes") or {}
        return any(int(str(a.get(k, "0")), 2) for k in ("blackbox", "whitebox"))

    def names(self):
        """(exact, normalised, loose {form: set of names}, black-box instance paths) of the whole design, flattened"""
        if self._names:
            return self._names
        exact, boxes, hard = set(), set(), set()

        def add(p):
            exact.add(p)
            parts = p.split(".")
            for i in range(1, len(parts)):          # generate scopes and flattened-instance prefixes are names too
                exact.add(".".join(parts[:i]))

        def walk(mod, prefix, depth):
            m = self.mods[mod]
            for sect in ("netnames", "memories"):
                for n, v in (m.get(sect) or {}).items():
                    if n.startswith("$"):
                        continue
                    full = prefix + n.replace("/", ".")
                    add(full)
                    width = len(v.get("bits") or []) or int(v.get("size") or 0)
                    if width > 1 or sect == "memories":
                        exact.add(full + "[]")
            for n, c in (m.get("cells") or {}).items():
                if n.startswith("$"):
                    continue
                full = prefix + n.replace("/", ".")
                add(full)
                t = c.get("type", "")
                if t.startswith("$") and t not in self.mods:
                    continue
                if t in self.macros:
                    hard.add(full)
                elif self.blackbox(t):
                    boxes.add(full)
                elif depth < 40:
                    walk(t, full + ".", depth + 1)

        if self.top:
            walk(self.top, "", 0)
        # keys may leave the wrapper instance(s) of the top off (rs_place_all strips the first component)
        top_insts = [n for n in (self.mods.get(self.top, {}).get("cells") or {}) if not n.startswith("$")]
        exact, boxes, hard = (strip_wrappers(top_insts, x) for x in (exact, boxes, hard))
        normed = {norm(s) for s in exact}
        lo = {}
        for s in exact:
            if not s.endswith("[]"):
                lo.setdefault(loose(s), set()).add(s)
        self._names = exact, normed, lo, boxes, hard
        return self._names

    def resolve(self, key):
        """(verdict, new name or None)"""
        if not self.top:
            return "UNJUDGED", None
        exact, normed, lo, boxes, hard = self.names()
        k = key.replace("/", ".")
        k = re.sub(r"__rs[0-9]+$", "", k)              # a relay_split clone is made at place from its flop K
        forms = [k]
        # trailing bit / rank indices of a bus, a memory word or a netlist register name
        s = k
        while re.search(r"\[[0-9]+\]$", s):
            s = re.sub(r"\[[0-9]+\]$", "", s)
            forms.append(s + "[]")
        for f in forms:
            if f in exact or norm(f) in normed:
                return "OK", None
        base = re.sub(r"(\[[0-9]+\])+$", "", k)
        if base in exact and base == k:
            return "OK", None
        # RELAY-SEG / RELAY-CNT (rs_place_all): P.cap[n] re-written as generate segments, X.q[b] as a counted dly line
        if re.search(r"\.q\[[0-9]+\]$", k):
            x = re.sub(r"\.q\[[0-9]+\]$", "", k)
            if x + ".r[]" in exact or x + ".r" in exact:
                return "OK", None
        for i in range(len(k.split(".")), 0, -1):
            head = ".".join(k.split(".")[:i])
            bare = re.sub(r"\[[0-9]+\]$", "", head)
            if head in hard or bare in hard:
                return "ABSENT", None
            if head in boxes or bare in boxes:
                return "UNJUDGED", None
        hits = lo.get(loose(k)) or lo.get(loose(base)) or set()
        # the two spellings of one object (with / without the wrapper) are one candidate
        short = {h for h in hits if not any(o != h and h.endswith("." + o) for o in hits)}
        if len(short) == 1:
            new = short.pop()
            tail = k[len(base):]
            return "RENAMED", new + tail if tail and not new.endswith(tail) else new
        return "ABSENT", None

    def has_token(self, tok):
        exact = self.names()[0]
        if not hasattr(self, "_tokens"):
            self._tokens = {re.sub(r"\[.*$", "", p) for s in exact for p in s.split(".")}
        return tok in self._tokens or any(tok in t for t in self._tokens)


def kit_hard_macros(kit):
    """modules the kit places as hard macros: every LEF the kit carries (macros/, config.mk ADDITIONAL_LEFS)"""
    kit = Path(kit)
    out = {f.stem for f in list(kit.glob("macros/*.lef")) + list(kit.glob("macros/*/*.lef"))}
    cfg = kit / "config.mk"
    if cfg.is_file():
        text = cfg.read_text(errors="replace").replace("\\\n", " ")
        out |= {m for m in re.findall(r"([A-Za-z_][A-Za-z0-9_]*)\.lef\b", text) if not m.startswith("asap7")}
    return out


def load_design(kit, path=None):
    for p in ([Path(path)] if path else [Path(kit) / n for n in ELAB_NAMES]):
        if p.is_file():
            return Design(json.loads(p.read_text()), kit_hard_macros(kit)), p.name
    return None, None


PAIR = re.compile(r"\{([^{}]+)\} \{(-?[\d.e+]+) (-?[\d.e+]+)\} ?")
RANK_LINE = re.compile(r"^rs_rank_line\s+\{([^{}]*)\}")
IST_FILES = ("istations.tcl", "istations_post.tcl")


def seat_keys(kit):
    """[(file, key)] of rs_place_all pairs; [(file, [alternatives])] of rank lines"""
    pairs, ranks = [], []
    for n in IST_FILES:
        f = Path(kit) / n
        if not f.is_file():
            continue
        for ln in f.read_text(errors="replace").splitlines():
            if ln.startswith("rs_place_all "):
                pairs += [(n, m.group(1)) for m in PAIR.finditer(ln)]
            m = RANK_LINE.match(ln)
            if m:
                ranks.append((n, m.group(1).split()))
    return pairs, ranks


def rewrite(kit, drop, rename, drop_ranks):
    """drop / rename seat keys in istations*.tcl; -> files changed"""
    changed = []
    for n in IST_FILES:
        f = Path(kit) / n
        if not f.is_file():
            continue
        text = f.read_text(errors="replace")
        out = []
        for ln in text.split("\n"):
            if ln.startswith("rs_place_all "):
                def sub(m):
                    k = m.group(1)
                    if k in drop:
                        return ""
                    return m.group(0).replace("{" + k + "}", "{" + rename[k] + "}", 1) if k in rename else m.group(0)
                ln = PAIR.sub(sub, ln)
            m = RANK_LINE.match(ln)
            if m and tuple(m.group(1).split()) in drop_ranks:
                ln = "# KEY-RESOLVE dropped (no such register): " + ln
            out.append(ln)
        new = "\n".join(out)
        if new != text:
            f.write_text(new)
            changed.append(n)
    return changed


def other_keys(kit, design):
    """REPORT-ONLY: core taps, station globs, region patterns that name nothing in the design"""
    out = []
    kit = Path(kit)
    f = kit / "core_taps.txt"
    if f.is_file():
        for ln in f.read_text(errors="replace").splitlines():
            p = ln.split()
            if len(p) >= 3 and not ln.startswith("#"):
                v, new = design.resolve(p[1])
                if v in ("ABSENT", "RENAMED"):
                    out.append({"kind": "tap", "key": p[1], "verdict": v, "new": new, "file": f.name})
    # station / region patterns: every literal instance token of the pattern must occur somewhere in the design
    pats = []
    for n in IST_FILES:
        f = kit / n
        if f.is_file():
            for m in re.finditer(r"(?m)^is_place(?:_alt)?\s+\{([^\n]*?)\}\s", f.read_text(errors="replace")):
                pats.append(("station", n, m.group(1)))
    f = kit / "place_regions_data.tcl"
    if f.is_file():
        for m in re.finditer(r"(?m)^\s*\{[A-Za-z]\w* \{(.*?)\} [\d.]+ ", f.read_text(errors="replace")):
            pats.append(("region", f.name, m.group(1)))
    for f in sorted(kit.glob("logic_cluster*.tcl")):
        for m in re.finditer(r"(?m)^ot_logic_cluster \S+ \S+ \S+ \S+ \S+ \{(.*)\}\s*$", f.read_text(errors="replace")):
            pats.append(("region", f.name, m.group(1)))
    seen = set()
    for kind, n, pat in pats:
        if "|" in pat:                       # alternatives: any one branch is enough
            continue
        toks = [t for t in re.findall(r"(?<![A-Za-z0-9\\])u_[A-Za-z0-9_]+", pat) if len(t) > 4 and not t.endswith("_")]
        miss = [t for t in toks if not design.has_token(t)]
        if miss and (kind, pat) not in seen:
            seen.add((kind, pat))
            out.append({"kind": kind, "key": pat, "verdict": "ABSENT", "new": None, "file": n, "missing": miss})
    return out


def kit_opted(kit):
    """the kit was generated with OT_KEY_RESOLVE=1 (item_env): gen_phys records it in kit_effective_env.json.  The lint stage does not see
    the item's gen env, so the opt-in has to travel with the kit."""
    try:
        return str(json.loads((Path(kit) / "kit_effective_env.json").read_text()).get("OT_KEY_RESOLVE", "")).strip() == "1"
    except (OSError, ValueError, AttributeError):
        return False


def run(kit, elab=None, apply=False, write=True, verified=None):
    kit = Path(kit)
    apply = apply or (write and kit_opted(kit))
    rec = {"schema": "opentallas.key_resolve.v1", "kit": str(kit), "elab": None, "seats": 0, "ok": 0, "unjudged": 0,
           "renamed": {}, "dropped": [], "dropped_ranks": [], "other": [], "applied": [], "note": ""}
    design, name = load_design(kit, elab)
    if design is None or not design.top:
        rec["note"] = "not checked: no elaborated design"
    else:
        rec["elab"] = name
        pairs, ranks = seat_keys(kit)
        rec["seats"] = len(pairs) + len(ranks)
        drop_ranks = set()
        for _, k in pairs:
            v, new = design.resolve(k)
            if v == "OK":
                rec["ok"] += 1
                if verified is not None:
                    verified.add(k)
            elif v == "UNJUDGED":
                rec["unjudged"] += 1
            elif v == "RENAMED":
                rec["renamed"][k] = new
            else:
                rec["dropped"].append(k)
        for _, alts in ranks:
            vs = [design.resolve(a)[0] for a in alts]
            if all(v == "ABSENT" for v in vs):
                drop_ranks.add(tuple(alts))
                rec["dropped_ranks"].append(alts)
            else:
                rec["ok"] += 1
        rec["other"] = other_keys(kit, design)
        bad = len(rec["dropped"]) + len(drop_ranks)
        if bad > 1 and bad == rec["seats"]:
            rec["note"] = "every seat key is absent: a naming mismatch of the check or a wrong plan; kit left unchanged"
        elif apply and (rec["dropped"] or rec["renamed"] or drop_ranks):
            rec["applied"] = rewrite(kit, set(rec["dropped"]), rec["renamed"], drop_ranks)
    if write:
        old = kit / RECEIPT
        if old.is_file() and not (rec["dropped"] or rec["renamed"] or rec["dropped_ranks"]):
            prev = json.loads(old.read_text())
            if prev.get("applied"):                  # a re-run on a rewritten kit keeps the first run's record
                return prev
        old.write_text(json.dumps(rec, indent=1) + "\n")
    return rec


def lines(rec):
    """loud report lines; [] when every key resolves"""
    out = []
    done = "DROPPED" if rec.get("applied") else "WOULD-DROP"
    if rec.get("note", "").startswith("every seat"):
        out.append(f"KEY-RESOLVE {rec['note']}")
    n = rec.get("seats")
    if rec.get("renamed"):
        out.append(f"KEY-RESOLVE REMAPPED {len(rec['renamed'])} of {n} seat keys: "
                   + ", ".join(f"{a} -> {b}" for a, b in sorted(rec["renamed"].items())[:3]))
    if rec.get("dropped") or rec.get("dropped_ranks"):
        d = rec.get("dropped") or [a[0] for a in rec["dropped_ranks"]]
        out.append(f"KEY-RESOLVE {done} {len(rec.get('dropped', [])) + len(rec.get('dropped_ranks', []))} of {n} seat keys that name no "
                   f"instance of this kit's netlist (re-key the plan; all in {RECEIPT}; first: {', '.join(sorted(d)[:3])})")
    for kind in ("tap", "station", "region"):
        o = [x for x in rec.get("other") or [] if x["kind"] == kind]
        if o:
            out.append(f"KEY-RESOLVE REPORT {len(o)} {kind} key(s) name no instance of this kit's netlist (not changed; first: "
                       + ", ".join(x["key"] for x in o[:3]) + ")")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kit", required=True)
    ap.add_argument("--json", help="elaborated design (yosys write_json); default: the kit's own")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--no-write", action="store_true")
    a = ap.parse_args(argv)
    rec = run(a.kit, a.json, a.apply, not a.no_write)
    print(f"KEY-RESOLVE seats {rec['seats']} ok {rec['ok']} unjudged {rec['unjudged']} renamed {len(rec['renamed'])} "
          f"absent {len(rec['dropped']) + len(rec['dropped_ranks'])} other {len(rec['other'])} {rec['note']}")
    for ln in lines(rec):
        print(ln)
    return 0


if __name__ == "__main__":
    sys.exit(main())
