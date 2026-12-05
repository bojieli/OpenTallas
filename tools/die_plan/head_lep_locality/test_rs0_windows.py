import unittest
from types import SimpleNamespace

from rs0_seats import schema, segment_windows


class SeatWindowsTest(unittest.TestCase):
    def test_adjacent_sites_have_disjoint_windows_and_spare_tracks(self):
        layers = {layer["name"]: layer for layer in schema.ASAP7_LAYERS}
        port = {"id": "seam", "layers": ["M4", "M6"]}
        actual = {}
        for bit, layer in enumerate(port["layers"]):
            layer_def = layers[layer]
            candidates = (round((layer_def["offset_um"] + k * layer_def["pitch_um"]) * 1000)
                          for k in range(100, 155))
            actual[bit] = next(y for y in candidates if y >= 6500 + bit * 160
                               and not schema.pg_blocked_any(layer_def, layer, y / 1000))
        segments = segment_windows(SimpleNamespace(layers=layers), port, 0, actual)
        self.assertLess(segments[0]["window_um"][1], segments[1]["window_um"][0])
        for bit, (segment, layer) in enumerate(zip(segments, port["layers"])):
            window = segment["window_um"]
            self.assertGreaterEqual(schema.usable_tracks(layers[layer], layer, *window), 2)
            self.assertEqual(schema._window_pins(port, layers, window, [bit]),
                             [(bit, layer, actual[bit] / 1000)])
