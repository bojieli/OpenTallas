#!/usr/bin/env python3
"""The hub release counter is the one on main (S1-TALLY 12-06, COORD-approved delta).  This file runs the pinned copy in
count-unified-1206/ (its commit: count-unified-1206/COMMIT) in this module namespace, so every import and the CLI are unchanged.
Rollback: cp tools/count_hourly.py.bak-unify-1206 tools/count_hourly.py"""
from pathlib import Path as _Path

__file__ = str(_Path.home() / "coord" / "tools" / "count-unified-1206" / "tools" / "autopilot" / "count_hourly.py")
exec(compile(_Path(__file__).read_text(), __file__, "exec"), globals())
