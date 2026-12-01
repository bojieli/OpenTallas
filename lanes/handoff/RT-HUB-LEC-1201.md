# Runtime release recovery, December 1

At takeover the hub was serving runtime a7b85d871691. The follower had failed to materialize main fa2556c39d69 because intel2 scratch2 was down to 23 GiB against the stock 100 GiB runtime floor. Stock prune found zero reclaimable versions. The previous full candidate d490df34e4c7 reported one INFRA result, the S81 t12 LEC check, because epyc2 was below its 90 GiB scheduler floor.

The S81 t12 LEC fixture was copied from epyc2 to the same absolute path on epyc13 and compared with a checksum dry run that reported no differences. The routed Verilog digest is c3af61601cc795143f84455200d683b3fbfa871eb012e5b4a66d229298248528. Both hosts use the same default LEC image openroad/orfs:asap7lock, digest 16470cea1d346bfa245e402108995a4f04a1e54fe7c7bb7441774d7f6a2ece29. The unchanged LEC command, scoped to that check for the diagnostic, passed on epyc13 in unit oth-ubuntu-2164871-1796169074. The results are in /tmp/codex-lec-epyc13-1201.2RkfFC/result.json on intel2.

Main 06e051ca482e changes only the LEC execution host and corresponding scheduler argument. The temporary follower wrapper delegates to the immutable a7b85d871691 qualifier with the full reference suite and the same one-check host relocation. The candidate runs its own full suite. The cleanup unit codex-rt-lec-1201-cleanup retires the override after a release containing the new host is promoted.

COORD authorized staging only exact current main on intel2 scratch3, retaining the 100 GiB floor and all existing runtime links. The non-flipping stock materialization unit codex-rt-stage-root-1201 began with 126 GiB available under /srv/opentallas-scratch3/claude/rt-hub-data. Normal full qualification and promotion remain required.
