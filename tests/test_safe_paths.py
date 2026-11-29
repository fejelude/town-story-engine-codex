import tempfile
import unittest
from pathlib import Path
from safe_paths import clip_dir


class SafeClipPaths(unittest.TestCase):
    def test_valid_name(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            self.assertEqual(Path(clip_dir("my_video-1", root)), root / "my_video-1")

    def test_invalid_names(self):
        with tempfile.TemporaryDirectory() as folder:
            for value in ("", ".", "..", "../elsewhere", "/absolute", "a/b", "a b", "con", "lpt1", "a" * 81):
                with self.subTest(value=value), self.assertRaises(ValueError):
                    clip_dir(value, Path(folder).resolve())

    def test_symlink(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            outside = root / "outside"
            outside.mkdir()
            try:
                (root / "clip").symlink_to(outside, target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("symlinks unavailable")
            with self.assertRaises(ValueError):
                clip_dir("clip", root)


if __name__ == "__main__":
    unittest.main()
