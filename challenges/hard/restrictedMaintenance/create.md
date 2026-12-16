# Restricted Maintenance - Design and Development Process

**CVE background:** [sudoedit advisory (oss-security, 2023)](https://www.openwall.com/lists/oss-security/2023/01/19/1).

## 1. Goal and project requirements

The goal was to create one independent **Hard CTF challenge** for a Master's-level Software Security project. 
For this challenge, I also wanted to keep the development effort reasonable and let participants work mainly with **command-line tools**. I used the following definition of *Hard* as a design target: advanced security knowledge, several connected steps, independent investigation and an attack strategy that is not given directly to the player.

## 2. Selecting the vulnerability

I considered different publicly documented CVEs, including web-server weaknesses and local privilege-escalation vulnerabilities. I chose **CVE-2023-22809** in `sudoedit` for three main reasons:

- It is a real security vulnerability with a clear technical cause and learning objective.
- It can be demonstrated in a small Linux environment without building a complex application.
- Its impact can be linked to a practical goal: modifying a protected configuration and then reading a root-protected flag.

I used an intentionally vulnerable **sudo 1.9.12p1** build. The `analyst` account is only permitted to edit `/etc/maintenance/service.conf` with `sudoedit`. The vulnerability makes it possible, under this configuration, to add an unauthorized edit target through editor arguments. This creates a meaningful privilege-escalation path rather than relying on a deliberately unrestricted sudo rule.

The first working version started directly as a Docker container with an `analyst` shell. I verified the restricted permissions and the intended privilege-escalation path before adding extra stages.

## 3. Why the challenge became multi-stage

The first version had one weakness from a challenge-design perspective: after logging in, a participant could inspect `sudo -l`, recognize the CVE and reach the flag relatively quickly. I therefore considered it closer to **Medium–Hard** than a convincing Hard challenge.

Instead of adding arbitrary encodings or unrelated puzzles, I extended it into a small investigation:

1. **Reconnaissance:** Identify services with `nmap`.
2. **Information disclosure:** Explore a maintenance HTTP site; `robots.txt` points toward a backup directory.
3. **Initial access:** Recover fictitious SSH credentials from an exposed backup and log in as `analyst`.
4. **Local analysis:** Investigate the restricted account, sudo version and sudoers permissions.
5. **Privilege escalation:** Identify and exploit CVE-2023-22809, then read the protected flag.

The final target exposes **HTTP on port 8080** and **SSH on port 2222**. These additions provide a logical attack chain and make the player select different tools independently. They do **not** make every individual step difficult: the backup discovery, in particular, is intentionally straightforward. 

## 4. Architecture decisions and alternatives

| Decision | Alternative considered | Reason for the final choice / trade-off |
| --- | --- | --- |
| Use a real vulnerable sudo version | Reimplement a simplified bug | Preserves the behavior of the actual CVE and gives a stronger security learning objective. |
| Keep the target in Docker | Install everything directly in Debian | The image was already working, is easy to rebuild and separates the vulnerable target from the participant's base system. |
| Deliver an offline VirtualBox **OVA** | Require participants to install Docker themselves | An OVA can be imported and started without participant-side Docker configuration. It is larger, however, and requires VirtualBox. |
| Put the participant terminal and target inside **one VM** | Windows Docker + separate Kali VM | Avoids host firewall changes and complicated host-only routing. Kali is unnecessary because the required CLI tools can be preinstalled. |
| Bind services to `127.0.0.1` inside the VM | Publish them on an external interface | Allows local scanning while reducing accidental exposure. This is not a substitute for switching off the VM's external network adapters. |
| Use a separate unprivileged `player` account | Give participants the VM administrator account | Makes the intended starting position clear and prevents ordinary use of host `sudo` or Docker administration. |
| Reset the container at VM boot | Rely on `docker restart` | Recreating the container removes exploit changes, while restarting the same container preserves its writable filesystem. |
| Distribute a local VM rather than server-hosted instances | CTF website starts a private VM for each player | The student team's hosting infrastructure was still unknown. A local OVA can be used without that integration, but participants control the VM and may inspect its disk. |

## 5. Implementation sequence

### A. Build and verify the vulnerable target

I created a Docker image based on Debian, compiled the vulnerable sudo version and configured two Linux accounts: `root` and the restricted user `analyst`. The sudoers policy allows `analyst` to use `sudoedit` only for the maintenance configuration. I placed the flag in `/root/flag.txt` and confirmed that it could not be read with normal `analyst` permissions.

I then tested that the CVE could make an additional protected file editable and that this could lead to root access **inside the isolated lab target**. This established a working security mechanism before I invested time in packaging.

### B. Add HTTP and SSH

I extended the image with a small HTTP maintenance portal, a `robots.txt` clue, a backup containing **synthetic** credentials and an SSH service. The container starts both services automatically. The intended player workflow became `nmap` → `curl` → `ssh` → Linux enumeration → CVE exploitation.

### C. Change from a Windows/Kali setup to a self-contained VM

Initially, Docker ran on Windows and Kali ran in VirtualBox. Accessing Docker through a VirtualBox host-only network caused connectivity problems; scans showed filtered ports. Opening Windows firewall rules would have complicated setup and increased risk without improving the learning objective.

I changed the design to one **Debian VirtualBox VM**. The VM contains the imported Docker image as well as `nmap`, `curl` and `openssh-client`. The player interacts with the target through the VM's own loopback interface. This removed the need for Kali, external port forwarding and Windows firewall changes.

### D. Restrict participant access and support resets

I created a non-administrative `player` account and verified that it is not a member of the `sudo` or `docker` groups. The separate VM administration account has a changed password and is hidden from the normal login flow for usability; hiding it is **not** a security boundary.

Docker starts with the VM. A systemd unit (`restricted-ctf.service`) invokes `/usr/local/sbin/reset-ctf.sh`, which removes any old `restricted-ctf` container and creates a fresh one from `restricted-maintenance:v2`. Rebooting the VM therefore restores the original vulnerable target after a player modifies sudoers.

### E. Isolate, export and test

After importing the image and installing the tools, I disabled external VM network adapters, removed the temporary shared folder and disabled shared clipboard and drag-and-drop. I exported the machine as **`RestrictedMaintenance-CTF.ova`**, imported that appliance as a separate test VM and checked the player session, local services and reset behavior.

## 6. Portability and known limitations

The intended participant workflow is simple: import the OVA in VirtualBox, keep network adapters disabled, start the VM, use the preinstalled CLI tools and submit the recovered flag to the CTF website. The website only needs to distribute the OVA, display the challenge description and verify the submitted flag; it is **not assumed to start VirtualBox machines automatically**. File-size limits and integration details must still be confirmed with the platform team.

There is an important limitation: **a downloadable VM cannot prevent its owner from inspecting the virtual disk or embedded Docker image**. A participant could potentially recover the flag without using the CVE. The participant rules prohibit such shortcuts, but technical enforcement would require an organizer-controlled hosted instance.
