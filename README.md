# Software Security

- **Course:** Software Security [II.3524 - Sécurité Logicielle]
- **Institution:** ISEP Paris

This repository is maintained by our study team for the Software Security
course. It contains six practical CTF-style challenges covering cryptography,
forensics, web security, network analysis, and Linux security.

## Challenges

| Difficulty | Challenge | Topic |
| --- | --- | --- |
| Easy | [Nova Robotics - Lost Wiki Password](challenges/easy/challenge_crypt/README.md) | Cryptography |
| Easy | [Hidden Evidence](challenges/easy/hiddenEvidence/README.md) | Forensics |
| Medium | [Apache Path Traversal](challenges/medium/apache-path-traversal/README.md) | Web security |
| Medium | [Suspicious File Transfer](challenges/medium/suspiciousFileTransfer/README.md) | Network forensics |
| Hard | [Vulnerable Struts Apps](challenges/hard/struts2-s2-045/README.md) | Web security |
| Hard | [Restricted Maintenance](challenges/restrictedMaintenance/README.md) | Linux security |

## Getting Started

1. Clone the repository.
2. Choose a challenge and read its `README.md`.
3. Follow the setup instructions for that challenge.
4. Use the `hints.md` file if you need guidance.

Requirements vary by challenge. Some require Docker or VirtualBox; others use
files that can be analyzed with common tools such as Wireshark, `file`, or
CyberChef.

## Repository Structure

```text
challenges/
  easy/
  medium/
  hard/
  backlog/
```

The `backlog/` directory contains additional challenge ideas and work in
progress. These are separate from the six challenges listed above.

## Safety

Challenges may contain intentionally vulnerable software. Run them only in
their documented, isolated environments, and do not expose them to the public
internet. Keep the Restricted Maintenance virtual machine offline.
