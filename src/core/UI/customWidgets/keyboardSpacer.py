from kivy.uix.widget import Widget
from kivy.core.window import Window

class KeyboardSpacer(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size_hint_y = None
        self.height = 0

        Window.bind(keyboard_height=self.on_keyboard_height)

    def on_keyboard_height(self, window, height):
        self.height = height