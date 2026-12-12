from kivy.uix.codeinput import CodeInput
from pygments.lexers.markup import MarkdownLexer

from kivy.uix.label import Label
from kivy.uix.checkbox import CheckBox
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, Rectangle, RoundedRectangle

from kivy.uix.tabbedpanel import TabbedPanel, TabbedPanelItem
from kivy.clock import Clock

import re
from urllib.parse import urlparse, unquote

from .MarkdownPreview import MarkdownPreview
from kivy.utils import get_color_from_hex as hexColor
from ...Utils.FileSystem import read_file
import os

font_size = 15


class DocumentFile:
    def __init__(self, MDEditor):
        self.MDEditor = MDEditor

    def load(self, path):
        if path and os.path.isfile(path):
            self.MDEditor.actualPath = path
            data = read_file(path)
            self.MDEditor.textEditor.text = data
            

        elif not path:
            self.MDEditor.actualPath = ""
            self.MDEditor.textEditor.text = ""
            

class CustomTab(TabbedPanelItem):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.background_normal = ""
        self.background_down = ""
        self.background_disabled_down = ""
        self.background_disabled_normal = ""
        self.background_color = (0, 0, 0, 0)


        with self.canvas.before:
            self.bg_color = Color(*hexColor("#21222c"))
            self.bg_rect = RoundedRectangle(
                pos = self.pos,
                size=self.size,
                radius=[8]
            )

        self.font_size = 16
        self.bold = True

        self.bind(pos=self.update_bg, size=self.update_bg)

    def update_bg(self, *args):
        self.bg_rect.size = self.size
        self.bg_rect.pos = self.pos

    def on_state(self, *args):
        if self.state == "down":
            self.bg_color.rgba = hexColor("#282a36")
        else:
            self.bg_color.rgba = hexColor("#21222c")
        

class Editor(CodeInput):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        self.background_color = hexColor("#21222c")
        self.foreground_color = hexColor("#f8f8f2")
        self.font_size = font_size * 1.5


class MarkdownEditor(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.tabs = TabbedPanel(do_default_tab=False)

        self.actualPath = ""

        self.textEditor = Editor()
        tabEditor = CustomTab(text="Editor")
        tabEditor.add_widget(self.textEditor)
        self.event = None
        self.textEditor.bind(text=lambda i, x: self.schedule_render())

        self.document = DocumentFile(self)

        self.Preview = MarkdownPreview()

        self.Preview.redirect = self.redirect
        self.await_sync = False
        tabPreview = CustomTab(text="Preview")
        tabPreview.add_widget(self.Preview)

        self.tabs.add_widget(tabEditor)
        self.tabs.add_widget(tabPreview)

        self.add_widget(self.tabs)

    def schedule_render(self):
        if self.await_sync: return

        if self.event:
            self.event.cancel()

        self.event = Clock.schedule_once(self.sync_text, 0.3)

    def sync_text(self, dt):
        self.await_sync = True
        self.Preview.render(self.textEditor.text)
        self.await_sync = False

    def turn_checklist(self, cb, value):
        if self.await_sync:
            return

        line = cb.line
        actual_text = self.textEditor.text.splitlines()

        if line >= len(actual_text):
            return

        actual_text[line] = re.sub(
            r'^(\s*[-*+]\s+\[)[ xX](\])',
            lambda m: m.group(1) + ('x' if value else ' ') + m.group(2),
            actual_text[line],
            count=1
        )

        self.textEditor.text = "\n".join(actual_text)

    def redirect(self, ref):
        path = unquote(urlparse(ref).path)
        self.document.load(path)