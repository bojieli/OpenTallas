"""BIND-ZST 12-25 (COORD): one reader for the two big files of a finished bind, OUT/asbuilt.json and OUT/bind_sinks.json.

Old binds hold FILE.zst (disk relief, tools/fleet) or FILE.gz (packaged cached elaborations) instead of FILE.  A reader that asks only for FILE takes a packed
bind for a bind without that file and skips its check in silence.  Every reader goes through this module:

  exists(p)       the content is there in any form (plain, .zst, .gz).  Never use Path.is_file() for these two files to decide whether a check runs.
  load(p)         the parsed JSON.  The plain file wins; if it is damaged (cut off, empty, no JSON) a packed form replaces it, with a line on stderr.
                  Nothing there -> Missing (a FileNotFoundError).  Every form damaged -> Damaged (a ValueError).  load(p, None) -> None only when no form exists.
  open_bytes(p)   the same choice as a binary stream (no unpacked copy on disk or in memory); a cut-off archive raises Damaged at its end, never a short read.
  sha256(p)       sha256 of the unpacked content, so it equals the sha of the plain file.
  plain(p)        a real unpacked file for a caller that needs a path (mmap, a link, a tool): FILE itself, else a temporary copy (OT_UNPACK_DIR, else TMPDIR)
                  that is removed when this process ends.  Refuses when the disk has no room.  Never writes into the bind folder.
A tool that only copies or links binds takes every form: forms(p).
The .zst is read with the zstd program; without it the reader stops and says so.  Used from shell: bind_files.py cat|exists|sha256 FILE."""
import atexit
import gzip
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PACKED = (".zst", ".gz")


class Missing(FileNotFoundError):
    """the file exists in no form"""


class Damaged(ValueError):
    """no form of the file can be read to its end"""


def _name(p):
    p = str(p)
    return next((p[:-len(s)] for s in PACKED if p.endswith(s)), p)


def forms(p):
    """the existing forms of FILE, best first: plain, .zst, .gz (p may name any of them).  A dangling link raises: the content was there and is lost."""
    out = []
    for q in (_name(p), *(_name(p) + s for s in PACKED)):
        if os.path.isfile(q):
            out.append(Path(q))
        elif os.path.islink(q):
            raise Missing(f"{q} is a link to a missing file ({os.readlink(q)}); look for the target's .zst")
    return out


def exists(p):
    return bool(forms(p))


def _need(p):
    f = forms(p)
    if not f:
        raise Missing(f"{_name(p)}: not there, neither plain nor as .zst or .gz")
    return f


def whole(p):
    """a cheap look at a plain JSON object: starts with { and ends with } (a cut-off or empty file does not)"""
    try:
        with open(p, "rb") as f:
            head = f.read(4096).lstrip()
            f.seek(max(0, os.path.getsize(p) - 4096))
            return head[:1] == b"{" and f.read().rstrip()[-1:] == b"}"
    except OSError:
        return False


class _Zst(io.RawIOBase):
    """zstd -dc FILE as a stream; a non-zero exit at the end is Damaged, not an end of file"""

    def __init__(self, path):
        exe = shutil.which("zstd")
        if not exe:
            raise RuntimeError(f"{path}: the zstd program is missing on this host, the file cannot be read")
        self.path = path
        self.err = tempfile.TemporaryFile()
        with open(path, "rb") as f:                   # as its input: given a name, zstd refuses a symbolic link (binds and kits link these files)
            self.p = subprocess.Popen([exe, "-dcq", "--long=31"], stdin=f, stdout=subprocess.PIPE, stderr=self.err)

    def readable(self):
        return True

    def readinto(self, b):
        n = self.p.stdout.readinto(b)
        if not n and self.p.wait():
            self.err.seek(0)
            raise Damaged(f"{self.path}: zstd cannot unpack it (exit {self.p.returncode}): {self.err.read(300).decode(errors='replace').strip()}")
        return n

    def close(self):
        if not self.closed:
            self.p.stdout.close()
            if self.p.poll() is None:
                self.p.kill()
            self.p.wait()
            self.err.close()
        super().close()


