from kivy.uix.screenmanager import Screen
from ..customWidgets.MarkdownEditor import MarkdownEditor


class MDEditor(Screen):
    def __init__(self, language, **kw):
        super().__init__(**kw)
        self.name = "MDEditor"
        self.markdownEditor = MarkdownEditor(language)
        self.add_widget(self.markdownEditor)