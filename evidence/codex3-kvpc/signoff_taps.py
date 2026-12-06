"""Run the pinned kit sign-off with a read-only tap observation in both STA sessions."""

from pathlib import Path
import sys


def with_tap_rows(session_tcl, observer):
    def session(corner, *args, **kwargs):
        tcl = session_tcl(corner, *args, **kwargs)
        anchor = "so PAIR_DONE 1\n"
        if corner not in ("tt", "ff") or tcl.count(anchor) != 1:
            raise ValueError("The pinned sign-off session has no unique pair report anchor")
        observation = f"set kvpc_routed_corner {corner}\n{observer}\n"
        return tcl.replace(anchor, observation + anchor, 1)

    return session


def main():
    kit = Path(sys.argv.pop(1)).resolve()
    sys.path.insert(0, str(kit))
    import signoff

    observer = Path(__file__).with_name("routed_taps.tcl").read_text()
    signoff.session_tcl = with_tap_rows(signoff.session_tcl, observer)
    return signoff.main()


if __name__ == "__main__":
    sys.exit(main())
