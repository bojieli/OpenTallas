#!/usr/bin/env python3
"""AUTOLOOP adapter of the Qwen compute die (QC).  See dieplan.py."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dieplan  # noqa: E402

DIE = dieplan.Die('QC', 'qc', reduction_types=r'cb[fnx]_q\w+')

if __name__ == '__main__':
    sys.exit(dieplan.main(DIE))
