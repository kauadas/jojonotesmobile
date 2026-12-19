from kivy.uix.codeinput import CodeInput
from kivy.uix.boxlayout import BoxLayout
from kivy.graphics import Color, RoundedRectangle
from kivy.uix.tabbedpanel import TabbedPanel, TabbedPanelItem
from kivy.uix.widget import Widget
from kivy.clock import Clock

import re
from urllib.parse import urlparse, unquote
from .MarkdownPreview import MarkdownPreview
from .keyboardSpacer import KeyboardSpacer
from kivy.utils import get_color_from_hex as hexColor
from kivy.metrics import dp
from ...Utils.FileSystem import read_file, write_file
from ...Utils.i18n import Language
from .Dialogs import saveFile
from .customButton import customButton
import os

font_size = dp(15)


class DocumentFile:
    def __init__(self, MDEditor):
        self.MDEditor = MDEditor

    def save(self, path):
        print(path)
        if path:
            self.MDEditor.actualPath = path
            write_file(path, self.MDEditor.textEditor.text)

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
        self.saved_selection = (0,0)

    def on_focus(self, instance, focused):
        if not focused:
            start = self.selection_from
            end = self.selection_to

            if start != end:
                self.saved_selection = (start, end)

class ActionButtons(BoxLayout):
    def __init__(self,MDEditor: "MarkdownEditor", **kwargs):
        super().__init__(**kwargs)
        self.orientation = "horizontal"
        self.size_hint = (1, 0.1)
        self.editor = MDEditor
        self.spacing = dp(3)
        fs = dp(12)
        def addButton(text, on_release):
            btn = customButton(normal=hexColor("#865ebf"), text=self.editor.language.get(text, "MDToolBar", default=text),
                                on_release = on_release, font_size=fs)
            self.add_widget(btn)

        addButton("save", lambda *args: self.editor.save(self.editor.actualPath))
        addButton("Header", lambda *args: self.editor.wrap_selection("#", "text", ""))
        addButton("List", lambda *args: self.editor.wrap_selection("- ", "item", "\n"))
        addButton("Bold", lambda *args: self.editor.wrap_selection("**", "text"))
        addButton("Italic", lambda *args: self.editor.wrap_selection("*", "text"))
        addButton("Code", lambda *args: self.editor.wrap_selection("```", "code"))
        addButton("Math", lambda *args: self.editor.wrap_selection("$", "x^2"))

class MarkdownEditor(BoxLayout):
    def __init__(self, language: Language, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.spacing = dp(4)
        self.language = language
        self.tabs = TabbedPanel(do_default_tab=False)

        self.actualPath = ""

        self.textEditor = Editor()
        tabEditor = CustomTab(text=language.get("Editor", "MDEditor", "Editor"))
        tabEditor.add_widget(self.textEditor)
        self.event = None
        self.textEditor.bind(text=lambda i, x: self.schedule_render())

        self.document = DocumentFile(self)

        self.Preview = MarkdownPreview()

        self.Preview.redirect = self.redirect
        self.await_sync = False
        tabPreview = CustomTab(text=language.get("Preview", "MDEditor", "Preview"))
        tabPreview.add_widget(self.Preview)

        self.tabs.add_widget(tabEditor)
        self.tabs.add_widget(tabPreview)

        btn_layout = ActionButtons(self)

        self.add_widget(self.tabs)
        self.add_widget(btn_layout)
        keyboardspacer = KeyboardSpacer()
        self.add_widget(keyboardspacer)
        self.textEditor.bind(focus=keyboardspacer.on_focus)

    def schedule_render(self):
        if self.await_sync: return

        if self.event:
            self.event.cancel()

        self.event = Clock.schedule_once(self.sync_text, 0.3)

    def sync_text(self, dt):
        self.await_sync = True
        self.Preview.render(self.textEditor.text)
        self.await_sync = False

    def save(self, *args):
        if self.actualPath:
            self.document.save(self.actualPath)

        else:
            pop = saveFile(self.document.save, [".md"], self.language)
            pop.FileChooser.path = self.actualPath
        
        self.textEditor.focus = True
        self.on_save()

    def on_save(self):
        pass


    def redirect(self, ref):
        path = unquote(urlparse(ref).path)
        root = self.parent.parent.parent.profile.root
        path = path.strip("/")
        print(root, path)
        path = os.path.join(root, path)
        print(path)
        self.document.load(path)

    def wrap_selection(self, prefix, placeholder: str, suffix = None):
        start = self.textEditor.selection_from
        end = self.textEditor.selection_to

        selection = self.textEditor.saved_selection
        min_x = min(selection[1], selection[0])
        max_x = max(selection[1], selection[0])
        self.textEditor.select_text(min_x, max_x)
        select_text = self.textEditor.selection_text 

        select = select_text if select_text else placeholder
        suffix = suffix if suffix is not None else prefix
        self.textEditor.delete_selection()
        self.textEditor.insert_text(f"{prefix}{select}{suffix}")
        self.textEditor.focus = True


