"""kv_boot_v36: the n30 definition is only compiled at the K round trip of the plan."""
import importlib.util
from pathlib import Path

import pytest

s = importlib.util.spec_from_file_location("kv_boot_v36", Path(__file__).with_name("kv_boot_v36.py"))
B = importlib.util.module_from_spec(s)
s.loader.exec_module(B)
OK = dict(OT_KV_BOOT_WIDE="1", OT_KV_K_RT="31")


def ages(n):
    return dict(qk=dict(k_rt_budget=n))


def test_right_value_and_older_definitions_pass():
    B.check_k_rt(ages(31), OK)
    B.check_k_rt(ages(80), {})


@pytest.mark.parametrize("env,n", [(dict(OT_KV_BOOT_WIDE="1"), 31), (dict(OK, OT_KV_K_RT="80"), 31), (dict(OK, OT_KV_K_RT="30"), 31),
                                   (OK, 80), (OK, None)])
def test_missing_or_other_value_stops(env, n):
    with pytest.raises(ValueError, match="K round trip"):
        B.check_k_rt(ages(n), env)


def test_compile_runs_the_check_before_anything_is_built():
    src = Path(B.__file__).read_text()
    body = src[src.index("def compile_(a):"):]
    assert body.index("check_k_rt(ages)") < body.index("P.profile(")
