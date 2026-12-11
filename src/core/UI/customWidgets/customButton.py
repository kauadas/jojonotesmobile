from kivy.uix.button import Button
from kivy.graphics import Color, RoundedRectangle
from kivy.utils import get_color_from_hex as hexColor

class customButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_color = (0,0,0,0)
        self.background_down = ""
        self.background_normal = ""

        with self.canvas.before:
            self.bg_color = Color(*hexColor("#282a36"))
            self.bg_rect = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[10]
            )

        self.bind(pos=self.update_bg, size=self.update_bg)
        self.bind(state=self.update_state)

    def update_state(self, *args):
        if self.state == "down":
            self.bg_color.rgba = hexColor("#21222c")
        else:
            self.bg_color.rgba = hexColor("#282a36")


    def update_bg(self, *args):
        self.bg_rect.size = self.size
        self.bg_rect.pos = self.pos