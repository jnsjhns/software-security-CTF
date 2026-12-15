
import base64

# 1. Message contenant le flag
message = """Nova Robotics - Wiki password reminder.
The internal wiki password is stored safely.
Flag: ISEP{congrats_you_found_me}"""

# 2. Convertir le message en bytes
data = message.encode("utf-8")

# 3. Appliquer XOR avec la clé 0x5A
key = 0x5A
encrypted = bytes(byte ^ key for byte in data)

# 4. Convertir le résultat en hexadecimal
hex_data = encrypted.hex()

# 5. Encoder le texte hexadecimal en Base64
result = base64.b64encode(hex_data.encode("ascii")).decode("ascii")

# 6. Enregistrer le résultat dans note.enc
with open("note.enc", "w", encoding="ascii") as file:
    file.write(result)

print("Challenge generated successfully!")
print("File created: note.enc")
