from kivy.uix.widget import Widget
from kivy.metrics import dp

class KeyboardSpacer(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size_hint_y = None
        self.height = 0

    def on_focus(self, ins, focused):
        if focused:
            self.size_hint_y = 1

        else:
            self.size_hint_y = None
            self.height = 0
            