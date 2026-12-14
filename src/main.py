from kivy.utils import platform
import os
import sys
import matplotlib
matplotlib.use("Agg")

if platform == "android":
    from jnius import autoclass

    Environment = autoclass(
        "android.os.Environment"
    )

    Intent = autoclass("android.content.Intent")
    Settings = autoclass("android.provider.Settings")
    Uri = autoclass("android.net.Uri")

    PythonActivity = autoclass(
        "org.kivy.android.PythonActivity"
    )

    activity = PythonActivity.mActivity

    # Verifica acesso a todos os arquivos
    if not Environment.isExternalStorageManager():
        intent = Intent(
            Settings.ACTION_MANAGE_APP_ALL_FILES_ACCESS_PERMISSION
        )

        intent.setData(
            Uri.parse(
                "package:" + activity.getPackageName()
            )
        )

        activity.startActivity(intent)

    # Pasta externa dos módulos
    DEV_PATH = "/storage/emulated/0/JojoNotes/dev"

    if Environment.isExternalStorageManager():
        if os.path.isdir(DEV_PATH):
            sys.path.insert(0, DEV_PATH)

            import importlib
            importlib.invalidate_caches()

    from kivy.core.window import Window
    Window.softinput_mode = 'below_target'

else:
    from kivy.core.window import Window
    Window.size = (384,726)

from kivy.app import App

from core.UI.Screens.MainLayout import MainLayout
from core.Utils.i18n import Language
from core.Utils.Paths import get_executable_path, get_last_state
from core.Utils.DataClasses import Profile

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm




class MyApp(App):
    def build(self):
        EXECUTABLE_PATH = "src/" if get_executable_path() == "." else get_executable_path()
        LAST_STATE = get_last_state()
        print(EXECUTABLE_PATH, LAST_STATE)

        # para acessar data interna do apk: App.get_running_app().directory
        font_path = os.path.join(App.get_running_app().directory, "assets/fonts/DejaVuSansMono.ttf")

        fm.fontManager.addfont(font_path)

        font_name = fm.FontProperties(fname=font_path).get_name()

        plt.rcParams["font.family"] = font_name

        if os.path.exists(LAST_STATE):
            profile = Profile.load(LAST_STATE)
            self.language = Language(profile.language)

        else:
            profile = None
            self.language = Language(os.path.join(EXECUTABLE_PATH, "languages/en-us.json"))

        self.main = MainLayout(self.language)

        if not profile:
            self.main.CreateNewProfile(self.main.loadProfile)

        else:
            self.main.loadProfile(profile)

        return self.main

    def on_stop(self):
        if self.main.profile:
            self.main.save()

        return super().on_stop()

    def set_screen(self, name):
        self.screenmanager.current = name

if __name__ == '__main__':
    MyApp().run()