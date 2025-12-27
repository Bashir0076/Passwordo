from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDTextButton, MDFlatButton
from kivymd.uix.textfield import MDTextField

from kivy.lang.builder import Builder

from ui.components.passwordwidget import PasswordWidget
from core.utils.paths import app_path

Builder.load_file( app_path("ui/menuscreen.kv") )


class MenuScreen(MDScreen):
    def __init__(self, password_manager, **kwargs):
        super().__init__(**kwargs)
        self.pm = password_manager
        for p in self.pm.get_all_passwords():
            self.add_password_widget(*p)

    def add_password_widget(self, id, service, username, password, modification_date=""):
        container = self.ids.passwords_container
        password_wid = PasswordWidget(id, service, username, password, self.pm)
        password_wid.on_delete.connect_to(self.confirm_delete)
        password_wid.on_edit.connect_to(self.cofirm_edit)
        container.add_widget(password_wid)

    def confirm_delete(self, password_widget:PasswordWidget, dialog: MDDialog):
        self.pm.delete_password(password_widget.pswd_id)
        self.ids.passwords_container.remove_widget(password_widget)
        dialog.dismiss()
    
    def cofirm_edit(self, password_widget:PasswordWidget):
        print("edit password")

    def open_add_popup(self):

        name_input = MDTextField(hint_text="Password Name", multiline=False)
        uname_input = MDTextField(hint_text="Username", multiline=False)
        pswd_input = MDTextField(hint_text="Password", multiline=False)

        content = MDBoxLayout(
            orientation="vertical",
            spacing=12,
            padding=12,
            size_hint_y=None,
        )
        content.bind(minimum_height=content.setter("height"))

        content.add_widget(name_input)
        content.add_widget(uname_input)
        content.add_widget(pswd_input)

        def save(*_):
            n = name_input.text.strip()
            u = uname_input.text.strip()
            p = pswd_input.text.strip()
            if n and p and u:
                self.pm.add_password(n, u, p)
                print(f"added password ( ({n}) {u}:{p})")
                dialog.dismiss()

        dialog = MDDialog(
            title="Add Password",
            type="custom",
            content_cls=content,
            buttons=[
                MDFlatButton(text="Cancel", on_release=lambda *_: dialog.dismiss()),
                MDFlatButton(text="Save", on_release=save),
            ],
        )

        dialog.open()

    def open_settings(self):
        dialog = MDDialog(
            title="Settings",
            text="Settings window (empty for now).",
            buttons=[MDTextButton(text="Close", on_release=lambda x: dialog.dismiss())]
        )
        dialog.open()