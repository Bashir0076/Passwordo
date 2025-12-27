from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDIconButton
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton, MDRaisedButton
from kivymd.uix.menu import MDDropdownMenu
from kivymd.toast import toast

from kivy.core.clipboard import Clipboard
from kivymd.uix.textfield import MDTextField
from core.signal import Signal
from ui.components.copylabel import CopyableLabel

from core.passwordmanager import PasswordManager

#TODO: Refactor this piece of shit

class PasswordWidget(MDBoxLayout):
        def __init__(self, password_id, service:str, username:str, password:str, password_manager:PasswordManager, *args, **kwargs):
                super().__init__(*args, **kwargs)
                self.size_hint_y=None
                self.height=60
                self.spacing=5

                self.pm = password_manager

                self.pswd_id = password_id
                self.service = service
                self.username = username
                self.password = password

                self.on_delete : Signal = Signal()
                self.on_edit : Signal = Signal()
                

                lbl_service = MDLabel(text=self.service, size_hint_x=0.25)
                lbl_username = CopyableLabel(text=self.username, size_hint_x=0.25)

                # Password field initially hidden
                lbl_password = CopyableLabel(text="*" * len(self.password), size_hint_x=0.2, text_to_copy=self.password)


                # Button to toggle password visibility
                def toggle_password_visibility(menu:MDDropdownMenu=None):
                        if menu: menu.dismiss()
                        if lbl_password.text.startswith("*"):
                                lbl_password.text = self.password
                        else:
                                lbl_password.text = "*" * len(self.password)

                # Button to copy password
                def copy_password(instance):
                        Clipboard.copy(password)
                        toast("password was copied to clipboard", duration=1.0)
                btn_copy = MDIconButton(icon="content-copy", on_release=copy_password)

                # Button to delete password
                def delete_password(menu:MDDropdownMenu=None):
                        if menu: menu.dismiss()
                        dialog = MDDialog(
                                title="Delete Password",
                                text=f"Are you sure you want to delete '{self.service}'?",
                                md_bg_color=(0.8, 0.4, 0.4, 1),
                                buttons=[
                                        MDFlatButton(
                                                text="Cancel",
                                                on_release=lambda x: dialog.dismiss()
                                        ),
                                        MDRaisedButton(
                                                text="Delete",
                                                md_bg_color=(1,0,0,1),
                                                text_color=(1,1,1,1),
                                                on_release=lambda x: self.on_delete.emit(self, dialog)
                                        ),                                ]
                        )
                        dialog.open()

                # Button to edit password
                def edit_password(new_name, new_username, new_password, dialog):
                        self.pm.edit_password(self.pswd_id, new_password)
                        dialog.dismiss()
                        lbl_service.text = new_name
                        lbl_username.text = new_username
                        
                        lbl_password.text = new_password
                        self.password = new_password
                        toggle_password_visibility()
                
                def open_edit_menu(menu:MDDropdownMenu):
                        content = MDBoxLayout()


                        name_input = MDTextField(hint_text="New Password Name", multiline=False, text = lbl_service.text)
                        uname_input = MDTextField(hint_text="New Username", multiline=False, text = lbl_username.text)
                        pswd_input = MDTextField(hint_text="New Password", multiline=False, text = self.password)

                        content = MDBoxLayout(
                        orientation="vertical",
                        spacing=12,
                        padding=12,
                        size_hint_y=None,
                        )
                        content.bind(minimum_height=content.setter("height"))

                        #content.add_widget(name_input)
                        #content.add_widget(uname_input)
                        content.add_widget(pswd_input)

                        dialog = MDDialog(
                                title=f"Editing Password '{self.service}'",
                                type="custom",
                                content_cls=content,
                                buttons=[
                                        MDFlatButton(
                                                text="Cancel",
                                                on_release=lambda x: dialog.dismiss()
                                        ),
                                        MDRaisedButton(
                                                text="Confirm Edit",
                                                on_release=lambda x: edit_password(
                                                        name_input.text, uname_input.text,pswd_input.text, dialog
                                                        ),
                                        )
                                ]
                        )
                        dialog.open()

                # Button for more buttons
                def open_more_menu(instance):
                        menu = None
                        menu_items = [
                                {
                                        "text": "Show",
                                        "text_color": (0,0,0,1),
                                        "height": 48,
                                        "on_release": lambda : toggle_password_visibility(menu),
                                },
                                {
                                        "text": "Edit",
                                        "text_color": (0,0,0.2,1),
                                        "height": 48,
                                        "on_release": lambda: open_edit_menu(menu),
                                },
                                {
                                        "text": "Delete",
                                        "text_color": (0.5,0,0,1),
                                        "height": 48,
                                        "on_release": lambda: delete_password(menu),
                                }
                        ]
                        menu = MDDropdownMenu(caller=instance, items=menu_items)
                        menu.open()
                btn_more = MDIconButton(icon="more", on_release=lambda x: open_more_menu(self))


                # Putting it all togeter
                self.add_widget(lbl_service)
                self.add_widget(lbl_username)
                self.add_widget(lbl_password)
                #self.add_widget(btn_show)
                self.add_widget(btn_copy)
                #self.add_widget(btn_delete)
                self.add_widget(btn_more)
