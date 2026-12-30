"""A stopped emit must not leave a readable (partial or absent) bind_core_input_pipe.json."""
import json
from pathlib import Path

import pytest

import bind


def test_complete_emit_writes_the_record():
    assert json.loads(bind.core_input_pipe_text({"a.i": 2})) == {"a.i": 2}
    assert bind.core_input_pipe_text({}) is None
    assert bind.core_input_pipe_text(None) is None


@pytest.mark.parametrize("declared", [{"a.i": 2}, {}, None])
def test_stopped_emit_is_unreadable(declared):
    text = bind.core_input_pipe_text(declared, "kv3_x: some emit error")
    assert text is not None and "kv3_x" in text
    with pytest.raises(ValueError):
        json.loads(text)


def test_bind_records_the_stop_and_uses_the_text():
    src = Path(bind.__file__).read_text()
    assert src.index("files = B.emit(out)") < src.index("emit_stop = str(e)")
    assert 'core_input_pipe_text(getattr(B, "core_input_pipe", None), emit_stop)' in src
