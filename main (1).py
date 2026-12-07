from cryptography.fernet import Fernet

key = Fernet.generate_key()

cipher = Fernet(key)

message = b"Siber Guvenlik Laboratuvari"

encrypted = cipher.encrypt(message)

decrypted = cipher.decrypt(encrypted)

print("Anahtar:", key)
print("Sifreli:", encrypted)
print("Cozulmus:", decrypted)

