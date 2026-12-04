#!/usr/bin/env python3
"""AUTOLOOP adapter of the S81 head die (HEAD).  See dieplan.py.  The lag feeds the HEAD plan latency table that the form
gate's LATCHECK reads (never bypassed)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dieplan  # noqa: E402

DIE = dieplan.Die('HEAD', 'head')

if __name__ == '__main__':
    sys.exit(dieplan.main(DIE))
