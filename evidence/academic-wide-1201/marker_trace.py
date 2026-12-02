"""Compare T2 router marker coordinates with the signed hd_tile raw metal and corrected abstract."""

import collections
import json
import pathlib
import sys

import odb

route, metal = (pathlib.Path(arg) for arg in sys.argv[1:3])
sys.path.extend((str(route), str(metal)))
import block_metal
import drc_classify
import region_drt

db = odb.dbDatabase.create()
odb.read_db(db, str(route / "merged.odb"))
block = db.getChip().getBlock()
dbu = block.getDbUnitsPerMicron()
raw = metal / "HEAD.hd_tile.raw.gz"
_, metal_shapes = block_metal.load_raw(raw)
truthful_lef = metal / "ot_s81hd_tile_p.lef"
_, _, _, corrected = drc_classify.parse_lef(truthful_lef, pins=False)


def overlap(a, b):
    return min(a[2], b[2]) > max(a[0], b[0]) and min(a[3], b[3]) > max(a[1], b[1])


def dbbox(box):
    return box.xMin(), box.yMin(), box.xMax(), box.yMax()


def nm_to_um(rect):
    return tuple(v / 1000.0 for v in rect)


def masks_in(inst, layer_name, rect):
    result = collections.Counter()
    for obs in inst.getMaster().getObstructions():
        layer = obs.getTechLayer()
        if (
            layer is not None
            and layer.getName() == layer_name
            and overlap(dbbox(obs), rect)
        ):
            result[layer_name] += 1
    return sum(result.values())


tiles = json.loads((route / "report.json").read_text())["tiles_with_drc"]
tile_instances = [
    (inst, dbbox(inst.getBBox()))
    for inst in block.getInsts()
    if inst.getMaster().getName() == "ot_s81hd_tile_p"
]
markers = []
for tile in tiles:
    for kind, sources, bbox, layer in drc_classify.iter_report(
        route / tile / "drt_drc.rpt"
    ):
        rect = tuple(round(v * dbu) for v in bbox)
        (net_name,) = [name for name in (n for k, n in sources if k == "net") if name]
        net = block.findNet(net_name)
        route_shapes = [
            box
            for _, box, _, _ in region_drt.wire_shapes(odb, net, (layer,))
            if overlap(box, rect)
        ]
        for inst, big in tile_instances:
            if not overlap(big, rect):
                continue
            orientation = str(inst.getOrient())
            width, height = inst.getMaster().getWidth(), inst.getMaster().getHeight()
            rect_local = drc_classify.box_map(
                drc_classify.to_local,
                orientation,
                width,
                height,
                (
                    rect[0] - big[0],
                    rect[1] - big[1],
                    rect[2] - big[0],
                    rect[3] - big[1],
                ),
            )
            # Use 0.12 um around the marker to detect neighboring obstruction geometry in a spacing marker.
            halo = tuple(
                value + (-120 if i < 2 else 120) for i, value in enumerate(rect_local)
            )
            native, nearby = {}, {}
            for label, shapes in zip(block_metal.CLASSES, metal_shapes[layer]):
                native[label] = sum(
                    overlap(shapes[i : i + 4], rect_local)
                    for i in range(0, len(shapes), 5)
                )
                nearby[label] = sum(
                    overlap(shapes[i : i + 4], halo) for i in range(0, len(shapes), 5)
                )
            detector = corrected.get(layer)
            rect_um = nm_to_um(rect_local)
            halo_um = nm_to_um(halo)
            local_routes = [
                drc_classify.box_map(
                    drc_classify.to_local,
                    orientation,
                    width,
                    height,
                    (
                        box[0] - big[0],
                        box[1] - big[1],
                        box[2] - big[0],
                        box[3] - big[1],
                    ),
                )
                for box in route_shapes
            ]
            direct_real = {
                label: sum(
                    any(overlap(shapes[i : i + 4], segment) for segment in local_routes)
                    for i in range(0, len(shapes), 5)
                )
                for label, shapes in zip(block_metal.CLASSES, metal_shapes[layer])
            }
            markers.append(
                dict(
                    tile=tile,
                    cell=inst.getName(),
                    net=net_name,
                    layer=layer,
                    rule=kind,
                    global_um=bbox,
                    local_um=rect_um,
                    t2_abstract_obs=masks_in(inst, layer, rect_local),
                    truthful_obs_at_marker=sum(1 for _ in detector.hits(*rect_um))
                    if detector
                    else 0,
                    truthful_obs_within_120nm=sum(1 for _ in detector.hits(*halo_um))
                    if detector
                    else 0,
                    signed_raw_metal_in_marker=native,
                    signed_raw_metal_within_120nm=nearby,
                    signed_raw_metal_overlapping_route_shapes=direct_real,
                    routed_shapes_touching_marker=len(route_shapes),
                )
            )
print(json.dumps({"markers": markers}, indent=2))
