#!/usr/bin/python3

# Unit tests for BaseModel class.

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

    def test_ids_are_unique(self):
        """Tests that different objects have different IDs."""

        another_model = BaseModel()

        self.assertNotEqual(self.model.id, another_model.id)

    def test_created_updated_types(self):
        """Tests that timestamps are datetime objects."""

        self.assertIsInstance(self.model.created_at, datetime)
        self.assertIsInstance(self.model.updated_at, datetime)

    def test_updated_at_after_created_at(self):
        """Tests that updated_at is after created_at."""

        self.assertGreaterEqual(self.model.updated_at,
                                self.model.created_at)

    def test_to_dict_has_no_sa_instance_state(self):
        """Tests that to_dict never contains _sa_instance_state."""
        self.assertNotIn("_sa_instance_state", self.model.to_dict())

    def test_kwargs_set_attributes(self):
        """Tests that kwargs become instance attributes."""
        model = BaseModel(name="California")
        self.assertEqual(model.name, "California")

    def test_kwargs_created_at_string(self):
        """Tests that a created_at string is turned into a datetime."""
        model = BaseModel(created_at="2026-12-21T10:00:00.123456")
        self.assertIsInstance(model.created_at, datetime)

    def test_str(self):
        """Tests the string representation format."""

        expected = "[BaseModel] ({}) {}".format(
            self.model.id, self.model.__dict__
        )

        self.assertEqual(str(self.model), expected)

    @unittest.skipIf(os.getenv("HBNB_TYPE_STORAGE") == "db",
                     "BaseModel is not mapped to a table in db mode")
    def test_save_updates_updated_at(self):
        """Tests that save() updates updated_at."""

        old_updated = self.model.updated_at

        self.model.save()

        self.assertGreater(self.model.updated_at, old_updated)

    @unittest.skipIf(os.getenv("HBNB_TYPE_STORAGE") == "db",
                     "BaseModel is not mapped to a table in db mode")
    def test_save_returns_none(self):
        """Tests that save() returns None."""

        result = self.model.save()

        self.assertIsNone(result)

    def test_to_dict_class(self):
        """Tests that to_dict includes the class name."""

        data = self.model.to_dict()

        self.assertEqual(data["__class__"], "BaseModel")

    def test_to_dict_id(self):
        """Tests that to_dict includes the correct ID."""

        data = self.model.to_dict()

        self.assertEqual(data["id"], self.model.id)

    def test_to_dict_timestamps(self):
        """Tests that timestamps are converted to strings."""

        data = self.model.to_dict()

        self.assertIsInstance(data["created_at"], str)
        self.assertIsInstance(data["updated_at"], str)

    def test_to_dict_attributes(self):
        """Tests that custom attributes are included."""

        data = self.model.to_dict()

        self.assertEqual(data["name"], "My_First_Model")
        self.assertEqual(data["my_number"], 89)

    def test_to_dict_does_not_change_object(self):
        """Tests that to_dict does not change the original object."""

        original_data = self.model.__dict__.copy()

        self.model.to_dict()

        self.assertEqual(self.model.__dict__, original_data)

    def test_init_from_dict_id(self):
        """Tests restoring an object ID from a dictionary."""

        data = self.model.to_dict()
        new_model = BaseModel(**data)

        self.assertEqual(new_model.id, self.model.id)

    def test_init_from_dict_timestamps(self):
        """Tests restoring datetime attributes."""

        data = self.model.to_dict()
        new_model = BaseModel(**data)

        self.assertIsInstance(new_model.created_at, datetime)
        self.assertIsInstance(new_model.updated_at, datetime)

    def test_init_from_dict_attributes(self):
        """Tests restoring custom attributes."""

        data = self.model.to_dict()
        new_model = BaseModel(**data)

        self.assertEqual(new_model.name, "My_First_Model")
        self.assertEqual(new_model.my_number, 89)

    def test_init_from_dict_class(self):
        """Tests that __class__ is not added as an object attribute."""

        data = self.model.to_dict()
        new_model = BaseModel(**data)

        self.assertNotIn("__class__", new_model.__dict__)

    def test_init_from_dict_creates_new_instance(self):
        """Tests that reconstruction creates a different object."""

        data = self.model.to_dict()
        new_model = BaseModel(**data)

        self.assertIsNot(new_model, self.model)


if __name__ == "__main__":
    unittest.main()
