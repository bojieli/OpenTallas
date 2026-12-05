# Western SU_C reset placement experiment

Reject this same-cycle retap of rsl1 in slw_su_c__cl92142dac. The calibrated TT placement replay reproduces the kit's -512.45 ps setup failure at -512.455 ps. Moving the flop from (748.278, 56.160) to (389.394, 461.430) µm and reconnecting D upstream of 13 noninverting buffers buys 737.337 ps on capture. On the output, the timing report charges 2250.524 ps to the first buffer output wire272968/Y. Overall slack drops to -1809.849 ps. The whole-block legalizer also moved neighboring cells (mean 0.2 µm and maximum 1.4 µm relative to its input coordinates).

Next trial: distribute repeaters along the new rsl1-to-rsl2 branch, keeping the existing register count and reset polarity. Check both legs and the independent x_su_l1_p1_i landing before CTS.

OpenROAD 26Q3-1510-g6cb3f2b704, epyc13 unit oth-ubuntu-3884573-1796487865. Probe uses the original 833 ps 3_place.sdc, ideal clocks, nominal-cap TT libraries, and the QC rc_wire_cal.tcl overlay. The observed input x_su_l1_p1_i[63] uses its forwarded clock with input delay -85.0/+166.6 ps (min/max). Results are static placement estimates. FF hold, routed export, router DRC, fresh final-ODB DRC and merged DRC are unmeasured.

Input kit on epyc13: /srv/opentallas-scratch3/claude/FABLE-REVIEW-QC-HEAD/SL-STRUCT/place_slw_su_c__cl92142dac/gen/slw_su_c__cl92142dac

3_place.odb SHA256 ef514628ac42606698183d3eadd83192e18d92c7f8ad7bb4e3e967ae07357d05
3_place.sdc SHA256 39bfcc53bf0e8ed7818630bc4112f9546b6464e621ff1a151336c616652a0fec
Image ID sha256:16470cea1d346bfa245e402108995a4f04a1e54fe7c7bb7441774d7f6a2ece29

Evidence is in /srv/opentallas-scratch3/claude/CODEX-L/cal on epyc13. Run collect.py against that directory to check the endpoint identities, baseline, and sign of the ECO result. For a fresh replay, use run.sh from an admitted ot-run job with the source kit and an empty output directory.
