#!/usr/bin/env python3
"""ot_marker: THE one way to read a .ot-keep-until marker, and the one home of the non-blocking open every fleet tool needs.

MARKER-READ-1216 (COORD, after PR #90): the same bug class was fixed FOUR times on one predicate -- PR #63 hardened the guard's marker read three
weeks ago, then ot_sweep's copy reintroduced a bare open() and needed two more fixes in one review round (a FIFO hang and a UnicodeDecodeError that
killed the pass) plus two of its own (a '%' in a path, a non-directory entry).  Per-site discipline failed every time, so the four rules live here
instead, with one test file:

  1. FIFO / non-regular rule   -- open_regular: O_NONBLOCK, then fstat the DESCRIPTOR.  A FIFO at the marker path blocks a bare open() FOR EVER
                                  (epyc10 39-minute hang, PR #63) and no scan cap saves the caller: a cap is checked between steps, never inside a
                                  blocked open().  A marker that cannot be read is PRESENT, never absent.
  2. byte rule                 -- text reads carry errors="replace", so a non-UTF-8 marker can never raise UnicodeDecodeError out of a caller.
                                  ot_sweep raised it out of run() and killed the pass while ot_delete_guard read the very same file as a valid
                                  explicit marker: two readers of one file disagreeing about whether it is a marker at all.
  3. non-directory rule        -- read_marker_in(d) answers ABSENT for a path that is not a directory (a lane entry can be a plain file or a
                                  symlink), instead of letting os.walk / open report it as an error the caller then reads as "cannot tell".
  4. message rule              -- cannot_tell() formats a refusal with ONE format application, because a path may itself contain '%' (an entry
                                  named 100%done made a pre-built template raise TypeError out of the protective path).

Read with read_marker_line / read_marker_in; never with a bare open().  test_ot_marker.py mutation-tests each rule and has a DISCOVERY test that
fails when any call site reads a marker without coming through here -- a fifth site is exactly how this recurs."""
import os
import re
import stat as _stat

KEEP_MARK = ".ot-keep-until"
KEEP_MAX_S = 48 * 3600           # the marker never protects for more than 48 h from its own mtime (disk never blocks, OWNER 12-06)

OK, ABSENT, UNREADABLE = "ok", "absent", "unreadable"     # read_marker_line states

# keep_renew's own AUTO marker (PR-REVIEW-190 B2): the guard's tag (ot_delete_guard._AUTO_TAG, same pattern, pinned equal by test_keep_renew_autoscope_1217) AND the
# auto phrase.  A human marker that merely mentions keep_renew or "new lane-root entry" is not one.
AUTO_TAG = re.compile(r"\[FLEET (?:keep_renew:|R41 renewed expired marker)")
AUTO_PHRASE = "new lane-root entry"


def is_auto_marker(line):
    """True for the marker keep_renew itself writes on a new lane-root entry (both the guard tag and the auto phrase)"""
    line = line or ""
    return bool(AUTO_TAG.search(line)) and AUTO_PHRASE in line


class NotRegular(OSError):
    """the path is not (a symlink to) a regular file: a protective record that cannot be read is PROTECTED, never absent"""


def open_regular(path, text=False, buffering=-1):
    """open a tree path for reading without ever blocking: O_NONBLOCK (symlinks ARE followed: a symlinked record still protects), then fstat the
    descriptor and refuse anything that is not a regular file (a FIFO swapped in after a stat check would otherwise block open() for ever:
    epyc10 39-minute hang).  Raises NotRegular (an OSError) for a FIFO / socket / device / directory."""
    fd = os.open(path, os.O_RDONLY | os.O_NONBLOCK | getattr(os, "O_CLOEXEC", 0))
    try:
        if not _stat.S_ISREG(os.fstat(fd).st_mode):
            raise NotRegular(22, "not a regular file", path)
        return os.fdopen(fd, "r", errors="replace") if text else os.fdopen(fd, "rb", buffering=buffering)
    except BaseException:
        os.close(fd)
        raise


def read_marker_line(mp):
    """-> (first line, mtime, state) of the marker file at mp.  state is OK, ABSENT (no such file) or UNREADABLE (present but a FIFO / socket /
    device / directory, or unreadable: the caller must treat it as "cannot tell", never as "no marker").  Never blocks, never raises."""
    try:
        fh = open_regular(mp, text=True)
    except FileNotFoundError:
        return None, None, ABSENT
    except OSError:
        try:
            return None, os.lstat(mp).st_mtime, UNREADABLE       # NotRegular / permission: PRESENT, and we still know when it appeared
        except OSError:
            return None, None, UNREADABLE
    with fh:
        try:
            line = fh.readline()                                 # errors="replace": bytes cannot raise out of here (rule 2)
        except OSError:
            return None, None, UNREADABLE
    try:
        return line, os.path.getmtime(mp), OK
    except OSError:
        return line, None, OK                                    # raced away after the read; the line itself is still what it said


def is_marker_dir(d):
    """rule 3, the one place that decides whether a path can hold a marker at all: a plain file or a symlink cannot.  Callers that walk a tree ask
    this before walking (os.walk reports a non-directory through onerror as NotADirectoryError, which must not read as "cannot tell"); callers that
    read one directory's marker get the same answer through read_marker_in.  A mode-000 DIRECTORY is still a marker dir -- isdir stats it through the
    readable parent -- and is caught when the read or the walk fails."""
    return os.path.isdir(d) and not os.path.islink(d)


def read_marker_in(d):
    """read_marker_line for the marker OF directory d.  A path that is not a directory holds no marker (rule 3): ABSENT, not an error."""
    if not is_marker_dir(d):
        return None, None, ABSENT
    return read_marker_line(os.path.join(d, KEEP_MARK))


def cannot_tell(mp, what, suffix="(retried next pass)"):
    """one refusal wording for every "present but cannot be read" case, formatted in ONE application so a '%' in the path cannot raise (rule 4).
    Worded as the guard's own scan refusals so ot_sweep._cls classes it as scan-unfinished rather than as a keep marker."""
    return "keep-marker scan failed (%s): cannot tell whether %s holds it %s" % (what, mp, suffix)
