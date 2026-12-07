# H8 SOT targets through both entry gather stamps

The corrected H8 SOP bookings exercised all sixteen live SOT frame decoders, SRAM targets and serializers through both native entry stamps. Epyc8 unit `oth-ubuntu-1072403-1796608855` exited zero. The two entry streams each returned 192 words at their exact booked edges. Together they delivered 128 gather beats and 16 clean target retirements with zero collisions.

Omitting head 15's last write suppressed exactly its 24 serialized words. A mismatched WIN_LOAD owner suppressed both halves. One corrupted gather header caused exactly one mismatch on half 1 at edge 2238. The previous attempt indexed the frame at -1 after shifting the fixture's launch one edge earlier. The corrected index preserves all four q words.

The bench uses the compiler's five-edge hop model and independently authored SM write fixtures. It measures the actual target, serializer and stamp inside those boundaries. Formed-die physical relays, SM arithmetic and whole-token completion retain their own gates.
