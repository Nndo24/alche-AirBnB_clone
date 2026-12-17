#!/usr/bin/python3
"""Unit tests for Amenity class."""
import unittest
import os
from models.amenity import Amenity


class TestAmenity(unittest.TestCase):
    """Tests for the Amenity class."""

    def tearDown(self):
        """Remove file.json if created."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_instantiation(self):
        """Test Amenity instance is created."""
        self.assertIsInstance(Amenity(), Amenity)

    def test_name_attribute(self):
        """Test default name attribute."""
        a = Amenity()
        self.assertEqual(a.name, "")

    def test_set_name(self):
        """Test setting name attribute."""
        a = Amenity()
        a.name = "Wifi"
        self.assertEqual(a.name, "Wifi")


if __name__ == "__main__":
    unittest.main()
