from cryptography.fernet import Fernet
import base64
import os
import sys
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.exceptions import InvalidKey

from core.utils.paths import data_path






class CryptoManager:
        """Manages Encryption/Decryption using a givin key.\n
        if `password` is not correct, it raises an Assertion Error."""
        def __init__(self, password: str):
                self._SALT_PATH = data_path("salt.bin")
                print(self._SALT_PATH)
                self._VERIFICATION_KEY_PATH = data_path("verification-key.bin")

                self._salt = self._get_salt(create_if_not_exist=True)


                assert self.verify_password(password), f"Password '{password}' is not correct!"

                self.frnt = Fernet( base64.urlsafe_b64encode(self._get_derived_encryption_key(password)) )


        def _get_salt(self, create_if_not_exist: bool = False):
                if create_if_not_exist and not os.path.isfile(self._SALT_PATH):
                        salt_file = open(self._SALT_PATH, "xb")
                        salt_file.write(os.urandom(32))
                        salt_file.close()
                with open(self._SALT_PATH, "rb") as salt_file:
                        return salt_file.read()


        def _get_derived_verification_key(self, password:str):
                verification_kdf = PBKDF2HMAC(hashes.SHA256(), 32, b"verification:" + self._salt, 400000)
                return verification_kdf.derive(password.encode())
        

        def _get_derived_encryption_key(self, password:str):
                kdf = PBKDF2HMAC(hashes.SHA256(), 32, b"encryption:" + self._salt, 400000)
                return kdf.derive(password.encode())

        def verify_password(self, password: str):
                #set a new password if the verification key doesn't exist
                if not os.path.isfile(self._VERIFICATION_KEY_PATH):
                        print("Verification key doesn't exist, setting a new one...")
                        new_password = input("Set a new master-password: ")
                        with open(self._VERIFICATION_KEY_PATH, "wb") as empty_ver_key_file:
                                empty_ver_key_file.write(self._get_derived_verification_key(new_password))
                
                #get stored verification key
                with open(self._VERIFICATION_KEY_PATH, "rb") as ver_key_file:
                        stored_ver_key = ver_key_file.read()
                
                #verify the expected verification key and the one we get from `password`
                try:
                        verification_kdf = PBKDF2HMAC(hashes.SHA256(), 32, b"verification:" + self._salt, 400000)
                        verification_kdf.verify(password.encode(), stored_ver_key)
                        return True
                except InvalidKey:
                        return False
                

        def _deprecated_set_password(self, old_password:str, new_password: str):
                """DEPRECATED: this will BREAK any previus encrypted files"""
                assert self.verify_password(old_password), "Old password is incorrect!"

                with open(self._VERIFICATION_KEY_PATH, "wb") as ver_key_file:
                        ver_key_file.write( self._get_derived_verification_key(new_password) )


        def encrypt(self, text: str) -> bytes:
                """encrypts a given text (string) and returns the encrypted bytes."""
                return self.frnt.encrypt(text.encode())

        def decrypt(self, token: bytes) -> str:
                """takes a token (encrypted bytes of a string) and returns the original string using a key."""
                return self.frnt.decrypt(token).decode()
