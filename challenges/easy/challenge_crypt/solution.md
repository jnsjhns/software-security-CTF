# Nova Robotics – Solution

## Challenge Overview

The objective is to recover the hidden message from `note.enc`.

The data was transformed using three steps:

1. XOR encryption with a one-byte key.
2. Conversion to hexadecimal.
3. Base64 encoding.

The XOR key is `0x5A`.

## Step 1 – Decode Base64

Open CyberChef and paste the content of `note.enc` into the Input field.

Add the operation:

`From Base64`

The output is a hexadecimal string.

## Step 2 – Decode Hexadecimal

Add the following operation:

`From Hex`

The output is now the encrypted bytes, which are not readable yet.

## Step 3 – XOR Brute Force

The data was encrypted using a single-byte XOR key.

Since a byte can have 256 possible values, the key can be found by testing all possible values from `0x00` to `0xFF`.

In CyberChef, add:

`XOR Brute Force`

Configure the key length to 1 byte and examine the results for readable text.

The correct key is:

`0x5A`

The decrypted message contains the flag.

## Recovered Message

The correct key is `0x5A`.

The original message is:

Nova Robotics - Wiki password reminder.  
The internal wiki password is stored safely.  
Flag: ISEP{congrats_you_found_me}

## Flag

`ISEP{congrats_you_found_me}`



## Creator Notes

Files to distribute:

- `note.enc`
- `README.md`
- `hints.md`

Files to keep private:

- `gen.py`
- `solution.md`
- `create.md`

Always test the challenge from the original file before distributing it to participants.