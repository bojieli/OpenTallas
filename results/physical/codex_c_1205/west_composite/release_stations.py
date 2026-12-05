"""Hand the seeded standard-cell stations to DPL after global placement."""
import os
import re
from openroad import Design, Tech
tech = Tech()
design = Design(tech)
design.readDb(os.environ["ODB"])
station = re.compile(r"^(?:u_ft_ft6_o_0/|u_ft6_rank_[123]/|u_bin/|u_e\.u_bin/|u_lpad\.|u_cross\.)")
released = 0
for inst in design.getBlock().getInsts():
    if inst.getPlacementStatus()=="FIRM" and station.match(inst.getName()):
        assert not inst.getMaster().isBlock()
        inst.setPlacementStatus("PLACED")
        released += 1
assert released == 8974, released
print("Released", released, "seeded flops before detailed placement", flush=True)
design.writeDb(os.environ["NEW_ODB"])
