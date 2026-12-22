import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import tiles


def test_container_tag_differs_per_run():
    a = tiles.tag(pathlib.Path('/x/runs/real1/chain/tiles'))
    b = tiles.tag(pathlib.Path('/x/runs/real2/chain/tiles'))
    assert a != b and 'real1' in a and 'real2' in b
