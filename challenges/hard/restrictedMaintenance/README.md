# Restricted Maintenance

**Category:** Linux / Privilege Escalation  
**Difficulty:** Hard  
**Format:** Offline VirtualBox appliance (`RestrictedMaintenance-CTF.ova`)  
**Required Software:** VirtualBox

## Scenario

You are assessing a legacy maintenance environment. The system was prepared for an internal audit, but its administrator believes ordinary users cannot access protected maintenance data.

Your objective is to investigate the available local services, gain the access needed for further investigation, and retrieve the flag stored in the administrator's protected directory.

## Objective

Find the flag in `/root/flag.txt` on the **target system** and submit it to the CTF platform.

## Getting started

1. Download all three .7z parts and extract the first (.7z.001) using 7-Zip to recover the .ova file.
2. Import the provided `.ova` file into VirtualBox.
3. **Before starting it, verify that all VM network adapters are disabled and that there are no shared folders.** The challenge works offline.
4. Start the VM. It should open a session as the unprivileged user `player` (or provide the password `player` for the login).
5. Use the preinstalled command-line tools to investigate the environment. No separate Kali VM is required.
6. Submit the flag through the CTF website.

## Rules

- Work **only inside the supplied offline VM**. Do not reconnect it to a physical network or the Internet.
- Do not use VirtualBox disk extraction, VM administration, Docker administration, or the organizer's administrative account to bypass the intended challenge.
- The intended path starts from the `player` session and proceeds through the exposed services.
- If you want to restart from a clean target state, reboot the VM.

## Notes

The VM contains intentionally vulnerable software for training purposes. It should not be used as a general-purpose machine or exposed to external networks.
