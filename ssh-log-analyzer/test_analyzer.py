import unittest
from datetime import datetime, timedelta

from analyzer import find_attacks, read_logins


def logins(*minutes, success=False):
    start = datetime(2026, 1, 10)
    return [(start + timedelta(minutes=m), "10.0.0.1", "root", success) for m in minutes]


class AnalyzerTest(unittest.TestCase):
    def test_fast_failures(self):
        self.assertEqual(find_attacks(logins(0, 1, 2, 3, 4))["10.0.0.1"]["peak"], 5)

    def test_slow_failures(self):
        self.assertEqual(find_attacks(logins(0, 20, 40, 60, 80)), {})

    def test_breach(self):
        attacks = find_attacks(logins(0, 1, 2, 3, 4) + logins(5, success=True))
        self.assertEqual(attacks["10.0.0.1"]["breached"], "root")

    def test_sample(self):
        attacks = find_attacks(read_logins("sample.log", 2026))
        self.assertEqual(set(attacks), {"203.0.113.7", "198.51.100.23"})


if __name__ == "__main__":
    unittest.main()
