from kivy.uix.boxlayout import BoxLayout
from .customButton import customButton as Button
from kivy.uix.label import Label
from kivy.uix.filechooser import FileChooserListView
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.utils import get_color_from_hex as hexColor
import os
import shutil
from ...Utils.FileSystem import newFile, get_unique_name
from ...Utils.i18n import Language
from ...Utils.Paths import get_home

HOME = get_home()
class chooseFile(Popup):
    def __init__(self, callback, filters, language: Language, **kwargs):
        super().__init__(**kwargs)
        self.title = language.get("file_name", "TreeFileView", "file name")
        self.background_color = hexColor("#21222c")
        self.background = ""
        self.separator_color = hexColor("#21222c")
        self.size_hint = (0.9, 0.9)
        layout = BoxLayout(orientation="vertical")
        self.FileChooser = FileChooserListView(filters=filters, path=HOME)
        btn_layout = BoxLayout(orientation="horizontal", size_hint=(1, 0.05))
        ok_btn = Button(text="Ok", on_release=lambda *args: self.on_select(callback))
        cancel_btn = Button(text="Cancel", on_release=self.dismiss)
        btn_layout.add_widget(ok_btn)
        btn_layout.add_widget(cancel_btn)

        layout.add_widget(self.FileChooser)
        layout.add_widget(btn_layout)
        self.add_widget(layout)
        self.open()

    def on_select(self, callback):
        if self.FileChooser.selection[0]:
            callback(self.FileChooser.selection[0])
            self.dismiss()


class newNote(Popup):
    def __init__(self, callback, filters, language: Language, **kwargs):
        super().__init__(**kwargs)
        self.title = language.get("newFile", "TreeFileView", "new file")
        self.background_color = hexColor("#21222c")
        self.background = ""
        self.separator_color = hexColor("#21222c")
        self.size_hint = (0.9, 0.9)
        layout = BoxLayout(orientation="vertical")
        self.FileChooser = FileChooserListView(filters=filters, dirselect=True, path=HOME)
        btn_layout = BoxLayout(orientation="horizontal", size_hint=(1, 0.05))

        self.file_name = TextInput(text=language.get("newNote", default="new note"), size_hint_x=2/4)
        ok_btn = Button(text="Ok", on_release=lambda *args: self.on_select(callback),size_hint_x=1/4)
        cancel_btn = Button(text="Cancel", on_release=self.dismiss, size_hint_x=1/4)
        btn_layout.add_widget(self.file_name)
        btn_layout.add_widget(ok_btn)
        btn_layout.add_widget(cancel_btn)

        layout.add_widget(self.FileChooser)
        layout.add_widget(btn_layout)
        self.add_widget(layout)
        self.open()

    def on_select(self, callback):
        file_name = self.file_name.text or "new note"
        select = self.FileChooser.selection[0] if self.FileChooser.selection else self.FileChooser.path
        if os.path.isdir(select):
            name, ext = os.path.splitext(file_name)
            if ext not in self.FileChooser.filters:
                ext = self.FileChooser.filters[0]
                file_name = ext.replace("*", name)

            name = get_unique_name(select, file_name)
            newFile(name)
            callback()
            self.dismiss()

class saveFile(Popup):
    def __init__(self, callback, filters, language: Language, **kwargs):
        super().__init__(**kwargs)
        self.title = language.get("save", default="save")
        self.background_color = hexColor("#21222c")
        self.background = ""
        self.separator_color = hexColor("#21222c")
        self.size_hint = (0.9, 0.9)
        layout = BoxLayout(orientation="vertical")
        self.FileChooser = FileChooserListView(filters=filters, dirselect=True, path=HOME)
        self.FileChooser.bind(selection=self.update_file_name)
        
        btn_layout = BoxLayout(orientation="horizontal", size_hint=(1, 0.05))

        self.file_name = TextInput(text="new note.md", size_hint_x=2/4)
        ok_btn = Button(text="Ok", on_release=lambda *args: self.on_select(callback),size_hint_x=1/4)
        cancel_btn = Button(text="Cancel", on_release=self.dismiss, size_hint_x=1/4)
        btn_layout.add_widget(self.file_name)
        btn_layout.add_widget(ok_btn)
        btn_layout.add_widget(cancel_btn)

        layout.add_widget(self.FileChooser)
        layout.add_widget(btn_layout)
        self.add_widget(layout)
        self.open()

    def update_file_name(self, *args):
        select = self.FileChooser.selection[0] if self.FileChooser.selection else self.FileChooser.path
        if os.path.isfile(select):
            name = os.path.splitroot(select)[-1]
            self.file_name = name

    def on_select(self, callback):
        file_name = self.file_name.text or "new note.md"
        select = self.FileChooser.selection[0] if self.FileChooser.selection else self.FileChooser.path
        if os.path.isdir(select):
                name, ext = os.path.splitext(file_name)
                if ext not in self.FileChooser.filters:
                    ext = self.FileChooser.filters[0]
                    file_name = ext.replace("*", name)

        if os.path.isdir(select):
            name = get_unique_name(select, file_name)
            callback(name)
            self.dismiss()

        else:
            callback(select)
            self.dismiss()

