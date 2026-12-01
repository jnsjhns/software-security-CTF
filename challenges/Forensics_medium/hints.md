# Hints – Midnight Exfiltration

Use these hints only if you are stuck.

---

## Hint 1 – Suspicious Traffic

Start by examining the protocols used in the capture. Not everything is normal.

## Hint 2 – DNS Queries

Look carefully at the DNS query names. Some of them look unusual.

## Hint 3 – Data Reconstruction

The suspicious DNS queries contain numbered pieces. Order matters — sort them, remove duplicates, and combine them. Consider writing a Python script to automate the extraction.

## Hint 4 – Encoding

The combined data uses a specific encoding format. By examining its characters, you'll notice that it contains only uppercase letters and digits from 2 to 7. Identify the encoding scheme and decode the data.

## Hint 5 – The Password

DNS is not the only suspicious protocol. Look at the other traffic and inspect the headers carefully.

## Hint 6 – Final Step

You have a file and a password. Now extract and read the contents.
