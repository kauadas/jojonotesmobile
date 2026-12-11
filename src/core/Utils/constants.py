from kivy.resources import resource_find
from kivy.atlas import Atlas

atlas_path = resource_find("data/images/defaulttheme.atlas")
ASSET_ATLAS = Atlas(atlas_path)