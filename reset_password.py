import hashlib, os, getpass
# import clipboard
import pyperclip

ITERATIONS = 600_000
password = getpass.getpass("Nouveau mot de passe : ")
salt = os.urandom(16)
key = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS)
print(f"{ITERATIONS}${salt.hex()}${key.hex()} ; Password : {password}")
pyperclip.copy(f"{ITERATIONS}${salt.hex()}${key.hex()}")