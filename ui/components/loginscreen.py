from kivy.lang import Builder
from kivy.metrics import dp
from kivy.uix.screenmanager import Screen, ScreenManager
from kivymd.app import MDApp
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton

from core.cryptomanager import CryptoManager
from core.signal import Signal

Builder.load_file("ui/components/loginscreen.kv")


class LoginScreen(Screen):
#    CORRECT_PASSWORD = "1234"  # Replace with real verification logic

        dialog = None

        def __init__(self, **kw):
                super().__init__(**kw)
                self.crypto_manager = None
                self.on_success = Signal()# args are: (Self, Password)


        def check_password(self):
                entered_password = self.ids.password_input.text

                try:
                        self.crypto_manager = CryptoManager(entered_password) # raises AssertionError if not correct
                        self.on_success.emit(entered_password)

                except AssertionError:
                        self.ids.password_input.error = True
                        self.ids.password_input.text = ""
                        self.show_error("Incorrect password")
                        print("PASSWORD INCORRECT")
                        return


        def show_error(self, message):
                if not self.dialog:
                        self.dialog = MDDialog(
                                title="Access denied",
                                text=message,
                                buttons=[
                                        MDFlatButton(
                                                text="OK",
                                                on_release=lambda x: self.dialog.dismiss()
                                        )
                                ],
                        )
                self.dialog.text = message
                self.dialog.open()

#class MainScreen(Screen):
#    pass
#
#
#class App(MDApp):
#    def build(self):
#        self.theme_cls.primary_palette = "Blue"
#
#        sm = ScreenManager()
#        sm.add_widget(PasswordScreen(name="login"))
#        sm.add_widget(MainScreen(name="main"))
#
#        return sm
#
#
#if __name__ == "__main__":
#    App().run()
#