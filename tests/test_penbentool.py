"""Unit tests for PenBen Tool Of Everything (penbentool.py).

Pure/simulated functions are tested directly; functions that read input or
print are exercised with unittest.mock (built-in). No network, no sudo, no
package installs are triggered.

run from the repo root:  python3 -m unittest tests.test_penbentool -v
"""

import io
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, "/work/fix-gh/PenBen-Tool-Of-Everything")

import penbentool  # noqa: E402  (imports requests, psutil — both installed)


class PrintRainbowTests(unittest.TestCase):
    def test_print_rainbow_text_contains_text_and_reset(self):
        import re

        buf = io.StringIO()
        with patch("sys.stdout", buf):
            penbentool.print_rainbow_text("ABC")
        out = buf.getvalue()
        plain = re.sub(r"\033\[[0-9;]*m", "", out)  # strip ANSI colors
        self.assertIn("ABC", plain)
        self.assertIn("\033[0m", out)  # reset terminator


class SimulatedActionTests(unittest.TestCase):
    def test_install_games_prints_simulated(self):
        with patch("builtins.input", return_value="Super Mario"):
            buf = io.StringIO()
            with patch("sys.stdout", buf):
                penbentool.install_games()
        self.assertIn("Super Mario", buf.getvalue())
        self.assertIn("(Simulated)", buf.getvalue())

    def test_uninstall_games_prints_simulated(self):
        with patch("builtins.input", return_value="Doom"):
            buf = io.StringIO()
            with patch("sys.stdout", buf):
                penbentool.uninstall_games()
        self.assertIn("Doom", buf.getvalue())
        self.assertIn("(Simulated)", buf.getvalue())

    def test_send_rickroll_prints_simulated(self):
        with patch("builtins.input", return_value="a@example.com"):
            buf = io.StringIO()
            with patch("sys.stdout", buf):
                penbentool.send_rickroll()
        self.assertIn("a@example.com", buf.getvalue())
        self.assertIn("(Simulated)", buf.getvalue())

    def test_pranks_prints_simulated(self):
        buf = io.StringIO()
        with patch("sys.stdout", buf):
            penbentool.pranks()
        self.assertIn("(Simulated)", buf.getvalue())


class MenuTests(unittest.TestCase):
    def test_display_menu_returns_choice(self):
        with patch("builtins.input", return_value="5"):
            self.assertEqual(penbentool.display_menu(), "5")

    def test_display_menu_invalid_choice_still_returns_it(self):
        with patch("builtins.input", return_value="99"):
            self.assertEqual(penbentool.display_menu(), "99")

    def test_display_alhck_menu_returns_choice(self):
        with patch("builtins.input", return_value="2"):
            self.assertEqual(penbentool.display_alhck_menu(), "2")


class FileTests(unittest.TestCase):
    def test_read_file_prints_content(self):
        import tempfile, os
        tmp_content = "hello file\n"
        with tempfile.NamedTemporaryFile("w", delete=False, suffix=".txt") as f:
            f.write(tmp_content)
            path = f.name
        try:
            with patch("builtins.input", return_value=path):
                buf = io.StringIO()
                with patch("sys.stdout", buf):
                    penbentool.read_file()
            self.assertIn(tmp_content, buf.getvalue())
        finally:
            os.unlink(path)

    def test_read_file_missing(self):
        with patch("builtins.input", return_value="/nonexistent/path.txt"):
            buf = io.StringIO()
            with patch("sys.stdout", buf):
                penbentool.read_file()
        self.assertIn("does not exist", buf.getvalue())

    def test_write_file_writes_content(self):
        import tempfile, os
        path = os.path.join(tempfile.gettempdir(), "penben_write_test.txt")
        try:
            if os.path.exists(path):
                os.unlink(path)
            with patch("builtins.input", side_effect=[path, "written content"]):
                buf = io.StringIO()
                with patch("sys.stdout", buf):
                    penbentool.write_file()
            self.assertIn("written", buf.getvalue())
            with open(path) as f:
                self.assertEqual(f.read(), "written content")
        finally:
            if os.path.exists(path):
                os.unlink(path)


class SystemTests(unittest.TestCase):
    def test_manage_drives_runs(self):
        buf = io.StringIO()
        with patch("sys.stdout", buf):
            penbentool.manage_drives()
        self.assertGreater(len(buf.getvalue()), 0)

    def test_get_system_info_runs(self):
        buf = io.StringIO()
        with patch("sys.stdout", buf):
            penbentool.get_system_info()
        self.assertIn("System Info", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
