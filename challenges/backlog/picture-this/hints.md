# Picture This — Hints

**Category:** Forensics / Steganography
**Difficulty:** Easy

### Hint 1 — Start with the File Structure
*Small hint*

Do not stop at the picture itself. Check whether the PNG contains data outside
the visible image or appendages after the normal PNG end marker.

### Hint 2 — Look for a Nested Archive
*Medium hint*

A PNG can be followed by or contain another file format. ZIP files begin with
the signature `PK`. Inspect the file for that signature and extract the archive
hidden behind the image.

### Hint 3 — Crack the Inner Archive
*Strong hint*

The extracted archive contains a wordlist and a second, password-protected ZIP
archive. Try each entry from the wordlist as the password for the ZIP until it
opens.

Tools such as `7z`, `unzip`, `zip2john` with `john`, or `hashcat` can help.
