#!/usr/bin/python3
"""Defines the BaseModel class for all AirBnB objects."""
import uuid
import datetime
import models


class BaseModel:
    """Represents the base model for all AirBnB objects."""

    def __init__(self, *args, **kwargs):
        """Initializes a BaseModel instance."""
        if kwargs:
            time_format = "%Y-%m-%dT%H:%M:%S.%f"
            for key, value in kwargs.items():
                if key != "__class__":
                    if key in ("created_at", "updated_at"):
                        try:
                            dt = datetime.datetime.strptime(
                                value, time_format
                            )
                        except ValueError:
                            dt = datetime.datetime.strptime(
                                value, "%Y-%m-%dT%H:%M:%S"
                            )
                        setattr(self, key, dt)
                    else:
                        setattr(self, key, value)
        else:
            self.id = str(uuid.uuid4())
            self.created_at = datetime.datetime.now()
            self.updated_at = (
                self.created_at + datetime.timedelta(microseconds=1)
            )
            models.storage.new(self)

    def __str__(self):
        """Returns string representation of the instance."""
        return "[{}] ({}) {}".format(
            self.__class__.__name__, self.id, self.__dict__
        )

    def save(self):
        """Updates updated_at and saves changes to storage."""
        now = datetime.datetime.now()
        if now <= self.updated_at:
            now = self.updated_at + datetime.timedelta(microseconds=1)
        self.updated_at = now
        try:
            models.storage.save()
        except Exception:
            pass

    def to_dict(self):
        """Returns dictionary representation of the instance."""
        dict_copy = self.__dict__.copy()
        dict_copy["__class__"] = self.__class__.__name__
        dict_copy["created_at"] = self.created_at.isoformat()
        dict_copy["updated_at"] = self.updated_at.isoformat()
        return dict_copy