class chooseDir(Popup):
    def __init__(self, callback, language: Language, **kwargs):
        super().__init__(**kwargs)
        self.language = language
        self.title = language.get("select_path", default="select a path")
        self.background_color = hexColor("#21222c")
        self.background = ""
        self.separator_color = hexColor("#21222c")
        self.size_hint = (0.9, 0.9)
        layout = BoxLayout(orientation="vertical")
        self.FileChooser = FileChooserListView(filters="", dirselect=True, path=HOME)
        btn_layout = BoxLayout(orientation="horizontal", size_hint=(1, 0.05), spacing=10)
        ok_btn = Button(text="Ok", on_release=lambda *args: self.on_select(callback))
        create_btn = Button(text=language.get("create", default="create"), on_release=lambda *args: self.on_create())
        cancel_btn = Button(text=language.get("cancel", default="cancel"), on_release=self.dismiss)
        btn_layout.add_widget(ok_btn)
        btn_layout.add_widget(create_btn)
        btn_layout.add_widget(cancel_btn)

        layout.add_widget(self.FileChooser)
        layout.add_widget(btn_layout)
        self.add_widget(layout)
        self.open()
        
    def on_select(self, callback):
        select_dir = self.FileChooser.selection[0] if self.FileChooser.selection else self.FileChooser.path
        callback(select_dir)
        self.dismiss()

    def on_create(self):
        path = self.FileChooser.selection[0] if self.FileChooser.selection else self.FileChooser.path
        MakeDir(path,self.language, self.on_mkdir)

    def on_mkdir(self, path):
        self.FileChooser.path = path

class Warning(Popup):
    def __init__(self, text, callback = None, **kwargs):
        super().__init__(**kwargs)
        self.background_color = hexColor("#21222c")
        self.background = ""
        self.separator_color = hexColor("#21222c")
        self.size_hint = (1,0.4)
        layout = BoxLayout(orientation="vertical", spacing=10)
        label = Label(text=text, font_size=15)
        label.valign = "center"
        label.halign = "center"
        label.bind(width=self.update_text_size)
        self.callback = callback

        btn_layout = BoxLayout(orientation="horizontal", spacing=10, padding=[20,20])
        ok_btn = Button(text="Ok", on_release=lambda *args: self.on_btn(1))
        cancel_btn = Button(text="Cancel", on_release=lambda *args: self.on_btn(0))
        btn_layout.add_widget(ok_btn)
        btn_layout.add_widget(cancel_btn)

        layout.add_widget(label)
        layout.add_widget(btn_layout)
        self.add_widget(layout)

    def update_text_size(self, instance, width):
        if width > 0:
            self.text_size = (width, None)

    def on_btn(self, code):
        if self.callback:
            self.callback(code)
        self.dismiss()


