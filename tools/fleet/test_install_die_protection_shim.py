"""epyc14 12-07: installing on a new host must accept the repository's own docker shim."""
import os, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import install_die_protection as D


class Shim(unittest.TestCase):
    def test_current_shim_is_left_alone(self):
        s = open(os.path.join(HERE, "ot-heavy-docker")).read()
        self.assertEqual(D.patch_docker(s), s)

    def test_unknown_shim_still_refused(self):
        with self.assertRaises(ValueError):
            D.patch_docker("#!/bin/bash\nexec docker\n")


if __name__ == "__main__":
    unittest.main()
