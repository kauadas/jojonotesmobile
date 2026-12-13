from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.graphics import Color, RoundedRectangle
from kivy.utils import get_color_from_hex as hexColor
from kivy.uix.screenmanager import ScreenManager
from .MDEditor import MDEditor
from .Files import Files
from .ProfileCreator import ProfileCreator
from .Configs import Config
from ...Utils.Paths import get_last_state
<<<<<<< HEAD

=======
>>>>>>> 13447ff (Bump version to 0.1.6 in buildozer.spec; add new profile functionality in Config screen and adjust MainLayout behavior)

bar_size = 0.05
class ScreenButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_color = (0,0,0,0)
        self.background_down = ""
        self.background_normal = ""

        with self.canvas.before:
            self.bg_color = Color(*hexColor("#bd93f9"))
            self.bg_rect = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[10]
            )

        self.bind(pos=self.update_bg, size=self.update_bg)

    def update_bg(self, *args):
        self.bg_rect.size = self.size
        self.bg_rect.pos = self.pos

class ScreenBar(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "horizontal"
        self.size_hint = (1, bar_size)
        self.buttons = []

    def addButton(self, text, function):
        btn = ScreenButton(text=text)
        btn.on_release = lambda: self.select(btn, function)
        self.buttons.append(btn)
        self.add_widget(btn)

    def select(self,btn, callback):
        for other in self.buttons:
            other.bg_color.rgba = hexColor("#282a36")

        btn.bg_color.rgba = hexColor("#bd93f9")
        callback()


class MainLayout(BoxLayout):
    def __init__(self, language, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.profile = None

        self.manager = ScreenManager()
        self.EditorScreen = MDEditor(language)
        self.EditorScreen.markdownEditor.on_save = self.save
        self.FilesScreen = Files(language)
        self.profileCreator = ProfileCreator(language)
        self.ConfigScreen = Config(language)
        self.manager.add_widget(self.FilesScreen)
        self.manager.add_widget(self.EditorScreen)
        self.manager.add_widget(self.profileCreator)
        self.manager.add_widget(self.ConfigScreen)

        self.bar = ScreenBar()

        self.add_widget(self.manager)
        self.add_widget(self.bar)

        self.FilesScreen.FileView.FileRecycle.clickFile = self.clickFile

        self.bar.addButton("Files", lambda : self.setScreen("Files"))
        self.bar.addButton("Editor", lambda : self.setScreen("MDEditor"))
        self.bar.addButton("Configs", lambda : self.setScreen("Configs"))

        self.bar.buttons[0].on_release()

        with self.canvas.before:
            self.bg_color = Color(*hexColor("#282a36"))
            self.bg_rect = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[10]
            )

        self.bind(pos=self.update_bg, size=self.update_bg)

    def CreateNewProfile(self, callback):
        self.profileCreator.callback = callback
        self.setScreen("ProfileCreator")
        
    def update_bg(self, *args):
        self.bg_rect.size = self.size
        self.bg_rect.pos = self.pos

    def setScreen(self, name):
        self.manager.current = name
        if name == self.profileCreator.name:
            self.bar.opacity = 0
            self.bar.size_hint_y = None
            self.bar.height = 0

        else:
            self.bar.opacity = 1
            self.bar.size_hint_y = bar_size

    def clickFile(self, path):
        self.EditorScreen.markdownEditor.document.load(path)
        self.setScreen("MDEditor")

    def loadProfile(self, profile):
        if self.profile:
            self.profile.save("")

        self.FilesScreen.FileView.setRoot(profile.root)

        if profile.last_file:
            self.EditorScreen.markdownEditor.document.load(profile.last_file)

        self.profile = profile
        self.setScreen("Files")

    def save(self):
        print("ok")
        if self.profile:
            print("ok")
            if self.EditorScreen.markdownEditor.actualPath:
                self.profile.last_file = self.EditorScreen.markdownEditor.actualPath

            self.profile.save("")
            self.profile.save(get_last_state())