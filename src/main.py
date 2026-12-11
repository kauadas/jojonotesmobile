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



from kivy.app import App
from core.UI.Screens.MainLayout import MainLayout


from kivy.core.window import Window

class MyApp(App):
    def build(self):
        layout = MainLayout()
        return layout

    def set_screen(self, name):
        print("ok")
        self.screenmanager.current = name


if __name__ == '__main__':
    MyApp().run()