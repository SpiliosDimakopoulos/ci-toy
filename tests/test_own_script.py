import unittest


class Own(unittest.TestCase):
    def test_runs_as_a_script(self):
        self.assertEqual(__name__, "__main__")


if __name__ == "__main__":
    unittest.main()
