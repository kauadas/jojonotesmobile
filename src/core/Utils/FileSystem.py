import os
import json
from pathlib import Path
__all__ = ["read_file", "load_json", "write_file", "save_json", "newFile", "get_unique_name", "list_files"]

def read_file(path: str):
    if os.path.isfile(path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    return ''

def load_json(path: str):
    if os.path.isfile(path):
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)

    return {}

def write_file(path: str, data: str):
     with open(path, "w", encoding="utf-8") as f:
          f.write(data)


def save_json(path: str, data: dict):
     with open(path, "w", encoding="utf-8") as f:
          json.dump(data, f)


def newFile(path: str):  
    if not os.path.isfile(path):
        f = open(path, "x")
        f.close()

def get_unique_name(dir, file):
    dest_path = os.path.join(dir, file)
    if not os.path.exists(dest_path):
        return dest_path

    name, ext = os.path.splitext(file)
    counter = 2
    while os.path.exists(dest_path):
        suffix = counter
        dest_path = os.path.join(dir, f"{name} - {suffix}{ext}")
        counter += 1

    return dest_path

def list_files(path):
    paths = []
    for dirpath, _, filenames in os.walk(path):
         for filename in filenames:
            paths.append(os.path.join(dirpath, filename))

    return paths


def levenshtein_distance(s1, s2):
    if len(s1) < len(s2):
        return levenshtein_distance(s2, s1)

    if len(s2) == 0:
        return len(s1)

    previous_row = range(len(s2) + 1)
    for i, c1 in enumerate(s1):
        current_row = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = previous_row[j + 1] + 1
            deletions = current_row[j] + 1
            substitutions = previous_row[j] + (c1 != c2)
            current_row.append(min(insertions, deletions, substitutions))
        previous_row = current_row

    max_length = max(len(s1), len(s2))
    return previous_row[-1] / max_length