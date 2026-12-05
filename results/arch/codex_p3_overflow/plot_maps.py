"""Plot round-15 FastRoute marker overflow from the recorded 50 um bins."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
from matplotlib.patches import Rectangle
from matplotlib.cm import ScalarMappable

root = Path(__file__).resolve().parent
rows = [json.loads(line) for path in sorted(root.glob("maps-*.jsonl"))
        for line in path.read_text().splitlines()]
examples = [("pv1489a898", 33), ("pv4cfde03b", 1771), ("pv8d734760", 1817),
            ("cl31d0dc4b", 1842), ("pv625eef47", 1863), ("pvcd8810ba", 6250)]
fig, axes = plt.subplots(len(examples), 1, figsize=(9, 9), sharex=True, layout="constrained")
norm = LogNorm(1, 2000)
cmap = plt.get_cmap("magma_r")
for ax, (row, expected) in zip(axes, examples):
    sample = next(r for r in rows if row in r["path"] and r["overflow"] == expected)
    bins = {}
    for x, y, direction, cost in sample["bins"]:
        bins[x, y] = bins.get((x, y), 0) + cost
    assert sum(bins.values()) == expected
    for (x, y), cost in bins.items():
        ax.add_patch(Rectangle((x, y), 50, min(50, 1278.72-y),
                               facecolor=cmap(norm(cost)), edgecolor="none"))
    north = sum(v for (_, y), v in bins.items() if y >= 1200)
    ax.set_title(f"{row}     {north:,} of {expected:,} overflow at y ≥ 1,200 µm", loc="left", fontsize=10)
    ax.set(xlim=(0, 1442.88), ylim=(900, 1278.72), yticks=[950, 1100, 1250])
    ax.axhline(1200, color="grey", ls=":", lw=0.6)
fig.suptitle("S81 p3 north-edge congestion at global-route round 15")
fig.supylabel("Die y (µm)")
axes[-1].set_xlabel("Die x (µm)")
fig.colorbar(ScalarMappable(norm=norm, cmap=cmap), ax=axes, label="Overflow in 50 µm bin")
fig.savefig(root / "north-edge.png", dpi=150)
