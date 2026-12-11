from kivy.app import App
from core.UI.Screens.MainLayout import MainLayout
from kivy.utils import platform

from kivy.core.window import Window

Window.size = (360, 800)

if platform == "android":
    from android.permissions import request_permissions, Permission

    request_permissions([
        Permission.READ_EXTERNAL_STORAGE
    ])

class MyApp(App):
    def build(self):
        layout = MainLayout()
        return layout

    def set_screen(self, name):
        print("ok")
        self.screenmanager.current = name


if __name__ == '__main__':
    MyApp().run()