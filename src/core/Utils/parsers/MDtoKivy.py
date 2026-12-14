from markdown_it import MarkdownIt
from markdown_it.renderer import RendererProtocol
from .handlers import *
import logging





class MDtoKivyRenderer(RendererProtocol):
    __output__ = "kivy"
    INLINE_TAGS = {
        "strong": ["[b]", "[/b]"],
        "em": ["[i]", "[/i]"],
        "code_inline": ["[color=#BD93F9]","[/color]"]
    }

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.heading = HeadingHandler(self)
        self.paragraph = ParagraphHandler(self)
        self.list = ListHandler(self)
        self.table = TableHandler(self)
        self.math = MathBlock(self)
        self.HANDLERS = {
            "heading_open": self.heading.open,
            "heading_close": self.heading.close,
            "paragraph_open": self.paragraph.open,
            "paragraph_close": self.paragraph.close,
            "bullet_list_open": self.list.open,
            "ordered_list_open": self.list.open,
            "list_item_open": self.list.open_item,
            "bullet_list_close": self.list.close,
            "ordered_list_close": self.list.close,
            "table_open": self.table.open,
            "tr_open": self.table.open_row,
            "tr_close": self.table.close_row,
            "th_close": self.table.close_header_cel,
            "td_close": self.table.close_body_cel,
            "table_close": self.table.close,
            "math_block": self.math.open
        }

        self.result = []
        self.open_block = None

    def render(self, tokens, options, env):
        self.result = []
        theme = env.get("theme", {})

        for token in tokens:
            if token.type in self.HANDLERS:
                self.HANDLERS[token.type](token, theme.get(token.tag, {}))

            elif token.type == "fence":
                self.parse_code(token, theme)

            elif token.type == "inline":

                if hasattr(self.open_block, "inline"):
                    text = self.parse_inline(token, theme)
                    self.open_block.inline(text)

        return self.result

    def parse_inline(self, token, theme):
        result = ""
        
        for child in token.children:
            if child.type == "text":
                result += child.content

            elif child.type == "softbreak":
                result += "\n"

            elif child.type == "hardbreak":
                result += "\n"

            elif child.type == "code_inline":
                result += f"{self.INLINE_TAGS["code_inline"][0]}{child.content}{self.INLINE_TAGS["code_inline"][1]}"

            elif child.type == "math_inline":
                result += f'[font=assets/fonts/DejaVuSansMono][color=#8be9fd]{latex_inline(child.content)}[/color][/font]'

            elif child.type == "link_open":
                result += f"[color=#BD93F9][ref={child.attrGet("href")}]"

            elif child.type == "link_close":
                result += f"[/ref][/color]"

            elif child.type == "image":
                self.result.append({
                    "kind": "image",
                    "args": {
                        "source": child.attrGet("src")
                    }
                })

            elif child.tag in self.INLINE_TAGS:
                index = 0 if child.nesting == 1 else 1
                result += self.INLINE_TAGS[child.tag][index]

        

        return result

    def parse_code(self, token, theme):
        self.result.append({
            "kind": "code",
            "args": {"text" : token.content.expandtabs(4)} | theme.get("code", {})
        })
if __name__ == "__main__":
    md = MarkdownIt(renderer_cls=MDtoKivyRenderer)

    markdown = """
# Meu título

Olá, **mundo!**

## Segundo título

Outro parágrafo.
    """

    result = md.render(markdown)
    print(result)