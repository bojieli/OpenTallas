# QC child provider recovery, 2026-12-05

The active r002p configuration refers to the removed qct13 directory. The two signed-store records name the surviving routed databases, final SDC, SPEF, and SRAM Liberty file hashes. Both records were recovered through the signed-export-1114 archive. The source receipts include the independent pin-table comparison and the signed input hashes.

On epyc8 the work is under /srv/opentallas-scratch2/claude/CODEX-AK. The first export used the archived final SDC and OpenROAD image openroad/orfs:asap7lock (sha256:16470cea1d346bfa245e402108995a4f04a1e54fe7c7bb7441774d7f6a2ece29). Both LEFs exactly matched QC-RESIDUE's copies. The four Liberty files differed only in output-delay table values. The providers directory uses the regenerated LEFs and the original Liberty bytes. Both triples match all six reference hashes. The archive and recovered pin tables are under source. Historical sign-off results refer only to the corresponding child cores.

The patch tests the current event and each old provider before replacing its location. It touches only the two provider lists. The operational editor on intel2 consumes this JSON patch. Its publication status is tracked in the CODEX-AK lane post.

The 833 ps cbn_q00__cldbcda913 placement on epyc10 is SHA-256 c0eb13b30db2d1be809cbbc62a883f655f57fd2792d6bc0384efac1442f907b1. The fresh pg_macro_reach result covers all 2,448 supply shapes of nine hard macros. The first route-resume attempt lacked its historical synthesis netlist. The second attempt includes the original synthesis artifacts and reads the same repaired placement. Timing and route DRC require a subsequent routed result.
