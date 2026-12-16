# Challenge Creation - Suspicious File Transfer

**Category:** Network  
**Difficulty:** Medium  
**Challange file:** `traffic.pcap`  
**Challenge type:** Offline packet analysis (PCAP)

## 1. Goal and Requirements

The goal was to create an independent network-forensics challenge for our Software Security CTF project. It should be solvable mainly from the command line, but graphical tools such as Wireshark should also work.

The main requirements were:

- **Medium difficulty:** Players should recognize the relevant technique themselves and complete several connected analysis steps, rather than just run one obvious command.
- **Portability:** The challenge must work as a downloadable file on a CTF platform without a running server or internet access.
- **Limited development effort:** We wanted to avoid complex infrastructure and keep the challenge reproducible.
- **Fairness:** All information needed to recover the flag must be in the provided capture; no guessing or external information should be required.

## 2. How the Design Evolved

### First version: Compressed HTTP download

The initial idea was a PCAP containing normal traffic and an HTTP download. The downloaded file had a `.dat` extension but contained gzip-compressed text with the flag. We added unrelated HTTP requests and later two more compressed files as decoys.

This version worked, but it was **too easy for Medium**. A player could export all HTTP objects with `tshark`, check their file types and decompress them. Adding more decoys increased the number of files to inspect but did not make the underlying analysis more advanced.

### Revised version: Fragmented HTTP upload

We changed the suspicious activity from a single download to an **outgoing file upload split across several HTTP POST requests**. This better matches the scenario of possible data exfiltration and requires players to correlate separate transfers.

The confidential report is gzip-compressed and split into **five pieces**. These pieces are sent in a shuffled order to an external-looking endpoint. Each request includes metadata such as `X-Upload-ID`, `X-Part` and `X-Total` so that players can identify related pieces and restore the correct order.

Three additional POST requests represent legitimate telemetry traffic. We also include normal HTTP GET requests and DNS queries to make the capture resemble a small workstation recording rather than only the attack traffic.

### Final refinement: TCP segmentation

At first, each POST request was contained in a single TCP data packet. This meant a simple packet-by-packet script could extract each piece immediately.

We improved this by dividing each POST request into **four TCP data segments**: one containing the HTTP headers and three containing parts of the body. The generator assigns consecutive TCP sequence numbers and includes acknowledgements. Players now need to account for TCP reassembly before rebuilding the uploaded file.

This change adds a relevant networking concept without introducing a second system or an unrelated puzzle.

## 3. Technical Implementation

We use **Python and Scapy** to generate synthetic packets directly. No real network traffic is captured, and no server needs to run. The generator writes the final `traffic.pcap` file, which is the main participant download.

The generated capture contains:

- **8 HTTP POST requests:** 5 suspicious upload fragments and 3 legitimate telemetry fragments.
- **5 HTTP GET requests** as background activity.
- **24 DNS queries** as additional background traffic.
- Correctly ordered TCP sequence numbers within each connection, even though the five upload requests occur in a mixed order.

The confidential report contains a CTF flag. It is compressed with gzip *before* being divided into pieces. A fixed random seed makes the generated traffic reproducible. The flag and generation logic remain in the private project files, not in the participant download.

## 4. Intended Solution

Players should be able to solve the challenge using `tshark` and Python, or investigate the streams in Wireshark.

1. **Find suspicious traffic:** Inspect outgoing HTTP POST requests and compare destinations, request patterns and upload metadata.
2. **Reassemble TCP data:** Recover complete POST requests from the TCP segments belonging to each connection.
3. **Rebuild the transferred file:** Group related requests using the upload ID and sort their bodies using the part numbers.
4. **Recover the report:** Concatenate the pieces, decompress the gzip data and read the flag.

The provided metadata makes the reconstruction deterministic and fair. It also limits the difficulty: after finding the right uploads, the remaining work is mostly careful data processing, not guessing.

## 5. Main Design Decisions and Trade-offs

| Decision | Reason | Trade-off |
|---|---|---|
| Downloadable PCAP instead of a live service | Portable, offline, simple to upload to CTFd | No interaction with a live target |
| HTTP POST instead of HTTP download | More suitable for a data-exfiltration investigation | HTTP is easy to inspect because it is unencrypted |
| Five shuffled upload fragments | Requires correlation and reconstruction across requests | Explicit part numbers reduce ambiguity |
| TCP segmentation | Tests TCP stream reconstruction, not just reading complete packets | Wireshark/tshark can automate much of the reassembly |
| Three legitimate telemetry uploads and background traffic | Gives players a real selection task | More packets alone do not guarantee higher difficulty |
| gzip compression | Produces a realistic binary payload and requires file identification | Decompression is straightforward once the correct bytes are recovered |
| Synthetic traffic with a fixed seed | Reproducible, safe and independent of network access | Less realistic than a large capture from a real environment |

We deliberately avoided encryption, broken packets and arbitrary encoding layers. Those additions could increase effort without improving the security learning objective.