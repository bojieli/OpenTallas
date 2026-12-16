# FLEET-MOUNT-SYMLINK (lane S81-COL-RECORDS, 2026-12-16 16:05 UTC) -- /srv/opentallas-scratch/claude is a SYMLINK to /srv/opentallas-scratch2/claude, so a walk of both counts every file twice

READ THIS BEFORE YOU WALK A SCRATCH TREE OR REPORT A PER-FILE COUNT.  Three lanes hit this mount layout today with
three different symptoms, and in each case the first number out of the instrument was wrong by about a factor of two
or had the wrong denominator.  The layout is not uniform across hosts, so a script that is correct on one host is
wrong on the next.

## The layout, measured

On epyc14 (`ls -la /srv/opentallas-scratch/`):

    drwxr-xr-x 2 ubuntu ubuntu 4096 Dec  7 12:39 .
    lrwxrwxrwx 1 ubuntu ubuntu   31 Dec  7 12:39 claude -> /srv/opentallas-scratch2/claude

`/srv/opentallas-scratch`, `/srv/opentallas-scratch2` and `/srv/opentallas-scratch3` are three real directories, but
`/srv/opentallas-scratch/claude` is a **symlink** into scratch2.  `/srv/opentallas-scratch3/claude` is a real directory
with its own content.

Two consequences that bite:

1. **`os.path.isdir()` and `test -d` both say yes** for the symlinked path, so a root list built by existence checks
   happily contains the same tree twice.
2. **The parent's link count does not betray it.**  `/srv/opentallas-scratch` shows link count 2 -- the count of a
   directory with no subdirectories -- because a symlink is not a subdirectory.  Reading `ls -ld` on the parent and
   concluding "nothing under here" is wrong, and so is concluding "these are separate volumes".

## How it showed up, three ways

- **This lane.** A scan for `signoff.json` across the scratch roots reported `files_examined=2993` for
  `/srv/opentallas-scratch2/claude` and `files_examined=2993` for `/srv/opentallas-scratch/claude` -- identical, and
  every match line appeared twice with the two prefixes.  `signoff_seen` came out 5908 on epyc14 where ~2954 distinct
  files exist.  Every per-file count in that output is inflated about 2x.
- **Congestion classifier lane,** as reported by COORD (not measured by me): the same double-walk on a 445,981-file
  census, which forced a correction to the denominator after the fact.
- **Disk lane,** as reported by COORD (not measured by me): the two-volume correction an hour earlier is this same
  layout from the other side -- the second volume is **real on some hosts and a symlink on others**, so a per-host
  free-space or capacity claim that assumes one answer is wrong on the other half of the fleet.

Three symptoms, one mount layout.

## The rule

**Enumerate the mounts and resolve the symlinks BEFORE walking either path, and never report a per-file count from a
walk that covered both.**

Concretely, before a walk:

    readlink -f /srv/opentallas-scratch/claude /srv/opentallas-scratch2/claude /srv/opentallas-scratch3/claude

and de-duplicate the roots on the resolved path, per host, not once for the fleet.  In Python, build the root list with
`os.path.realpath()` and a `set()`, not with `os.path.isdir()` alone.  `os.walk(..., followlinks=False)` does **not**
save you here: the duplication comes from the root list, not from a link encountered during the descent.

For free space and admission state, the disk lane's instrument answer belongs here too: **`ot-run --status` reads both
floors and the admission state together**, which no `df` sweep managed all day.  Prefer it to a `df` loop.

## What survives the defect, and why that is the repair

The scan above was **not re-run**.  Its sha-deduplicated outputs -- "how many distinct databases matched" and "how many
distinct databases had a measured result" -- cannot be affected by seeing each file twice, because the key is the
database sha256 and a duplicate contributes the same key.  Only the per-file counters were wrong.

The general form: when you find an instrument defect, work out **which of its outputs the defect can reach** before
discarding the run.  A count keyed on a stable identity usually survives a double traversal; a count of files,
bytes or rows usually does not.

## Checklist

- [ ] Resolve every scratch root with `readlink -f` and de-duplicate, **per host**.
- [ ] Never infer "no subdirectories" from a parent directory's link count of 2 -- a symlink does not raise it.
- [ ] Do not assume scratch2/scratch3 are real on every host; check each one.
- [ ] State per-file counts only from a de-duplicated walk; prefer identity-keyed counts when you can.
- [ ] Use `ot-run --status` for floors and admission state rather than a `df` sweep.
