from weak_keygen import generate_key_from_pid
from Crypto.Cipher import PKCS1_OAEP
import base64

SECRET_PID = 1847  # <-- known only to us, the admin of the fictional server
PID_RANGE_MAX = 3000  # documented in the challenge: freshly restarted server

key = generate_key_from_pid(SECRET_PID, bits=1024)
public_key = key.publickey()

# Saving the public key (what the player will get)
with open("server_public_key.pem", "wb") as f:
    f.write(public_key.export_key())

# Encryption of the flag with this public key
flag = b"flag{debian_weak_rsa_cve_2008_0166_pid_" + str(SECRET_PID).encode() + b"}"
cipher = PKCS1_OAEP.new(public_key)
ciphertext = cipher.encrypt(flag)

with open("flag_encrypted.b64", "w") as f:
    f.write(base64.b64encode(ciphertext).decode())

print("Public key and encrypted flag generated.")
print(f"[DEBUG - do not give to players] Secret PID used : {SECRET_PID}")