"""Verify the functional R5f shell and retained control export statements byte-for-byte."""
import re
from pathlib import Path
orig=Path("/srv/opentallas-scratch2/claude/KV-GRID/seed/bind/rtl/kv3_hgi_part.sv").read_text()
new=Path("/dev/shm/CODEX-C/hier_parent/rtl/kv3_hgi_part.sv").read_text()
header=lambda s:s.split("\n);",1)[0]
assert header(orig)==header(new)
pat=r"^\s*assign (fclk_out_\w+) = (clk_t\d+);"
g=dict(re.findall(pat,orig,re.M))
assert len(g)==7 and g==dict(re.findall(pat,new,re.M))
required={"ft0_o":"clk_t21","ft2_o":"clk_t34","ft5_o":"clk_t15","ft6_o":"clk_t49",
    "o_head_Q_N_N__u_fts_s_b":"clk_t1","o_hst_Q_N_N_sN_s_b":"clk_t15","cland_up":"clk_t53"}
assert g=={"fclk_out_"+n:t for n,t in required.items()}
for prop in ("u_cland_origin","u_cland_raw_reset_o","u_cland_tstart_o","u_cland_collect_rst_root_n",
             *("u_cland_fstart_"+n for n in required if n!="cland_up")):
    def expr(s):
        m=re.search(r"\b"+prop+r"\s*\([^;]*?\);",s)
        assert m,prop
        return m[0]
    assert expr(new)==expr(orig),prop
# Only the original FT6 and tN hard reader roots have a special physical phase implementation.
for n in ("rr_t10","rst_rl_204","rst_n","rst_rl_331"):
    assert n in new
print("R5F_HEADER identical; 7/7 forwarded clocks match original distinct physical source names; 10 retained START/status export instances identical")
