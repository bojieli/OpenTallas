import ot_fairshare as F


def test_the_folder_at_the_end_of_a_long_command_is_kept():
    a = "bash -c " + "x" * 9000 + " /srv/claude/HEAD-LEP0N13/gen"
    assert "HEAD-LEP0N13" in F.clip(a, 3000) and len(F.clip(a, 3000)) < 4600 and F.clip("short", 3000) == "short"
