# Midnight Exfiltration

## Challenge Information

- **Category:** Forensics
- **Difficulty:** Medium
- **Flag Format:** `ISEP{...}`
- **Files Provided:** `capture.pcap`

## Scenario

A security team has detected unusual network activity coming from a workstation.

The network capture contains thousands of packets. Hidden among ordinary requests, some communications carry data that should never have left the machine.

Your task is to investigate the traffic and recover the hidden information.

## Your Mission

1. Identify the suspicious protocol used to exfiltrate data.
2. Extract and reconstruct the hidden file from the traffic.
3. Find the information needed to access the file.
4. Read the flag.

## Rules

- The only file provided is `capture.pcap`.
- You may use Wireshark, tshark, Python, or any forensic tool.
- The flag follows the format `ISEP{...}`.

Good luck!
