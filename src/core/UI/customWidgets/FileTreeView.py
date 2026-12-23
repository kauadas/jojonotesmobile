from kivy.uix.recycleview import RecycleView
from kivy.uix.recycleboxlayout import RecycleBoxLayout
from kivy.uix.recycleview.views import RecycleDataViewBehavior
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.graphics import Color, Rectangle
from kivy.utils import get_color_from_hex as hexColor
from kivy.metrics import dp
from .customButton import customButton
from .Dialogs import MakeDir, newNote, PlusEdit
from ...Utils.FileSystemModel import FileSystemModel
from ...Utils.constants import ASSET_ATLAS
from ...Utils.FileSystem import get_unique_name, newFile
from ...Utils.i18n import Language

import os
from pathlib import Path
import shutil
from time import time


class FileTreeItem(RecycleDataViewBehavior, BoxLayout):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.size_hint = (1, None)
        self.orientation = "horizontal"

        self.select = False
        self.last_click = time()
        self.path = ""
        self.rv = None

        self.image = Image(size_hint=(0.5,1))
        self.label = Label(markup=True)
        self.add_widget(self.image)
        self.add_widget(self.label)
        
        with self.canvas.before:
            self.bg_color = Color(*hexColor("#3b3f65"))
            self.bg_rect = Rectangle(
                pos=self.pos,
                size=self.size
            )

        self.bind(pos=self.update_bg, size=self.update_bg)

    def update_bg(self, *args):
            self.bg_rect.size = self.size
            self.bg_rect.pos = self.pos

    def refresh_view_attrs(self, rv, index, data):
        result = super().refresh_view_attrs(rv, index, data)
        name = data["name"]
        path = data["path"]
        icon = "filechooser_folder" if os.path.isdir(data["path"]) else "filechooser_file"
        self.image.source = f"atlas://data/images/defaulttheme/{icon}"
        self.label.text = name
        self.rv = rv

        return result

    def on_touch_up(self, touch):
        if self.collide_point(*touch.pos):
            actual_time = time()
            if not self.onSelect():
                print(actual_time - self.last_click)
                if actual_time - self.last_click < 0.3:
                    if os.path.isdir(self.path):
                        self.rv.loadPath(self.path)

                    else:
                        self.rv.clickFile(self.path)

            self.last_click = actual_time
            return True

        return super().on_touch_down(touch)

    def onSelect(self):
        if self.rv.select != self:
            if self.rv.select:
                 self.rv.select.onSelect()

            self.rv.select = self
            self.bg_color.rgba = hexColor("#710a24")

        else:
            self.rv.select = None
            self.bg_color.rgba = hexColor("#3b3f65")
            return False

        return True



class FileTreeRecycle(RecycleView):
    def __init__(self, path, **kwargs):
        super().__init__(**kwargs)
        layout = RecycleBoxLayout(
                    orientation="vertical",
                    default_size=(None, dp(60)),
                    default_size_hint=(1, None),
                    size_hint=(1,None),
                    spacing=dp(5),
                    padding=[dp(20),dp(20)]
                )

        layout.bind(
            minimum_height=layout.setter("height")
        )

        self.fileSystem = FileSystemModel([".md"])
        self.RootPath = path
        self.actualPath = path
        self.search = ""
        self.select = None
        

        self.add_widget(layout)
        self.layout_manager = layout
        self.viewclass = FileTreeItem

        self.loadPath(path)

    def loadPath(self, path):
         self.actualPath = path
         self.fileSystem.get(path, self.search)
         self.data = self.fileSystem.data

    def clickFile(self, path):
         pass

    def reloadPath(self):
        self.loadPath(self.actualPath)

    def up(self):
          if self.actualPath == self.RootPath:
                return

          parent = os.path.split(self.actualPath)[0]
          self.loadPath(parent)


class toolBar(BoxLayout):
    def __init__(self, language: Language, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "horizontal"
        self.size_hint = (1, 0.05)
        fs = dp(9)
        self.up = customButton(text=language.get("return", "TreeFileView", "return"), font_size=fs)
        self.add_widget(self.up)
        self.mkdir = customButton(text=language.get("mkdir", "TreeFileView", "new dir"), font_size=fs)
        self.add_widget(self.mkdir)
        self.newfile = customButton(text=language.get("newFile", "TreeFileView", "new file"), font_size=fs)
        self.add_widget(self.newfile)
        self.remove = customButton(text=language.get("remove", "TreeFileView", "remove"), font_size=fs)
        self.add_widget(self.remove)
        self.plus = customButton(text="+")
        self.add_widget(self.plus)

class FileTreeView(BoxLayout):
    def __init__(self, path, language: Language, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.language = language

        self.toolBar = toolBar(language)
        self.add_widget(self.toolBar)
        self.search = TextInput(multiline=False, size_hint_y=0.05)
        self.search.background_color = hexColor("#3b3f65")
        self.search.on_text_validate = self.on_search
        self.add_widget(self.search)
        self.FileRecycle = FileTreeRecycle(path)
        self.add_widget(self.FileRecycle)
        self.toolBar.up.on_release = lambda *args: self.FileRecycle.up()
        self.toolBar.newfile.on_release = self.newFile
        self.toolBar.mkdir.on_release = self.MKDIR
        self.toolBar.remove.on_release = self.removeFile
        self.toolBar.plus.on_release = self.openPlusEdit

        with self.canvas.before:
                Color(*hexColor("#21222c"))
                self.bg_rect = Rectangle(
                    pos=self.pos,\
                    size=self.size
                )
                
        self.bind(pos=self.update_bg, size=self.update_bg)

    def update_bg(self, *args):
         self.bg_rect.pos = self.pos
         self.bg_rect.size = self.size

    def on_search(self, *args):
        self.FileRecycle.search = self.search.text
        self.FileRecycle.reloadPath()

    def newFile(self, *args):
         pop = newNote(self.FileRecycle.reloadPath, ["*.md"], self.language)
         pop.FileChooser.path = self.FileRecycle.actualPath

    def removeFile(self, *args):
        if self.FileRecycle.select:
            path = self.FileRecycle.select.path
            self.FileRecycle.select.onSelect()

            if os.path.isfile(path):
                os.remove(path)

            else:
                shutil.rmtree(path)

            self.FileRecycle.reloadPath()

    def MKDIR(self, *args):
        MakeDir(self.FileRecycle.actualPath,self.language, lambda *args: self.FileRecycle.reloadPath())

    def setRoot(self, path):
         self.FileRecycle.loadPath(path)
         self.FileRecycle.RootPath = path

    def link_file(self, file):
        file = os.path.relpath(file, self.FileRecycle.RootPath)
        url = Path(file).as_posix()
        self.parent.parent.parent.EditorScreen.markdownEditor.wrap_selection("[", "link", f"](<{url}>)")
        self.parent.parent.parent.setScreen("MDEditor")

    def openPlusEdit(self, *args):
         if self.FileRecycle.select:
            dialog = PlusEdit(self.FileRecycle.select.path, self.language, self.FileRecycle.reloadPath)
            dialog.link = self.link_file
            dialog.open()