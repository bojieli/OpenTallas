"""Keep stage 2 timing separate from timing-model export on this lane arm."""
import sys
from pathlib import Path


def replace(path, old, new):
    content = path.read_text()
    if content.count(old) != 1:
        raise ValueError(f"Expected one timing-model integration point in {path}")
    result = path.with_suffix(".deferred")
    result.write_text(content.replace(old, new))
    result.chmod(path.stat().st_mode)
    result.replace(path)


arm = Path(sys.argv[1])
replace(arm / "kit/signoff.py",
        '    if t.count("so DONE 1\\n") == 1:\n        t = t.replace("so DONE 1\\n", ETM_TCL',
        '    if os.environ.get("OT_SIGNOFF_DEFER_ETM") != "1" and t.count("so DONE 1\\n") == 1:\n'
        '        t = t.replace("so DONE 1\\n", ETM_TCL')
replace(arm / "evidence/job.sh",
        'OT_AUTO_EXPORT=0 OT_SIGNOFF_PROFILE=minimal',
        'OT_AUTO_EXPORT=0 OT_SIGNOFF_PROFILE=minimal OT_SIGNOFF_DEFER_ETM=1')
