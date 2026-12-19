from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.utils import get_color_from_hex as hexColor
from ..customWidgets.customButton import customButton as Button
from .LanguageSelector import LanguageSelector
from ..customWidgets.Dialogs import chooseDir, chooseFile
from ..customWidgets.SyncDialog import SyncOptions
from ...Utils.DataClasses import Profile
class Config(Screen):
    def __init__(self, language, **kw):
        super().__init__(**kw)
        self.name = "Configs"
        self.actual_language = language
        self.rootPath = ""
        self.language = language.path

        self.layout = BoxLayout(
                    orientation="vertical"
                )
        
        self.scrollView = ScrollView(
            do_scroll_x=False,
            do_scroll_y=True
        )
        self.container = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=5
        )

        self.container.bind(minimum_height=self.container.setter("height"))
        self.scrollView.add_widget(self.container)


        self.add_widget(self.layout)
        self.layout.add_widget(self.scrollView)

        name_layout = BoxLayout(orientation="horizontal", size_hint_y=None, height=60)
        name_label = Label(text=language.get("ProfileName", "Configs", "Name"))
        self.name_input = TextInput(multiline=False)
        name_layout.add_widget(name_label)
        name_layout.add_widget(self.name_input)

        self.changeProfile = BoxLayout(orientation="horizontal", size_hint_y=None, height=60)
        self.changeProfileInput = Button(normal=hexColor("#bd93f9"), down=hexColor("#855bc0"),
                                           text=language.get("ChangeProfile", "Configs", "change profile"))
        self.changeProfileInput.on_release = self.start_change_profile
        self.changeProfile.add_widget(self.changeProfileInput)

        self.NewProfile = BoxLayout(orientation="horizontal", size_hint_y=None, height=60)
        self.NewProfileInput = Button(normal=hexColor("#bd93f9"), down=hexColor("#855bc0"),
                                            text=language.get("NewProfile", "Configs", "new profile"))
        self.NewProfileInput.on_release = self.start_new_profile
        self.NewProfile.add_widget(self.NewProfileInput)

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

        sync_layout = BoxLayout(orientation="horizontal", size_hint_y=None, height=60)
        self.sync_input = Button(normal=hexColor("#bd93f9"), down=hexColor("#855bc0"), text=language.get("sync", default="Sync Files"))
        self.sync_input.on_release = self.start_sync
        sync_layout.add_widget(self.sync_input)

        self.container.add_widget(name_layout)
        self.container.add_widget(self.changeProfile)
        self.container.add_widget(self.NewProfile)
        self.container.add_widget(root_layout)
        self.container.add_widget(language_layout)
        self.container.add_widget(sync_layout)
        

        self.save = Button(text=language.get("save", default="save"), normal=(0,0.7,0.3,1), size_hint_y=0.1)
        self.save.on_release = self.on_save
        self.layout.add_widget(self.save)

    def on_enter(self, *args):
         self.name_input.text = self.parent.parent.profile.name
         self.rootPath = self.parent.parent.profile.root
         self.root_input.text = self.rootPath.split("/")[-1]
         return super().on_enter(*args)

    def on_save(self, *args):
        if not (self.name_input.text and self.rootPath and self.language):
                    print("no")
                    return
                
        profile = Profile(self.name_input.text, "", self.rootPath, self.language)
        self.parent.parent.loadProfile(profile)

    def start_sync(self, *args):
         SyncOptions(self.actual_language, self.parent.parent.profile).open()

    def start_get_root(self, *args):
        f = chooseDir(self.select_root, self.actual_language)
        f.FileChooser.path = self.parent.parent.profile.root

    def start_get_language(self, *args):
        LanguageSelector(self.select_language)

    def select_language(self, language):
        self.language = language
        self.language_input.text = language.split("/")[-1]

    def start_change_profile(self):
         chooseFile(self.setProfile, ["*profile.json"], self.actual_language)

    def setProfile(self, file):
         profile = Profile.load(file)
         self.parent.parent.loadProfile(profile)

    def select_root(self, path):
        self.rootPath = path
        self.root_input.text = path.split("/")[-1]

    def start_new_profile(self):
         self.parent.parent.CreateNewProfile(self.parent.parent.loadProfile)