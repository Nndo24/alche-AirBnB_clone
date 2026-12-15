#!/usr/bin/python3
"""Defines the FileStorage class for JSON serialization."""
import json
import models
from models.base_model import BaseModel


class FileStorage:
    """Serializes instances to a JSON file and deserializes back."""

    __file_path = "file.json"
    __objects = {}

    def all(self):
        """Returns the dictionary __objects."""
        return FileStorage.__objects

    def new(self, obj):
        """Sets obj in __objects with key <class name>.id."""
        key = "{}.{}".format(obj.__class__.__name__, obj.id)
        FileStorage.__objects[key] = obj

    def save(self):
        """Serializes __objects to the JSON file."""
        serialized = {}
        for key, obj in FileStorage.__objects.items():
            serialized[key] = obj.to_dict()
        with open(FileStorage.__file_path, "w", encoding="utf-8") as f:
            json.dump(serialized, f)

    def reload(self):
        """Deserializes JSON file to __objects if it exists."""
        try:
            with open(FileStorage.__file_path, "r", encoding="utf-8") as f:
                obj_dict = json.load(f)
            for key, value in obj_dict.items():
                cls_name = value.get("__class__")
                if cls_name == "BaseModel":
                    self.new(BaseModel(**value))
                elif hasattr(models, cls_name):
                    cls = getattr(models, cls_name)
                    self.new(cls(**value))
        except FileNotFoundError:
            pass
