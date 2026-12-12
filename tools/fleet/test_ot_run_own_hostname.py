"""FLEET 12-12: `ot-run --hosts <this machine's own hostname>` ran `ssh <hostname>` (Host key verification failed, BLOCKED for days).  A --hosts value
naming this machine (hostname, FQDN, short name or address) is this machine."""
import importlib.machinery
import importlib.util
import pathlib

H = pathlib.Path(__file__).resolve().parent
l = importlib.machinery.SourceFileLoader("ot_run_own", str(H / "ot-run"))
RUN = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_run_own", l))
l.exec_module(RUN)

NAMES = {"exact-sole", "exact-sole.example.net", "84.0.0.14", "127.0.0.1"}


def test_own_hostname_on_a_fleet_machine_becomes_its_alias():
    assert RUN.canon_hosts(["exact-sole"], me="epyc14", local_names=NAMES) == ["epyc14"]
    assert RUN.canon_hosts(["exact-sole.example.net", "epyc8"], me="epyc14", local_names=NAMES) == ["epyc14", "epyc8"]
    assert RUN.canon_hosts(["84.0.0.14"], me="epyc14", local_names=NAMES) == ["epyc14"]


def test_own_hostname_and_alias_name_the_machine_once():
    assert RUN.canon_hosts(["exact-sole", "epyc14"], me="epyc14", local_names=NAMES) == ["epyc14"]


def test_own_hostname_on_the_hub_is_localhost():
    assert RUN.canon_hosts(["exact-sole", "epyc2"], me="intel2", local_names=NAMES) == ["localhost", "epyc2"]


def test_other_names_and_fleet_aliases_are_unchanged():
    assert RUN.canon_hosts(["epyc8", "some-other-host"], me="epyc14", local_names=NAMES) == ["epyc8", "some-other-host"]
    assert RUN.canon_hosts(["exact-sole"], me="", local_names=NAMES) == ["exact-sole"]       # a machine that is no fleet alias: unchanged


def test_short_name_of_an_fqdn_counts():
    assert RUN.canon_hosts(["exact-sole"], me="epyc14", local_names={"exact-sole.example.net"}) == ["epyc14"]
