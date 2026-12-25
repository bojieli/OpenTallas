#!/usr/bin/env python3
"""TOOL-SCHED mutation check for ot_sched.py: each mutant must make test_ot_sched.py fail (a surviving mutant = a gap in the tests).
    python3 -I mutate_ot_sched.py <dir with ot_sched.py + test_ot_sched.py>"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MUTANTS = [
    ("debounce ignored", "return now - (self.last_event or now) >= DEBOUNCE_S or", "return True or"),
    ("coalesce cap ignored", "or now - (self.first_dirty or now) >= COALESCE_MAX_S", "or False"),
    ("all dies on every event", 'die_set = None if (reconcile or "*" in dirty) else set(dirty)', "die_set = None"),
    ("sandbox write check off", "                if not any(p == r or p.startswith(r.rstrip(\"/\") + \"/\") for r in roots):\n                    note(f\"write {p}\")",
     "                if False:\n                    note(f\"write {p}\")"),
    ("sandbox exec check off", "            if argv_mutates(argv):", "            if False:"),
    ("rename dst unchecked", 'paths = args[:2] if event in ("os.rename", "os.replace", "os.link", "os.symlink") else args[:1]', "paths = args[:1]"),
    ("git subcommand not checked", "return git_subcommand(a[1:]) in GIT_MUTATING", "return False"),
    ("eligibility clock restarts", 'if not cur or cur.get("state") != "WOULD-LAUNCH":', "if True:"),
    ("errored die drops rows", "recs = self.book.update(set(die_set) - set(errs), res, trigger, t1, die_t=die_t)", "recs = self.book.update(set(die_set), res, trigger, t1, die_t=die_t)"),
    ("global cap not applied", "            if n < max(0, cap):", "            if True:"),
    ("reconcile not flagged", 'r["missed_event"] = True', 'r["missed_event"] = False'),
    ("host admit threshold off by one", 'if n.get("admit", 0) - o.get("admit", 0) >= free_gb:', 'if n.get("admit", 0) - o.get("admit", 0) > free_gb:'),
    ("refusal site not named", 'return f"{name}:{ln} {cond[:220]}"', 'return ""'),
    ("compare ignores interval end", "if a <= t + slack_s and (b is None or b >= t - slack_s):", "if a <= t + slack_s:"),
    ("closed intervals never shadow-only", "end = until if b is None else b", "end = until if b is None else a"),
    ("taint not applied to rows", "        bad = taint(v0)\n        if bad:", "        bad = []\n        if bad:"),
    ("no sequential re-check", "        if len(parts) > 1 and len(wl) > 1:", "        if False:"),
    ("sandbox left off after a real launch", "            SANDBOX_ON[0], AP.DRY = True, True\n", "            SANDBOX_ON[0], AP.DRY = False, True\n"),
    ("drive without OT_SCHED_DRIVE", 'want = set(getattr(self, "cfg_drive", set())) if self.drive_enabled else set()', 'want = set(getattr(self, "cfg_drive", set()))'),
    ("drive heartbeat never written", "            p.touch()\n            os.utime(p, None)\n", "            pass\n"),
    ("failed driven die never released", "                if self.drive_fail[die] >= DRIVE_FAIL_RELEASE and die in self.drive_locks:", "                if False:"),
    ("infra flag not passed to drive_launch", "infra=bool(r.get(\"infra\")), item_edits", "infra=False, item_edits"),
    ("systemctl writes pass", "        return sub not in SYSTEMCTL_READ", "        return False"),
    ("host-input cache never expires", "            if 0 <= age < max_age and", "            if 0 <= age and"),
    ("status taken from the cache", "or k in HOST_INPUTS_FRESH_KEYS or", "or"),
    ("older cached probe verdict wins", "            if k not in book or _entry_t(v) > _entry_t(book.get(k)):", "            if True:"),
    ("scan edits not passed to drive_launch", "infra=bool(r.get(\"infra\")), item_edits=r.get(\"_item_edits\"))", "infra=bool(r.get(\"infra\")), item_edits=None)"),
    ("per-row drive failures ignored", "or (n_.get(die, 0) > 0 and bad.get(die, 0) >= n_.get(die, 0))", ""),
    ("heartbeat touched without drive_launch", "            if self.drive_capable:\n                self.touch_drive_hb(die, now)", "            self.touch_drive_hb(die, now)"),
    ("children keep the drive lock fds", "        _die_with_parent()\n        close_drive_fds()", "        _die_with_parent()"),
    ("no heartbeat between evaluations", "                self.touch_drive_hb(die, now)\n\n", "                pass\n\n"),
    ("no synthetic row", "            synth(die, r, would[0])\n", "            pass\n"),
    ("notify raises", "    except Exception:                    # noqa: BLE001  a producer never fails on the scheduler\n        return None",
     "    except ZeroDivisionError:\n        return None"),
    ("receipt die from line ignored", "            dies.update(m)", "            dies.add('*')"),
    ("fit ignores cores", "ok = [h for h in hosts if free[h][0] >= mem and free[h][1] >= thr]", "ok = [h for h in hosts if free[h][0] >= mem]"),
    ("host events wake every die", 'if ev.get("kind") == "host" and die == "*" and self.resource_bound is not None:', "if False:"),
    ("timeout never kills", "        if fd in open_fds:\n            try:", "        if False:\n            try:"),
]


def main(src_dir):
    src = Path(src_dir)
    code = (src / "ot_sched.py").read_text()
    survived = []
    for name, old, new in MUTANTS:
        if old not in code:
            print(f"MUTANT-NOT-APPLICABLE {name}")
            survived.append(name + " (n/a)")
            continue
        with tempfile.TemporaryDirectory() as d:
            for f in ("ot_sched.py", "test_ot_sched.py"):
                shutil.copy(src / f, Path(d) / f)
            (Path(d) / "ot_sched.py").write_text(code.replace(old, new, 1))
            p = subprocess.run([sys.executable, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider", "test_ot_sched.py"], cwd=d,
                               capture_output=True, text=True, timeout=600)
            ok = p.returncode != 0
            print(f"{'KILLED' if ok else 'SURVIVED'} {name}")
            if not ok:
                survived.append(name)
    print(f"# {len(MUTANTS) - len(survived)}/{len(MUTANTS)} mutants killed; survived: {survived or 'none'}")
    return 1 if survived else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
