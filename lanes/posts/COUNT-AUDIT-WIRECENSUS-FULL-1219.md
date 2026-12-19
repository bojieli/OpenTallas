# COUNT-AUDIT WIRE CENSUS of counted databases with no wire evidence (12-19, epyc8, DEF awk method, DEF sha256-checked against the manifest)
measured 341 databases: top layer {'5': 152, '6': 10, '7': 25, '8': 148, '9': 6, 'none': 6}; none with M10 or above; unmeasured 6 (listed). Units with top M9 listed; the other top layers (M5-M8) are not listed row by row (full per-batch CENSUS.tsv on epyc8 COUNT-AUDIT-WIRECENSUS/batch0N).
# die	unit	db_sha256	wire_top	exception row (M10-M11)	would-be old-stack mark
HEAD	hd_tile	a406e9d44d815f9654c989b3eebb5fb0b07bc7f25c540510acedc2abb7c0d858	UNMEASURED (no DEF on AGIdock)	-	-
KV	kv_cland_w259_ns_a43af	7e65c32482d7538b67a3530f07e8c71e1a6daa1dd2ba69295dfaa5ac8e189373	UNMEASURED (no DEF on AGIdock)	-	-
KV	kv_cland_w292_ew_81b3f	49af95caa3c41029964e179fbf91c2f7077c550c9dbddd9493d584e319cf150c	UNMEASURED (no DEF on AGIdock)	-	-
KV	kv_cland_w294_ew_a7ae4	844d2b14ca67a51e6b8474c6dca5feb4985d94cf839d88f303c9a2fcfbedb218	UNMEASURED (no DEF on AGIdock)	-	-
KV	kv_cland_w300_ew_ba263	39f8028509c3fc88d08df2c3a03f5820541e15ad59c32f5764557b932d6e3eee	UNMEASURED (no DEF on AGIdock)	-	-
S81	ot_s81_cfg7_seq	9de8cd8147e5a4ad070c5e03f74f536f90fe8bfb7ed5203fd238ef9669d32c74	UNMEASURED (no DEF on AGIdock)	-	-
S81	dsdv_slice_lepw_mus_LP__t2	bd005888ff30127583653d2de2ca0661d0016a8315e6ba60a653d94e04a6cfc4	M9	n/a	no (M9 is within the stack)
S81	ot_s81sl_leaf__t23	54781a9dff48860975d6a867048bf0ced746fad724eaf073ba78398220fd51f5	M9	n/a	no (M9 is within the stack)
S81	ot_s81sl_leaf__t34	3de436490ecc5e8debf03435fe2b8053461c8997b956645ce0efb9afe395835f	M9	n/a	no (M9 is within the stack)
S81	ot_s81sl_leaf__t35	db244bd7f5fb93aab59bcc79879b797fc234e5b5a25a67fe525f9ea27979fd5b	M9	n/a	no (M9 is within the stack)
S81	ot_s81sl_leaf__t4	552db020076f33884b35060aa4f57616e7955a82b5a9e1d179689795bb7a8c77	M9	n/a	no (M9 is within the stack)
S81	ot_s81sl_leaf__t50	28c0e445c4c30f82ed115127dc0a82c7ed7b1bcd174496d6453a1b6af35b85cb	M9	n/a	no (M9 is within the stack)

## Wire census unavailable (no DEF on AGIdock; UNKNOWN, not clean). Who could re-export a DEF (tally owner column; blank = none recorded, die lane named instead)
S81	ot_s81_cfg7_seq	db 9de8cd8147e5	record 7a93e566379a	owner: none recorded; S81 lane that exported the record
HEAD	hd_tile	db a406e9d44d81	record 14b80db2544c	owner: HEAD-FIX
KV	kv_cland_w259_ns_a43af	db 7e65c32482d7	record a62a703d0f23	owner: none recorded; KV cland lane
KV	kv_cland_w292_ew_81b3f	db 49af95caa3c4	record 077416511f92	owner: none recorded; KV cland lane
KV	kv_cland_w294_ew_a7ae4	db 844d2b14ca67	record 2ffedbfd2a48	owner: none recorded; KV cland lane
KV	kv_cland_w300_ew_ba263	db 39f8028509c3	record e14172cd7d16	owner: none recorded; KV cland lane
No host time spent on them (COORD 12-19).

## The missing one (348 asked, 347 censused)
Recomputed with the same selection (counted, active four, no wire evidence in record or pin sweep): 348 now. The one without census: QC sle_su_l0__cl7a55c676, db 5e4d3826ac1c (record 0be0e0b34468): it became the counted database at the 09:xx pin swap, after the manifests were cut. Not run yet (it can be added to the next batch; no host time spent).
