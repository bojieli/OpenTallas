"""Make an active controller visible to the host's live-directory delete guard."""
import select
import shlex
import subprocess
from contextlib import contextmanager


class WorkDirectoryUnavailable(OSError):
    pass


@contextmanager
def hold_directory(command_argv, directory, *, ready_timeout=30):
    """Keep a live cwd until the controller closes its pipe."""
    # The delete guard sees this cwd even if the source host never runs the job.
    # Closing the client's pipe, including on exit, releases the remote process.
    command = f"cd -- {shlex.quote(directory)} && printf R && exec cat >/dev/null"
    try:
        holder = subprocess.Popen(command_argv(command), stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    except OSError as exc:
        raise WorkDirectoryUnavailable(f"{directory}: {exc}") from exc
    with holder:
        try:
            ready, _, _ = select.select([holder.stdout], [], [], ready_timeout)
            if not ready or holder.stdout.read(1) != b"R" or holder.poll() is not None:
                raise WorkDirectoryUnavailable(f"{directory}: no live work-directory acknowledgement")
            yield holder
        finally:
            holder.stdin.close()
            try:
                holder.wait(timeout=10)
            except subprocess.TimeoutExpired:
                holder.kill()
                holder.wait()
