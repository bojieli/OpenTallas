"""The copied service sources equal their originals, and every kind of drift is refused."""
import importlib.util
import shutil
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
_s = importlib.util.spec_from_file_location('check_body_copies', Path(__file__).with_name('check_body_copies.py'))
C = importlib.util.module_from_spec(_s)
_s.loader.exec_module(C)


@pytest.fixture
def tree(tmp_path):
    for src, _, copy, _ in C.COPIES:
        for f in (src, copy):
            (tmp_path / f).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / f, tmp_path / f)
    return tmp_path


def test_repository_copies_are_equal():
    assert C.differences(ROOT) == []


@pytest.mark.parametrize('n', range(len(C.COPIES)))
@pytest.mark.parametrize('side', (0, 2))
def test_changed_line_inside_the_module_is_refused(tree, n, side):
    f = tree / C.COPIES[n][side]
    t = f.read_text()
    i = t.index('\nmodule ' + C.COPIES[n][1])
    j = t.index('always @(posedge', i)
    f.write_text(t[:j] + 'always @(negedge' + t[j + len('always @(posedge'):])
    d = C.differences(tree)
    assert len(d) == 1 and C.COPIES[n][2] in d[0]


@pytest.mark.parametrize('n', range(len(C.COPIES)))
def test_changed_macro_before_the_module_is_refused(tree, n):
    f = tree / C.COPIES[n][0]
    t = f.read_text()
    i = t.index('\nmodule ' + C.COPIES[n][1])
    f.write_text(t[:i] + '\n`define DRIFT 1' + t[i:])
    assert len(C.differences(tree)) == 1


def test_extra_define_in_the_copy_is_refused(tree):
    f = tree / C.COPIES[0][2]
    f.write_text('`define OT_SVC_SOMETHING\n' + f.read_text())
    assert len(C.differences(tree)) == 1
