#!/usr/bin/python3
"""Unit tests for User class."""
import unittest
import os
from models.user import User


class TestUser(unittest.TestCase):
    """Tests for the User class."""

    def tearDown(self):
        """Remove file.json if created."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_instantiation(self):
        """Test User instance is created."""
        self.assertIsInstance(User(), User)

    def test_attributes(self):
        """Test default attributes."""
        u = User()
        self.assertEqual(u.email, "")
        self.assertEqual(u.password, "")
        self.assertEqual(u.first_name, "")
        self.assertEqual(u.last_name, "")

    def test_set_attributes(self):
        """Test setting attributes."""
        u = User()
        u.email = "test@example.com"
        self.assertEqual(u.email, "test@example.com")


if __name__ == "__main__":
    unittest.main()
