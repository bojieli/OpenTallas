[ "$(id -u)" = 1000 ] && [ -n "${OT_HEAVY_UNIT:-}" ] || { echo 'use ot-run with the private route directory' >&2; exit 2; }
[ "$(command -v docker)" = /usr/local/lib/ot-heavy/bin/docker ] || { echo 'fleet Docker shim missing at admission' >&2; exit 2; }
