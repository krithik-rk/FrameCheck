import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from framecheck import check, ranges


class SequenceTests(unittest.TestCase):
    def test_bounds_and_empty(self):
        with TemporaryDirectory() as d:
            folder = Path(d)
            (folder / "a002.exr").write_bytes(b"x")
            (folder / "a003.exr").touch()
            self.assertEqual(check(folder, "a###.exr", 1, 4), ([1, 4], [3]))
            self.assertEqual(check(folder, "a###.exr", 2, 2), ([], []))

    def test_ranges(self):
        self.assertEqual(ranges([0, 1, 2, 5, 9, 10]), "0-2,5,9-10")
        self.assertEqual(ranges([]), "none")

    def test_invalid(self):
        for pattern in ["abc", "../#.png", "#a#"]:
            with self.assertRaises(ValueError):
                check(Path("."), pattern, 1, 2)
