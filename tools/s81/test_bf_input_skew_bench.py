"""the BF input skew regression (bf_input_skew_bench.py) still fits the bench it patches, and keeps its red and green cases"""
import shutil
from pathlib import Path

import bf_input_skew_bench as B


def test_patch_applies_to_the_current_bench(tmp_path):
    for f in ('rtl/dsrom_sys/s81_die_bind/test/bf_die_pair_static.sv', 'tools/s81/bf_txn_bench.py'):
        (tmp_path / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(B.ROOT / f, tmp_path / f)
    B.patch(str(tmp_path))
    t = (tmp_path / 'rtl/dsrom_sys/s81_die_bind/test/bf_die_pair_static.sv').read_text()
    assert '.xb(xb_k)' in t and '$value$plusargs("GB=%d",GB)' in t
    assert 'XGOBF wrong=' in (tmp_path / 'tools/s81/bf_txn_bench.py').read_text()


def test_copied_sources_exist():
    assert [d for d in B.COPY if not (Path(B.ROOT) / d).is_dir()] == []


def test_every_rule_has_its_failing_case():
    red = {k for k, (_, wrong, _) in B.CASES.items() if wrong}
    assert {'x_late_new_programme', 'x_late_old_programme', 'x2_data_late', 'xab_data_late'} <= red
    assert not {'aligned', 'x_and_go_later', 'x_late_new_programme_go_bf_on_time'} & red
