from itertools import product

# NAND3 feeds OR5.E. OR5.D is RED2.busy. The separate west rd_v leg is !C.
for a, b, c, d, e, f, g in product((False, True), repeat=7):
    old = e or f or g or d or not (a and b and c)
    east = e or f or g or e or not (a and b and a)
    assert old == (east or not c or d)
    if a and b and c and not (e or f or g) and d:
        assert old != (east or not c)
    if a and b and not c and not (e or f or g or d):
        assert old != (east or d)
print("128 OR3 and NAND/OR chain assignments match; both missing-branch controls differ.")
