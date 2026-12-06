The ec7-eco initial seeded route ended in DRT-0206 after reporting connectivity failures on six preserved boundary clock ports: clk, clk_c2, clk_c3, clk_c4, clk_t1 and clk_t2. Final 5_2_route metrics were absent.

Both seeded retries reuse their own existing 5_1_grt ODB and the original guides. Use this pre-DRT hook to reopen all eight boundary clock wire objects, then run the native finish-stage recipe. The four-buffer ec3 arm already reconstructs all signal wires from guides.
