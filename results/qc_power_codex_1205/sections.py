import hashlib, json, subprocess, sys
from pathlib import Path
def sections(f):
    active = None
    result = {}
    for line in f:
        if active:
            digest, count = result[active]
            digest.update(line)
            result[active][1] = count + 1
            if line.strip() == b"END " + active:
                active = None
        elif line.startswith((b"NETS ", b"PINS ", b"COMPONENTS ")):
            active = line.split()[0]
            result[active] = [hashlib.sha256(line), 1]
    if active or set(result) != {b"COMPONENTS", b"NETS", b"PINS"}:
        raise ValueError("incomplete DEF sections")
    return {key.decode(): [d.hexdigest(), n] for key, (d,n) in result.items()}
with subprocess.Popen(["zstd", "-dc", sys.argv[1]], stdout=subprocess.PIPE) as proc:
    seed=sections(proc.stdout)
if proc.returncode:
    raise ValueError("could not read signed DEF")
with Path(sys.argv[2]).open("rb") as f:
    eco=sections(f)
print(json.dumps(dict(seed=seed,eco=eco,equal=seed==eco),indent=1))
raise SystemExit(int(seed!=eco))
