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
        self.assertIsNone(p.city_id)
        self.assertIsNone(p.user_id)
        self.assertIsNone(p.name)
        self.assertIsNone(p.description)
        self.assertIsNone(p.number_rooms)
        self.assertIsNone(p.number_bathrooms)
        self.assertIsNone(p.max_guest)
        self.assertIsNone(p.price_by_night)
        self.assertIsNone(p.latitude)
        self.assertIsNone(p.longitude)

    @unittest.skipIf(os.getenv("HBNB_TYPE_STORAGE") == "db",
                     "amenity_ids is only used with FileStorage")
    def test_amenity_ids_default(self):
        """Test amenity_ids is an empty list with FileStorage."""
        self.assertEqual(Place().amenity_ids, [])

    def test_set_attributes(self):
        """Test setting attributes."""
        p = Place()
        p.name = "Cabin"
        p.number_rooms = 3
        self.assertEqual(p.name, "Cabin")
        self.assertEqual(p.number_rooms, 3)


if __name__ == "__main__":
    unittest.main()
