// RD-SVC-LO-RS (redesign/SVC-LO-RS.md, CONTRACT.md): sliced face widths of the service slice.  Active only with
// OT_RD_SLICE; OT_SVC_DN_SL = N of the dn q / hw streams, OT_SVC_RO_SL = N of the P.V return tree.  Unset = as built.
`ifndef SVC_DNW
`ifdef OT_RD_SLICE
`ifdef OT_SVC_DN_SL
`define SVC_DNSL
`ifndef OT_SVC_DN_QD
`define OT_SVC_DN_QD 2
`endif
`ifndef OT_SVC_DN_HD
`define OT_SVC_DN_HD 8       // the host's 8-credit contract per half
`endif
`endif
`ifdef OT_SVC_RO_SL
`define SVC_ROSL
`endif
`endif
`ifdef SVC_DNSL
// {hw link, q link}; a link = {valid, data[LW-1:0]} (CONTRACT.md form B, counted)
`define SVC_DNW ((((512 + `OT_SVC_DN_SL - 1) / `OT_SVC_DN_SL) + 1) + (((291 + `OT_SVC_DN_SL - 1) / `OT_SVC_DN_SL) + 1))
`else
`define SVC_DNW 805
`endif
`ifdef SVC_ROSL
`define SVC_ROW (((513 + `OT_SVC_RO_SL - 1) / `OT_SVC_RO_SL) + 1)
`else
`define SVC_ROW 514
`endif
// the P path paces its beats when either stream is sliced (words must be N cycles apart)
`ifdef SVC_DNSL
`define SVC_PPER (2 * `OT_SVC_DN_SL)
`elsif SVC_ROSL
`define SVC_PPER (2 * `OT_SVC_RO_SL)
`endif
`endif
