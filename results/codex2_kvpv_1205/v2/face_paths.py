import json
import re
from pathlib import Path
import odb

root = Path("/work")
db = odb.dbDatabase.create()
odb.read_db(db, str(root/"seed.odb"))
block = db.getChip().getBlock()
units = block.getDbUnitsPerMicron()
families = ("i_astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data_p_2",
            "o_vport_E_N_vo", "o_vport_W_N_vo")
report = {}
paths = []
for port in block.getBTerms():
    match = re.fullmatch(r"(.+)\[(\d+)\]",port.getName())
    if not match or match[1] not in families:
        continue
    box = port.getBBox()
    port_xy = [(box.xMin()+box.xMax())/(2*units), (box.yMin()+box.yMax())/(2*units)]
    from_input = str(port.getIoType()) == "INPUT"
    downstream = "INPUT" if from_input else "OUTPUT"
    upstream = "OUTPUT" if from_input else "INPUT"
    stack = [(port.getNet(), [])]
    seen = set()
    while stack:
        net, chain = stack.pop()
        if net.getId() in seen:
            continue
        seen.add(net.getId())
        for term in net.getITerms():
            if str(term.getIoType()) != downstream or str(term.getSigType()) != "SIGNAL":
                continue
            inst = term.getInst()
            mst = inst.getMaster().getName()
            box = inst.getBBox()
            cx = (box.xMin()+box.xMax())/(2*units)
            cy = (box.yMin()+box.yMax())/(2*units)
            row = [inst.getName(),mst,round(cx,3),round(cy,3),str(inst.getPlacementStatus())]
            next_chain = chain+[row]
            if not re.match(r"^(?:INV|HB[0-9]|BUF)",mst):
                paths.append([port.getName(),port_xy,next_chain])
                continue
            for other in inst.getITerms():
                if str(other.getIoType())==upstream and str(other.getSigType())=="SIGNAL" and other.getNet():
                    stack.append((other.getNet(),next_chain))
for fam in families:
    bank = [p for p in paths if p[0].startswith(fam+"[")]
    tang = 1 if fam.startswith("i_astk") else 0
    seq = [p for p in bank if p[2][-1][1].startswith(("DFF","SDF","DLL"))]
    err = sorted(abs(p[2][-1][2+tang]-p[1][tang]) for p in seq)
    dist=sorted(sum(abs(p[2][-1][2+i]-p[1][i]) for i in range(2)) for p in seq)
    def stats(v):
        return [round(v[int((len(v)-1)*f)],3) for f in (.5,.9,.99,1)] if v else []
    report[fam]={"reached":len(bank),"sequential":len(seq),"port_to_sequential_manhattan_p50_p90_p99_max_um":stats(dist),
                 "along_face_error_p50_p90_p99_max_um":stats(err),"unique_ports":len({p[0] for p in bank})}
(root/"face_path_summary.json").write_text(json.dumps(report,indent=2)+"\n")
(root/"face_paths.json").write_text(json.dumps(paths,separators=(",",":")))
print(report,flush=True)
