"""An omitted instance, control or corner must be visible in the diagnostic."""
import copy
import json
from pathlib import Path
import subprocess
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import io_hold_scope as scope
from test_io_hold import _plan, _sta, bind_seam
from test_io_hold_ring_parent import add_transfer


def case():
    raw = copy.deepcopy(_plan("sender_min").raw)
    raw["clock"]["ring_hold"] = {"sender_ps": 80}
    typ = raw["partition_types"]["fb"]
    typ["buses"].append(dict(typ["buses"][0], name="m_tx_i"))
    typ.setdefault("clock", {})["landing_contract"] = contract = dict(bands={}, pins=[])
    buses = ["m_tx_i"]
    for b in ("x_i", "z_i"):
        contract["bands"][b] = {}
        contract["pins"].append(dict(name="fclk_in_"+b, dir="in", kind="clock"))
        buses.append(b)
        for prefix in ("cland_dn_ready_", "cland_dn_fault_", "cland_fstart_in_"):
            contract["pins"].append(dict(name=prefix+b, dir="in"))
            buses.append(prefix+b)
    raw["ports"].append(dict(copy.deepcopy(next(x for x in raw["ports"] if x["id"] == "x")),
                             id="tx", dst=dict(part="pfb", bus="m_tx_i")))
    incoming = [p for p in raw["ports"] if p["dst"]["part"] == "pfb"]
    receivers = ["pfb", "pfb2", "pfb3"]
    sta = _sta(5)
    for name in receivers[1:]:
        raw["partitions"].append(dict(raw["partitions"][1], name=name))
        sta["instances"][name] = typ["module"]
        for port in incoming:
            raw["ports"].append(dict(port, id=name+port["id"], dst=dict(port["dst"], part=name)))
    for c in sta["corners"].values():
        for table in ("seams", "pairskew"):
            item = c[table]["pfa->pfb/x_i"]
            c[table] = {f"pfa->{dst}/{bus}": copy.deepcopy(item) for dst in receivers for bus in buses}
    for dst in receivers:
        for clock in ('fclk_in_x_i', 'fclk_in_z_i'):
            add_transfer(sta, 'pfa', dst, clock)
    edges = []
    for dst in receivers:
        for bus in buses:
            output, width = {'x_i': ('x_o', 277), 'z_i': ('fz_o', 65), 'm_tx_i': ('x_o', 277)}.get(bus, (bus+'_o', 1))
            if width == 1:
                edges.append(dict(kind='ctl', width=1, epoch=False, src=dict(part='pfa', bus=output),
                                  dst=dict(part=dst, bus=bus)))
            for c in sta['corners'].values():
                bind_seam(c, f'pfa->{dst}/{bus}', output, width)
    raw['clock']['landing_network'] = dict(edges=edges)
    p = scope.schema.Plan(raw)
    return p, scope.sdc_lint._io_hold_ctx(p, "fb"), sta


def test_all_instances_and_implicit_ring_inputs():
    p, lint, sta = case()
    r = scope.review(p, "fb", lint)
    assert r["diagnostic_only"] and not r["sta_checked"] and "verdict" not in r
    assert len(r["groups"]) == 27
    assert sum(row["in_min_ps"] == 80 for row in r["groups"]) == 24
    assert scope.review(p, "fb", lint, sta)["issues"] == 0
    for key in list(sta["corners"]["TT"]["seams"]):
        missing = copy.deepcopy(sta)
        for c in missing["corners"].values():
            del c["seams"][key]
        out = scope.review(p, "fb", lint, missing)
        assert out["issues"] == 1
        row, = [r for r in out["groups"] if "issue" in r]
        assert key == f"{row['src']}->{row['dst']}/{row['bus']}"


def test_failures_are_retained():
    p, lint, sta = case()
    del sta["instances"]["pfb"]
    ff = sta["corners"]["FF"]
    del ff["pairskew"]["pfa->pfb2/cland_fstart_in_z_i"]
    ff["seams"]["pfa->pfb2/m_tx_i"]["min"]["worst"] = -1
    tt = sta["corners"]["TT"]
    tt["seams"]["pfa->pfb3/x_i"]["max"]["worst"] = -1
    tt["seams"]["wrong->pfb3/z_i"] = tt["seams"]["pfa->pfb3/z_i"]
    assert scope.review(p, "fb", lint, sta)["issues"] == 13
    sta["boundary_hold_contract"] = True
    assert scope.review(p, "fb", lint, sta)["issues"] == 27
    del lint["hold_in_min_ports_ps"]["cland_dn_ready_x_i"]
    with pytest.raises(ValueError, match="limits"):
        scope.review(p, "fb", lint)


def test_missing_parent_has_no_receipt(tmp_path):
    p, lint, _ = case()
    for name, data in (("plan", p.raw), ("lint", lint), ("sta", {})):
        (tmp_path/name).write_text(json.dumps(data))
    cmd = [sys.executable, "-I", scope.__file__, "plan", "fb", "lint", "--sta", "sta"]
    run = subprocess.run(cmd, cwd=tmp_path, capture_output=True, text=True)
    assert run.returncode == 2, run.stderr
    out = json.loads(run.stdout)
    assert out["issues"] == 27 and "qualification" not in out and "verdict" not in out

    (tmp_path/"sta").write_text("null")
    run = subprocess.run(cmd, cwd=tmp_path, capture_output=True, text=True)
    assert run.returncode == 2 and "JSON object" in run.stderr


def test_unsupported_or_ambiguous_sources():
    p, lint, _ = case()
    p.ports["duplicate"] = p.ports["x"]
    with pytest.raises(ValueError, match="unique partition sender"):
        scope.inventory(p, "fb", lint)
    del p.ports["duplicate"]
    del p.ports["x"]
    with pytest.raises(ValueError):
        scope.inventory(p, "fb", lint)
