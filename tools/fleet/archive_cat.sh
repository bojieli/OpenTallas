#!/bin/sh
# archive_cat.sh PATH...  -> the PLAIN bytes of each archive file: PATH if it exists, else PATH.zst through zstd -dc.
# For readers of a view .lib (a new export stores <name>.lib.zst, COORD 12-23); the sha256 of the output is the one in MANIFEST.json.
# Run on the archive host, or: ssh agidock sh -s PATH < archive_cat.sh   (sh -s passes PATH as $1).
rc=0
for p in "$@"; do
    if [ -f "$p" ]; then cat -- "$p" || rc=1
    elif [ -f "$p.zst" ]; then zstd -dc -- "$p.zst" || rc=1
    else echo "archive_cat: neither $p nor $p.zst exists" >&2; rc=1; fi
done
exit $rc
