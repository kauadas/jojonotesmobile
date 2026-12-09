from html.parser import HTMLParser
from json import load

with open("/home/kstocker/Documentos/programação/jojonotesmobile/src/core/Utils/parsers/tags.json") as raw:
    tags = load(raw)


class HTMLToKivy(HTMLParser):
    TAGS = tags
    HEADINGS = {
        "h1": 32,
        "h2": 28,
        "h3": 24,
        "h4": 20,
        "h5": 18,
        "h6": 16,
    }
    def __init__(self):
        super().__init__()
        self.output = []
        self.stack = []
        self.checklists = {}

    def handle_starttag(self, tag, attrs):
        print(tag)
        if tag in self.TAGS:
            markup = self.TAGS[tag]
            self.output.append(markup[0])
            self.stack.append((tag, markup[1]))

        elif tag in self.HEADINGS:
            size = self.HEADINGS[tag]
            self.output.append(f"[color=bd93f9][b][size={size}]")
            self.stack.append((tag, "[/size][/b][/color]\n"))

        elif tag == "input" and dict(attrs)["type"] == 'checkbox':
            attrs = dict(attrs)
            id = attrs["id"]
            line = int(id.replace("CB", ""))
            self.checklists[id] = {
                "line": line,
                "checked": "checked" in attrs
            }
            self.output.append(f"[anchor={id}]")
            self.stack.append((tag, "       "))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                _, closing = self.stack.pop(i)
                self.output.append(closing)
                break

    def handle_data(self, data):
        print(data)
        if not data.strip():
            return

        self.output.append(data.strip(" \t\r"))

    def convert(self, html,font_size = 15, style = None):
        self.font_size = font_size
        self.checklists.clear()
        self.output.clear()
        self.stack.clear()
        self.feed(html)

        while self.stack:
            _, closing = self.stack.pop()
            self.output.append(closing)

        print(self.output)

        return "".join(self.output), self.checklists