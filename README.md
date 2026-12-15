# Software Security - Capture the Flag

A shared repository for security and CTF challenges. Each challenge lives in
its own folder under `challenges/` and includes a description and a separate
file with three progressive hints.

## Challenges

| Challenge | Category | Difficulty |
| --- | --- | --- | 
| [Apache Path Traversal](challenges/apache-path-traversal/README.md) | Web | Medium |
| [Nova Robotics - Lost Wiki Password](challenges/easy/challenge_crypt/README.md) | Cryptography | Easy |
| [Hidden Evidence](challenges/easy/hiddenEvidence/README.md) | Forensics | Easy |
| [Picture This](challenges/backlog/picture-this/README.md) | Forensics | Easy |
| [Suspicious File Transfer](challenges/medium/suspiciousFileTransfer/README.md) | Network | Medium |
| [SensorNet Status Page] | Web | Medium |
| [The Forgotten Debian Server] | Cryptography | Medium |
| [Vulnerable Struts Apps] | Web | Hard |

Each challenge's hints are in its `hints.md` file. If you want to solve a
challenge without help, read them only when needed.

## Requirements

- Requirements depend on the selected challenge.
- Challenges marked for Docker require [Docker](https://docs.docker.com/get-docker/)
  with Docker Compose.
- Most file-analysis challenges require only a Linux terminal and common tools
  such as `file`, `unzip`, `binwalk`, or `fcrackzip`.


## Contributing a challenge

1. Choose a unique, lowercase folder name with hyphens, for example
   `challenges/my-new-topic/`.
2. Copy `README.md` and `hints.md` from
   [`templates/challenge/`](templates/challenge/).
3. Add the challenge files (such as source code, configuration, or container
   files) to the same folder.
4. Add an entry to the challenge table above.
5. Review the checklist in [CONTRIBUTING.md](CONTRIBUTING.md) before opening a
   pull request.

See [CONTRIBUTING.md](CONTRIBUTING.md) for details on folder names, hints, and
the team workflow.

## Safety

Challenges are intentionally vulnerable and are meant only for a local,
authorized learning environment. Do not expose them to the public internet.
Never commit real credentials, personal data, or production secrets; flags
must be synthetic values created specifically for the challenge.


