import tempfile
import unittest
from pathlib import Path

from monitor import compare, scan


class MonitorTest(unittest.TestCase):
    def test_changes(self):
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            (folder / "a.txt").write_text("a")
            (folder / "b.txt").write_text("b")
            before = scan(folder)
            self.assertEqual(list(compare(before, scan(folder))), [])

            (folder / "a.txt").write_text("changed")
            (folder / "b.txt").unlink()
            (folder / "c.txt").write_text("c")
            self.assertEqual(
                list(compare(before, scan(folder))),
                [("modified", "a.txt"), ("deleted", "b.txt"), ("added", "c.txt")],
            )


if __name__ == "__main__":
    unittest.main()
