"""A continuation port whose name starts with a keyword (input_done) keeps its name and inherits the direction."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_port_bind as B  # noqa: E402

SRC = """module m(
    input wire clk,
    output wire fault, online, input_done, output_v, logic_fault, signed_x
);
endmodule
"""


def test_keyword_prefixed_continuation_names():
    m = B.parse_modules(SRC, "m.sv")
    m = m["m"] if isinstance(m, dict) else [x for x in m if x.name == "m"][0]
    assert list(m.order) == ["clk", "fault", "online", "input_done", "output_v", "logic_fault", "signed_x"]
    for name in m.order[1:]:
        assert m.ports[name][0] == "output", name
