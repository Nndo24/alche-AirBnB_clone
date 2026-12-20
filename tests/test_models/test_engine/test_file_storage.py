#!/usr/bin/python3

"""Unit tests for FileStorage class."""

import unittest
import os
import datetime

from models import storage
from models.base_model import BaseModel


class TestFileStorage(unittest.TestCase):

    """Tests for the FileStorage class."""

    def setUp(self):
        """Cleans state before each test."""

        storage._FileStorage__objects.clear()

        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Removes file.json after tests."""

        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_all_returns_dict(self):
        """Tests that all() returns a dictionary."""

        self.assertIsInstance(storage.all(), dict)

    def test_new_adds_object(self):
        """Tests that new() stores an object."""

        obj = BaseModel()
        key = "{}.{}".format(obj.__class__.__name__, obj.id)

        self.assertIn(key, storage.all())
        self.assertEqual(storage.all()[key], obj)

    def test_save_creates_file(self):
        """Tests that save() creates file.json."""

        obj = BaseModel()
        obj.save()

        self.assertTrue(os.path.exists("file.json"))

    def test_reload_deserializes_objects(self):
        """Tests that reload() restores saved object attributes."""

        obj = BaseModel()
        obj.name = "Reload_Test"
        obj.save()

        obj_id = obj.id

        storage._FileStorage__objects.clear()
        storage.reload()

        all_objs = storage.all()
        key = "BaseModel.{}".format(obj_id)

        self.assertIn(key, all_objs)

        restored_obj = all_objs[key]

        self.assertEqual(restored_obj.name, "Reload_Test")
        self.assertEqual(restored_obj.id, obj_id)

        self.assertIsInstance(
            restored_obj.created_at, datetime.datetime
        )

        self.assertIsInstance(
            restored_obj.updated_at, datetime.datetime
        )


if __name__ == "__main__":
    unittest.main()
