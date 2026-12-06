"""Run the pinned kit sign-off with a read-only tap observation in both STA sessions."""

from pathlib import Path
import sys


def with_observers(session_tcl, taps, hold):
    def session(corner, *args, **kwargs):
        tcl = session_tcl(corner, *args, **kwargs)
        anchor = "so PAIR_DONE 1\n"
        if corner not in ("tt", "ff") or tcl.count(anchor) != 1:
            raise ValueError("The pinned sign-off session has no unique pair report anchor")
        if corner == "ff":
            hold_anchor = "# ---- DRV ----\n"
            if tcl.count(hold_anchor) != 1 or tcl.index(hold_anchor) >= tcl.index(anchor):
                raise ValueError("The pinned sign-off session has no pre-skew hold anchor")
            tcl = tcl.replace(hold_anchor, hold + "\n" + hold_anchor, 1)
        return tcl.replace(anchor, taps + "\n" + anchor, 1)

    return session


def main():
    kit = Path(sys.argv.pop(1)).resolve()
    sys.path.insert(0, str(kit))
    import signoff

    scripts = Path(__file__).parent
    taps = (scripts / "routed_taps.tcl").read_text()
    hold = (scripts / "routed_hold.tcl").read_text()
    signoff.session_tcl = with_observers(signoff.session_tcl, taps, hold)
    return signoff.main()


if __name__ == "__main__":
    sys.exit(main())
