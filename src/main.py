from kivy.app import App
from core.UI.MarkdownEditor import MarkdownEditor
from kivy.core.window import Window

Window.size = (800, 600)

class MyApp(App):
    
    def build(self):
        return MarkdownEditor()


if __name__ == '__main__':
    MyApp().run()