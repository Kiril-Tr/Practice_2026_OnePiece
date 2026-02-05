import hashlib
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

print(hashlib.sha256(b"Gomu Gomu no Mi").hexdigest())

key = Fernet.generate_key()
f = Fernet(key)
token = f.encrypt(b"Laugh Tale Coordinates")
print(token)
print(f.decrypt(token).decode())

priv = rsa.generate_private_key(public_exponent=65537, key_size=2048)
sig = priv.sign(
    b"I will be Pirate King",
    padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
    hashes.SHA256()
)
print(sig.hex())