from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager
from ui.components.menuscreen import MenuScreen
from ui.components.loginscreen import LoginScreen


import sys
from core.passwordmanager import PasswordManager

from core.utils.paths import data_path

#from kivy.clock import Clock


TEMP_PASSWORD = "mypswd"




class PasswordApp(MDApp):
        def __init__(self, **kwargs):
                super().__init__(**kwargs)
                self.sm = ScreenManager()

        def build(self):   
                return self.sm




def main():
        app = PasswordApp()
        def on_successful_password(password):
                pm = PasswordManager(data_path("passwords.db"), password)
                menu_screen = MenuScreen(pm, name="menu")
                pm.on_add_password.connect_to(menu_screen.add_password_widget)
                app.sm.add_widget(menu_screen)
                app.sm.current = "menu"


        login_screen = LoginScreen(name="login")
        login_screen.on_success.connect_to(on_successful_password)
        app.sm.add_widget(login_screen)
        app.sm.current = "login"

        
        
        app.run()




if __name__ == "__main__":
        main()
