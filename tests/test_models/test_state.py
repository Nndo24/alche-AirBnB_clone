#!/usr/bin/python3
"""Unit tests for State class."""
import unittest
import os
from models.state import State


class TestState(unittest.TestCase):
    """Tests for the State class."""

    def tearDown(self):
        """Remove file.json if created."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_instantiation(self):
        """Test State instance is created."""
        self.assertIsInstance(State(), State)

    def test_name_attribute(self):
        """Test default name attribute."""
        s = State()
        self.assertEqual(s.name, "")

    def test_set_name(self):
        """Test setting name attribute."""
        s = State()
        s.name = "California"
        self.assertEqual(s.name, "California")


if __name__ == "__main__":
    unittest.main()
