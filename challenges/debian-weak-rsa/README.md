# The Forgotten Debian Server

**Category:** Cryptography
**Difficulty:** Medium
**CVE:** CVE-2008-0166 (Debian OpenSSL weak PRNG)

## Scenario

A small company still runs an old file server whose SSH key hasn't been touched
since it was first provisioned back in 2007 — right when Debian's OpenSSL
package shipped with a critical flaw: a patch meant to silence a static
analysis warning had accidentally removed the real entropy sources feeding
the random number generator. On affected systems, a key's randomness
collapsed down to the generating process's PID, taken from a very small
range.

You've intercepted the server's RSA public key (`server_public_key.pem`) and
an encrypted flag (`flag_encrypted.b64`). The server was known to have just
rebooted when the key was generated (PID below 3000).

## Files

- `server_public_key.pem` — the server's RSA public key
- `flag_encrypted.b64` — the flag, encrypted with that public key (RSA-OAEP)

## Goal

Recover the private key and decrypt the flag.

## Deployment / setup (organizer only)

```bash
pip install pycryptodome
python setup_challenge.py
```

This regenerates `server_public_key.pem` and `flag_encrypted.b64`.

## Flag format

`flag{...}`