from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView
from kivy.uix.boxlayout import BoxLayout
from kivy.utils import get_color_from_hex as hexColor
from ..customWidgets.customButton import customButton as Button
from ...Utils.Paths import get_languages, get_executable_path
import os

class LanguageSelector(Popup):
    def __init__(self, callback, **kw):
        super().__init__(**kw)
        layout = BoxLayout(orientation="vertical")
        root = get_executable_path()
        path = get_languages(root)
        languages = [language for language in os.listdir(path) if language.endswith(".json")]
        self.select = None
        self.btn = None
        scroll = ScrollView(size_hint_y=0.9)
        
        LanguagesView = BoxLayout(
            orientation="vertical",
            size_hint_y=None
        )

        LanguagesView.bind(minimum_height=LanguagesView.setter("height"))

        for i, language in enumerate(languages):
            btn = Button(
                text=language
            )

            
            btn.on_release = lambda btn_= btn, language_=os.path.join(path, language), *args: self.select_(btn=btn_, language=language_)
            LanguagesView.add_widget(btn)
            print(i)
            if i == 0:
                btn.on_release()

        scroll.add_widget(LanguagesView)
        layout.add_widget(scroll)
        self.add_widget(layout)
        self.ok = Button(normal=(0,0.7,0.3,1),text="OK",size_hint_y=0.1)
        self.ok.on_release = lambda : self.on_select(callback)
        layout.add_widget(self.ok)

        self.open()

    def on_select(self, callback):
        callback(self.select)
        self.dismiss()

    def select_(self, language, btn=None):
        
        
        if self.btn:
            self.btn.normal = hexColor("#282a36")
            self.btn.bg_color.rgba = self.btn.normal

        if btn:
            btn.normal = (0,0.7,0.3,1)
            btn.bg_color.rgba = btn.normal
            self.btn = btn

        self.select = language