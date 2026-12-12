from kivy.uix.screenmanager import Screen
from ..customWidgets.FileTreeView import FileTreeView


class Files(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.name = "Files"
        self.FileView = FileTreeView("./")
        self.add_widget(self.FileView)

    def on_enter(self, *args):
        self.FileView.FileRecycle.reloadPath()
        return super().on_enter(*args)