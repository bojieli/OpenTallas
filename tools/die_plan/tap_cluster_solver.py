"""Offline T3 clock study. Keep the same ports and all hard pin owners."""

import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
from scipy.optimize import linear_sum_assignment


def redirect(p, q, a, fixed):
    n = len(q)
    far = np.flatnonzero((np.abs(p - q[a]).sum(1) > 400000) & ~fixed)
    if len(far):
        a[far] = cdist(p[far], q, "cityblock").argmin(1)
    load = np.bincount(a, minlength=n)
    if load.min() == 0:
        return False
    bucket = [np.flatnonzero((a == i) & ~fixed) for i in range(n)]
    choices = [np.flatnonzero(v <= 850000) for v in cdist(q, q, "cityblock")]

    def transfer(i, deny):
        if len(deny) >= 6 or len(bucket[i]) == 0:
            return False
        deny = deny | {i}
        dst = np.array([j for j in choices[i] if j not in deny], int)
        if not len(dst):
            return False
        b = bucket[i]
        dist = cdist(p[b], q[dst], "cityblock")
        ds = np.abs(p[b] - q[i]).sum(1)
        # Underloaded destinations first. Then clear room by augmenting through a full neighbor.
        free = np.flatnonzero(load[dst] < 800)
        if len(free):
            legal = dist[:, free] <= 400000
            flat = np.flatnonzero(legal)
            if len(flat):
                rows, cols = np.divmod(flat, len(free))
                cols = free[cols]
                rank = np.argsort(dist[rows, cols] - ds[rows], kind="stable")
                assigned = np.zeros(len(b), bool)
                for k in rank:
                    r = rows[k]
                    j = dst[cols[k]]
                    if not assigned[r] and load[j] < 800:
                        assigned[r] = True
                        a[b[r]] = j
                        load[j] += 1
                        load[i] -= 1
                        if load[i] < 800:
                            break
                        if len(deny) == 1 and load[i] == 800:
                            break
                if assigned.any():
                    for j in np.unique(a[b[assigned]]):
                        bucket[j] = np.r_[bucket[j], b[a[b] == j]]
                    bucket[i] = b[~assigned]
                    return True
        # Recurse with a restricted branching factor, always retaining legal reach.
        cost = np.where(dist <= 400000, dist - ds[:, None], 1e10)
        cand = cost.min(0)
        for k in np.argsort(cand)[:4]:
            j = dst[k]
            if cand[k] >= 1e10 or load[j] != 800:
                continue
            r = cost[:, k].argmin()
            if transfer(j, deny):
                assert load[j] < 800
                a[b[r]] = j
                load[j] += 1
                load[i] -= 1
                bucket[i] = np.delete(b, r)
                bucket[j] = np.r_[bucket[j], b[r]]
                return True
        return False

    for i in np.argsort(-load):
        while load[i] > 800:
            if not transfer(i, set()):
                return False
    return True


