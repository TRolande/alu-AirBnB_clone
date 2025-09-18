#!/usr/bin/python3
"""FileStorage engine: serializes/deserializes JSON objects"""

import json
import os


class FileStorage:
    """Serializes instances to JSON file & deserializes back"""

    __file_path = "file.json"
    __objects = {}

    def all(self):
        """Return all objects"""
        return FileStorage.__objects

    def new(self, obj):
        """Add new object to __objects"""
        key = f"{obj.__class__.__name__}.{obj.id}"
        FileStorage.__objects[key] = obj

    def save(self):
        """Serialize __objects to JSON file"""
        with open(FileStorage.__file_path, "w") as f:
            json.dump({k: v.to_dict() for k, v in FileStorage.__objects.items()}, f)

    def reload(self):
        """Deserialize JSON file to __objects"""
        from models.base_model import BaseModel
        classes = {"BaseModel": BaseModel}

        if os.path.exists(FileStorage.__file_path):
            with open(FileStorage.__file_path, "r") as f:
                data = json.load(f)
                for k, v in data.items():
                    cls = classes[v["__class__"]]
                    FileStorage.__objects[k] = cls(**v)

