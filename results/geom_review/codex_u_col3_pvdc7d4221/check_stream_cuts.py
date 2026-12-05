"""Check each routed COL3 landing in the stream used as the merged DRC input."""
import collections
import csv
import json
from pathlib import Path
import pya

hits = collections.Counter()
misses = []
with open('/out/actual-cuts.tsv') as f:
    landings = list(csv.DictReader(f, delimiter='\t'))
for stream, layers in [('merged',(50,55,60)), ('parent_only',(55,60)), ('macros_only',(50,))]:
    ly = pya.Layout()
    ly.read('/full/' + stream + '.gds')
    top = ly.top_cell()
    for row in landings:
        x = round(float(row['x_um']) / ly.dbu)
        y = round(float(row['y_um']) / ly.dbu)
        # The center of a multi-cut array may be between two cuts. Record that
        # explicitly. The connected rail proof uses the real ODB via object.
        query = pya.Box(x-1,y-1,x+1,y+1)
        for layer in layers:
            li = ly.find_layer(layer, 0)
            it = top.begin_shapes_rec_touching(li, query)
            found = False
            while not it.at_end():
                shape = it.shape()
                if (shape.is_box() or shape.is_path() or shape.is_polygon()) and not (
                    pya.Region(shape.polygon.transformed(it.trans())) & pya.Region(query)).is_empty():
                    found = True
                    break
                it.next()
            hits[stream,row['inst'],row['net'],layer,found] += 1
            if not found and len(misses) < 12:
                misses.append([stream,layer,row])
    print(stream, len(landings), flush=True)
Path('/out/stream_cut_pg.json').write_text(json.dumps({'counts':[[*k,v] for k,v in sorted(hits.items())],
                                                    'sample_misses':misses},indent=1))
