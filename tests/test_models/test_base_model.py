#!/usr/bin/python3
"""Unit tests for BaseModel class."""
import unittest
import os
from datetime import datetime
from models.base_model import BaseModel


class TestBaseModel(unittest.TestCase):
    """Tests for the BaseModel class."""

    def setUp(self):
        """Sets up a BaseModel instance."""
        self.model = BaseModel()
        self.model.name = "My_First_Model"
        self.model.my_number = 89

    def tearDown(self):
        """Removes file.json if created."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_id_is_string(self):
        """Tests that id is generated as a string."""
        self.assertIsInstance(self.model.id, str)

    def test_created_updated_types(self):
        """Tests that created_at and updated_at are datetime objects."""
        self.assertIsInstance(self.model.created_at, datetime)
        self.assertIsInstance(self.model.updated_at, datetime)

    def test_updated_at_after_created_at(self):
        """Tests that updated_at is after created_at on init."""
        self.assertGreater(self.model.updated_at, self.model.created_at)

    def test_str(self):
        """Tests the string representation format."""
        expected = "[BaseModel] ({}) {}".format(
            self.model.id, self.model.__dict__
        )
        self.assertEqual(str(self.model), expected)

    def test_save_updates_updated_at(self):
        """Tests that save() strictly updates updated_at."""
        old_updated = self.model.updated_at
        self.model.save()
        self.assertGreater(self.model.updated_at, old_updated)

    def test_to_dict(self):
        """Tests that to_dict returns proper keys and ISO formats."""
        d = self.model.to_dict()
        self.assertEqual(d["__class__"], "BaseModel")
        self.assertEqual(d["id"], self.model.id)
        self.assertIsInstance(d["created_at"], str)
        self.assertIsInstance(d["updated_at"], str)
        self.assertEqual(d["name"], "My_First_Model")

    def test_init_from_dict(self):
        """Tests recreating an instance from a dictionary."""
        d = self.model.to_dict()
        new_model = BaseModel(**d)
        self.assertEqual(new_model.id, self.model.id)
        self.assertIsInstance(new_model.created_at, datetime)
        self.assertIsInstance(new_model.updated_at, datetime)
        self.assertIsNot(new_model, self.model)


if __name__ == "__main__":
    unittest.main()
