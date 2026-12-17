#!/usr/bin/python3
"""Unit tests for Review class."""
import unittest
import os
from models.review import Review


class TestReview(unittest.TestCase):
    """Tests for the Review class."""

    def tearDown(self):
        """Remove file.json if created."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_instantiation(self):
        """Test Review instance is created."""
        self.assertIsInstance(Review(), Review)

    def test_attributes(self):
        """Test default attributes."""
        r = Review()
        self.assertEqual(r.place_id, "")
        self.assertEqual(r.user_id, "")
        self.assertEqual(r.text, "")

    def test_set_attributes(self):
        """Test setting attributes."""
        r = Review()
        r.text = "Great stay!"
        self.assertEqual(r.text, "Great stay!")


if __name__ == "__main__":
    unittest.main()
