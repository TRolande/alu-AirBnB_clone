#!/usr/bin/python3
"""Unit tests for BaseModel"""

import unittest
from models.base_model import BaseModel
from datetime import datetime


class TestBaseModel(unittest.TestCase):
    def test_id_is_string(self):
        obj = BaseModel()
        self.assertIsInstance(obj.id, str)

    def test_created_and_updated_are_datetime(self):
        obj = BaseModel()
        self.assertIsInstance(obj.created_at, datetime)
        self.assertIsInstance(obj.updated_at, datetime)

    def test_to_dict_contains_keys(self):
        obj = BaseModel()
        d = obj.to_dict()
        self.assertIn("__class__", d)
        self.assertIn("created_at", d)
        self.assertIn("updated_at", d)


if __name__ == "__main__":
    unittest.main()

