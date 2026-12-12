from kivy.uix.boxlayout import BoxLayout
from .customButton import customButton as Button
from kivy.uix.filechooser import FileChooserListView
from kivy.uix.popup import Popup
from ...Utils.Paths import get_home

HOME = get_home()
class chooseFile(Popup):
    def __init__(self, callback, filters, **kwargs):
        super().__init__(**kwargs)
        self.title = "choose a file"
        layout = BoxLayout(orientation="vertical")
        self.FileChooser = FileChooserListView(filters=filters, path=HOME)
        btn_layout = BoxLayout(orientation="horizontal", size_hint=(1, 0.05))
        select_btn = Button(text="Select", on_release=lambda : self.on_select(callback))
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



class chooseDir(Popup):
    def __init__(self, callback, **kwargs):
        super().__init__(**kwargs)
        self.title = "choose a dir"
        layout = BoxLayout(orientation="vertical")
        self.FileChooser = FileChooserListView(filters="", dirselect=True, path=HOME)
        btn_layout = BoxLayout(orientation="horizontal", size_hint=(1, 0.05))
        select_btn = Button(text="Select", on_release=lambda : self.on_select(callback))
        cancel_btn = Button(text="Cancel", on_release=self.dismiss)
        btn_layout.add_widget(select_btn)
        btn_layout.add_widget(cancel_btn)

        layout.add_widget(self.FileChooser)
        layout.add_widget(btn_layout)
        self.add_widget(layout)
        self.open()
        
    def on_select(self, callback):
        select_dir = self.filechooser.selection[0] if self.filechooser.selection else self.filechooser.path
        callback(select_dir)