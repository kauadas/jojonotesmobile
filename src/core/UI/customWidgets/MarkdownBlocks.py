from kivy.uix.recycleview.views import RecycleDataViewBehavior
from kivy.uix.label import Label
from kivy.core.image import Image as CoreImage
from kivy.uix.image import Image
from kivy.uix.checkbox import CheckBox
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.utils import get_color_from_hex as hexColor
from kivy.metrics import dp
from kivy.graphics import Color, Rectangle

from ...Utils.parsers.MathtoBuffer import LatexBuffer



class DynamicLabel(Label):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.markup = True
        self.size_hint = (1, None)

        self.bind(width=self.update_text_size)
        self.bind(texture_size=self.update_height)

    def update_text_size(self, instance, width):
        if width > 0:
            self.text_size = (width, None)

    def update_height(self, instance, texture_size):
        height = texture_size[1]

        if abs(self.height - height) > 0.1:
            self.height = height

    def on_ref_press(self, ref):
            self.parent.redirect(ref)

class Heading(DynamicLabel):
    def __init__(self, level: int = 1, **kwargs):
        super().__init__(**kwargs)


        level_size = (32 - 4*(level-1))/15
        self.font_size = level_size*self.font_size

class Checklist(BoxLayout):
    def __init__(self,active=False, text="", **kwargs):
        super().__init__(**kwargs)
        self.orientation = "horizontal"
        self.spacing = 10
        self.checkBox = CheckBox(
                active=active,
                size_hint=[0.03,1])

        self.label = Label(text=text)

        self.label.bind(size=lambda instance, value: setattr(
                    instance, "text_size", value))

        self.label.bind(texture_size=lambda i, value: setattr(self, "height", value[1]))

        self.add_widget(self.checkBox)
        self.add_widget(self.label)

class ParagraphHandler:
    def __init__(self, renderer):
        self.args = None
        self.renderer = renderer
        

    def open(self, token, theme):
        if self.renderer.open_block: return
        self.renderer.open_block = self
        self.data = {
                    "kind": "paragraph",
                    "args": theme.copy()
                }

    def inline(self, text):
        print("close", text)
        self.data["args"]["text"] = text

    def close(self, *args):
        if self.renderer.open_block != self: return
        print(self.data)
        self.renderer.result.append({
            "kind": self.data["kind"],
            "args": self.data["args"]
        })
        self.renderer.open_block = None
        self.data = None

class Paragraph(DynamicLabel):
    pass

class Code(DynamicLabel):
    pass

class List(Label):
    def __init__(self, ordered, items, **kwargs):
        super().__init__(**kwargs)
        self.markup = True
        print(items)

        text = ""

        i = 0
        for item in items:
            if item["index"] > 0 and item["level"] == 0:
                text += "\n"

            text += "       "*item["level"]
            if item["checkbox"]:
                checkBox = "[color=#008000][X][/color]" if item["checked"] else "[color=#808080][ ][/color]"
                text += f"• {checkBox} {item["text"]}\n"

            else:
                text += f'{item["index"] + 1}. {item["text"]}' if ordered else f'• {item["text"]}'
                text += "\n"

        self.text = text

        self.markup = True
        self.size_hint_y = None

        self.bind(width=self.update_text_size)
        self.bind(texture_size=self.update_height)

    def update_text_size(self, instance, width):
        self.text_size = (width, None)

    def update_height(self, instance, texture_size):
        self.height = texture_size[1]

    def on_ref_press(self, ref):
                self.parent.redirect(ref)

class Cell(Label):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        with self.canvas.before:
            Color(*hexColor("#21222c"))
            self.bg = Rectangle(
                pos=self.pos,
                size=self.size
            )

        self.size_hint_y = None
        self.halign = "center"
        self.valign = "middle"
        self.padding = (dp(0), dp(2))

        self.bind(size=self.update_bg, pos=self.update_bg)
        self.bind(width=self.update_text_size)
        self.bind(texture_size=self.update_height)

    def update_text_size(self, instance, width):
        self.text_size = (
            max(0, width - self.padding[0] * 2),
            None
        )

    def update_height(self, instance, texture_size):
        self.height = texture_size[1] + self.padding[1] * 2

    def update_bg(self, *args):
        self.bg.pos = self.pos
        self.bg.size = self.size
    

class Table(BoxLayout):
    def __init__(self, header, rows, **kwargs):
        super().__init__(**kwargs)

        self.orientation = "vertical"
        self.size_hint_y = None
        self.spacing = dp(5)

        with self.canvas.before:
            Color(*hexColor("#282a36"))
            self.bg = Rectangle(
                pos=self.pos,
                size=self.size
            )

        self.grid = GridLayout(
            cols=len(header),
            size_hint_y=None,
            spacing=dp(5),
            padding=(dp(10), dp(5))
        )

        self.grid.bind(
            minimum_height=self.grid.setter("height")
        )

        for cell in header:
            self.grid.add_widget(
                Cell(text=cell, bold=True)
            )

        for row in rows:
            for cell in row:
                self.grid.add_widget(
                    Cell(text=cell)
                )

        self.add_widget(self.grid)

        self.bind(size=self.update_bg, pos=self.update_bg)
        self.grid.bind(height=self.update_height)

    def update_height(self, instance, height):
        self.height = height

    def update_bg(self, *args):
        self.bg.pos = self.pos
        self.bg.size = self.size

class IMG(Image):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(texture_size=lambda i, value: setattr(self, "size", value))


class MATH(Image):
    buffers = {}
    def __init__(self, lines, **kwargs):
        super().__init__(**kwargs)
        key = "".join(lines)
        if key in self.buffers:
            key = "".join(lines)
            buffer = self.buffers[key]
        else:
            buffer = LatexBuffer(lines)
            
            self.buffers[key] = buffer

        buffer.seek(0)
        texture = CoreImage(buffer, ext="png")
        self.texture = texture.texture

        self.size_hint = (1, None)
        self.allow_stretch = True
        self.keep_ratio = True

        self.bind(
            width=self.update_height,
            texture_size=self.update_height
        )

    def update_height(self, *_):
        if not self.texture or self.width <= 0:
            return

        tex_w, tex_h = self.texture.size

        if tex_w <= 0:
            return

        self.height = self.width * (tex_h / tex_w)

class Block(RecycleDataViewBehavior, BoxLayout):
    TAGS = {
            "heading": Heading,
            "paragraph": Paragraph,
            "list": List,
            "code": Code,
            "image": IMG,
            "table": Table,
            "math": MATH

        }
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "horizontal"
        self.size_hint = (1, None)

    def refresh_view_attrs(self, rv, index, data):
        result = super().refresh_view_attrs(rv, index, data)

        self.clear_widgets()

        kind = data.get("kind")

        if kind in self.TAGS:
            try:
                widget = self.TAGS[kind]
                child = widget(**data.get("args", []))
                self.add_widget(child)

                child.bind(height=self.update_child_height)
            except Exception as e:
                print(kind, e)

        else:
            print(kind)


        return result

    def update_child_height(self, child, height):
        if abs(self.height - height) > 0.1:
            self.height = height

    def redirect(self, ref):
        self.parent.parent.redirect(ref)