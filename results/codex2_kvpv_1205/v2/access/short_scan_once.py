"""Permit the serial readback and independent scanner to reuse one scan of the same ODB."""
import fcntl
import hashlib
import json
import os
import runpy
from pathlib import Path

report=Path(os.environ['SS_OUT'])
database=Path(os.environ['SS_DB'])
with Path('/w/short_scan.lock').open('a') as lock:
    fcntl.flock(lock.fileno(),fcntl.LOCK_EX)
    h=hashlib.sha256()
    with database.open('rb') as f:
        for chunk in iter(lambda:f.read(1<<20),b''):
            h.update(chunk)
    identity=h.hexdigest()
    receipt=Path('/w/short_scan_odb.sha256')
    if not (receipt.exists() and receipt.read_text().strip()==identity and report.exists()):
        runpy.run_path('/v2/stock_short_scan.py',run_name='__main__')
        assert json.loads(report.read_text())['shapes']>0
        receipt.write_text(identity+'\n')
    else:
        print('Reusing complete all-layer report bound to ODB',identity)
