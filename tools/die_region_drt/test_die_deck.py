import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_deck as D  # noqa: E402

DECK = '''<text>
report("x")\r
v3 = input(35, 0)
info("DRC section")
###   M3
m3.width(18.nm).output("M3.W.1")
###   M8
m8.width(40.nm).output("M8.W.1")
###   PAD
pad.width(1.nm).output("PAD.W.1")
</text>
</klayout-macro>
'''


def test_deck_cut_keeps_the_die_layers(tmp_path):
    (tmp_path / 'a.awk').write_text(D.AWK)
    (tmp_path / 'deck').write_text(DECK)
    out = subprocess.run(['awk', '-f', str(tmp_path / 'a.awk'), str(tmp_path / 'deck')], capture_output=True,
                         text=True).stdout
    assert 'M8.W.1' in out and 'input(35, 0)' in out and 'M3.W.1' not in out and 'PAD.W.1' not in out
    assert out.rstrip().endswith('</klayout-macro>')


def test_marker_count(tmp_path):
    p = tmp_path / 'r.lyrdb'
    p.write_text("<items><item><category>'M8.L.1'</category> <cell>die_metal</cell></item>"
                 "<item><category>M8.L.1</category><cell>die_metal</cell></item>"
                 "<item><category>'V5.M6.AUX.2'</category><cell>die_metal</cell></item></items>")
    assert D.markers(p) == {'M8.L.1': 2, 'V5.M6.AUX.2': 1}
