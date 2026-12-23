"""LINT-CACHE: the yosys lint step is reused only when every input is identical and only a PASS is stored."""
import json
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rtl_lint


FAKE = """#!/bin/sh
# fake yosys: counts runs, writes the write_json files the script names, exit code from the FAKE_RC file
echo run >> "{count}"
for last; do :; done
grep '^write_json' "$last" | while read c p; do echo '{{"ok":1}}' > "{kit}${{p#/work}}"; done
echo "Warning: fake log $(cat {kit}/rtl/demo.sv | wc -c)"
exit $(cat "{rc}" 2>/dev/null || echo 0)
"""


@pytest.fixture
def env(tmp_path, monkeypatch):
    kit = tmp_path / 'kit'
    (kit / 'rtl').mkdir(parents=True)
    (kit / 'macros').mkdir()
    (kit / 'config.mk').write_text('export DESIGN_NAME = demo\nexport VERILOG_FILES = /work/rtl/demo.sv\n')
    (kit / 'rtl' / 'demo.sv').write_text('`include "inc.svh"\nmodule demo; endmodule\n')
    (kit / 'rtl' / 'inc.svh').write_text('`define X 1\n')
    count = tmp_path / 'count'
    rc = tmp_path / 'rc'
    fake = tmp_path / 'fake_yosys'
    fake.write_text(FAKE.format(count=count, kit=kit, rc=rc))
    fake.chmod(0o755)
    cache = tmp_path / 'cache'
    cache.mkdir()
    monkeypatch.setenv(rtl_lint.CACHE_ENV, str(cache))

    class E:
        pass
    e = E()
    e.kit, e.fake, e.cache, e.count, e.rc = kit, fake, cache, count, rc
    e.runs = lambda: len(count.read_text().split()) if count.exists() else 0
    e.lint = lambda: (rtl_lint.run(kit, str(fake)), json.loads((kit / 'rtl_lint.json').read_text()))[1]
    return e


def test_off_by_default_runs_every_time_and_adds_no_field(env, monkeypatch):
    monkeypatch.delenv(rtl_lint.CACHE_ENV)
    assert env.lint().get('lint_cache') is None
    assert env.lint().get('lint_cache') is None
    assert env.runs() == 2


def test_pass_is_stored_then_reused_with_a_receipt(env):
    first = env.lint()
    assert first['verdict'] == 'PASS' and first['lint_cache']['status'] == 'STORED' and env.runs() == 1
    log = (env.kit / 'rtl_lint.log').read_text()
    (env.kit / 'rtl_lint.log').unlink()
    second = env.lint()
    rec = second['lint_cache']
    assert second['verdict'] == 'PASS' and env.runs() == 1, 'reused: yosys did not run again'
    assert rec['status'] == 'REUSED' and rec['key'] == first['lint_cache']['key']
    assert len(rec['entry_sha256']) == 64 and rec['reused_from'].endswith(rec['key']), rec
    assert (env.kit / 'rtl_lint.log').read_text() == log


def test_one_changed_byte_in_an_included_file_runs_again(env):
    env.lint()
    (env.kit / 'rtl' / 'inc.svh').write_text('`define X 2\n')
    assert env.lint()['lint_cache']['status'] == 'STORED' and env.runs() == 2


def test_one_changed_byte_in_a_source_runs_again(env):
    env.lint()
    (env.kit / 'rtl' / 'demo.sv').write_text('`include "inc.svh"\nmodule demo; endmodule \n')
    assert env.lint()['lint_cache']['status'] == 'STORED' and env.runs() == 2


def test_changed_parameter_or_define_runs_again(env):
    env.lint()
    cfg = env.kit / 'config.mk'
    cfg.write_text(cfg.read_text() + 'export VERILOG_TOP_PARAMS = W 8\n')
    assert env.lint()['lint_cache']['status'] == 'STORED' and env.runs() == 2
    cfg.write_text(cfg.read_text() + 'export VERILOG_DEFINES = -DNARROW\n')
    assert env.lint()['lint_cache']['status'] == 'STORED' and env.runs() == 3


def test_changed_yosys_binary_runs_again(env):
    env.lint()
    env.fake.write_text(env.fake.read_text() + '# a different build\n')
    assert env.lint()['lint_cache']['status'] == 'STORED' and env.runs() == 2


def test_changed_lint_script_runs_again(env, monkeypatch, tmp_path):
    env.lint()
    other = tmp_path / 'other_lint.py'
    other.write_text('# another version\n')
    monkeypatch.setattr(rtl_lint, '__file__', str(other))
    assert env.lint()['lint_cache']['status'] == 'STORED' and env.runs() == 2


@pytest.mark.parametrize('victim', ['log.txt', 'entry.json'])
def test_truncated_cache_entry_runs_again(env, victim):
    key = env.lint()['lint_cache']['key']
    f = env.cache / key[:2] / key / victim
    f.write_bytes(f.read_bytes()[:-5])
    assert env.lint()['lint_cache']['status'] == 'STORED' and env.runs() == 2
    assert env.lint()['lint_cache']['status'] == 'REUSED', 'the replaced entry is valid again'


def test_missing_entry_file_runs_again(env):
    key = env.lint()['lint_cache']['key']
    (env.cache / key[:2] / key / 'log.txt').unlink()
    assert env.lint()['lint_cache']['status'] == 'STORED' and env.runs() == 2


