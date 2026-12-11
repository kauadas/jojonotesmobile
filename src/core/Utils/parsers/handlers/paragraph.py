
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
        self.data["args"]["text"] = text.expandtabs(4)

    def close(self, *args):
        if self.renderer.open_block != self: return
        self.renderer.result.append({
            "kind": self.data["kind"],
            "args": self.data["args"]
        })
        self.renderer.open_block = None
        self.data = None