#!/usr/bin/env python3
"""Run the release counter from the active OpenTallas runtime."""
from pathlib import Path as _Path

_runtime = _Path("/srv/opentallas-scratch2/claude/rt/current").resolve(strict=True)
__file__ = str(_runtime / "tools" / "autopilot" / "count_hourly.py")
exec(compile(_Path(__file__).read_text(), __file__, "exec"), globals())