class _Gz(io.RawIOBase):
    def __init__(self, path):
        self.path, self.f = path, gzip.open(path, "rb")

    def readable(self):
        return True

    def readinto(self, b):
        try:
            d = self.f.read(len(b))
        except (EOFError, OSError) as e:
            raise Damaged(f"{self.path}: gzip cannot unpack it: {e}") from e
        b[:len(d)] = d
        return len(d)

    def close(self):
        self.f.close()
        super().close()


def _stream(q):
    q = Path(q)
    if q.suffix == ".zst":
        return io.BufferedReader(_Zst(q), 1 << 20)
    if q.suffix == ".gz":
        return io.BufferedReader(_Gz(q), 1 << 20)
    return open(q, "rb")


def _say(bad, q):
    print(f"BIND-FILES {bad} is damaged, reading {q} instead", file=sys.stderr, flush=True)


def _candidates(p):
    """the forms worth reading: a plain file that is visibly cut off steps back when a packed form exists; alone it is Damaged"""
    f = _need(p)
    if f[0].suffix not in PACKED and not whole(f[0]):
        if len(f) == 1:
            raise Damaged(f"{f[0]}: not a whole JSON object (empty or cut off), and no packed form beside it")
        _say(f[0], f[1])
        f = f[1:]
    return f


def open_bytes(p):
    return _stream(_candidates(p)[0])


def open_text(p):
    return io.TextIOWrapper(open_bytes(p), encoding="utf-8")


_RAISE = object()


def load(p, default=_RAISE):
    if default is not _RAISE and not exists(p):
        return default
    f = _candidates(p)
    errs = []
    for i, q in enumerate(f):
        try:
            with _stream(q) as s:
                return json.loads(s.read())
        except ValueError as e:                    # JSONDecodeError, UnicodeDecodeError, Damaged
            errs.append(f"{q}: {type(e).__name__} {str(e)[:200]}")
            if i + 1 < len(f):
                _say(q, f[i + 1])
    raise Damaged("; ".join(errs))


def sha256(p):
    h = hashlib.sha256()
    with open_bytes(p) as s:
        for b in iter(lambda: s.read(8 << 20), b""):
            h.update(b)
    return h.hexdigest()


def supersede(p):
    """after a tool wrote FILE anew: a .zst / .gz beside it holds older content, and a reader must never fall back to it.  Renamed to *.superseded, not deleted"""
    for q in (_name(p) + x for x in PACKED):
        if os.path.lexists(q):
            os.replace(q, q + ".superseded")


_TMP = {}


def _drop():
    for d, pid in _TMP.pop("dirs", []):
        if pid == os.getpid():                     # a forked child must not remove its parent's copy
            shutil.rmtree(d, ignore_errors=True)


def plain(p):
    q = _candidates(p)[0]
    if q.suffix not in PACKED:
        return q
    st = q.stat()
    key = (str(q.resolve()), st.st_size, st.st_mtime_ns)
    if key in _TMP and _TMP[key].is_file():
        return _TMP[key]
    if "dirs" not in _TMP:
        _TMP["dirs"] = []
        atexit.register(_drop)
    d = Path(tempfile.mkdtemp(prefix="bind_files_", dir=os.environ.get("OT_UNPACK_DIR") or None))
    _TMP["dirs"].append((d, os.getpid()))
    out = d / Path(_name(q)).name
    with _stream(q) as s, open(out, "wb") as f:
        for b in iter(lambda: s.read(8 << 20), b""):
            if shutil.disk_usage(d).free < len(b) + (2 << 30):
                raise OSError(f"no room to unpack {q} in {d} (2 GB must stay free): set OT_UNPACK_DIR to a larger disk")
            f.write(b)
    _TMP[key] = out
    return out


def main(argv):
    if len(argv) != 2 or argv[0] not in ("cat", "exists", "sha256"):
        print("usage: bind_files.py cat|exists|sha256 FILE", file=sys.stderr)
        return 2
    try:
        if argv[0] == "exists":
            return 0 if exists(argv[1]) else 1
        if argv[0] == "sha256":
            print(sha256(argv[1]))
            return 0
        with open_bytes(argv[1]) as s:
            shutil.copyfileobj(s, sys.stdout.buffer, 8 << 20)
        sys.stdout.buffer.flush()
        return 0
    except (OSError, ValueError, RuntimeError) as e:
        print(f"BIND-FILES ERROR {e}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
