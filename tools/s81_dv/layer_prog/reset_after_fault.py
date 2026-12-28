"""S81 reset length after a fault: a boot programme states how long the die reset is held, and a short or missing value is refused.

Contract physical/die_plan/s81/reset_contract/after_fault_1225.json: the reset root stays low for at least 2,047 clocks
with the clock running, counted as the host's hold of rst_n plus the plan's root hold counter (reset.source.hold).  The
programme does not drive rst_n; it can only state and check the two numbers.  What enforces the length on the die is the
root counter; this check keeps a programme from being written for a die or a host that would be too short."""
import json
from pathlib import Path

CONTRACT = Path(__file__).resolve().parents[3] / 'physical/die_plan/s81/reset_contract/after_fault_1225.json'


def check(hold, contract=CONTRACT):
    """hold = {host_hold_clocks, root_counter_clocks, clock_running}; returns the record for the manifest or raises ValueError."""
    need = json.loads(Path(contract).read_text())
    if need.get('schema') != 'opentallas.reset_after_fault.v1' or type(need.get('min_low_clocks_at_root')) is not int:
        raise ValueError(f'{contract}: not a reset-after-fault contract')
    if not isinstance(hold, dict):
        raise ValueError('reset_after_fault missing: state host_hold_clocks, root_counter_clocks and clock_running')
    for k in ('host_hold_clocks', 'root_counter_clocks'):
        if type(hold.get(k)) is not int or hold[k] < 0:
            raise ValueError(f'reset_after_fault.{k} missing or not a clock count')
    if hold['host_hold_clocks'] < 1:
        raise ValueError('reset_after_fault.host_hold_clocks 0: without a host pulse there is no reset')
    if hold.get('clock_running') is not True:
        raise ValueError('reset_after_fault.clock_running must be true: clocks do not count while the clock stands still')
    total = hold['host_hold_clocks'] + hold['root_counter_clocks']
    if total < need['min_low_clocks_at_root']:
        raise ValueError(f"reset after a fault is {total} clocks at the reset root, the contract needs "
                         f"{need['min_low_clocks_at_root']}")
    return dict(host_hold_clocks=hold['host_hold_clocks'], root_counter_clocks=hold['root_counter_clocks'],
                low_clocks_at_root=total, contract_min=need['min_low_clocks_at_root'], contract=Path(contract).name)
