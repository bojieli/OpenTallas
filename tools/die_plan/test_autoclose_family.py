import autoclose as A


def test_tap_clocks_of_one_root_are_one_domain():
    f = A.clock_family(['clk', 'clk_t5', 'clk_t96', 'fclk_in_ft0_i', None])
    assert f['clk_t5'] == f['clk_t96'] == f['clk'] == 'clk' and f['fclk_in_ft0_i'] == 'fclk_in_ft0_i'
    assert A.clock_family(['clk_t5', 'clk_t96'], {'clk': 833.0})['clk_t96'] == 'clk'


def test_a_suffix_without_its_root_or_with_another_period_stays_separate():
    assert A.clock_family(['x_t1', 'y'])['x_t1'] == 'x_t1'
    assert A.clock_family(['clk', 'clk_t2'], {'clk': 833.0, 'clk_t2': 1666.0})['clk_t2'] == 'clk_t2'
