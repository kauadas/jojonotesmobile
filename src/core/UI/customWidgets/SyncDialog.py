# from PySide6.QtWidgets import (QDialog, QLabel, QVBoxLayout,
#                                 QHBoxLayout, QFileDialog, QLineEdit, QPushButton)
# from PySide6.QtCore import Qt

from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from .customButton import customButton as Button
from .Dialogs import Warning
from kivy.uix.textinput import TextInput
from kivy.utils import get_color_from_hex as hexColor

from ...Utils.sync import Sync, getIP, genPort
from ...Utils.DataClasses import Profile
from ...Utils.FileSystem import list_files

sync = Sync()


class SenderDialog(Popup):
    def __init__(self, language, profile: Profile) -> None:
        super().__init__()
        self.profile = profile
        self.language = language

        self.background_color = hexColor("#21222c")
        self.background = ""
        self.separator_color = hexColor("#21222c")
        self.size_hint = (0.9, 0.9)
        self.vlayout = BoxLayout(orientation="vertical")
        self.add_widget(self.vlayout)
        title = Label(text=language.get("senderDialog", default="sender: set the ip and port in the receiver."))

        ip = Label(text="IP: "+getIP())

        self.port = genPort()
        port = Label(text="Port: " + str(self.port))

        self.vlayout.add_widget(title)
        self.vlayout.add_widget(ip)
        self.vlayout.add_widget(port)

        send = Button(text=language.get("send",default="send"))
        send.on_release = self.send
        self.vlayout.add_widget(send)

    def send(self):
        try:
            rootPath = self.profile.root
            files = list_files(rootPath)
            filtered_files = []
            for file in files:
                 if not file.endswith("profile.json"):
                      filtered_files.append(file)

            sync.connect(port=self.port)
            sync.send(self.profile.name, files, rootPath)

        except Exception as e:
            Warning(str(e)).open()

        self.dismiss()


class ReceiveDialog(Popup):
    def __init__(self, language, profile: Profile) -> None:
        super().__init__()
        self.profile = profile
        self.language = language
        self.background_color = hexColor("#21222c")
        self.background = ""
        self.separator_color = hexColor("#21222c")
        self.size_hint = (0.9, 0.9)
        self.vlayout = BoxLayout(orientation="vertical")
        self.add_widget(self.vlayout)
        title = Label(text=language.get("ReceiveDialog", default="Receiver: set the sender ip and port above."))

        self.ip = TextInput(text=getIP(), multiline=False)
        self.port = TextInput(text="8000", multiline=False)
        self.vlayout.add_widget(title)
        self.vlayout.add_widget(self.ip)
        self.vlayout.add_widget(self.port)

        receive = Button(text=language.get("receive",default="receive"))
        receive.on_release = self.receive
        self.vlayout.add_widget(receive)
        

    def receive(self):
        try:
            rootPath = self.profile.root
            ip = self.ip.text
            port = int(self.port.text)
            sync.connect(ip, port)
            sync.recv(self.profile.name, rootPath)
            
        except Exception as e:
                    Warning(str(e)).open()

        self.dismiss()


class SyncOptions(Popup):
    def __init__(self,language, profile: Profile) -> None:
        super().__init__()
        self.profile = profile
        self.language = language
        self.background_color = hexColor("#21222c")
        self.background = ""
        self.separator_color = hexColor("#21222c")
        self.size_hint = (0.9, 0.9)
        self.vlayout = BoxLayout(orientation="vertical", spacing=10)
        self.add_widget(self.vlayout)
        sender = Button(text=language.get("sendFiles", default="send files"))
        sender.on_release = self.setSender
        receiver = Button(text=language.get("recvFiles", default="receive files"))
        receiver.on_release = self.setReceiver

        self.vlayout.add_widget(sender)
        self.vlayout.add_widget(receiver)

    def setSender(self, *args):
        SenderDialog(self.language, self.profile).open()
        self.dismiss()

    def setReceiver(self, *args):
        ReceiveDialog(self.language, self.profile).open()
        self.dismiss()