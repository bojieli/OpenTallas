"""route_bind_need: the ONE formula for the memory a `route_bind.py check` needs, from the size of the database (6_final.odb).

route_bind.py uses it for what each container session demands (Session.fits refuses a session whose need is above the job's admission) and
fleet/ot_mem_guard.py uses it as the lower bound of the class value ot-run lowers a --mem to (12-23 COORD: ot-run cut a route_bind request to 44 GB, earlier 38,
while route_bind demanded 54 GB for a 1.2 GB database and refused; every lane worked around it with OT_MEM_FORCE).  Pure python, no imports of its own.
"""

# 12-24 (COORD, FLEET-FIX data): the 1.5x margin demanded 54 GB for a 1,348 MB database and 64 GB for 1,800 MB against whole-job peaks of 35-40 GB, and held
# memory the fleet needed.  FLEET-FIX's finished runs of the last 24 h (80 runs, 8 hosts): peak median 31.0, p95 42.1, max 45.0 GB.  The iter0 column (the one that
# decides the demand above 300 MB) is now 1.15 x the measured peak at the top of each row: 29 GB at 1.0 GB -> 34, about 36.5 GB at 1.5 GB (between 35 at 1.4 GB and 43.6 at
# 2.1 GB) -> 42, the observed maximum 45 GB -> 52 for the row up to 2 GB.  Above 2000 MB it scales linearly from 52 GB (54.6 GB at 2.1 GB, 94 GB at 3.6 GB).
# GB to admit each session with, by 6_final.odb size in MB.  12-22 (COORD urgent, FLEET-FIX rightsize): the table above 300 MB used to ask for
# 64 GB (<= 1 GB) and 128 GB (<= 2 GB) of iter0 and 64 GB of check_drc, which refused a 72 GB job for a 1094 MB database whose finished runs peaked at
# 27-29 GB.  It now follows the measured whole-job peaks of `route_bind.py check` (61 finished runs on 7 hosts, /var/tmp/ot-heavy/peaks.tsv + admit.log,
# peak 10 GB at 130 MB, 18 at 675 MB, 29 at 1.0 GB, 35 at 1.4 GB, 43.6 at 2.1 GB) with a margin of about 1.5x, and above 2000 MB it still scales
# linearly with the size (68 GB at 2.1 GB, 120 GB at 3.6 GB), so a really large database keeps asking for a large floor.  Rows up to 300 MB are unchanged.
NEED = ((30, dict(digest=2, check_drc=4, iter0=6)), (100, dict(digest=2, check_drc=24, iter0=16)),
        (300, dict(digest=3, check_drc=28, iter0=32)), (1000, dict(digest=12, check_drc=32, iter0=34)),
        (1500, dict(digest=18, check_drc=40, iter0=42)), (2000, dict(digest=24, check_drc=44, iter0=52)))


def need_gb(kind, odb_bytes):
    """GB a re-check session of this kind needs for a database of this size (table above)"""
    for limit, row in NEED:
        if odb_bytes <= limit * 1e6:
            return row[kind]
    return int(NEED[-1][1][kind] * odb_bytes / (NEED[-1][0] * 1e6) + 0.999)


def demand_gb(odb_bytes):
    """GB the whole check must be admitted with: the largest session demand (what Session.fits compares with the job's admission)"""
    return max(need_gb(k, odb_bytes) for k in NEED[0][1])
