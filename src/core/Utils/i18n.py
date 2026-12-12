from .FileSystem import load_json
import os

__all__ = ["Language"]

class Language:
    def __init__(self, path):
        self.path = path
        self.name = os.path.split(path)[-1]
        self.data = load_json(path)

    def get(self, key: str, category: str | None = None, default: str = ""):
        if category is not None and category in self.data:
            if key in self.data[category]:
                return self.data[category][key]

        elif key in self.data:
            return self.data[key]

        return default
