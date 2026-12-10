# Hints — The Forgotten Debian Server

1. Normally, RSA key generation draws on a huge amount of entropy. Research
   CVE-2008-0166: what happened to Debian/Ubuntu's OpenSSL between 2006 and
   2008, and what single value ended up determining the whole key?

2. If the only real source of randomness is a small integer (like a process
   ID), then the full space of possible keys for a given key size is tiny —
   small enough to regenerate every single one of them offline.

3. Try regenerating RSA keys for every PID in the range the challenge gives
   you, and compare each one's modulus `n` to the modulus in
   `server_public_key.pem`. Once they match, you have the private key.