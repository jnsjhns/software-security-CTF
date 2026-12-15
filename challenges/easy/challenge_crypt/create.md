# Nova Robotics – Challenge Creation Guide

## 1. Requirements

Before creating the challenge, make sure Python 3 is installed.

You need the following file:

- `gen.py` – Python script that generates the encrypted note.

## 2. Prepare the Project

Create a folder for the challenge:

```text
Nova-Robotics/
├── gen.py
```

Open a terminal inside this folder.

## 3. Generate the Encrypted File

Run the following command:

```bash
python gen.py
```

The script automatically:

1. Creates the original secret message.
2. Encrypts the message using XOR with the key `0x5A`.
3. Converts the encrypted bytes into hexadecimal.
4. Encodes the hexadecimal data using Base64.
5. Saves the final result in `note.enc`.

## 4. Verify the Generated File

After running the script, check that `note.enc` has been created.

The folder should now contain:

```text
Nova-Robotics/
├── gen.py
└── note.enc
```

Open `note.enc` to verify that its content is encoded and not directly readable.

## 5. Test the Challenge

Before distributing the challenge:

1. Copy `note.enc` into a separate participant folder.
2. Follow the steps described in `solution.md`.
3. Decode the Base64 content.
4. Decode the hexadecimal content.
5. Use XOR Brute Force with a one-byte key.
6. Verify that the recovered message contains the expected flag.

The correct XOR key should be:

```text
0x5A
```

## 6. Prepare the Final Challenge

Once everything works correctly, distribute only:

```text
participant/
├── note.enc
└── README.md
└── create.md
```

Keep the following files private:

- `gen.py`
- `solution.md`


**Important:** Never distribute `gen.py` or `solution.md` to participants, as they contain information that could reveal the solution.

