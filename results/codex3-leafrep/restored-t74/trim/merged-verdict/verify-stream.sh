#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
lane=$(dirname "$(dirname "$PWD")")
native=$(sed -n 's/^EVIDENCE_OUTPUT=//p' ../trimmed-merged.otrun.log)/merged
test -s "$native/beol.lydrc"
normalizer="$lane/merged-cache-proof/normalize_gds"
test -x "$normalizer"
stage() {
    local role=$1
    if cmp -s "$PWD/$role.gds" "$native/$role.gds"; then
        printf '%s BYTE_IDENTICAL\n' "$role"
        return
    fi
    "$normalizer" "$PWD/$role.gds" | sha256sum | cut -d ' ' -f 1 > "$role.delta.normalized.sha256"
    "$normalizer" "$native/$role.gds" | sha256sum | cut -d ' ' -f 1 > "$role.native.normalized.sha256"
    cmp "$role.delta.normalized.sha256" "$role.native.normalized.sha256"
    printf '%s NORMALIZED_IDENTICAL %s\n' "$role" "$(cat "$role.native.normalized.sha256")"
}
stage macros_only & macro=$!
stage parent_only & parent=$!
stage merged & merged=$!
wait "$macro"
wait "$parent"
wait "$merged"
