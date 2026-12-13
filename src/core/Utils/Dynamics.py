from kivy.core.window import Window
from kivy.metrics import sp

def responsive_font(scale=0.035, minimum=10, maximum=20):
    size = Window.width * scale
    return sp(max(minimum, min(size, maximum)))