from kivy.uix.codeinput import CodeInput
from pygments.lexers.markup import MarkdownLexer

from kivy.uix.label import Label
from kivy.uix.checkbox import CheckBox
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, Rectangle

from kivy.uix.tabbedpanel import TabbedPanel, TabbedPanelItem
from kivy.clock import Clock

import re

from ..Utils.Colors import hexColor
from ..Utils.parsers.MDtoHTML import converter as toHTML
from ..Utils.parsers.HTMLtoKivy import HTMLToKivy

KivyConverter = HTMLToKivy()

font_size = 30

class Editor(CodeInput):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.lexer = MarkdownLexer()
        self.background_color = hexColor("#21222c")
        self.foreground_color = hexColor("#f8f8f2")
        self.font_size = font_size


class Preview(ScrollView):
    def __init__(self, text="", **kwargs):
        super().__init__(**kwargs)
        self.do_scroll_x = False
        self.do_scroll_y = True
        self.checklists = {}
        self.checklists_data = {}

        with self.canvas.before:
            Color(*hexColor("#21222c"))
            self.bg = Rectangle(
                pos=self.pos,
                size=self.size
            )


        self.label = Label(text=text)
        self.label.font_size = font_size
        self.label.color = hexColor("#f8f8f2")
        self.label.markup = True
        self.label.halign = "left"
        self.label.valign = "top"

        self.label.size_hint = (1, None)
        self.label.padding = (20,10)
        self.label.bind(size=self.update_text_size,
                        texture_size=self.update_height)

        self.bind(
            pos=self.update_bg,
            size=self.update_bg
        )
        
        self.add_widget(self.label)

    def update_bg(self, *args):
         self.bg.pos = self.pos
         self.bg.size = self.size

    def render(self, content):
        html = toHTML(content, "")
        kivy, checklists_data = KivyConverter.convert(html)
        self.checklists_data = checklists_data
        self.label.text = kivy
        Clock.schedule_once(self.renderCheckLists, 0)
        

    def renderCheckLists(self, *args):
        font_size = self.label.font_size
        size = font_size/1.5
        for i in self.checklists.values():
            self.label.remove_widget(i)

        self.checklists.clear()

        for i, p in self.label.anchors.items():
            x, y = p
            x += size/2
            y = self.label.height - y - font_size - self.label.padding[1]

            cb = CheckBox(pos=(x,y))
            data = self.checklists_data.get(i)
            cb.size_hint = (None, None)
            cb.size = (size,size)
            cb.line = data["line"]
            cb.active = data["checked"]
            cb.bind(active=self.on_checkbox)
            self.label.add_widget(cb)
            self.checklists[i] = cb

    def update_text_size(self, instance, size):
        self.label.text_size = (
            size[0],
            None
        )
        
    def on_checkbox(self, cb, value):
        pass

    def update_height(self, instance, texture_size):
        self.label.height = texture_size[1] + self.label.padding[1] * 2
        Clock.schedule_once(self.renderCheckLists, 0)
        
                

class MarkdownEditor(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        tabs = TabbedPanel(do_default_tab=False)

        self.textEditor = Editor()
        tabEditor = TabbedPanelItem(text="Editor")
        tabEditor.add_widget(self.textEditor)
        self.event = None
        self.textEditor.bind(text=lambda i, x: self.schedule_render())

        self.Preview = Preview()
        self.Preview.on_checkbox = self.turn_checklist
        self.await_sync = False
        tabPreview = TabbedPanelItem(text="Preview")
        tabPreview.add_widget(self.Preview)

        tabs.add_widget(tabEditor)
        tabs.add_widget(tabPreview)

        self.add_widget(tabs)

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