def propose(p, t, owner, fixed, names, boxes):
    """Search the fixed-size T3 profile, in nanometres. No DB writes."""
    n = len(t)
    hard = np.bincount(owner[fixed], minlength=n)
    native = np.flatnonzero(~fixed)
    # Keep macro-associated sites and the root. New centers avoid all existing sites.
    retain = np.flatnonzero((hard > 0) | (names == "clk"))
    free = np.setdiff1d(np.arange(n), retain)
    cap = 800 - max(hard)
    if n != 295 or cap != 794 or len(retain) != 74:
        raise ValueError("requires the T3 grid profile")

    def span(idx):
        return np.ptp(p[idx], axis=0).sum()

    def partition(target, axis, limit, count):
        groups = []

        def cut(idx):
            r = p[idx]
            w = np.ptp(r, axis=0)
            size = len(idx)
            if size <= target and sum(w) <= limit:
                groups.append(idx)
                return
            ax = w.argmax()
            v = r[:, ax]
            order = np.argsort(v, kind="stable")
            v = v[order]
            if size > target:
                k = (size + target - 1) // target
                k1 = k // 2
                k2 = k - k1
                lo = max(1, size - k2 * target)
                hi = min(size - 1, k1 * target)
                if axis == 1:
                    cutpoint = min(
                        max(lo, int(np.searchsorted(v, (v[0] + v[-1]) // 2))), hi
                    )
                else:
                    cutpoint = round(size * k1 / k)
                candidates = np.arange(lo, hi + 1)
                gap = v[candidates] - v[candidates - 1]
                penalty = np.abs(candidates - cutpoint) * max(1, (v[-1] - v[0]) / size)
                middle = candidates[(gap - penalty).argmax()]
            else:
                middle = np.searchsorted(v, (v[0] + v[-1]) // 2)
                middle = min(size - 1, max(1, middle))
            cut(idx[order[:middle]])
            cut(idx[order[middle:]])

        cut(native)
        low = np.array([p[idx].min(0) for idx in groups])
        high = np.array([p[idx].max(0) for idx in groups])
        z = np.array(list(map(len, groups)))
        # Merge neighboring clusters by incremental span penalty until they fit.
        while len(groups) > count:
            s = (high - low).sum(1)
            x, y = np.nonzero(np.triu(z[:, None] + z[None, :] <= cap, k=1))
            if not len(x):
                return
            w = (np.maximum(high[x], high[y]) - np.minimum(low[x], low[y])).sum(1)
            delta = (
                np.maximum(0, w - 295000) ** 2
                - np.maximum(0, s[x] - 295000) ** 2
                - np.maximum(0, s[y] - 295000) ** 2
            )
            score = delta + 25000 * w
            k = score.argmin()
            i, j = x[k], y[k]
            groups[i] = np.concatenate([groups[i], groups.pop(j)])
            low[i] = np.minimum(low[i], low[j])
            high[i] = np.maximum(high[i], high[j])
            z[i] += z[j]
            low = np.delete(low, j, axis=0)
            high = np.delete(high, j, axis=0)
            z = np.delete(z, j)
        while len(groups) < count:
            k = np.argmax(list(map(span, groups)))
            idx = groups.pop(k)
            r = p[idx]
            w = np.ptp(r, axis=0)
            v = r[:, w.argmax()]
            m = (v.min() + v.max()) // 2
            if not w.max():
                return None
            groups.extend((idx[v <= m], idx[v > m]))
        return groups

    def score(groups):
        ss = np.array(list(map(span, groups)))
        return int((ss > 299500).sum()), int(ss.max()), int(ss.sum())

    candidates = []
    for target, count in [(794, 295), (780, 295), (794, 290)]:
        for axis in range(2):
            for limit in [299500, 355000]:
                groups = partition(target, axis, limit, count)
                if groups is None:
                    continue
                candidates.append((score(groups), groups))
    P = np.array(
        [(x, y) for x in range(9120, 1494241, 8640) for y in range(8672, 2963489, 8640)]
    )
    P = np.vstack(
        [
            P[(((P[:, 0] - 17760) % 17280) == 0) & (((P[:, 1] - 17312) % 17280) == 0)],
            P + 4352,
        ]
    )
    for r in boxes:
        x, y, u, v = map(int, r[:4])
        P = P[
            (P[:, 0] < x - 2000)
            | (P[:, 0] > u + 2000)
            | (P[:, 1] < y - 2000)
            | (P[:, 1] > v + 2000)
        ]

    P = P[cKDTree(t).query(P, p=1)[0] >= 3500]
    # Add only internal channels otherwise missed by coarse placement.
    inside = (
        (P[:, 0] >= 65000)
        & (P[:, 0] <= 1447000)
        & (P[:, 1] >= 65000)
        & (P[:, 1] <= 2600000)
    )
    coarse = ((P[:, 0] - 17760) % 17280 == 0) & ((P[:, 1] - 17312) % 17280 == 0)
    P = P[coarse | inside]
    grid = np.vstack([t, P])
    U = grid @ np.array([[1, 1], [1, -1]])

    def match(groups, penalty):
        med = np.array([np.median(p[x], axis=0) for x in groups])
        loc = cdist(med, grid, "cityblock")
        for k, g in enumerate(groups):
            u = p[g] @ np.array([[1, 1], [1, -1]])
            dd = np.maximum(u.max(0) - U, U - u.min(0)).max(1)
            loc[k] += np.maximum(0, dd - 305000) * penalty * 794 / len(g)
        weight = np.array(list(map(len, groups)))
        # Simultaneously pick one site per cluster and require every fixed site.
        loc *= weight[:, None]
        # Spare slots may be allocated to fixed taps with macros and no DFFs.
        m = len(groups)
        if m < n:
            spare = np.full((n - m, len(grid)), 1e13)
            spare[:, np.flatnonzero(hard > 0)] = 0
            loc = np.vstack([loc, spare])
        loc[:, retain] -= 1e14
        _, chosen = linear_sum_assignment(loc)
        if (
            not set(retain) <= set(chosen)
            or np.max(loc[np.arange(n), chosen] + np.isin(chosen, retain) * 1e14)
            >= 1e10
        ):
            return
        newpos = grid[chosen]
        newidx = chosen.copy()
        move = np.nonzero(chosen >= n)[0]
        ports = np.setdiff1d(free, chosen)
        assert len(ports) == len(move)
        _, rec = linear_sum_assignment(cdist(newpos[move], t[ports], "cityblock"))
        newidx[move] = ports[rec]
        a = owner.copy()
        q = t.copy()
        q[newidx] = newpos
        for g, j in zip(groups, newidx):
            a[g] = j
        if np.any(np.bincount(a, minlength=n) == 0) or np.any(np.bincount(a) > 800):
            return None
        # A rigid cluster may leave some registers past the allowed radius.
        # Reassign outliers to nearest, then exchange adjacent loads within reach.
        if not redirect(p, q, a, fixed):
            return
        z = np.abs(p - q[a]).sum(1)
        assert np.all(q[retain] == t[retain])
        return a, q, z.mean(), len(move)

    trials = []
    for _, groups in sorted(candidates, key=lambda z: (-len(z[1]), z[0])):
        if trials and len(groups) < n:
            break
        for coeff in [4.0, 0.4]:
            r = match(groups, coeff)
            if r is None:
                continue
            a, q, avg, moves = r
            actual = [np.flatnonzero((a == j) & ~fixed) for j in range(n)]
            fitted = [g for g in actual if len(g)]
            z = np.abs(p - q[a]).sum(1)
            nfar = sum(z > 400000)
            longest = z.max()
            over, maxspan, total = score(fitted)

            # Rank feasible variants, trading the number of broad clusters against the longest runs.
            cost = (
                0.01 * nfar
                + max(0, longest - 600000) * 0.001
                + max(0, maxspan - 600000) * 0.00015
                + over
                + avg * 0.0001
            )
            if np.any(z[~fixed] > 400000):
                continue
            trials.append(((cost, avg, maxspan), a, q))
            if len(trials) >= 8:
                break
        if len(trials) >= 8:
            break
    if not trials:
        raise ValueError("no feasible T3 cluster assignment found")
    _, assignment, coord = min(trials, key=lambda z: z[0])
    return coord, assignment
