"""Bind the measured TT and FF tap rows to the exact final-route inputs."""

import hashlib
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tap_sink_receipt import record as record_tap_sinks


def text(path):
    return path.read_text(errors="replace") if path.is_file() else ""


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def tap_witness(out, so, rec):
    base = out / "kit/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base"
    corner_witness = {}
    tap_scope = {}
    for name in ("tt", "ff"):
        c = (rec.get("corners") or {}).get(name, {})
        session = so.parent/name/"session.tcl"
        log = so.parent/name/"sta.log"
        program = text(session)
        corner_log = text(log)
        measured = re.findall(r" (clk(?:_t[0-9]+|_c[0-9]+)?)=-?[0-9.]+\(", next(
            (line for line in corner_log.splitlines() if line.startswith("OT_TAP_RC mean(min-max,sinks):")), ""))
        sites = dict((row[0], row[1:]) for row in re.findall(
            r"^SVCRT_TAP_SITE (\S+) (-?\d+) (-?\d+) (-?\d+) (-?\d+)$", corner_log,re.M))
        site_units = re.search(r"^SVCRT_TAP_DONE (\d+)$", corner_log,re.M)
        if site_units:
            tap_scope[name] = record_tap_sinks(out, so.parent/name, measured, sites)
        required = (base/"6_final.odb",base/"6_final.spef",base/"6_final.sdc")
        if (c.get("done") is True and c.get("rc") == 0 and not c.get("errors")
                and c.get("parasitics") == "spef" and measured and site_units
                and tap_scope[name]["valid"]
                and len(set(measured)) == len(measured) and set(measured) <= set(sites)
                and "read_db /base/6_final.odb" in program
                and "read_spef /base/6_final.spef" in program
                and "set_propagated_clock [all_clocks]" in program
                and all(f.is_file() and log.stat().st_mtime_ns >= f.stat().st_mtime_ns for f in required)):
            corner_witness[name] = {"basis":"EXTRACTED", "tap_rows":len(measured),
                                    "tap_sites_dbu":{p:sites[p] for p in sorted(measured)},
                                    "dbu_per_um":int(site_units[1]), "log_sha256":sha(log),
                                    "session_sha256":sha(session)}
    return corner_witness, tap_scope


def main(out):
    kit = out / "kit"
    sys.path.insert(0, str(kit))
    from clock_period import core_clock_period
    from signoff_profile import internal_hold_measurement, metrics

    so = kit / "signoff/signoff.json"
    rec = json.loads(so.read_text())
    _, tt, ff, ff_source = metrics(rec)
    hold = internal_hold_measurement(rec)
    corner_witness, tap_scope = tap_witness(out, so, rec)
    extracted = set(corner_witness) == {"tt", "ff"}
    base = kit / "run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base"
    period = core_clock_period(base / "6_final.sdc")
    result = {
        "basis": "EXTRACTED" if extracted else None,
        "period_ps": period,
        "tt_setup_ps": tt,
        "ff_internal_hold_ps": ff,
        "ff_source": ff_source,
        "internal_hold": hold,
        "passes_timing": bool(extracted and period == 833.0 and hold["complete"]
                              and tt is not None and tt >= -42 and ff is not None and ff >= 0),
        "corner_tap_witness": corner_witness,
        "corner_tap_sink_records": tap_scope,
    }
    output = out / "provenance/stage2-timing.json"
    temporary = output.with_suffix(".tmp")
    temporary.write_text(json.dumps(result, indent=2) + "\n")
    temporary.replace(output)
    print(f"SVCRT_STAGE2_TIMING basis={result['basis']} period_ps={period} "
          f"tt={tt} ff_internal={ff} passes_timing={result['passes_timing']}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
