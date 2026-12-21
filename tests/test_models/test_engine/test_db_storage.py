#!/usr/bin/python3
"""Unit tests for the DBStorage class."""
import os
import unittest
from io import StringIO
from unittest.mock import patch
from console import HBNBCommand
from models import storage
from models.state import State


@unittest.skipIf(os.getenv("HBNB_TYPE_STORAGE") != "db",
                 "DBStorage tests only apply to db storage")
class TestDBStorage(unittest.TestCase):
    """Tests for the DBStorage class, checked directly with MySQLdb."""

    def setUp(self):
        """Opens a plain MySQLdb connection, separate from SQLAlchemy."""
        import MySQLdb
        self.db = MySQLdb.connect(
            host=os.getenv("HBNB_MYSQL_HOST"),
            user=os.getenv("HBNB_MYSQL_USER"),
            passwd=os.getenv("HBNB_MYSQL_PWD"),
            db=os.getenv("HBNB_MYSQL_DB"),
            autocommit=True)
        self.cursor = self.db.cursor()

    def tearDown(self):
        """Closes the MySQLdb connection."""
        self.cursor.close()
        self.db.close()

    def count_states(self):
        """Returns the number of rows in the states table."""
        self.cursor.execute("SELECT COUNT(*) FROM states")
        return self.cursor.fetchone()[0]

    def test_all_returns_dict(self):
        """Tests that all() returns a dictionary."""
        self.assertIsInstance(storage.all(), dict)

    def test_save_adds_row(self):
        """Tests that saving a State adds one row to the states table."""
        before = self.count_states()
        state = State(name="California")
        state.save()
        self.assertEqual(self.count_states(), before + 1)

    def test_delete_removes_row(self):
        """Tests that delete() removes one row from the states table."""
        state = State(name="Nevada")
        state.save()
        before = self.count_states()
        storage.delete(state)
        storage.save()
        self.assertEqual(self.count_states(), before - 1)

    def test_all_with_class(self):
        """Tests that all(State) returns only State objects."""
        state = State(name="Arizona")
        state.save()
        key = "State.{}".format(state.id)
        self.assertIn(key, storage.all(State))
        self.assertIn(key, storage.all())
        for obj in storage.all(State).values():
            self.assertIsInstance(obj, State)

    def test_delete_none(self):
        """Tests that delete(None) does nothing."""
        before = self.count_states()
        storage.delete(None)
        storage.save()
        self.assertEqual(self.count_states(), before)

    def test_tables_exist(self):
        """Tests that reload() created the states table."""
        self.cursor.execute("SHOW TABLES")
        tables = [row[0] for row in self.cursor.fetchall()]
        self.assertIn("states", tables)

    def test_console_create_adds_row(self):
        """Tests that the console create command adds a row."""
        before = self.count_states()
        with patch("sys.stdout", new=StringIO()):
            HBNBCommand().onecmd('create State name="Texas"')
        self.assertEqual(self.count_states(), before + 1)


if __name__ == "__main__":
    unittest.main()
