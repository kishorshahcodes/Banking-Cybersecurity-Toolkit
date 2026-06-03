from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher = Fernet(key)

message = input("Transaction Data: ")
encrypted = cipher.encrypt(message.encode())
print("Encrypted:", encrypted.decode())

decrypted = cipher.decrypt(encrypted)
print("Decrypted:", decrypted.decode())
