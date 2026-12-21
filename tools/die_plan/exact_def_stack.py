"""Opt-in route/finish export of a block abstract using a single final ODB.

Use on ASAP7 block views with a blanket LEF and signal pins on M4-M7.
Run inside the kit container after do-generate_abstract. Keep the original
LEF intact on refusal, including missing cuts or no added pin metal.
"""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def export(kit):
    # A failed re-export must not leave a previous run's success receipt.
    published = kit / "abstract_exact_receipt.json"
    published.unlink(missing_ok=True)
    # One block export per kit. Never mix checkpoint trees or guess a view.
    db, = kit.glob("run/results/asap7/*/base/6_final.odb")
    view, = db.parent.glob("*.lef")
    if view.is_symlink() or db.is_symlink():
        raise ValueError("expected local final ODB and LEF")
    source_sha = sha(db)
    with tempfile.TemporaryDirectory(dir=view.parent) as tmp, (kit / "abstract_exact.log").open("w") as log:
        work = Path(tmp)

        def run(*args, **env):
            subprocess.run(args, cwd=work, env={**os.environ, **env}, stdout=log,
                           stderr=subprocess.STDOUT, check=True)

        # Keep user-supplied path components out of Tcl.
        (work / "input.odb").symlink_to(db)
        tcl = work / "export.tcl"
        tcl.write_text("read_db input.odb\nwrite_def signed.def\nwrite_abstract_lef -bloat_factor 0 b0.lef\n")
        run("openroad", "-threads", "1", "-no_init", "-exit", tcl)
        exact = kit / "abstract_exact.py"
        cuts = work / "cuts.json"
        run("openroad", "-threads", "1", "-python", "-no_init", "-exit", exact, AE_CUTS_ODB=str(db), AE_CUTS_OUT=str(cuts))
        stack = work / "pin_stack.json"
        run(sys.executable, "-I", kit / "pinstack_def.py", "signed.def", stack)
        out = work / "formed.lef"
        receipt = work / "receipt.json"
        run(sys.executable, "-I", exact, "form", "--base", view, "--detail", "b0.lef", "--out", out,
            "--receipt", receipt, "--cuts", cuts, "--require-cuts", "--pin-stack", stack)
        data = json.loads(receipt.read_text())
        if data["verdict"] != "OK" or not data.get("pin_stack_rects"):
            raise ValueError("no exact pin stacks formed")
        if sha(db) != source_sha or sha(view) != data["base_sha256"] or sha(out) != data["out_sha256"]:
            raise ValueError("abstract inputs or output changed during export")
        blanket = view.with_suffix(".lef.blanket")
        (work / "blanket").write_bytes(view.read_bytes())
        (work / "blanket").replace(blanket)
        cut_file = kit / "abstract_exact_cuts.json"
        stack_file = kit / "abstract_exact_pin_stack.json"
        data.update(base=str(blanket), cuts=str(cut_file), pin_stack=str(stack_file),
                    pin_stack_sha256=sha(stack), odb_sha256=source_sha)
        receipt.write_text(json.dumps(data, indent=1))
        cuts.replace(cut_file)
        stack.replace(stack_file)
        out.replace(view)
        receipt.replace(published)
    print("ABSTRACT_EXACT rc 0", view)


if __name__ == "__main__":
    export(Path(__file__).resolve().parent)
