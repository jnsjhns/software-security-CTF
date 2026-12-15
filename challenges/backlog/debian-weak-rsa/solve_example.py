from weak_keygen import generate_key_from_pid
from Crypto.Cipher import PKCS1_OAEP
from Crypto.PublicKey import RSA
import base64

# Load the server's public key
with open("server_public_key.pem", "rb") as f:
    target_public_key = RSA.import_key(f.read())

target_n = target_public_key.n

PID_RANGE_MAX = 3000  # indicated in the challenge

found_pid = None
for pid in range(1, PID_RANGE_MAX + 1):
    candidate_key = generate_key_from_pid(pid, bits=1024)
    if candidate_key.n == target_n:
        found_pid = pid
        break

if found_pid is None:
    print("Key not found in the tested range.")
else:
    print(f"PID found : {found_pid}")
    private_key = generate_key_from_pid(found_pid, bits=1024)

    with open("flag_encrypted.b64", "r") as f:
        ciphertext = base64.b64decode(f.read())

    cipher = PKCS1_OAEP.new(private_key)
    flag = cipher.decrypt(ciphertext)
    print("Flag:", flag.decode())