
class ListHandler:
    def __init__(self, renderer):
        self.data = {}
        self.renderer = renderer
        self.orderer = False
        self.list_stack = []
        

    def open(self, token, theme):
        if self.renderer.open_block: return
        self.renderer.open_block = self
        self.data = {
                    "kind": "list",
                    "args": {
                        "ordered": token.tag == "ol",
                        "items": []
                    } | theme.copy()
                }

    def open_item(self, *args):
        index = len(self.list_stack)
        self.list_stack.append({
            "index": index,
            "text": ""
        })

    def inline(self, text):
        self.list_stack[-1]["text"] = text.expandtabs(4)

    def close(self, *args):
        print(self.data)
        self.data["args"]["items"] = self.list_stack
        self.list_stack = []
        self.renderer.result.append(self.data)
        self.renderer.open_block = None