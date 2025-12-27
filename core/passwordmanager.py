from core.dbmanager import DBManager
from core.signal import Signal
from core.cryptomanager import CryptoManager


class PasswordManager:
    """Manages adding/saving/deleting/encrypting passwords.\n
        relies on `DBManager` which relies on `CryptoManager` which relies on `cryptography` module.
    """

    def __init__(self, save_path, password):
        self.db_manager = DBManager(save_path)
        self.crypto_manager = CryptoManager(password)

        #Signals
        self.on_add_password = Signal()
        self.on_delete_password = Signal()


    def add_password(self, service: str, username: str, password:str):
        """Adds the password to the disk by saving after appending to the list."""        
        #Adding to list
        pswd_id = self.db_manager.add_password(service, username, self.crypto_manager.encrypt(password))
        
        #emitting signal
        self.on_add_password.emit(pswd_id, service, username, password)


    def get_all_passwords(self):
        pswds_encrypted = self.db_manager.get_all_passwords()
        pswds_decrypted = []

        for pe in pswds_encrypted:
            pd = list(pe)
            pd[3] = self.crypto_manager.decrypt(pd[3])
            pd = tuple(pd)
            pswds_decrypted.append(pd)

        return pswds_decrypted


    def delete_password(self, password_id):
        """ Deletes the first occurence of a password with that name 
        NOTE: This function deletes the password from disk permenantly."""

        id, service, username, encrypted_pswd, last_modification_date = self.db_manager.get_password_by_id(password_id)

        #emitting signal
        self.on_delete_password.emit(id, service, username, self.crypto_manager.decrypt(encrypted_pswd))

        #Removing from list
        self.db_manager.delete_password(password_id)
        


    def edit_password(self, password_id, new_password: str):
        self.db_manager.update_password(password_id, self.crypto_manager.encrypt(new_password))
