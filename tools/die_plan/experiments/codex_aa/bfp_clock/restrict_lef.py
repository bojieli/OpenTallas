"""Remove the one unsupported BFP clock port from the published column LEF."""
import argparse
import hashlib
from pathlib import Path


def restrict_clock_port(source):
    start = source.index(b'  PIN clk[0]\n')
    stop = source.index(b'  END clk[0]\n', start)
    pin = source[start:stop]
    extra = b'    PORT\n      LAYER M5 ;\n        RECT  4.464 29.365 15.96 30.899 ;\n    END\n'
    original = b'        RECT  15.108 30 15.156 30.48 ;'
    if pin.count(extra) != 1 or pin.count(original) != 1:
        raise ValueError('Expected the published BFP M5 clock port pair')
    return source[:start] + pin.replace(extra, b'') + source[stop:]


def restricted(source):
    output = restrict_clock_port(source)
    if hashlib.sha256(output).hexdigest() != 'c480e4ed3a227594a1fe1239ebc87893dd60aa970539c95025621ff459a77c6c':
        raise ValueError('Restricted BFP LEF differs from the measured view')
    return output


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    if args.input.resolve() == args.output.resolve():
        parser.error('Choose a separate output path for the restricted view')
    args.output.write_bytes(restricted(args.input.read_bytes()))
