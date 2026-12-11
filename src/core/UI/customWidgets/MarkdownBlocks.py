from kivy.uix.recycleview.views import RecycleDataViewBehavior
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.uix.checkbox import CheckBox
from kivy.uix.boxlayout import BoxLayout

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

        self.text = "\n".join(
            f'{item["index"] + 1}. {item["text"]}'
            if ordered else f'• {item["text"]}'
            for item in items
        )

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

class IMG(Image):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(texture_size=lambda i, value: setattr(self, "size", value))

class Block(RecycleDataViewBehavior, BoxLayout):
    TAGS = {
            "heading": Heading,
            "paragraph": Paragraph,
            "list": List,
            "code": Code,
            "image": IMG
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
            widget = self.TAGS[kind]
            child = widget(**data.get("args", []))
            self.add_widget(child)

            child.bind(height=self.update_child_height)


        return result

    def update_child_height(self, child, height):
        if abs(self.height - height) > 0.1:
            self.height = height

    def redirect(self, ref):
        self.parent.parent.redirect(ref)