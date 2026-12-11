from kivy.uix.screenmanager import Screen
from ..customWidgets.MarkdownEditor import MarkdownEditor


class MDEditor(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.name = "MDEditor"
        self.markdownEditor = MarkdownEditor()
        self.add_widget(self.markdownEditor)