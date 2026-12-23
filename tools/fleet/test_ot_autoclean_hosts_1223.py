"""TOOLFIX 12-23 (COORD): the drive's default host list no longer names the terminated intel1."""
import importlib.machinery
import importlib.util
from pathlib import Path

SRC = Path(__file__).with_name("ot-autoclean.py")


def load():
    loader = importlib.machinery.SourceFileLoader("ot_autoclean_hosts", str(SRC))
    spec = importlib.util.spec_from_loader("ot_autoclean_hosts", loader)
    m = importlib.util.module_from_spec(spec)
    loader.exec_module(m)
    return m


def test_default_hosts_do_not_name_intel1_and_keep_the_others():
    m = load()
    assert "intel1" not in m.HOSTS
    assert {"intel2", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3", "localhost"} <= set(m.HOSTS)
    assert len(m.HOSTS) == len(set(m.HOSTS))

