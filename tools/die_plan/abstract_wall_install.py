"""Install wall views into a kit's macros/ dir and re-stamp the core GDS record's view_lef(+_sha256).
No supported re-stamp tool existed (core_view_sha.py only checks); the SHA is the sha256 of the installed view LEF, as core_gds_pack writes it.
usage: abstract_wall_install.py KIT_MACROS_DIR WALL_LEF_DIR [master ...]"""
import glob
import hashlib
import json
import os
import shutil
import sys


def install(macros, src, only=()):
    done = []
    for f in sorted(glob.glob(os.path.join(src, "*.lef"))):
        m = os.path.basename(f)[:-4]
        if only and m not in only:
            continue
        dst = os.path.join(macros, m + ".lef")
        shutil.copy(f, dst)
        jp = os.path.join(macros, m + ".gds.json")
        j = json.load(open(jp))
        j.setdefault("view_lef_sha256_before_wall", j.get("view_lef_sha256"))
        j["view_lef"] = dst
        j["view_lef_sha256"] = hashlib.sha256(open(dst, "rb").read()).hexdigest()
        json.dump(j, open(jp, "w"), indent=1)
        done.append(m)
    return done


if __name__ == "__main__":
    print("\n".join(install(sys.argv[1], sys.argv[2], sys.argv[3:])))
