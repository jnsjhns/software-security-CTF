# Restricted Maintenance — Hints

> **Organizer material.** Release hints one at a time. Do not publish this complete file alongside the player challenge.

## Hint 1 — Reconnaissance (light)

The provided VM already contains the tools you need. Treat its loopback interface as the place to begin your investigation. Enumerate services rather than guessing file paths.

## Hint 2 — Initial access (moderate)

Inspect the HTTP service carefully, including common discovery files and locations that may have been excluded from indexing. Historical maintenance artifacts can disclose more than intended.

## Hint 3 — Privilege escalation (strong)

After obtaining a shell on the target, inspect what the current account is permitted to do with `sudo`. Pay particular attention to **sudoedit**, its version, and how editor-related environment variables affect the list of files being edited.

## Organizer guidance

A participant who has completed the web and SSH stages but cannot identify the local vulnerability should normally receive Hint 3. The hint deliberately suggests the attack surface but not the exact CVE number or exploit command. Record which hints test participants used when assessing difficulty.