def test_fail_is_never_cached(env):
    env.rc.write_text('1')
    first = env.lint()
    assert first['verdict'] == 'FAIL' and first['lint_cache']['status'] == 'RUN'
    assert not list(env.cache.rglob('entry.json')), 'a FAIL left an entry'
    env.lint()
    assert env.runs() == 2
    env.rc.write_text('0')
    assert env.lint()['lint_cache']['status'] == 'STORED' and env.runs() == 3


def test_missing_or_unreadable_input_runs_the_lint(env):
    (env.kit / 'rtl' / 'inc.svh').unlink()
    ys = env.kit / 'rtl_lint.ys'
    ys.write_text(rtl_lint.script(env.kit))
    receipt = {}
    rtl_lint.yosys_step(env.kit, ys, str(env.fake), receipt)
    assert receipt['lint_cache']['status'] == 'RUN' and 'not found' in receipt['lint_cache']['reason']
    assert env.runs() == 1
    (env.kit / 'rtl' / 'inc.svh').write_text('`define X 1\n')
    (env.kit / 'rtl' / 'demo.sv').chmod(0)
    if os.access(env.kit / 'rtl' / 'demo.sv', os.R_OK):
        pytest.skip('running as a user that ignores file modes')
    receipt = {}
    rtl_lint.yosys_step(env.kit, ys, str(env.fake), receipt)
    assert receipt['lint_cache']['status'] == 'RUN' and 'no key' in receipt['lint_cache']['reason']


def test_missing_yosys_binary_has_no_key(env):
    ys = env.kit / 'rtl_lint.ys'
    ys.write_text(rtl_lint.script(env.kit))
    with pytest.raises(rtl_lint.Uncacheable, match='yosys binary .* not found'):
        rtl_lint.cache_key(env.kit, ys.read_text(), 'no-such-yosys-binary')


def test_script_with_a_command_the_key_does_not_cover_is_not_cached(env):
    ys = env.kit / 'rtl_lint.ys'
    ys.write_text(rtl_lint.script(env.kit) + 'write_rtlil /work/x.rtlil\n')
    receipt = {}
    rtl_lint.yosys_step(env.kit, ys, str(env.fake), receipt)
    assert receipt['lint_cache']['status'] == 'RUN' and 'not covered' in receipt['lint_cache']['reason']
    assert not list(env.cache.rglob('entry.json'))


def test_write_json_outputs_are_restored_from_the_entry(env):
    ys = env.kit / 'rtl_lint.ys'
    ys.write_text(rtl_lint.script(env.kit) + 'write_json /work/kit_assembly_elaborated.json\n')
    receipt = {}
    assert rtl_lint.yosys_step(env.kit, ys, str(env.fake), receipt)[0] == 0 and receipt['lint_cache']['status'] == 'STORED'
    out = env.kit / 'kit_assembly_elaborated.json'
    body = out.read_text()
    out.unlink()
    receipt = {}
    assert rtl_lint.yosys_step(env.kit, ys, str(env.fake), receipt)[0] == 0
    assert receipt['lint_cache']['status'] == 'REUSED' and out.read_text() == body and env.runs() == 1
    entry = next(env.cache.rglob('out/kit_assembly_elaborated.json'))
    assert entry.stat().st_nlink == 1 and out.stat().st_ino != entry.stat().st_ino, 'copied, not hard linked'
    entry.write_text('{"ok":0}\n')      # a tampered output file
    receipt = {}
    rtl_lint.yosys_step(env.kit, ys, str(env.fake), receipt)
    assert receipt['lint_cache']['status'] == 'STORED' and env.runs() == 2


def test_cache_dir_unusable_never_fails_the_lint(env, monkeypatch, tmp_path):
    blocker = tmp_path / 'afile'
    blocker.write_text('x')
    monkeypatch.setenv(rtl_lint.CACHE_ENV, str(blocker / 'sub'))
    rec = env.lint()
    assert rec['verdict'] == 'PASS' and rec['lint_cache']['status'] == 'RUN'


def test_runner_mounts_the_cache_only_when_asked():
    import gen_phys
    run_kit = gen_phys.RUN_KIT
    assert 'OT_RTL_LINT_CACHE' in run_kit and '/lintcache' in run_kit


@pytest.mark.parametrize('edit', ['key_doc', 'outputs'])
def test_entry_json_rewritten_consistently_but_for_another_input_set_is_a_miss(env, edit):
    """a hand-edited or foreign entry whose own files are intact must still not be reused"""
    ys = env.kit / 'rtl_lint.ys'
    ys.write_text(rtl_lint.script(env.kit) + 'write_json /work/kit_assembly_elaborated.json\n')
    receipt = {}
    rtl_lint.yosys_step(env.kit, ys, str(env.fake), receipt)
    key = receipt['lint_cache']['key']
    meta_file = env.cache / key[:2] / key / 'entry.json'
    meta = json.loads(meta_file.read_text())
    if edit == 'key_doc':
        meta['key_doc']['files']['/work/rtl/demo.sv'] = '0' * 64
    else:
        meta['outputs'] = {}
    meta_file.write_text(json.dumps(meta))
    receipt = {}
    rtl_lint.yosys_step(env.kit, ys, str(env.fake), receipt)
    assert receipt['lint_cache']['status'] == 'STORED' and env.runs() == 2
