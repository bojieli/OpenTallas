set block [ord::get_db_block]
set tech [[ord::get_db] getTech]
set term [$block findBTerm {wclk}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 768 24 792
$port setPlacementStatus FIRM
set term [$block findBTerm {rclk}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 864 24 888
$port setPlacementStatus FIRM
set term [$block findBTerm {r_ce_in}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 960 24 984
$port setPlacementStatus FIRM
set term [$block findBTerm {r_addr_in[0]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 1056 24 1080
$port setPlacementStatus FIRM
set term [$block findBTerm {r_addr_in[1]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 1152 24 1176
$port setPlacementStatus FIRM
set term [$block findBTerm {r_addr_in[2]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 1248 24 1272
$port setPlacementStatus FIRM
set term [$block findBTerm {r_addr_in[3]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 1344 24 1368
$port setPlacementStatus FIRM
set term [$block findBTerm {r_addr_in[4]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 1440 24 1464
$port setPlacementStatus FIRM
set term [$block findBTerm {r_addr_in[5]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 1536 24 1560
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[0]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 1632 24 1656
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[1]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 1728 24 1752
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[2]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 1824 24 1848
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[3]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 1920 24 1944
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[4]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 2016 24 2040
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[5]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 2112 24 2136
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[6]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 2208 24 2232
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[7]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 2304 24 2328
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[8]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 2400 24 2424
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[9]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 2496 24 2520
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[10]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 2592 24 2616
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[11]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 2688 24 2712
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[12]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 2784 24 2808
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[13]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 2880 24 2904
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[14]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 2976 24 3000
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[15]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 3072 24 3096
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[16]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 3168 24 3192
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[17]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 3264 24 3288
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[18]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 3360 24 3384
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[19]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 3456 24 3480
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[20]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 3552 24 3576
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[21]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 3648 24 3672
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[22]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 3744 24 3768
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[23]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 3840 24 3864
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[24]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 3936 24 3960
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[25]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 4032 24 4056
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[26]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 4128 24 4152
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[27]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 4224 24 4248
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[28]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 4320 24 4344
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[29]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 4416 24 4440
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[30]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 4512 24 4536
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[31]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 4608 24 4632
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[32]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 4704 24 4728
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[33]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 4800 24 4824
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[34]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 4896 24 4920
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[35]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 4992 24 5016
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[36]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 5088 24 5112
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[37]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 5184 24 5208
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[38]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 5280 24 5304
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[39]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 5376 24 5400
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[40]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 5472 24 5496
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[41]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 5568 24 5592
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[42]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 5664 24 5688
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[43]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 5760 24 5784
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[44]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 5856 24 5880
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[45]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 5952 24 5976
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[46]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 6048 24 6072
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[47]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 6144 24 6168
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[48]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 6240 24 6264
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[49]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 6336 24 6360
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[50]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 6432 24 6456
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[51]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 6528 24 6552
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[52]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 6624 24 6648
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[53]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 6720 24 6744
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[54]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 6816 24 6840
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[55]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 6912 24 6936
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[56]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 7008 24 7032
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[57]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 7104 24 7128
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[58]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 7200 24 7224
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[59]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 7296 24 7320
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[60]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 7392 24 7416
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[61]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 7488 24 7512
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[62]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 7584 24 7608
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[63]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 7680 24 7704
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[64]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 7776 24 7800
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[65]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 7872 24 7896
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[66]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 7968 24 7992
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[67]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 8064 24 8088
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[68]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 8160 24 8184
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[69]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 8256 24 8280
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[70]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 8352 24 8376
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[71]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 8448 24 8472
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[72]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 8544 24 8568
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[73]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 8640 24 8664
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[74]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 8736 24 8760
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[75]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 8832 24 8856
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[76]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 8928 24 8952
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[77]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 9024 24 9048
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[78]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 9120 24 9144
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[79]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 9216 24 9240
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[80]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 9312 24 9336
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[81]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 9408 24 9432
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[82]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 9504 24 9528
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[83]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 9600 24 9624
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[84]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 9696 24 9720
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[85]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 9792 24 9816
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[86]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 9888 24 9912
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[87]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 9984 24 10008
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[88]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 10080 24 10104
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[89]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 10176 24 10200
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[90]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 10272 24 10296
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[91]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 10368 24 10392
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[92]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 10464 24 10488
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[93]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 10560 24 10584
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[94]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 10656 24 10680
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[95]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 10752 24 10776
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[96]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 10848 24 10872
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[97]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 10944 24 10968
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[98]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 11040 24 11064
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[99]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 11136 24 11160
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[100]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 11232 24 11256
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[101]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 11328 24 11352
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[102]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 11424 24 11448
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[103]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 11520 24 11544
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[104]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 11616 24 11640
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[105]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 11712 24 11736
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[106]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 11808 24 11832
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[107]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 11904 24 11928
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[108]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 12000 24 12024
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[109]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 12096 24 12120
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[110]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 12192 24 12216
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[111]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 12288 24 12312
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[112]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 12384 24 12408
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[113]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 12480 24 12504
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[114]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 12576 24 12600
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[115]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 12672 24 12696
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[116]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 12768 24 12792
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[117]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 12864 24 12888
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[118]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 12960 24 12984
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[119]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 13056 24 13080
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[120]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 13152 24 13176
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[121]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 13248 24 13272
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[122]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 13344 24 13368
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[123]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 13440 24 13464
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[124]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 13536 24 13560
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[125]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 13632 24 13656
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[126]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 13728 24 13752
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[127]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 13824 24 13848
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[128]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 13920 24 13944
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[129]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 14016 24 14040
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[130]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 14112 24 14136
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[131]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 14208 24 14232
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[132]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 14304 24 14328
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[133]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 14400 24 14424
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[134]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 14496 24 14520
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[135]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 14592 24 14616
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[136]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 14688 24 14712
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[137]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 14784 24 14808
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[138]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 14880 24 14904
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[139]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 14976 24 15000
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[140]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 15072 24 15096
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[141]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 15168 24 15192
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[142]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 15264 24 15288
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[143]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 15360 24 15384
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[144]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 15456 24 15480
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[145]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 15552 24 15576
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[146]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 15648 24 15672
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[147]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 15744 24 15768
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[148]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 15840 24 15864
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[149]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 15936 24 15960
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[150]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 16032 24 16056
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[151]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 16128 24 16152
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[152]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 16224 24 16248
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[153]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 16320 24 16344
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[154]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 16416 24 16440
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[155]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 16512 24 16536
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[156]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 16608 24 16632
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[157]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 16704 24 16728
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[158]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 16800 24 16824
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[159]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 16896 24 16920
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[160]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 16992 24 17016
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[161]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 17088 24 17112
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[162]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 17184 24 17208
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[163]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 17280 24 17304
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[164]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 17376 24 17400
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[165]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 17472 24 17496
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[166]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 17568 24 17592
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[167]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 17664 24 17688
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[168]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 17760 24 17784
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[169]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 17856 24 17880
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[170]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 17952 24 17976
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[171]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 18048 24 18072
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[172]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 18144 24 18168
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[173]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 18240 24 18264
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[174]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 18336 24 18360
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[175]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 18432 24 18456
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[176]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 18528 24 18552
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[177]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 18624 24 18648
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[178]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 18720 24 18744
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[179]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 18816 24 18840
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[180]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 18912 24 18936
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[181]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 19008 24 19032
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[182]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 19104 24 19128
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[183]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 19200 24 19224
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[184]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 19296 24 19320
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[185]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 19392 24 19416
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[186]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 19488 24 19512
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[187]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 19584 24 19608
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[188]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 19680 24 19704
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[189]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 19776 24 19800
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[190]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 19872 24 19896
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[191]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 19968 24 19992
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[192]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 20064 24 20088
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[193]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 20160 24 20184
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[194]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 20256 24 20280
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[195]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 20352 24 20376
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[196]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 20448 24 20472
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[197]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 20544 24 20568
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[198]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 20640 24 20664
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[199]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 20736 24 20760
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[200]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 20832 24 20856
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[201]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 20928 24 20952
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[202]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 21024 24 21048
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[203]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 21120 24 21144
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[204]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 21216 24 21240
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[205]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 21312 24 21336
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[206]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 21408 24 21432
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[207]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 21504 24 21528
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[208]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 21600 24 21624
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[209]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 21696 24 21720
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[210]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 21792 24 21816
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[211]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 21888 24 21912
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[212]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 21984 24 22008
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[213]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 22080 24 22104
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[214]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 22176 24 22200
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[215]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 22272 24 22296
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[216]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 22368 24 22392
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[217]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 22464 24 22488
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[218]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 22560 24 22584
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[219]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 22656 24 22680
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[220]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 22752 24 22776
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[221]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 22848 24 22872
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[222]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 22944 24 22968
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[223]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 23040 24 23064
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[224]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 23136 24 23160
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[225]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 23232 24 23256
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[226]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 23328 24 23352
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[227]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 23424 24 23448
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[228]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 23520 24 23544
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[229]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 23616 24 23640
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[230]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 23712 24 23736
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[231]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 23808 24 23832
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[232]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 23904 24 23928
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[233]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 24000 24 24024
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[234]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 24096 24 24120
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[235]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 24192 24 24216
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[236]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 24288 24 24312
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[237]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 24384 24 24408
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[238]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 24480 24 24504
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[239]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 24576 24 24600
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[240]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 24672 24 24696
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[241]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 24768 24 24792
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[242]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 24864 24 24888
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[243]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 24960 24 24984
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[244]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 25056 24 25080
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[245]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 25152 24 25176
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[246]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 25248 24 25272
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[247]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 25344 24 25368
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[248]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 25440 24 25464
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[249]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 25536 24 25560
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[250]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 25632 24 25656
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[251]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 25728 24 25752
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[252]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 25824 24 25848
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[253]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 25920 24 25944
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[254]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 26016 24 26040
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[255]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 26112 24 26136
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[256]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 26208 24 26232
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[257]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 26304 24 26328
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[258]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 26400 24 26424
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[259]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 26496 24 26520
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[260]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 26592 24 26616
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[261]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 26688 24 26712
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[262]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 26784 24 26808
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[263]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 26880 24 26904
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[264]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 26976 24 27000
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[265]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 27072 24 27096
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[266]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 27168 24 27192
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[267]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 27264 24 27288
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[268]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 27360 24 27384
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[269]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 27456 24 27480
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[270]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 27552 24 27576
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[271]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 27648 24 27672
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[272]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 27744 24 27768
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[273]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 27840 24 27864
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[274]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 27936 24 27960
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[275]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 28032 24 28056
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[276]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 28128 24 28152
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[277]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 28224 24 28248
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[278]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 28320 24 28344
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[279]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 28416 24 28440
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[280]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 28512 24 28536
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[281]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 28608 24 28632
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[282]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 28704 24 28728
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[283]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 28800 24 28824
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[284]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 28896 24 28920
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[285]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 28992 24 29016
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[286]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 29088 24 29112
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[287]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 29184 24 29208
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[288]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 29280 24 29304
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[289]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 29376 24 29400
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[290]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 29472 24 29496
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[291]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 29568 24 29592
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[292]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 29664 24 29688
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[293]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 29760 24 29784
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[294]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 29856 24 29880
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[295]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 29952 24 29976
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[296]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 30048 24 30072
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[297]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 30144 24 30168
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[298]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 30240 24 30264
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[299]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 30336 24 30360
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[300]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 30432 24 30456
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[301]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 30528 24 30552
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[302]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 30624 24 30648
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[303]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 30720 24 30744
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[304]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 30816 24 30840
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[305]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 30912 24 30936
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[306]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 31008 24 31032
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[307]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 31104 24 31128
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[308]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 31200 24 31224
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[309]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 31296 24 31320
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[310]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 31392 24 31416
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[311]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 31488 24 31512
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[312]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 31584 24 31608
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[313]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 31680 24 31704
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[314]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 31776 24 31800
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[315]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 31872 24 31896
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[316]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 31968 24 31992
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[317]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 32064 24 32088
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[318]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 32160 24 32184
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[319]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 32256 24 32280
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[320]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 32352 24 32376
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[321]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 32448 24 32472
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[322]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 32544 24 32568
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[323]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 32640 24 32664
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[324]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 32736 24 32760
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[325]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 32832 24 32856
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[326]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 32928 24 32952
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[327]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 33024 24 33048
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[328]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 33120 24 33144
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[329]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 33216 24 33240
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[330]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 33312 24 33336
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[331]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 33408 24 33432
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[332]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 33504 24 33528
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[333]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 33600 24 33624
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[334]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 33696 24 33720
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[335]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 33792 24 33816
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[336]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 33888 24 33912
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[337]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 33984 24 34008
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[338]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 34080 24 34104
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[339]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 34176 24 34200
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[340]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 34272 24 34296
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[341]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 34368 24 34392
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[342]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 34464 24 34488
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[343]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 34560 24 34584
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[344]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 34656 24 34680
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[345]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 34752 24 34776
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[346]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 34848 24 34872
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[347]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 34944 24 34968
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[348]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 35040 24 35064
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[349]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 35136 24 35160
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[350]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 35232 24 35256
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[351]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 35328 24 35352
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[352]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 35424 24 35448
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[353]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 35520 24 35544
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[354]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 35616 24 35640
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[355]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 35712 24 35736
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[356]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 35808 24 35832
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[357]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 35904 24 35928
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[358]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 36000 24 36024
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[359]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 36096 24 36120
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[360]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 36192 24 36216
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[361]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 36288 24 36312
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[362]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 36384 24 36408
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[363]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 36480 24 36504
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[364]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 36576 24 36600
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[365]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 36672 24 36696
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[366]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 36768 24 36792
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[367]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 36864 24 36888
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[368]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 36960 24 36984
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[369]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 37056 24 37080
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[370]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 37152 24 37176
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[371]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 37248 24 37272
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[372]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 37344 24 37368
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[373]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 37440 24 37464
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[374]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 37536 24 37560
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[375]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 37632 24 37656
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[376]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 37728 24 37752
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[377]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 37824 24 37848
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[378]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 37920 24 37944
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[379]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 38016 24 38040
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[380]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 38112 24 38136
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[381]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 38208 24 38232
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[382]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 38304 24 38328
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[383]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 38400 24 38424
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[384]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 38496 24 38520
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[385]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 38592 24 38616
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[386]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 38688 24 38712
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[387]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 38784 24 38808
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[388]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 38880 24 38904
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[389]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 38976 24 39000
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[390]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 39072 24 39096
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[391]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 39168 24 39192
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[392]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 39264 24 39288
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[393]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 39360 24 39384
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[394]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 39456 24 39480
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[395]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 39552 24 39576
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[396]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 39648 24 39672
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[397]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 39744 24 39768
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[398]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 39840 24 39864
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[399]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 39936 24 39960
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[400]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 40032 24 40056
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[401]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 40128 24 40152
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[402]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 40224 24 40248
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[403]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 40320 24 40344
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[404]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 40416 24 40440
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[405]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 40512 24 40536
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[406]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 40608 24 40632
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[407]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 40704 24 40728
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[408]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 40800 24 40824
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[409]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 40896 24 40920
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[410]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 40992 24 41016
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[411]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 41088 24 41112
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[412]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 41184 24 41208
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[413]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 41280 24 41304
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[414]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 41376 24 41400
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[415]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 41472 24 41496
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[416]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 41568 24 41592
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[417]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 41664 24 41688
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[418]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 41760 24 41784
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[419]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 41856 24 41880
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[420]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 41952 24 41976
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[421]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 42048 24 42072
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[422]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 42144 24 42168
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[423]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 42240 24 42264
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[424]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 42336 24 42360
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[425]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 42432 24 42456
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[426]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 42528 24 42552
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[427]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 42624 24 42648
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[428]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 42720 24 42744
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[429]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 42816 24 42840
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[430]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 42912 24 42936
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[431]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 43008 24 43032
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[432]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 43104 24 43128
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[433]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 43200 24 43224
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[434]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 43296 24 43320
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[435]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 43392 24 43416
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[436]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 43488 24 43512
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[437]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 43584 24 43608
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[438]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 43680 24 43704
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[439]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 43776 24 43800
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[440]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 43872 24 43896
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[441]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 43968 24 43992
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[442]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 44064 24 44088
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[443]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 44160 24 44184
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[444]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 44256 24 44280
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[445]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 44352 24 44376
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[446]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 44448 24 44472
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[447]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 44544 24 44568
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[448]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 44640 24 44664
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[449]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 44736 24 44760
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[450]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 44832 24 44856
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[451]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 44928 24 44952
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[452]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 45024 24 45048
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[453]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 45120 24 45144
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[454]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 45216 24 45240
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[455]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 45312 24 45336
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[456]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 45408 24 45432
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[457]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 45504 24 45528
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[458]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 45600 24 45624
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[459]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 45696 24 45720
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[460]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 45792 24 45816
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[461]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 45888 24 45912
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[462]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 45984 24 46008
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[463]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 46080 24 46104
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[464]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 46176 24 46200
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[465]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 46272 24 46296
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[466]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 46368 24 46392
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[467]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 46464 24 46488
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[468]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 46560 24 46584
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[469]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 46656 24 46680
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[470]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 46752 24 46776
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[471]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 46848 24 46872
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[472]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 46944 24 46968
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[473]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 47040 24 47064
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[474]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 47136 24 47160
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[475]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 47232 24 47256
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[476]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 47328 24 47352
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[477]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 47424 24 47448
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[478]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 47520 24 47544
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[479]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 47616 24 47640
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[480]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 47712 24 47736
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[481]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 47808 24 47832
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[482]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 47904 24 47928
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[483]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 48000 24 48024
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[484]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 48096 24 48120
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[485]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 48192 24 48216
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[486]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 48288 24 48312
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[487]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 48384 24 48408
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[488]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 48480 24 48504
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[489]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 48576 24 48600
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[490]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 48672 24 48696
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[491]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 48768 24 48792
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[492]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 48864 24 48888
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[493]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 48960 24 48984
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[494]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 49056 24 49080
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[495]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 49152 24 49176
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[496]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 49248 24 49272
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[497]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 49344 24 49368
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[498]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 49440 24 49464
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[499]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 49536 24 49560
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[500]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 49632 24 49656
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[501]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 49728 24 49752
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[502]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 49824 24 49848
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[503]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 49920 24 49944
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[504]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 50016 24 50040
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[505]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 50112 24 50136
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[506]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 50208 24 50232
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[507]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 50304 24 50328
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[508]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 50400 24 50424
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[509]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 50496 24 50520
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[510]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 50592 24 50616
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[511]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 50688 24 50712
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[512]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 50784 24 50808
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[513]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 50880 24 50904
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[514]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 50976 24 51000
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[515]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 51072 24 51096
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[516]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 51168 24 51192
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[517]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 51264 24 51288
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[518]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 51360 24 51384
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[519]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 51456 24 51480
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[520]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 51552 24 51576
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[521]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 51648 24 51672
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[522]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 51744 24 51768
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[523]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 51840 24 51864
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[524]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 51936 24 51960
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[525]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 52032 24 52056
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[526]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 52128 24 52152
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[527]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 52224 24 52248
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[528]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 52320 24 52344
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[529]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 52416 24 52440
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[530]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 52512 24 52536
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[531]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 52608 24 52632
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[532]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 52704 24 52728
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[533]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 52800 24 52824
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[534]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 52896 24 52920
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[535]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 52992 24 53016
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[536]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 53088 24 53112
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[537]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 53184 24 53208
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[538]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 53280 24 53304
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[539]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 53376 24 53400
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[540]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 53472 24 53496
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[541]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 53568 24 53592
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[542]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 53664 24 53688
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[543]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 53760 24 53784
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[544]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 53856 24 53880
$port setPlacementStatus FIRM
set term [$block findBTerm {rd_out[545]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 53952 24 53976
$port setPlacementStatus FIRM
set term [$block findBTerm {w_ce_in}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 54048 24 54072
$port setPlacementStatus FIRM
set term [$block findBTerm {w_addr_in[0]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 54144 24 54168
$port setPlacementStatus FIRM
set term [$block findBTerm {w_addr_in[1]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 54240 24 54264
$port setPlacementStatus FIRM
set term [$block findBTerm {w_addr_in[2]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 54336 24 54360
$port setPlacementStatus FIRM
set term [$block findBTerm {w_addr_in[3]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 54432 24 54456
$port setPlacementStatus FIRM
set term [$block findBTerm {w_addr_in[4]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 54528 24 54552
$port setPlacementStatus FIRM
set term [$block findBTerm {w_addr_in[5]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 54624 24 54648
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[0]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 54720 24 54744
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[1]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 54816 24 54840
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[2]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 54912 24 54936
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[3]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 55008 24 55032
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[4]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 55104 24 55128
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[5]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 55200 24 55224
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[6]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 55296 24 55320
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[7]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 55392 24 55416
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[8]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 55488 24 55512
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[9]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 55584 24 55608
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[10]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 55680 24 55704
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[11]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 55776 24 55800
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[12]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 55872 24 55896
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[13]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 55968 24 55992
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[14]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 56064 24 56088
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[15]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 56160 24 56184
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[16]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 56256 24 56280
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[17]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 56352 24 56376
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[18]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 56448 24 56472
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[19]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 56544 24 56568
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[20]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 56640 24 56664
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[21]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 56736 24 56760
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[22]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 56832 24 56856
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[23]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 56928 24 56952
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[24]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 57024 24 57048
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[25]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 57120 24 57144
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[26]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 57216 24 57240
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[27]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 57312 24 57336
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[28]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 57408 24 57432
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[29]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 57504 24 57528
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[30]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 57600 24 57624
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[31]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 57696 24 57720
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[32]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 57792 24 57816
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[33]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 57888 24 57912
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[34]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 57984 24 58008
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[35]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 58080 24 58104
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[36]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 58176 24 58200
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[37]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 58272 24 58296
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[38]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 58368 24 58392
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[39]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 58464 24 58488
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[40]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 58560 24 58584
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[41]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 58656 24 58680
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[42]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 58752 24 58776
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[43]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 58848 24 58872
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[44]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 58944 24 58968
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[45]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 59040 24 59064
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[46]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 59136 24 59160
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[47]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 59232 24 59256
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[48]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 59328 24 59352
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[49]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 59424 24 59448
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[50]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 59520 24 59544
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[51]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 59616 24 59640
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[52]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 59712 24 59736
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[53]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 59808 24 59832
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[54]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 59904 24 59928
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[55]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 60000 24 60024
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[56]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 60096 24 60120
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[57]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 60192 24 60216
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[58]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 60288 24 60312
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[59]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 60384 24 60408
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[60]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 60480 24 60504
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[61]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 60576 24 60600
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[62]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 60672 24 60696
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[63]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 60768 24 60792
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[64]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 60864 24 60888
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[65]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 60960 24 60984
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[66]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 61056 24 61080
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[67]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 61152 24 61176
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[68]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 61248 24 61272
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[69]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 61344 24 61368
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[70]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 61440 24 61464
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[71]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 61536 24 61560
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[72]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 61632 24 61656
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[73]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 61728 24 61752
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[74]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 61824 24 61848
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[75]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 61920 24 61944
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[76]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 62016 24 62040
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[77]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 62112 24 62136
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[78]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 62208 24 62232
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[79]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 62304 24 62328
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[80]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 62400 24 62424
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[81]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 62496 24 62520
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[82]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 62592 24 62616
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[83]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 62688 24 62712
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[84]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 62784 24 62808
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[85]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 62880 24 62904
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[86]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 62976 24 63000
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[87]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 63072 24 63096
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[88]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 63168 24 63192
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[89]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 63264 24 63288
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[90]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 63360 24 63384
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[91]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 63456 24 63480
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[92]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 63552 24 63576
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[93]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 63648 24 63672
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[94]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 63744 24 63768
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[95]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 63840 24 63864
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[96]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 63936 24 63960
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[97]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 64032 24 64056
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[98]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 64128 24 64152
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[99]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 64224 24 64248
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[100]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 64320 24 64344
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[101]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 64416 24 64440
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[102]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 64512 24 64536
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[103]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 64608 24 64632
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[104]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 64704 24 64728
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[105]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 64800 24 64824
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[106]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 64896 24 64920
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[107]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 64992 24 65016
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[108]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 65088 24 65112
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[109]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 65184 24 65208
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[110]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 65280 24 65304
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[111]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 65376 24 65400
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[112]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 65472 24 65496
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[113]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 65568 24 65592
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[114]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 65664 24 65688
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[115]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 65760 24 65784
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[116]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 65856 24 65880
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[117]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 65952 24 65976
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[118]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 66048 24 66072
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[119]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 66144 24 66168
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[120]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 66240 24 66264
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[121]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 66336 24 66360
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[122]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 66432 24 66456
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[123]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 66528 24 66552
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[124]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 66624 24 66648
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[125]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 66720 24 66744
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[126]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 66816 24 66840
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[127]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 66912 24 66936
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[128]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 67008 24 67032
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[129]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 67104 24 67128
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[130]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 67200 24 67224
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[131]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 67296 24 67320
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[132]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 67392 24 67416
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[133]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 67488 24 67512
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[134]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 67584 24 67608
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[135]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 67680 24 67704
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[136]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 67776 24 67800
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[137]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 67872 24 67896
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[138]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 67968 24 67992
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[139]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 68064 24 68088
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[140]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 68160 24 68184
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[141]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 68256 24 68280
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[142]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 68352 24 68376
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[143]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 68448 24 68472
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[144]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 68544 24 68568
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[145]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 68640 24 68664
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[146]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 68736 24 68760
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[147]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 68832 24 68856
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[148]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 68928 24 68952
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[149]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 69024 24 69048
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[150]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 69120 24 69144
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[151]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 69216 24 69240
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[152]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 69312 24 69336
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[153]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 69408 24 69432
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[154]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 69504 24 69528
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[155]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 69600 24 69624
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[156]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 69696 24 69720
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[157]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 69792 24 69816
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[158]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 69888 24 69912
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[159]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 69984 24 70008
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[160]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 70080 24 70104
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[161]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 70176 24 70200
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[162]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 70272 24 70296
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[163]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 70368 24 70392
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[164]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 70464 24 70488
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[165]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 70560 24 70584
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[166]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 70656 24 70680
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[167]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 70752 24 70776
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[168]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 70848 24 70872
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[169]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 70944 24 70968
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[170]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 71040 24 71064
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[171]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 71136 24 71160
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[172]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 71232 24 71256
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[173]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 71328 24 71352
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[174]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 71424 24 71448
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[175]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 71520 24 71544
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[176]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 71616 24 71640
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[177]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 71712 24 71736
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[178]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 71808 24 71832
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[179]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 71904 24 71928
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[180]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 72000 24 72024
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[181]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 72096 24 72120
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[182]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 72192 24 72216
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[183]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 72288 24 72312
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[184]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 72384 24 72408
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[185]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 72480 24 72504
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[186]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 72576 24 72600
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[187]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 72672 24 72696
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[188]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 72768 24 72792
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[189]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 72864 24 72888
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[190]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 72960 24 72984
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[191]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 73056 24 73080
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[192]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 73152 24 73176
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[193]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 73248 24 73272
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[194]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 73344 24 73368
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[195]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 73440 24 73464
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[196]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 73536 24 73560
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[197]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 73632 24 73656
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[198]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 73728 24 73752
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[199]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 73824 24 73848
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[200]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 73920 24 73944
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[201]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 74016 24 74040
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[202]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 74112 24 74136
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[203]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 74208 24 74232
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[204]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 74304 24 74328
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[205]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 74400 24 74424
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[206]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 74496 24 74520
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[207]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 74592 24 74616
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[208]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 74688 24 74712
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[209]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 74784 24 74808
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[210]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 74880 24 74904
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[211]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 74976 24 75000
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[212]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 75072 24 75096
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[213]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 75168 24 75192
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[214]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 75264 24 75288
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[215]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 75360 24 75384
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[216]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 75456 24 75480
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[217]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 75552 24 75576
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[218]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 75648 24 75672
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[219]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 75744 24 75768
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[220]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 75840 24 75864
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[221]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 75936 24 75960
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[222]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 76032 24 76056
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[223]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 76128 24 76152
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[224]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 76224 24 76248
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[225]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 76320 24 76344
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[226]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 76416 24 76440
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[227]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 76512 24 76536
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[228]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 76608 24 76632
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[229]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 76704 24 76728
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[230]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 76800 24 76824
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[231]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 76896 24 76920
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[232]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 76992 24 77016
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[233]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 77088 24 77112
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[234]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 77184 24 77208
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[235]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 77280 24 77304
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[236]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 77376 24 77400
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[237]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 77472 24 77496
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[238]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 77568 24 77592
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[239]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 77664 24 77688
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[240]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 77760 24 77784
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[241]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 77856 24 77880
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[242]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 77952 24 77976
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[243]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 78048 24 78072
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[244]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 78144 24 78168
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[245]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 78240 24 78264
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[246]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 78336 24 78360
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[247]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 78432 24 78456
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[248]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 78528 24 78552
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[249]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 78624 24 78648
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[250]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 78720 24 78744
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[251]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 78816 24 78840
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[252]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 78912 24 78936
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[253]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 79008 24 79032
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[254]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 79104 24 79128
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[255]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 79200 24 79224
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[256]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 79296 24 79320
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[257]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 79392 24 79416
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[258]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 79488 24 79512
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[259]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 79584 24 79608
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[260]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 79680 24 79704
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[261]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 79776 24 79800
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[262]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 79872 24 79896
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[263]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 79968 24 79992
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[264]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 0 80064 24 80088
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[265]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 768 178632 792
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[266]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 864 178632 888
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[267]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 960 178632 984
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[268]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 1056 178632 1080
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[269]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 1152 178632 1176
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[270]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 1248 178632 1272
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[271]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 1344 178632 1368
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[272]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 1440 178632 1464
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[273]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 1536 178632 1560
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[274]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 1632 178632 1656
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[275]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 1728 178632 1752
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[276]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 1824 178632 1848
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[277]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 1920 178632 1944
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[278]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 2016 178632 2040
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[279]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 2112 178632 2136
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[280]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 2208 178632 2232
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[281]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 2304 178632 2328
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[282]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 2400 178632 2424
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[283]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 2496 178632 2520
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[284]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 2592 178632 2616
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[285]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 2688 178632 2712
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[286]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 2784 178632 2808
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[287]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 2880 178632 2904
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[288]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 2976 178632 3000
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[289]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 3072 178632 3096
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[290]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 3168 178632 3192
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[291]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 3264 178632 3288
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[292]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 3360 178632 3384
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[293]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 3456 178632 3480
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[294]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 3552 178632 3576
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[295]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 3648 178632 3672
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[296]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 3744 178632 3768
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[297]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 3840 178632 3864
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[298]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 3936 178632 3960
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[299]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 4032 178632 4056
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[300]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 4128 178632 4152
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[301]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 4224 178632 4248
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[302]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 4320 178632 4344
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[303]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 4416 178632 4440
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[304]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 4512 178632 4536
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[305]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 4608 178632 4632
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[306]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 4704 178632 4728
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[307]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 4800 178632 4824
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[308]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 4896 178632 4920
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[309]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 4992 178632 5016
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[310]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 5088 178632 5112
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[311]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 5184 178632 5208
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[312]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 5280 178632 5304
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[313]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 5376 178632 5400
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[314]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 5472 178632 5496
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[315]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 5568 178632 5592
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[316]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 5664 178632 5688
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[317]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 5760 178632 5784
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[318]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 5856 178632 5880
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[319]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 5952 178632 5976
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[320]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 6048 178632 6072
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[321]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 6144 178632 6168
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[322]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 6240 178632 6264
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[323]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 6336 178632 6360
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[324]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 6432 178632 6456
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[325]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 6528 178632 6552
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[326]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 6624 178632 6648
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[327]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 6720 178632 6744
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[328]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 6816 178632 6840
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[329]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 6912 178632 6936
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[330]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 7008 178632 7032
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[331]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 7104 178632 7128
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[332]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 7200 178632 7224
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[333]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 7296 178632 7320
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[334]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 7392 178632 7416
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[335]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 7488 178632 7512
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[336]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 7584 178632 7608
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[337]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 7680 178632 7704
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[338]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 7776 178632 7800
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[339]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 7872 178632 7896
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[340]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 7968 178632 7992
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[341]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 8064 178632 8088
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[342]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 8160 178632 8184
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[343]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 8256 178632 8280
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[344]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 8352 178632 8376
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[345]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 8448 178632 8472
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[346]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 8544 178632 8568
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[347]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 8640 178632 8664
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[348]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 8736 178632 8760
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[349]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 8832 178632 8856
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[350]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 8928 178632 8952
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[351]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 9024 178632 9048
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[352]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 9120 178632 9144
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[353]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 9216 178632 9240
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[354]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 9312 178632 9336
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[355]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 9408 178632 9432
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[356]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 9504 178632 9528
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[357]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 9600 178632 9624
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[358]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 9696 178632 9720
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[359]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 9792 178632 9816
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[360]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 9888 178632 9912
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[361]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 9984 178632 10008
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[362]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 10080 178632 10104
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[363]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 10176 178632 10200
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[364]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 10272 178632 10296
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[365]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 10368 178632 10392
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[366]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 10464 178632 10488
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[367]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 10560 178632 10584
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[368]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 10656 178632 10680
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[369]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 10752 178632 10776
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[370]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 10848 178632 10872
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[371]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 10944 178632 10968
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[372]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 11040 178632 11064
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[373]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 11136 178632 11160
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[374]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 11232 178632 11256
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[375]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 11328 178632 11352
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[376]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 11424 178632 11448
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[377]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 11520 178632 11544
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[378]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 11616 178632 11640
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[379]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 11712 178632 11736
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[380]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 11808 178632 11832
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[381]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 11904 178632 11928
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[382]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 12000 178632 12024
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[383]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 12096 178632 12120
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[384]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 12192 178632 12216
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[385]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 12288 178632 12312
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[386]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 12384 178632 12408
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[387]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 12480 178632 12504
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[388]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 12576 178632 12600
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[389]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 12672 178632 12696
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[390]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 12768 178632 12792
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[391]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 12864 178632 12888
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[392]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 12960 178632 12984
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[393]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 13056 178632 13080
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[394]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 13152 178632 13176
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[395]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 13248 178632 13272
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[396]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 13344 178632 13368
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[397]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 13440 178632 13464
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[398]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 13536 178632 13560
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[399]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 13632 178632 13656
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[400]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 13728 178632 13752
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[401]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 13824 178632 13848
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[402]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 13920 178632 13944
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[403]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 14016 178632 14040
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[404]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 14112 178632 14136
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[405]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 14208 178632 14232
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[406]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 14304 178632 14328
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[407]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 14400 178632 14424
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[408]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 14496 178632 14520
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[409]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 14592 178632 14616
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[410]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 14688 178632 14712
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[411]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 14784 178632 14808
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[412]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 14880 178632 14904
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[413]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 14976 178632 15000
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[414]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 15072 178632 15096
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[415]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 15168 178632 15192
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[416]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 15264 178632 15288
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[417]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 15360 178632 15384
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[418]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 15456 178632 15480
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[419]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 15552 178632 15576
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[420]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 15648 178632 15672
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[421]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 15744 178632 15768
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[422]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 15840 178632 15864
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[423]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 15936 178632 15960
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[424]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 16032 178632 16056
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[425]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 16128 178632 16152
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[426]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 16224 178632 16248
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[427]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 16320 178632 16344
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[428]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 16416 178632 16440
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[429]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 16512 178632 16536
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[430]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 16608 178632 16632
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[431]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 16704 178632 16728
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[432]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 16800 178632 16824
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[433]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 16896 178632 16920
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[434]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 16992 178632 17016
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[435]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 17088 178632 17112
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[436]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 17184 178632 17208
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[437]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 17280 178632 17304
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[438]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 17376 178632 17400
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[439]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 17472 178632 17496
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[440]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 17568 178632 17592
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[441]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 17664 178632 17688
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[442]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 17760 178632 17784
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[443]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 17856 178632 17880
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[444]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 17952 178632 17976
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[445]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 18048 178632 18072
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[446]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 18144 178632 18168
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[447]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 18240 178632 18264
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[448]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 18336 178632 18360
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[449]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 18432 178632 18456
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[450]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 18528 178632 18552
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[451]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 18624 178632 18648
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[452]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 18720 178632 18744
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[453]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 18816 178632 18840
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[454]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 18912 178632 18936
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[455]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 19008 178632 19032
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[456]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 19104 178632 19128
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[457]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 19200 178632 19224
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[458]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 19296 178632 19320
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[459]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 19392 178632 19416
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[460]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 19488 178632 19512
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[461]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 19584 178632 19608
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[462]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 19680 178632 19704
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[463]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 19776 178632 19800
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[464]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 19872 178632 19896
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[465]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 19968 178632 19992
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[466]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 20064 178632 20088
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[467]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 20160 178632 20184
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[468]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 20256 178632 20280
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[469]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 20352 178632 20376
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[470]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 20448 178632 20472
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[471]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 20544 178632 20568
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[472]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 20640 178632 20664
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[473]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 20736 178632 20760
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[474]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 20832 178632 20856
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[475]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 20928 178632 20952
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[476]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 21024 178632 21048
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[477]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 21120 178632 21144
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[478]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 21216 178632 21240
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[479]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 21312 178632 21336
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[480]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 21408 178632 21432
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[481]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 21504 178632 21528
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[482]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 21600 178632 21624
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[483]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 21696 178632 21720
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[484]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 21792 178632 21816
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[485]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 21888 178632 21912
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[486]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 21984 178632 22008
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[487]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 22080 178632 22104
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[488]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 22176 178632 22200
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[489]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 22272 178632 22296
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[490]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 22368 178632 22392
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[491]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 22464 178632 22488
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[492]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 22560 178632 22584
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[493]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 22656 178632 22680
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[494]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 22752 178632 22776
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[495]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 22848 178632 22872
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[496]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 22944 178632 22968
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[497]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 23040 178632 23064
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[498]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 23136 178632 23160
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[499]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 23232 178632 23256
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[500]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 23328 178632 23352
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[501]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 23424 178632 23448
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[502]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 23520 178632 23544
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[503]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 23616 178632 23640
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[504]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 23712 178632 23736
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[505]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 23808 178632 23832
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[506]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 23904 178632 23928
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[507]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 24000 178632 24024
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[508]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 24096 178632 24120
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[509]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 24192 178632 24216
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[510]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 24288 178632 24312
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[511]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 24384 178632 24408
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[512]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 24480 178632 24504
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[513]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 24576 178632 24600
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[514]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 24672 178632 24696
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[515]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 24768 178632 24792
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[516]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 24864 178632 24888
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[517]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 24960 178632 24984
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[518]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 25056 178632 25080
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[519]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 25152 178632 25176
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[520]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 25248 178632 25272
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[521]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 25344 178632 25368
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[522]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 25440 178632 25464
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[523]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 25536 178632 25560
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[524]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 25632 178632 25656
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[525]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 25728 178632 25752
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[526]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 25824 178632 25848
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[527]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 25920 178632 25944
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[528]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 26016 178632 26040
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[529]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 26112 178632 26136
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[530]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 26208 178632 26232
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[531]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 26304 178632 26328
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[532]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 26400 178632 26424
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[533]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 26496 178632 26520
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[534]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 26592 178632 26616
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[535]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 26688 178632 26712
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[536]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 26784 178632 26808
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[537]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 26880 178632 26904
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[538]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 26976 178632 27000
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[539]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 27072 178632 27096
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[540]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 27168 178632 27192
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[541]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 27264 178632 27288
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[542]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 27360 178632 27384
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[543]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 27456 178632 27480
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[544]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 27552 178632 27576
$port setPlacementStatus FIRM
set term [$block findBTerm {wd_in[545]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 27648 178632 27672
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[0]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 27744 178632 27768
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[1]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 27840 178632 27864
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[2]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 27936 178632 27960
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[3]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 28032 178632 28056
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[4]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 28128 178632 28152
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[5]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 28224 178632 28248
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[6]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 28320 178632 28344
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[7]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 28416 178632 28440
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[8]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 28512 178632 28536
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[9]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 28608 178632 28632
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[10]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 28704 178632 28728
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[11]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 28800 178632 28824
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[12]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 28896 178632 28920
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[13]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 28992 178632 29016
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[14]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 29088 178632 29112
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[15]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 29184 178632 29208
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[16]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 29280 178632 29304
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[17]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 29376 178632 29400
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[18]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 29472 178632 29496
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[19]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 29568 178632 29592
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[20]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 29664 178632 29688
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[21]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 29760 178632 29784
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[22]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 29856 178632 29880
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[23]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 29952 178632 29976
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[24]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 30048 178632 30072
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[25]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 30144 178632 30168
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[26]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 30240 178632 30264
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[27]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 30336 178632 30360
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[28]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 30432 178632 30456
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[29]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 30528 178632 30552
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[30]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 30624 178632 30648
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[31]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 30720 178632 30744
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[32]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 30816 178632 30840
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[33]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 30912 178632 30936
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[34]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 31008 178632 31032
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[35]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 31104 178632 31128
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[36]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 31200 178632 31224
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[37]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 31296 178632 31320
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[38]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 31392 178632 31416
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[39]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 31488 178632 31512
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[40]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 31584 178632 31608
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[41]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 31680 178632 31704
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[42]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 31776 178632 31800
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[43]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 31872 178632 31896
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[44]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 31968 178632 31992
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[45]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 32064 178632 32088
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[46]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 32160 178632 32184
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[47]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 32256 178632 32280
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[48]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 32352 178632 32376
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[49]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 32448 178632 32472
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[50]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 32544 178632 32568
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[51]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 32640 178632 32664
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[52]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 32736 178632 32760
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[53]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 32832 178632 32856
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[54]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 32928 178632 32952
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[55]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 33024 178632 33048
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[56]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 33120 178632 33144
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[57]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 33216 178632 33240
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[58]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 33312 178632 33336
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[59]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 33408 178632 33432
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[60]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 33504 178632 33528
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[61]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 33600 178632 33624
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[62]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 33696 178632 33720
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[63]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 33792 178632 33816
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[64]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 33888 178632 33912
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[65]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 33984 178632 34008
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[66]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 34080 178632 34104
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[67]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 34176 178632 34200
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[68]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 34272 178632 34296
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[69]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 34368 178632 34392
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[70]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 34464 178632 34488
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[71]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 34560 178632 34584
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[72]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 34656 178632 34680
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[73]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 34752 178632 34776
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[74]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 34848 178632 34872
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[75]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 34944 178632 34968
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[76]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 35040 178632 35064
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[77]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 35136 178632 35160
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[78]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 35232 178632 35256
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[79]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 35328 178632 35352
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[80]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 35424 178632 35448
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[81]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 35520 178632 35544
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[82]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 35616 178632 35640
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[83]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 35712 178632 35736
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[84]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 35808 178632 35832
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[85]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 35904 178632 35928
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[86]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 36000 178632 36024
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[87]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 36096 178632 36120
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[88]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 36192 178632 36216
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[89]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 36288 178632 36312
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[90]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 36384 178632 36408
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[91]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 36480 178632 36504
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[92]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 36576 178632 36600
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[93]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 36672 178632 36696
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[94]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 36768 178632 36792
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[95]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 36864 178632 36888
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[96]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 36960 178632 36984
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[97]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 37056 178632 37080
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[98]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 37152 178632 37176
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[99]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 37248 178632 37272
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[100]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 37344 178632 37368
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[101]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 37440 178632 37464
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[102]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 37536 178632 37560
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[103]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 37632 178632 37656
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[104]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 37728 178632 37752
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[105]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 37824 178632 37848
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[106]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 37920 178632 37944
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[107]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 38016 178632 38040
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[108]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 38112 178632 38136
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[109]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 38208 178632 38232
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[110]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 38304 178632 38328
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[111]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 38400 178632 38424
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[112]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 38496 178632 38520
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[113]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 38592 178632 38616
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[114]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 38688 178632 38712
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[115]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 38784 178632 38808
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[116]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 38880 178632 38904
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[117]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 38976 178632 39000
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[118]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 39072 178632 39096
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[119]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 39168 178632 39192
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[120]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 39264 178632 39288
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[121]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 39360 178632 39384
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[122]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 39456 178632 39480
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[123]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 39552 178632 39576
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[124]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 39648 178632 39672
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[125]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 39744 178632 39768
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[126]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 39840 178632 39864
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[127]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 39936 178632 39960
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[128]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 40032 178632 40056
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[129]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 40128 178632 40152
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[130]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 40224 178632 40248
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[131]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 40320 178632 40344
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[132]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 40416 178632 40440
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[133]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 40512 178632 40536
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[134]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 40608 178632 40632
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[135]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 40704 178632 40728
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[136]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 40800 178632 40824
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[137]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 40896 178632 40920
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[138]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 40992 178632 41016
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[139]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 41088 178632 41112
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[140]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 41184 178632 41208
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[141]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 41280 178632 41304
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[142]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 41376 178632 41400
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[143]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 41472 178632 41496
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[144]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 41568 178632 41592
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[145]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 41664 178632 41688
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[146]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 41760 178632 41784
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[147]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 41856 178632 41880
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[148]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 41952 178632 41976
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[149]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 42048 178632 42072
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[150]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 42144 178632 42168
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[151]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 42240 178632 42264
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[152]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 42336 178632 42360
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[153]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 42432 178632 42456
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[154]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 42528 178632 42552
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[155]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 42624 178632 42648
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[156]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 42720 178632 42744
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[157]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 42816 178632 42840
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[158]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 42912 178632 42936
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[159]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 43008 178632 43032
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[160]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 43104 178632 43128
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[161]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 43200 178632 43224
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[162]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 43296 178632 43320
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[163]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 43392 178632 43416
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[164]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 43488 178632 43512
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[165]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 43584 178632 43608
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[166]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 43680 178632 43704
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[167]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 43776 178632 43800
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[168]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 43872 178632 43896
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[169]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 43968 178632 43992
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[170]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 44064 178632 44088
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[171]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 44160 178632 44184
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[172]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 44256 178632 44280
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[173]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 44352 178632 44376
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[174]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 44448 178632 44472
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[175]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 44544 178632 44568
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[176]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 44640 178632 44664
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[177]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 44736 178632 44760
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[178]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 44832 178632 44856
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[179]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 44928 178632 44952
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[180]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 45024 178632 45048
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[181]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 45120 178632 45144
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[182]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 45216 178632 45240
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[183]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 45312 178632 45336
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[184]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 45408 178632 45432
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[185]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 45504 178632 45528
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[186]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 45600 178632 45624
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[187]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 45696 178632 45720
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[188]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 45792 178632 45816
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[189]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 45888 178632 45912
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[190]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 45984 178632 46008
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[191]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 46080 178632 46104
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[192]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 46176 178632 46200
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[193]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 46272 178632 46296
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[194]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 46368 178632 46392
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[195]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 46464 178632 46488
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[196]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 46560 178632 46584
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[197]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 46656 178632 46680
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[198]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 46752 178632 46776
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[199]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 46848 178632 46872
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[200]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 46944 178632 46968
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[201]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 47040 178632 47064
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[202]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 47136 178632 47160
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[203]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 47232 178632 47256
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[204]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 47328 178632 47352
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[205]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 47424 178632 47448
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[206]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 47520 178632 47544
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[207]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 47616 178632 47640
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[208]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 47712 178632 47736
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[209]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 47808 178632 47832
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[210]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 47904 178632 47928
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[211]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 48000 178632 48024
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[212]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 48096 178632 48120
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[213]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 48192 178632 48216
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[214]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 48288 178632 48312
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[215]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 48384 178632 48408
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[216]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 48480 178632 48504
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[217]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 48576 178632 48600
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[218]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 48672 178632 48696
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[219]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 48768 178632 48792
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[220]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 48864 178632 48888
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[221]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 48960 178632 48984
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[222]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 49056 178632 49080
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[223]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 49152 178632 49176
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[224]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 49248 178632 49272
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[225]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 49344 178632 49368
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[226]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 49440 178632 49464
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[227]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 49536 178632 49560
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[228]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 49632 178632 49656
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[229]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 49728 178632 49752
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[230]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 49824 178632 49848
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[231]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 49920 178632 49944
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[232]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 50016 178632 50040
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[233]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 50112 178632 50136
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[234]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 50208 178632 50232
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[235]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 50304 178632 50328
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[236]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 50400 178632 50424
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[237]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 50496 178632 50520
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[238]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 50592 178632 50616
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[239]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 50688 178632 50712
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[240]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 50784 178632 50808
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[241]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 50880 178632 50904
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[242]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 50976 178632 51000
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[243]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 51072 178632 51096
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[244]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 51168 178632 51192
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[245]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 51264 178632 51288
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[246]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 51360 178632 51384
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[247]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 51456 178632 51480
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[248]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 51552 178632 51576
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[249]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 51648 178632 51672
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[250]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 51744 178632 51768
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[251]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 51840 178632 51864
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[252]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 51936 178632 51960
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[253]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 52032 178632 52056
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[254]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 52128 178632 52152
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[255]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 52224 178632 52248
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[256]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 52320 178632 52344
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[257]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 52416 178632 52440
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[258]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 52512 178632 52536
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[259]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 52608 178632 52632
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[260]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 52704 178632 52728
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[261]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 52800 178632 52824
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[262]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 52896 178632 52920
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[263]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 52992 178632 53016
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[264]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 53088 178632 53112
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[265]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 53184 178632 53208
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[266]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 53280 178632 53304
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[267]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 53376 178632 53400
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[268]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 53472 178632 53496
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[269]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 53568 178632 53592
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[270]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 53664 178632 53688
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[271]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 53760 178632 53784
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[272]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 53856 178632 53880
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[273]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 53952 178632 53976
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[274]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 54048 178632 54072
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[275]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 54144 178632 54168
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[276]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 54240 178632 54264
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[277]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 54336 178632 54360
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[278]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 54432 178632 54456
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[279]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 54528 178632 54552
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[280]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 54624 178632 54648
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[281]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 54720 178632 54744
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[282]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 54816 178632 54840
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[283]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 54912 178632 54936
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[284]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 55008 178632 55032
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[285]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 55104 178632 55128
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[286]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 55200 178632 55224
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[287]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 55296 178632 55320
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[288]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 55392 178632 55416
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[289]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 55488 178632 55512
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[290]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 55584 178632 55608
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[291]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 55680 178632 55704
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[292]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 55776 178632 55800
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[293]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 55872 178632 55896
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[294]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 55968 178632 55992
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[295]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 56064 178632 56088
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[296]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 56160 178632 56184
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[297]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 56256 178632 56280
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[298]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 56352 178632 56376
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[299]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 56448 178632 56472
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[300]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 56544 178632 56568
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[301]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 56640 178632 56664
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[302]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 56736 178632 56760
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[303]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 56832 178632 56856
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[304]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 56928 178632 56952
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[305]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 57024 178632 57048
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[306]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 57120 178632 57144
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[307]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 57216 178632 57240
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[308]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 57312 178632 57336
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[309]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 57408 178632 57432
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[310]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 57504 178632 57528
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[311]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 57600 178632 57624
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[312]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 57696 178632 57720
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[313]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 57792 178632 57816
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[314]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 57888 178632 57912
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[315]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 57984 178632 58008
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[316]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 58080 178632 58104
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[317]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 58176 178632 58200
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[318]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 58272 178632 58296
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[319]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 58368 178632 58392
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[320]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 58464 178632 58488
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[321]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 58560 178632 58584
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[322]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 58656 178632 58680
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[323]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 58752 178632 58776
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[324]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 58848 178632 58872
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[325]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 58944 178632 58968
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[326]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 59040 178632 59064
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[327]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 59136 178632 59160
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[328]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 59232 178632 59256
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[329]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 59328 178632 59352
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[330]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 59424 178632 59448
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[331]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 59520 178632 59544
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[332]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 59616 178632 59640
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[333]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 59712 178632 59736
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[334]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 59808 178632 59832
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[335]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 59904 178632 59928
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[336]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 60000 178632 60024
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[337]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 60096 178632 60120
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[338]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 60192 178632 60216
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[339]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 60288 178632 60312
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[340]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 60384 178632 60408
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[341]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 60480 178632 60504
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[342]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 60576 178632 60600
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[343]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 60672 178632 60696
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[344]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 60768 178632 60792
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[345]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 60864 178632 60888
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[346]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 60960 178632 60984
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[347]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 61056 178632 61080
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[348]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 61152 178632 61176
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[349]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 61248 178632 61272
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[350]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 61344 178632 61368
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[351]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 61440 178632 61464
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[352]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 61536 178632 61560
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[353]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 61632 178632 61656
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[354]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 61728 178632 61752
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[355]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 61824 178632 61848
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[356]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 61920 178632 61944
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[357]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 62016 178632 62040
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[358]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 62112 178632 62136
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[359]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 62208 178632 62232
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[360]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 62304 178632 62328
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[361]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 62400 178632 62424
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[362]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 62496 178632 62520
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[363]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 62592 178632 62616
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[364]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 62688 178632 62712
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[365]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 62784 178632 62808
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[366]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 62880 178632 62904
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[367]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 62976 178632 63000
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[368]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 63072 178632 63096
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[369]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 63168 178632 63192
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[370]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 63264 178632 63288
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[371]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 63360 178632 63384
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[372]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 63456 178632 63480
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[373]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 63552 178632 63576
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[374]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 63648 178632 63672
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[375]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 63744 178632 63768
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[376]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 63840 178632 63864
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[377]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 63936 178632 63960
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[378]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 64032 178632 64056
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[379]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 64128 178632 64152
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[380]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 64224 178632 64248
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[381]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 64320 178632 64344
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[382]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 64416 178632 64440
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[383]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 64512 178632 64536
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[384]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 64608 178632 64632
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[385]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 64704 178632 64728
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[386]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 64800 178632 64824
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[387]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 64896 178632 64920
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[388]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 64992 178632 65016
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[389]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 65088 178632 65112
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[390]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 65184 178632 65208
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[391]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 65280 178632 65304
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[392]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 65376 178632 65400
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[393]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 65472 178632 65496
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[394]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 65568 178632 65592
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[395]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 65664 178632 65688
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[396]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 65760 178632 65784
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[397]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 65856 178632 65880
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[398]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 65952 178632 65976
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[399]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 66048 178632 66072
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[400]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 66144 178632 66168
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[401]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 66240 178632 66264
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[402]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 66336 178632 66360
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[403]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 66432 178632 66456
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[404]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 66528 178632 66552
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[405]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 66624 178632 66648
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[406]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 66720 178632 66744
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[407]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 66816 178632 66840
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[408]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 66912 178632 66936
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[409]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 67008 178632 67032
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[410]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 67104 178632 67128
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[411]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 67200 178632 67224
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[412]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 67296 178632 67320
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[413]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 67392 178632 67416
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[414]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 67488 178632 67512
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[415]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 67584 178632 67608
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[416]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 67680 178632 67704
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[417]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 67776 178632 67800
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[418]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 67872 178632 67896
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[419]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 67968 178632 67992
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[420]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 68064 178632 68088
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[421]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 68160 178632 68184
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[422]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 68256 178632 68280
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[423]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 68352 178632 68376
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[424]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 68448 178632 68472
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[425]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 68544 178632 68568
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[426]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 68640 178632 68664
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[427]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 68736 178632 68760
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[428]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 68832 178632 68856
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[429]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 68928 178632 68952
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[430]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 69024 178632 69048
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[431]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 69120 178632 69144
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[432]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 69216 178632 69240
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[433]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 69312 178632 69336
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[434]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 69408 178632 69432
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[435]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 69504 178632 69528
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[436]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 69600 178632 69624
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[437]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 69696 178632 69720
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[438]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 69792 178632 69816
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[439]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 69888 178632 69912
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[440]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 69984 178632 70008
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[441]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 70080 178632 70104
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[442]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 70176 178632 70200
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[443]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 70272 178632 70296
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[444]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 70368 178632 70392
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[445]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 70464 178632 70488
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[446]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 70560 178632 70584
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[447]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 70656 178632 70680
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[448]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 70752 178632 70776
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[449]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 70848 178632 70872
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[450]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 70944 178632 70968
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[451]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 71040 178632 71064
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[452]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 71136 178632 71160
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[453]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 71232 178632 71256
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[454]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 71328 178632 71352
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[455]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 71424 178632 71448
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[456]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 71520 178632 71544
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[457]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 71616 178632 71640
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[458]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 71712 178632 71736
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[459]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 71808 178632 71832
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[460]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 71904 178632 71928
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[461]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 72000 178632 72024
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[462]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 72096 178632 72120
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[463]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 72192 178632 72216
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[464]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 72288 178632 72312
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[465]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 72384 178632 72408
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[466]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 72480 178632 72504
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[467]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 72576 178632 72600
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[468]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 72672 178632 72696
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[469]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 72768 178632 72792
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[470]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 72864 178632 72888
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[471]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 72960 178632 72984
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[472]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 73056 178632 73080
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[473]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 73152 178632 73176
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[474]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 73248 178632 73272
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[475]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 73344 178632 73368
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[476]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 73440 178632 73464
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[477]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 73536 178632 73560
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[478]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 73632 178632 73656
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[479]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 73728 178632 73752
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[480]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 73824 178632 73848
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[481]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 73920 178632 73944
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[482]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 74016 178632 74040
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[483]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 74112 178632 74136
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[484]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 74208 178632 74232
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[485]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 74304 178632 74328
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[486]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 74400 178632 74424
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[487]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 74496 178632 74520
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[488]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 74592 178632 74616
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[489]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 74688 178632 74712
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[490]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 74784 178632 74808
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[491]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 74880 178632 74904
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[492]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 74976 178632 75000
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[493]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 75072 178632 75096
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[494]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 75168 178632 75192
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[495]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 75264 178632 75288
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[496]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 75360 178632 75384
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[497]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 75456 178632 75480
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[498]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 75552 178632 75576
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[499]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 75648 178632 75672
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[500]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 75744 178632 75768
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[501]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 75840 178632 75864
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[502]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 75936 178632 75960
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[503]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 76032 178632 76056
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[504]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 76128 178632 76152
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[505]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 76224 178632 76248
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[506]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 76320 178632 76344
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[507]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 76416 178632 76440
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[508]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 76512 178632 76536
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[509]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 76608 178632 76632
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[510]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 76704 178632 76728
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[511]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 76800 178632 76824
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[512]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 76896 178632 76920
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[513]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 76992 178632 77016
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[514]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 77088 178632 77112
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[515]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 77184 178632 77208
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[516]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 77280 178632 77304
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[517]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 77376 178632 77400
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[518]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 77472 178632 77496
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[519]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 77568 178632 77592
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[520]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 77664 178632 77688
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[521]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 77760 178632 77784
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[522]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 77856 178632 77880
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[523]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 77952 178632 77976
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[524]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 78048 178632 78072
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[525]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 78144 178632 78168
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[526]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 78240 178632 78264
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[527]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 78336 178632 78360
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[528]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 78432 178632 78456
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[529]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 78528 178632 78552
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[530]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 78624 178632 78648
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[531]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 78720 178632 78744
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[532]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 78816 178632 78840
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[533]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 78912 178632 78936
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[534]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 79008 178632 79032
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[535]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 79104 178632 79128
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[536]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 79200 178632 79224
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[537]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 79296 178632 79320
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[538]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 79392 178632 79416
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[539]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 79488 178632 79512
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[540]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 79584 178632 79608
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[541]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 79680 178632 79704
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[542]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 79776 178632 79800
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[543]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 79872 178632 79896
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[544]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 79968 178632 79992
$port setPlacementStatus FIRM
set term [$block findBTerm {w_mask_in[545]}]
foreach old [$term getBPins] { odb::dbBPin_destroy $old }
set port [odb::dbBPin_create $term]
odb::dbBox_create $port [$tech findLayer M4] 178608 80064 178632 80088
$port setPlacementStatus FIRM
