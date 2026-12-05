"""Check that count agreement alone cannot pass swapped bits, wrong layers or faces."""
import json
from pathlib import Path
import tempfile
import unittest

from check_strip_faces import audit, external


class StripFaces(unittest.TestCase):
    def test_pin_identity_and_layer(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            plan = root / "pins.json"
            plan.write_text(json.dumps({"pins": [
                {"name": f"x_i[{i}]", "x": 10, "y": i, "layer": "M4"} for i in range(4)
            ]}))
            lef = root / "strip.lef"
            lef.write_text("".join(
                f"PIN x_o[{b}]\n LAYER {layer} ;\n RECT 0 {y} 0.192 {y}.02 ;\nEND x_o[{b}]\n"
                for b, y, layer in [(0, 0, "M4"), (1, 2, "M4"), (2, 1, "M4"), (3, 3, "M5")]
            ))
            self.assertEqual(audit(lef, plan, {"x_i": "x_o"}, 10, 0)["x_i"],
                             dict(sites=4, matched=1, occupied_other=2, empty=1))

    def test_destination_mirror_and_window(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            lef = root / "west.lef"
            lef.write_text("PIN ft6_i_i[0]\n LAYER M4 ;\n RECT 0 1 0.1 1.1 ;\nEND ft6_i_i[0]\n")
            plan = root / "ports.json"
            data = {"ports": [], "parts": {}}
            for orient in ("R0", "MY"):
                data["parts"][orient] = dict(orient=orient, origin_um=[0, 0])
                data["ports"].append(dict(id=orient, face="E", width=1, window_um=[0, 0.5], layers=["M4"],
                                          dst=dict(part=orient, bus="ft6_i")))
            plan.write_text(json.dumps(data))
            result = external(plan, lef, lef)
            self.assertEqual((result["R0"]["wrong_face"], result["MY"]["wrong_face"]), (0, 1))
            self.assertEqual(result["R0"]["outside_y_window"], 1)
