"""KV-CAL-A 2026-12-03: brute-force collision check of a periodic multi-user frame, independent of the compiler's own
bookkeeping (no use of Reservations / CyclicRes / check_kv_programme).  Every busy interval is reduced to its residue
mod H, split at the frame edge, and compared pairwise on its resource: no copies of raw start cycles are involved, so a
unit placed any number of frames later is seen where it plays."""
from __future__ import annotations

KV_STAGES = 36


def pieces(a, b, H):
    """the residues [x, y) inside [0, H) of the raw interval [a, b); length > H is reported by the caller"""
    n = b - a
    r = a % H
    if r + n <= H:
        return [(r, r + n)]
    return [(r, H), (0, r + n - H)]


def clashes_of(items, H, may_share, limit=8):
    """items = [(a, b, owner, tag)] of one resource (raw cycles).  Returns pairs of items that hold the resource in one
    residue cycle; may_share(x, y) = True for pairs that legally do.  An item longer than the frame collides with
    itself.  Full pairwise sweep over the residue pieces (nested intervals included)."""
    out, ev = [], []
    for i, it in enumerate(items):
        a, b = it[0], it[1]
        if b <= a:
            continue
        if b - a > H:
            out.append((it, it, a % H))
        ev += [(x, y, i) for x, y in pieces(a, min(b, a + H), H)]
    ev.sort()
    active, seen = [], set()
    for x, y, i in ev:
        active = [(e, j) for e, j in active if e > x]
        for _, j in active:
            key = (min(i, j), max(i, j))
            if i != j and key not in seen and not may_share(items[i], items[j]):
                seen.add(key)
                out.append((items[j], items[i], x))
                if len(out) >= limit:
                    return out
        active.append((y, i))
    return out


def frame_resources(schedule):
    """{resource: [(a, b, user, (unit index, unit name, unit start))]} of a compiled frame {user: [(name, t0, block)]}"""
    per = {}
    for u, seq in schedule.items():
        for i, (name, t0, blk) in enumerate(seq):
            for res, iv in blk["windows"].items():
                for a, b in iv:
                    per.setdefault(res, []).append((t0 + a, t0 + b, int(u), (i, name, t0)))
    return per


def check_frame(schedule, H, self_ok=("kv.lp",)):
    """compiled periodic frame: no resource held by two units in one cycle of the frame.  Resources in self_ok may be
    shared by one user's own events.  -> dict(resources, windows, span_over_H, clashes)"""
    per = frame_resources(schedule)
    bad = []
    for res, lst in sorted(per.items()):
        share = (lambda x, y: x[2] == y[2]) if res in self_ok else (lambda x, y: False)
        for x, y, c in clashes_of(lst, H, share):
            bad.append(dict(resource=res, residue=c, users=[x[2], y[2]],
                            units=[[x[3][1], x[3][2], x[0], x[1]], [y[3][1], y[3][2], y[0], y[1]]]))
    lo = min(a for l in per.values() for a, _, _, _ in l)
    hi = max(b for l in per.values() for _, b, _, _ in l)
    return dict(resources=len(per), windows=sum(map(len, per.values())), span_over_H=(hi - lo) / H, clashes=bad)


def check_kv(rows, gaps, starts, H, att_end, roots, go_roots, meta_hold, limit=8):
    """the KV layer programme played with `rows` (36 stage rows), `gaps` (4 x 36) and token starts {user: [cycle]} on a
    periodic frame H: one user's events an edge; attention busy spans [issue, run + att_end] pairwise disjoint; two
    users' go roots more than meta_hold edges apart; a user's tokens do not overlap themselves"""
    ev, att, gos, tok = [], [], [], []
    for u, ss in starts.items():
        u = int(u)
        for k, s0 in enumerate(ss):
            b = s0
            for s in range(KV_STAGES):
                b += gaps[u][s]
                r = rows[s]
                for kind, o in [("stage_start", 0)] + [(n, r[n]) for n in roots] + [("stage_done", r["stage_end"])]:
                    ev.append((b + o, b + o + 1, u, (k, s + 1, kind)))
                att.append((b + r["attention_issue"], b + r["attention_run"] + att_end + 1, u, (k, s + 1, "att")))
                gos += [(b + r[n], b + r[n] + meta_hold + 1, u, (k, s + 1, n)) for n in go_roots]
                b += r["stage_end"]
            tok.append((s0, b + 1, u, (k, 0, "token")))
    bad = []
    # same-user events may share an edge (done + next begin); two users' may not
    for res, lst, share in (("kv.events", ev, lambda x, y: x[2] == y[2]),
                            ("kv.attention", att, lambda x, y: False),
                            ("kv.go_meta_hold", gos, lambda x, y: x[2] == y[2])):
        for x, y, c in clashes_of(lst, H, share, limit):
            bad.append(dict(resource=res, residue=c, users=[x[2], y[2]], units=[[x[3], x[0], x[1]], [y[3], y[0], y[1]]]))
    for u in {t[2] for t in tok}:
        for x, y, c in clashes_of([t for t in tok if t[2] == u], H, lambda x, y: False, limit):
            bad.append(dict(resource="kv.user_token", residue=c, users=[u, u], units=[[x[3], x[0], x[1]], [y[3], y[0], y[1]]]))
    all_ = ev + att
    return dict(events=len(ev), attention_windows=len(att), tokens=len(tok),
                span_over_H=(max(i[1] for i in all_) - min(i[0] for i in all_)) / H, clashes=bad)
