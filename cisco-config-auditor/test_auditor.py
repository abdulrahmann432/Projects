import unittest

from auditor import BAD, audit


class AuditorTest(unittest.TestCase):
    def test_hardened(self):
        with open("hardened.txt") as file:
            self.assertEqual(audit(file.read()), [])

    def test_weak(self):
        with open("weak.txt") as file:
            problems = audit(file.read())
        self.assertIn(BAD[r"^enable password"], problems)
        self.assertIn("No log server", problems)

    def test_disabled_web_interface(self):
        self.assertNotIn(BAD[r"^ip http server"], audit("no ip http server"))


if __name__ == "__main__":
    unittest.main()
