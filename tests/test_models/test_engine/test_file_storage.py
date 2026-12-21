#!/usr/bin/python3

"""Unit tests for FileStorage class."""

import unittest
import os
import json
import datetime

from models import storage
from models.base_model import BaseModel
from models.state import State
from models.engine.file_storage import FileStorage


@unittest.skipIf(os.getenv("HBNB_TYPE_STORAGE") == "db",
                 "FileStorage tests only apply to file storage")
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

        storage._FileStorage__objects.clear()

    def test_all_returns_dict(self):
        """Tests that all() returns a dictionary."""

        self.assertIsInstance(storage.all(), dict)

    def test_new_adds_object(self):
        """Tests that new() stores an object."""

        obj = BaseModel()
        storage.new(obj)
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

    def test_all_returns_same_dictionary(self):
        """Tests that all() returns the storage dictionary."""

        self.assertIs(storage.all(), storage.all())

    def test_all_empty_after_clear(self):
        """Tests that all() is empty after clearing objects."""

        obj = BaseModel()

        storage._FileStorage__objects.clear()

        self.assertEqual(storage.all(), {})

    def test_new_returns_none(self):
        """Tests that new() returns None."""

        obj = BaseModel()

        result = storage.new(obj)

        self.assertIsNone(result)

    def test_new_uses_correct_key(self):
        """Tests that new() uses the class name and ID."""

        obj = BaseModel()
        storage.new(obj)

        key = "BaseModel.{}".format(obj.id)

        self.assertIn(key, storage.all())

    def test_save_contains_class_name(self):
        """Tests that saved data contains the class name."""

        obj = BaseModel()
        storage.new(obj)
        storage.save()

        with open("file.json", "r", encoding="utf-8") as f:
            data = json.load(f)

        key = "BaseModel.{}".format(obj.id)

        self.assertEqual(data[key]["__class__"], "BaseModel")

    def test_save_contains_custom_attributes(self):
        """Tests that saved data contains custom attributes."""

        obj = BaseModel()
        obj.name = "Test_Name"
        storage.new(obj)
        storage.save()

        with open("file.json", "r", encoding="utf-8") as f:
            data = json.load(f)

        key = "BaseModel.{}".format(obj.id)

        self.assertEqual(data[key]["name"], "Test_Name")

    def test_save_multiple_objects(self):
        """Tests that save() stores multiple objects."""

        obj1 = BaseModel()
        obj2 = BaseModel()
        storage.new(obj1)
        storage.new(obj2)

        storage.save()

        with open("file.json", "r", encoding="utf-8") as f:
            data = json.load(f)

        self.assertEqual(len(data), 2)
        self.assertIn("BaseModel.{}".format(obj1.id), data)
        self.assertIn("BaseModel.{}".format(obj2.id), data)

    def test_reload_multiple_objects(self):
        """Tests that reload() restores multiple objects."""

        obj1 = BaseModel()
        obj2 = BaseModel()
        storage.new(obj1)
        storage.new(obj2)

        storage.save()

        storage._FileStorage__objects.clear()
        storage.reload()

        self.assertIn("BaseModel.{}".format(obj1.id), storage.all())
        self.assertIn("BaseModel.{}".format(obj2.id), storage.all())

    def test_reload_missing_file(self):
        """Tests that reload() handles a missing file."""

        storage.reload()

        self.assertEqual(storage.all(), {})

    def test_delete(self):
        """Test that delete removes an object from storage"""
        storage = FileStorage()
        obj = State()
        storage.new(obj)
        key = "State." + obj.id
        self.assertIn(key, storage.all())
        storage.delete(obj)
        self.assertNotIn(key, storage.all())
        storage.delete(None)


if __name__ == "__main__":
    unittest.main()
