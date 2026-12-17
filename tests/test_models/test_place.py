#!/usr/bin/python3
"""Unit tests for Place class."""
import unittest
import os
from models.place import Place


class TestPlace(unittest.TestCase):
    """Tests for the Place class."""

    def tearDown(self):
        """Remove file.json if created."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_instantiation(self):
        """Test Place instance is created."""
        self.assertIsInstance(Place(), Place)

    def test_attributes(self):
        """Test default attributes."""
        p = Place()
        self.assertEqual(p.city_id, "")
        self.assertEqual(p.user_id, "")
        self.assertEqual(p.name, "")
        self.assertEqual(p.description, "")
        self.assertEqual(p.number_rooms, 0)
        self.assertEqual(p.number_bathrooms, 0)
        self.assertEqual(p.max_guest, 0)
        self.assertEqual(p.price_by_night, 0)
        self.assertEqual(p.latitude, 0.0)
        self.assertEqual(p.longitude, 0.0)
        self.assertEqual(p.amenity_ids, [])

    def test_set_attributes(self):
        """Test setting attributes."""
        p = Place()
        p.name = "Cabin"
        p.number_rooms = 3
        self.assertEqual(p.name, "Cabin")
        self.assertEqual(p.number_rooms, 3)


if __name__ == "__main__":
    unittest.main()
