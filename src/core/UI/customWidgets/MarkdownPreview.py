from kivy.uix.recycleview import RecycleView
from kivy.uix.recycleboxlayout import RecycleBoxLayout
from kivy.clock import Clock
from kivy.graphics import Color, Rectangle
from kivy.utils import get_color_from_hex as hexColor
from markdown_it import MarkdownIt
from mdit_py_plugins.dollarmath import dollarmath_plugin
from ...Utils.parsers.MDtoKivy import MDtoKivyRenderer
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import logging
from .MarkdownBlocks import Block

executor = ThreadPoolExecutor(max_workers=1)
Converter = MarkdownIt("gfm-like2", renderer_cls=MDtoKivyRenderer)
Converter.use(dollarmath_plugin)
original_validate = Converter.validateLink

def validate_link(url):
    if url.startswith("file://"):
        return True

    return original_validate(url)

Converter.validateLink = validate_link

logging.getLogger("markdown_it").disabled = True

env = {
    "theme": {
        "h1": {
            "color": (1, 0.5, 0.5, 1),
            "padding": [20,20]
        },
        "h2": {
            "color": (0.5, 1, 0.5, 1),
            "padding": [20,20]
        },
        "h3": {
                    "color": (0.5, 1, 0.5, 1),
                    "padding": [20,20]
                },
        "h4": {
                    "color": (0.5, 1, 0.5, 1),
                    "padding": [20,20]
                }
        ,
        "p": {
            "padding": [20,20],
            "color": (1, 1, 1, 1)
        },
        "list":
            {
                "padding": [20,20]
            },
        "code":
            {
                "padding": [20,20],
                "color": hexColor("#BD93F9")
            }
    }
}

class MarkdownPreview(RecycleView):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = RecycleBoxLayout(
            orientation="vertical",
            default_size=(None, 60),
            default_size_hint=(1, None),
            size_hint=(1,None),
            spacing=5,
            padding=[20,20]
        )

        layout.bind(
            minimum_height=layout.setter("height")
        )

        self.add_widget(layout)
        self.layout_manager = layout

        self.viewclass = Block

        with self.canvas.before:
            Color(*hexColor("#21222c"))
            self.bg_rect = Rectangle(
                pos=self.pos,
                size=self.size
            )

        self.bind(pos=self.update_bg, size=self.update_bg)

    def update_bg(self, *args):
        self.bg_rect.size = self.size
        self.bg_rect.pos = self.pos

    def render(self, MD: str):
        self._render_id = getattr(self, "_render_id", 0) + 1
        render_id = self._render_id
        future = executor.submit(
            Converter.render,
            MD,
            deepcopy(env)
        )

        def finished(future):
            Clock.schedule_once(lambda dt: self.apply_render(future, render_id), 0)

        future.add_done_callback(finished)

    def apply_render(self, future, render_id):
        if render_id != self._render_id:
            return

        try:
            data = future.result()

        except Exception as error:
            print("Erro ao renderizar:", error)
            return

        self.data = data

    def redirect(self, ref):
        print(ref)