class MakeDir(Popup):
    def __init__(self, path,language: Language,callback=None, **kwargs):
        super().__init__(**kwargs)
        self.background_color = hexColor("#21222c")
        self.background = ""
        self.separator_color = hexColor("#21222c")
        self.size_hint = (0.9, 0.9)
        layout = BoxLayout(orientation="vertical", padding=[20,200])
        self.path = path
        self.name = TextInput(text=language.get("mkdir", "TreeFileView", default="new dir"), size_hint_y=None, height=60)

        btn_layout = BoxLayout(orientation="horizontal", padding=[20,20], spacing=20)
        create_btn = Button(text=language.get("create", default="create"), on_release=lambda *args: self.create(callback))
        cancel_btn = Button(text=language.get("cancel", default="cancel"), on_release=lambda *args: self.dismiss())
        btn_layout.add_widget(create_btn)
        btn_layout.add_widget(cancel_btn)

        layout.add_widget(self.name)
        layout.add_widget(btn_layout)

        self.add_widget(layout)
        self.open()

    def create(self, callback):
        dir_name = get_unique_name(self.path, self.name.text)
        os.mkdir(dir_name)
        if callback:
            callback(dir_name)
        self.dismiss()

class Rename(Popup):
    def __init__(self, path,language: Language,callback=None, **kwargs):
        super().__init__(**kwargs)
        self.background_color = hexColor("#21222c")
        self.background = ""
        self.separator_color = hexColor("#21222c")
        self.size_hint = (0.9, 0.9)
        layout = BoxLayout(orientation="vertical", padding=[20,200])
        self.path = path
        self.name = TextInput(text=language.get("newNote", default="new note"), size_hint_y=None, height=60)

        btn_layout = BoxLayout(orientation="horizontal", padding=[20,20], spacing=20)
        ok_btn = Button(text=language.get("ok", default="ok"), on_release=lambda *args: self.ok(callback))
        cancel_btn = Button(text=language.get("cancel", default="cancel"), on_release=lambda *args: self.dismiss())
        btn_layout.add_widget(ok_btn)
        btn_layout.add_widget(cancel_btn)

        layout.add_widget(self.name)
        layout.add_widget(btn_layout)

        self.add_widget(layout)
        self.open()

    def ok(self, callback):
        dirname, filename = os.path.split(self.path)
        dir_name = get_unique_name(dirname, self.name.text)
        if callback:
            callback(dir_name)
        self.dismiss()


class PlusEdit(Popup):
    def __init__(self, file, language: Language, callback=None):
        super().__init__()
        self.file = file
        self.callback = callback
        self.language = language

        self.background_color = hexColor("#21222c")
        self.background = ""
        self.separator_color = hexColor("#21222c")
        self.size_hint = (0.9, 0.4)
        layout = BoxLayout(orientation="vertical", padding=[0,50], spacing=3)

        copy = Button(text=language.get("duplicate", default="Duplicate"))
        copy.on_release = self.duplicate
        layout.add_widget(copy)

        move = Button(text=language.get("move", default="move"))
        move.on_release = self.start_move
        layout.add_widget(move)

        rename = Button(text=language.get("rename", default="rename"))
        rename.on_release = self.start_rename
        layout.add_widget(rename)

        link = Button(text=language.get("Linkfile", "MDToolBar", default="link"))
        link.on_release = self.on_link
        layout.add_widget(link)

        self.add_widget(layout)

    def duplicate(self, *args):
        dirpath, filename = os.path.split(self.file)
        dist = get_unique_name(dirpath, filename)

        if os.path.isfile(self.file):
            shutil.copy2(self.file, dist)
        else:
            shutil.copytree(self.file, dist)

        self.dismiss()

        if self.callback:
            self.callback()

    def start_move(self, *args):
        dirpath, filename = os.path.split(self.file)
        chooser = chooseDir(self.moveTo, self.language)
        chooser.FileChooser.path = dirpath

    def moveTo(self, path):
        dirpath, filename = os.path.split(self.file)
        dist = get_unique_name(path, filename)
        shutil.move(self.file, dist)

        if self.callback:
            self.callback()

        self.dismiss()

    def start_rename(self):
        Rename(self.file, self.language, self.rename)

    def rename(self, path):
        if os.path.isfile(self.file):
            _, ext_path = os.path.splitext(path)

            if not ext_path:
                _, ext = os.path.splitext(self.file)
                path += ext

        shutil.move(self.file, path)

        if self.callback:
            self.callback()

        self.dismiss()

    def on_link(self, *args):
        self.link(self.file)
        self.dismiss()

    def link(self, file):
        print(file)