
class ListHandler:
    def __init__(self, renderer):
        self.data = {}
        self.renderer = renderer
        self.orderer = False
        self.list_stack = []
        self.level = 0
        

    def open(self, token, theme):
        if self.renderer.open_block: return
        self.renderer.open_block = self
        self.level = token.level
        print(self.level)
        self.data = {
                    "kind": "list",
                    "args": {
                        "ordered": token.tag == "ol",
                        "items": []
                    } | theme.copy()
                }

    def open_item(self,token, *args):
        index = len(self.list_stack)
        checklist = token.attrGet("class") == "task-list-item"
        print()
        self.list_stack.append({
            "index": index,
            "text": "",
            "checkbox": checklist,
            "checked": token.meta.get("checked") if checklist else None,
            "level": (token.level-1)//2
        })

    def inline(self, text):
        print()
        self.list_stack[-1]["text"] = text.expandtabs(4)

    def close(self,token, *args):
        if token.level != self.level: return
        self.data["args"]["items"] = self.list_stack
        self.list_stack = []
        self.renderer.result.append(self.data)
        self.renderer.open_block = None