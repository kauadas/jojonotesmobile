
class HeadingHandler:
    def __init__(self, renderer):
        self.data = {}
        self.renderer = renderer
        

    def open(self, token, theme):
        if self.renderer.open_block: return
        self.renderer.open_block = self
        self.data = {
                    "kind": "heading",
                    "args": {
                        "level": int(token.tag[1])
                    } | theme.copy()
                }

    def inline(self, text):
        self.data["args"]["text"] = text.expandtabs(4)

    def close(self, *args):
        self.renderer.result.append(self.data)
        self.renderer.open_block = None