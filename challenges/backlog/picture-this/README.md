# Picture This

**Category:** Forensics   
**Difficulty:** Easy - Medium
**Flag format:** `CTF{...}` or `FLAG{...}`

## Scenario

An employee sent the image `pict1.png` as a file attachment. The picture
appears harmless at first glance, but security analysts suspect that hidden
data may be attached to the image.

## Provided file

`pict1.png`

## Your mission

Analyze the structure of the provided PNG file. A hidden ZIP archive contains
another ZIP archive, and the inner archive is password protected. Use the
supplied wordlist to crack the password and recover the flag from the archive.

## Requirements

- A Linux terminal
- Basic knowledge of file formats and archive handling


## Objective

Extract the contents and recover the hidden flag. Submit the flag exactly as it
appears inside the protected archive.

## Skills tested

- Identifying appended data in a PNG file
- Inspecting nested archives
- Detecting password-protected ZIP entries
- Using a wordlist for password cracking

## Hints

The three progressive hints are in [`hints.md`](hints.md).

## Solution

The full walkthrough is in [`solution.md`](solution.md).
