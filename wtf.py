import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

key = AESGCM.generate_key(bit_length=256)   # 32 bytes, keep this secret
aes = AESGCM(key)

nonce = os.urandom(12)
payload = nonce + aes.encrypt(nonce, b"hello chromacode", None)
print(len(payload))   # 44 bytes, vs Fernet's 89