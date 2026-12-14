from pylatexenc.latex2text import LatexNodes2Text
import re

converter = LatexNodes2Text()


def latex_inline(latex_str):
    text = re.sub(
            r'\^\{([^{}]+)\}',
            r'[sup]\1[/sup]',
            latex_str
        )

    text = re.sub(
            r'_\{([^{}]+)\}',
            r'[sub]\1[/sub]',
            text
        )

    text = re.sub(
        r'\^([-+]?[^\s_])',
        r'[sup]\1[/sup]',
        text
    )

    text = re.sub(r'_([-+]?[^\s_])', r'[sub]\1[/sub]', text)
    
    text = converter.latex_to_text(text)
    

    return text

def clean_align(latex_str):

    text = re.sub(r"\\(?:begin|end)\{align\*?\}", "", latex_str)

    text = re.sub(r"(?<!\\)&", "", text)

    text = re.sub(r"\\\\", r"\n", text)
    return text.strip()

class MathBlock:
    def __init__(self, renderer):
        self.args = None
        self.renderer = renderer
        

    def open(self, token, theme):
        print(token.content)
        if self.renderer.open_block: return
        self.renderer.open_block = self
        self.data = {
                    "kind": "math",
                    "args": {
                        "lines": self.render(token.content)
                    } | theme.copy()
                }

        self.renderer.result.append(self.data)

        self.renderer.open_block = None

    def render(self, latex_str):
        latex_str = clean_align(latex_str)
        latex_str = latex_str.strip()
        latex_str = latex_str.splitlines()


        return latex_str