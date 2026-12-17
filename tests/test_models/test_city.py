#!/usr/bin/python3
"""Unit tests for City class."""
import unittest
import os
from models.city import City


class TestCity(unittest.TestCase):
    """Tests for the City class."""

    def tearDown(self):
        """Remove file.json if created."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_instantiation(self):
        """Test City instance is created."""
        self.assertIsInstance(City(), City)

    def test_attributes(self):
        """Test default attributes."""
        c = City()
        self.assertEqual(c.state_id, "")
        self.assertEqual(c.name, "")

    def test_set_attributes(self):
        """Test setting attributes."""
        c = City()
        c.state_id = "123"
        c.name = "San Francisco"
        self.assertEqual(c.state_id, "123")
        self.assertEqual(c.name, "San Francisco")


if __name__ == "__main__":
    unittest.main()
