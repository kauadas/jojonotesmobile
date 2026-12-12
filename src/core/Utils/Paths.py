import sys
import os
from pathlib import Path
from kivy.utils import platform
from kivy.app import App

__all__ = ["get_executable_path", "get_last_state", "get_languages", "get_profile_json"]

def get_home():
    if platform == "android":
        return str(Path("/storage/emulated/0"))

    return str(Path.home())

def get_executable_path():
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable) 

    if platform == "android":
        return App.get_running_app().user_data_dir

    return "."

def get_last_state():
    return get_executable_path() + "/lastState.json"

def get_profile_json(profile) -> str:
    return profile.root+"/profile.json"

def get_languages():
    return App.get_running_app().directory+"/languages"