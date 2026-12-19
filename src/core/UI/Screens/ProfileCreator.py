from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.utils import get_color_from_hex as hexColor
from ..customWidgets.customButton import customButton as Button
from ..customWidgets.Dialogs import chooseDir, Warning, chooseFile
from kivy.uix.textinput import TextInput
from .LanguageSelector import LanguageSelector
from ...Utils.Paths import get_last_state
from ...Utils.i18n import Language
from ...Utils.DataClasses import Profile

class ProfileCreator(Screen):
    def __init__(self, language: Language, callback=None, **kw):
        super().__init__(**kw)
        layout = BoxLayout(orientation="vertical", size_hint_y=None, spacing=5)
        layout.padding = [20,200]
        self.name = "ProfileCreator"
        self.actual_language = language
        layout.bind(minimum_height=layout.setter("height"))
        self.callback = callback
        self.rootPath = ""
        self.language = language.path

        name_layout = BoxLayout(orientation="horizontal", size_hint_y=None, height=60)
        name_label = Label(text=language.get("ProfileName", "Configs", "Name"))
        self.name_input = TextInput(multiline=False)
        name_layout.add_widget(name_label)
        name_layout.add_widget(self.name_input)

        root_layout = BoxLayout(orientation="horizontal", size_hint_y=None, height=60)
        root_label = Label(text=language.get("ProfilePath", "Configs", "Root Path of the profile"))
        self.root_input = Button(normal=hexColor("#bd93f9"), down=hexColor("#855bc0"), text=language.get("select_path", default="select a path"))
        self.root_input.on_release = self.start_get_root
        root_layout.add_widget(root_label)
        root_layout.add_widget(self.root_input)

        language_layout = BoxLayout(orientation="horizontal", size_hint_y=None, height=60)
        language_label = Label(text=language.get("Language", default="language"))
        self.language_input = Button(normal=hexColor("#bd93f9"), down=hexColor("#855bc0"), text=language.name)
        self.language_input.on_release = self.start_get_language
        language_layout.add_widget(language_label)
        language_layout.add_widget(self.language_input)

        self.load = Button(normal=(0,0.7,0.3,1),text=language.get("select_profile", default="select a profile.json"),size_hint_y=None, height=60)
        self.load.on_release = lambda : self.on_load(self.language)

        self.ok = Button(normal=(0,0.7,0.3,1),text="OK",size_hint_y=None, height=60)
        self.ok.on_release = lambda : self.on_ok()

        layout.add_widget(name_layout)
        layout.add_widget(root_layout)
        layout.add_widget(language_layout)

        layout.add_widget(self.load)
        layout.add_widget(self.ok)

        self.add_widget(layout)

    def start_get_root(self, *args):
        chooseDir(self.select_root, self.actual_language)

    def start_get_language(self, *args):
        LanguageSelector(self.select_language)

    def select_root(self, path):
        self.rootPath = path
        self.root_input.text = path.split("/")[-1]

    def select_language(self, language):
        self.language = language
        self.language_input.text = language.split("/")[-1]
        print(language)
        Warning("alterações de linguagem só serão \n aplicadas de fato, \n após reiniciar o aplicativo.").open()

    def on_load(self, language):
        chooseFile(self.loadProfile, ["*profile.json"], self.actual_language)

    def loadProfile(self, path):
        profile = Profile.load(path)

        if self.callback:
            self.callback(profile)

    def on_ok(self):
        if not (self.name_input.text and self.rootPath and self.language):
            print("no")
            return
        
        profile = Profile(self.name_input.text, "", self.rootPath, self.language)
        if self.callback:
            self.callback(profile)