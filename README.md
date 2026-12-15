# Software Security - Capture the Flag

A hands-on repository for learning software, network, web, cryptography, and
forensics security through deliberately vulnerable CTF challenges.

## Active Challenges

The event currently includes **six challenges**: two Easy, two Medium, and
two Hard. Challenges under [`challenges/backlog/`](challenges/backlog/) are
not part of the active event yet.

| Difficulty | Challenge | Category | Environment |
| --- | --- | --- | --- |
| Easy | [Nova Robotics - Lost Wiki Password](challenges/easy/challenge_crypt/README.md) | Cryptography | Local text/file analysis |
| Easy | [Hidden Evidence](challenges/easy/hiddenEvidence/README.md) | Forensics | Local image analysis |
| Medium | [Apache Path Traversal](challenges/medium/apache-path-traversal/README.md) | Web | Docker Compose |
| Medium | [Suspicious File Transfer](challenges/medium/suspiciousFileTransfer/README.md) | Network forensics | Packet capture |
| Hard | [Vulnerable Struts Apps](challenges/hard/struts2-s2-045/README.md) | Web / Exploitation | Docker |
| Hard | [Restricted Maintenance](challenges/restrictedMaintenance/README.md) | Linux / Privilege escalation | Offline VirtualBox |

### Easy

- **Nova Robotics - Lost Wiki Password:** Decode an encoded note and recover
  the missing wiki password.
- **Hidden Evidence:** Inspect a recovered image for information that is not
  visible at first glance.

### Medium

- **Apache Path Traversal:** Explore an intentionally misconfigured archive
  portal to access a protected resource.
- **Suspicious File Transfer:** Reassemble suspicious network traffic and
  recover the exfiltrated file.

### Hard

- **Vulnerable Struts Apps:** Exploit an old Apache Struts2 vulnerability and
  execute commands on the target system.
- **Restricted Maintenance:** Assess an isolated legacy system and escalate
  from an unprivileged account to protected maintenance data.

## Getting Started

1. Clone this repository.
2. Read the README of the selected challenge.
3. Follow the challenge-specific setup instructions.
4. Use the three progressive hints in `hints.md` only if you need help.
5. Submit the challenge flag in the flag format specified in its README.

### General Requirements

Requirements vary by challenge:

- **Docker challenges:** Docker and Docker Compose.
- **Packet/image/file challenges:** A terminal and suitable analysis tools such
  as `file`, `strings`, `unzip`, `binwalk`, or Wireshark.
- **Cryptography challenges:** CyberChef or command-line cryptography tools.
- **Restricted Maintenance:** A current version of VirtualBox.

## Challenge Layout

```text
challenges/
  easy/
  medium/
  hard/
  backlog/
```

Each active challenge contains its own documentation and supporting files.
Solutions and detailed hints should not be opened before the participant is
ready to verify or reveal the intended answer.


## Backlog

The [`challenges/backlog/`](challenges/backlog/) directory contains ideas and
in-progress challenges that are not currently included in the event. They do
not count toward the active six and may be incomplete or change before
publication.

## Safety

These challenges are intentionally vulnerable and are for authorized,
isolated learning environments only. Do not expose Docker containers or other
challenge systems to the public internet. VirtualBox challenges must remain
offline unless their README explicitly documents another safe test setup.


