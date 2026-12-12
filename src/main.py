from kivy.utils import platform
import os
import sys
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
    Window.softinput_mode = "below_target"


from kivy.app import App
from kivy.clock import Clock
from core.UI.Screens.MainLayout import MainLayout
from core.UI.Screens.ProfileCreator import ProfileCreator
from core.Utils.i18n import Language
from core.Utils.Paths import get_executable_path, get_last_state
from core.Utils.DataClasses import Profile
class MyApp(App):
    def build(self):
        EXECUTABLE_PATH = "src/" if get_executable_path() == "." else get_executable_path()
        LAST_STATE = get_last_state()
        print(EXECUTABLE_PATH, LAST_STATE)

        if os.path.exists(LAST_STATE):
            profile = Profile.load(LAST_STATE)
            self.language = Language(profile.language)

        else:
            profile = None
            self.language = Language(os.path.join(EXECUTABLE_PATH, "languages/en-us.json"))

        self.main = MainLayout(self.language)

        if not profile:
            pc = ProfileCreator(self.language, self.main.loadProfile)
            self.main.manager.add_widget(pc)
            self.main.setScreen("ProfileCreator")

        else:
            self.main.loadProfile(profile)

        return self.main

    def on_stop(self):
        if self.main.profile:
            last_file = self.main.EditorScreen.markdownEditor.actualPath
            if last_file:
                self.main.profile.last_file = last_file
                
            self.main.profile.save(get_last_state())
            self.main.profile.save("")

        return super().on_stop()

    def set_screen(self, name):
        self.screenmanager.current = name

if __name__ == '__main__':
    MyApp().run()