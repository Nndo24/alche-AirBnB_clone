#!/usr/bin/python3
"""Unit tests for console.py."""
import unittest
from io import StringIO
from contextlib import redirect_stdout
from console import HBNBCommand


class TestConsole(unittest.TestCase):
    """Tests for the HBNBCommand class."""

    def setUp(self):
        """Set up a console instance."""
        self.console = HBNBCommand()

    def test_prompt(self):
        """Test the prompt string."""
        self.assertEqual(HBNBCommand.prompt, "(hbnb) ")

    def test_emptyline(self):
        """Test empty line does nothing."""
        self.assertIsNone(self.console.emptyline())

    def test_do_quit(self):
        """Test quit returns True."""
        self.assertTrue(self.console.do_quit(""))

    def test_do_eof(self):
        """Test EOF returns True and prints newline."""
        with redirect_stdout(StringIO()) as out:
            self.assertTrue(self.console.do_EOF(""))
        self.assertEqual(out.getvalue(), "\n")


if __name__ == "__main__":
    unittest.main()
