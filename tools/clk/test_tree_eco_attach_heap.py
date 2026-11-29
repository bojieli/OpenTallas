"""P-DIEJOB-NO-PROGRESS (HEAD-TILE-R4 11-29): tree_eco ATTACH keeps the old full re-scan's picks (cheapest best option over
all pending taps, ties to the earliest) but runs as a re-priced heap.  The golden digests below were taken from the old
O(P^2 C) loop (main c03e5d3dd12) on synthetic trees where freed-leaf reuse, max_added_kids and the soft long-leg cap compete;
the size test is a case the old loop took ~21 s on (the hd_tile pocket ECO, ~20k moved taps, ran > 3.5 h)."""
import hashlib
import json
import random
import time

import tree_eco as E

CAL = dict(leg=[8.8, 0.24, 0.0, 10.0], tap=[0.15, 0.0])


class Site:
    def legal(self, q):
        return True

    def nearest(self, q):
        return q


def case(seed=7, regions=6, leaves=40, moved=0.5, new=0.4):
    rnd = random.Random(seed)
    N = {"0": dict(id=0, x=0.0, y=0.0, parent=None, level=0, kids=[], inv_parity=0)}
    T, cur, pr = [], [], {}
    nid = 1
    for r in range(regions):
        part = f"p{r}"
        pr[part] = f"r{r}"
        cx, cy = 400.0 * r, 200.0
        top = nid; nid += 1
        N[str(top)] = dict(id=top, x=cx, y=cy, parent=0, level=1, kids=[], inv_parity=1, region_root=f"r{r}", dme=f"r{r}")
        N["0"]["kids"].append(top)
        mids = []
        for m in range(4):
            i = nid; nid += 1
            N[str(i)] = dict(id=i, x=cx + rnd.uniform(-150, 150), y=cy + rnd.uniform(-150, 150), parent=top, level=2,
                             kids=[], inv_parity=0, dme=f"r{r}")
            N[str(top)]["kids"].append(i); mids.append(i)
        for k in range(leaves):
            pa = rnd.choice(mids)
            x, y = N[str(pa)]["x"] + rnd.uniform(-60, 60), N[str(pa)]["y"] + rnd.uniform(-60, 60)
            i = nid; nid += 1
            N[str(i)] = dict(id=i, x=round(x, 3), y=round(y, 3), parent=pa, level=3, kids=[], inv_parity=1, dme=f"r{r}")
            N[str(pa)]["kids"].append(i)
            T.append(dict(port=f"t_{part}__clk_t{k}", part=part, tap=f"clk_t{k}", xy=[round(x, 3), round(y, 3)], node=i))
            u = rnd.random()
            if u < moved:
                cur.append((part, f"clk_t{k}", round(x + rnd.uniform(5, 90), 3), round(y + rnd.uniform(5, 90), 3)))
            else:
                cur.append((part, f"clk_t{k}", round(x, 3), round(y, 3)))
        for k in range(int(leaves * new)):
            cur.append((part, f"clk_t{leaves + k}", round(cx + rnd.uniform(-200, 200), 3), round(cy + rnd.uniform(-200, 200), 3)))
    return dict(meta={}, nodes=N, taps=T), cur, pr


def attach_digest(r):
    return hashlib.sha256(json.dumps([[a["part"], a["port"], a["how"], a["node"], a["parent"]]
                                      for a in r["attached"]]).encode()).hexdigest()[:16]


GOLDEN = [(3, 1, 120.0, "1aa4254b1f7e182f", 20), (4, 2, 120.0, "8b0cb0f3500d85c9", 0), (6, 3, 80.0, "faeb892df5c44936", 0),
          (11, 2, None, "7402967a6c259e73", 0), (17, None, 120.0, "3872f51ae7a0c813", 0), (23, 1, 80.0, "aaa96d7c87eaf9f3", 20)]


def test_attach_order_matches_full_rescan():
    for seed, mak, cap, digest, unplaced in GOLDEN:
        b, cur, pr = case(seed=seed, regions=4, leaves=25)
        t, r = E.eco(b, cur, Site(), E.Model(CAL, 150.0), pr, max_added_kids=mak, max_attach_leg_um=cap)
        assert (attach_digest(r), r["counts"]["unplaced"]) == (digest, unplaced), (seed, mak, cap)


def test_attach_scales_on_many_moved_taps():
    b, cur, pr = case(seed=99, regions=20, leaves=80)
    t0 = time.time()
    t, r = E.eco(b, cur, Site(), E.Model(CAL, 150.0), pr, max_added_kids=2, max_attach_leg_um=120.0)
    assert time.time() - t0 < 8.0
    assert r["counts"]["unplaced"] == 440 and sum(sum(v.values()) for v in r["counts"]["attached"].values()) == 997


def test_progress_line(capsys):
    b, cur, pr = case(seed=5, regions=3, leaves=20)
    E.eco(b, cur, Site(), E.Model(CAL, 150.0), pr, progress=10)
    assert "TREE-ECO-PROGRESS attached 10 " in capsys.readouterr().out
