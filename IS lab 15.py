from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

key = AESGCM.generate_key(bit_length=128)
aes = AESGCM(key)

nonce = os.urandom(12)
message = b"Hello World"

ciphertext = aes.encrypt(nonce, message, None)
print("Encrypted:", ciphertext.hex())

decrypted = aes.decrypt(nonce, ciphertext, None)
print("Decrypted:", decrypted.decode())
