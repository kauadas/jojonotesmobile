
class TableHandler:
    def __init__(self, renderer):
        self.data = {}
        self.renderer = renderer
        self.orderer = False
        self.header = []
        self.rows = []
        self.row = []
        self.cel = ""
        self.index = 0
        

    def open(self, token, theme):
        if self.renderer.open_block: return
        self.renderer.open_block = self
        self.data = {
                    "kind": "table",
                    "args": {
                        "header": [],
                        "rows": []
                    } | theme.copy()
                }

    def open_row(self, *args):
        self.row = []

    def close_row(self, *args):
        if self.row:
            self.rows.append(self.row)
            self.row = []

    def close_body_cel(self, *args):
       self.row.append(self.cel)

    def close_header_cel(self, *args):
        self.header.append(self.cel)

    def inline(self, text):
        self.cel = text.expandtabs(4)

    def close(self, *args):
        self.data["args"]["header"] = self.header
        self.data["args"]["rows"] = self.rows
        print(self.data)
        self.renderer.result.append(self.data)
        self.rows = []
        self.header = []
        self.renderer.open_block = None