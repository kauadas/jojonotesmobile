from kivy.uix.boxlayout import BoxLayout
from .customButton import customButton as Button
from kivy.uix.label import Label
from kivy.uix.filechooser import FileChooserListView
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
import os
from ...Utils.FileSystem import newFile, get_unique_name
from ...Utils.Paths import get_home

HOME = get_home()
class chooseFile(Popup):
    def __init__(self, callback, filters, language, **kwargs):
        super().__init__(**kwargs)
        self.title = "choose a file"
        layout = BoxLayout(orientation="vertical")
        self.FileChooser = FileChooserListView(filters=filters, path=HOME)
        btn_layout = BoxLayout(orientation="horizontal", size_hint=(1, 0.05))
        select_btn = Button(text="Select", on_release=lambda *args: self.on_select(callback))
        cancel_btn = Button(text="Cancel", on_release=self.dismiss)
        btn_layout.add_widget(select_btn)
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
    def __init__(self, callback, filters, language, **kwargs):
        super().__init__(**kwargs)
        self.title = "choose a file"
        layout = BoxLayout(orientation="vertical")
        self.FileChooser = FileChooserListView(filters=filters, dirselect=True, path=HOME)
        btn_layout = BoxLayout(orientation="horizontal", size_hint=(1, 0.05))

        self.file_name = TextInput(text="new note.md", size_hint_x=2/4)
        select_btn = Button(text="Select", on_release=lambda *args: self.on_select(callback),size_hint_x=1/4)
        cancel_btn = Button(text="Cancel", on_release=self.dismiss, size_hint_x=1/4)
        btn_layout.add_widget(self.file_name)
        btn_layout.add_widget(select_btn)
        btn_layout.add_widget(cancel_btn)

        layout.add_widget(self.FileChooser)
        layout.add_widget(btn_layout)
        self.add_widget(layout)
        self.open()

    def on_select(self, callback):
        file_name = self.file_name.text or "new note.md"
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
    def __init__(self, callback, filters, language, **kwargs):
        super().__init__(**kwargs)
        self.title = "choose a file"
        layout = BoxLayout(orientation="vertical")
        self.FileChooser = FileChooserListView(filters=filters, dirselect=True, path=HOME)
        self.FileChooser.bind(selection=self.update_file_name)
        
        btn_layout = BoxLayout(orientation="horizontal", size_hint=(1, 0.05))

        self.file_name = TextInput(text="new note.md", size_hint_x=2/4)
        select_btn = Button(text="Select", on_release=lambda *args: self.on_select(callback),size_hint_x=1/4)
        cancel_btn = Button(text="Cancel", on_release=self.dismiss, size_hint_x=1/4)
        btn_layout.add_widget(self.file_name)
        btn_layout.add_widget(select_btn)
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
    def __init__(self, callback, **kwargs):
        super().__init__(**kwargs)
        self.title = "choose a dir"
        layout = BoxLayout(orientation="vertical")
        self.FileChooser = FileChooserListView(filters="", dirselect=True, path=HOME)
        btn_layout = BoxLayout(orientation="horizontal", size_hint=(1, 0.05), spacing=10)
        select_btn = Button(text="Select", on_release=lambda *args: self.on_select(callback))
        create_btn = Button(text="New dir", on_release=lambda *args: self.on_create())
        cancel_btn = Button(text="Cancel", on_release=self.dismiss)
        btn_layout.add_widget(select_btn)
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
        MakeDir(path, self.on_mkdir)

    def on_mkdir(self, path):
        self.FileChooser.path = path

class Warning(Popup):
    def __init__(self, text, callback = None, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (0.4,0.4)
        layout = BoxLayout(orientation="vertical", spacing=10)
        label = Label(text=text)
        self.callback = callback

        btn_layout = BoxLayout(orientation="horizontal", spacing=10, padding=[20,20])
        ok_btn = Button(text="Ok", on_release=lambda *args: self.on_btn(1))
        cancel_btn = Button(text="Cancel", on_release=lambda *args: self.on_btn(0))
        btn_layout.add_widget(ok_btn)
        btn_layout.add_widget(cancel_btn)

        layout.add_widget(label)
        layout.add_widget(btn_layout)
        self.add_widget(layout)

    def on_btn(self, code):
        if self.callback:
            self.callback(code)
        self.dismiss()


class MakeDir(Popup):
    def __init__(self, path,callback=None, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation="vertical", padding=[20,200])
        self.path = path
        self.name = TextInput(text="new dir", size_hint_y=None, height=60)

        btn_layout = BoxLayout(orientation="horizontal", padding=[20,20], spacing=20)
        create_btn = Button(text="create", on_release=lambda *args: self.create(callback))
        cancel_btn = Button(text="Cancel", on_release=lambda *args: self.dismiss())
        btn_layout.add_widget(create_btn)
        btn_layout.add_widget(cancel_btn)

        layout.add_widget(self.name)
        layout.add_widget(btn_layout)

        self.add_widget(layout)
        self.open()

    def create(self, callback):
        dir_name = get_unique_name(self.path, self.name.text)
        os.mkdir(dir_name)
        callback(dir_name)
        self.dismiss()