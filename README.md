# Network Visibility Project

## Project Overview

This project documents how our group built and used a shared network-security lab with Ubuntu Linux, Suricata, Zeek, Wireshark, Python, and Gephi. We collected a baseline packet capture, reviewed network activity, generated IDS alerts, and created visual maps of system communication.

The repository contains two parts:

1. A baseline lab analysis created from traffic collected in our authorized home-lab environment.
2. A clearly labeled simulated dataset representing a larger network with 70 systems, 589 relationships, 5,094 Suricata EVE records, and 890 simulated alerts.

The raw baseline PCAP is intentionally excluded from the public repository because packet captures may contain private network information.

## Goals

- Create a shared network-analysis environment for the group.
- Establish a baseline of normal lab traffic.
- Use Suricata to review rule-based security alerts.
- Use Zeek to document connections, DNS requests, protocols, and unusual activity.
- Use Gephi to visualize communication between systems.
- Compare a small baseline environment with a larger simulated network.

## Tools Used

- Ubuntu Linux
- Suricata
- Zeek
- Wireshark
- Gephi
- Python
- NetworkX
- Matplotlib
- Apache Guacamole and XRDP for remote access
- WireGuard for secure teammate access

## Repository Structure

```text
baseline-analysis/     Sanitized results from the original lab baseline
simulated-network/     Larger synthetic Suricata and Gephi dataset
docs/                  Design, implementation, troubleshooting, and findings
scripts/               Python graph-generation code
```

## Baseline Analysis

Zeek was used to describe connections, DNS activity, HTTP, SSH, and unusual protocol behavior. Suricata was used to identify traffic that matched IDS rules. Checksum-related noise was reviewed and a final clean Suricata run was retained.

## Simulated Network

The larger dataset contains:

- 70 simulated systems
- 589 communication relationships
- 5,094 EVE JSON records
- 890 simulated Suricata alerts
- Gephi-compatible node and edge files
- A generated network visualization

The most common simulated alert was Nmap scanning with 210 detections.

## Gephi Visualization

The graph uses different colors for different device groups. Gray edges represent regular communication, while red edges identify relationships associated with simulated security alerts.

## Team Contributions

- James Horsman — lab setup, remote access, Suricata, integration, and project organization
- Ameerkhan — baseline Gephi visualization
- Jeshnavi — Zeek baseline analysis
- Haven — documentation and presentation support

## Privacy and Academic Notice

The larger 70-system dataset is simulated for educational use. It is not traffic captured from a real organization. Credentials, VPN keys, public home addresses, raw packet captures, and unnecessary internal service details are excluded from this public repository.

## Individual Contributions – Haven Guililat

### Project Responsibilities

My role in this project was capturing baseline network traffic using Wireshark, working on the project documentation, and assisting with the presentation. During the beginning stages of the project, I also contributed to the project proposal by adding additional sections and working with my group members to finalize the proposal before submission.

### Wireshark and Baseline Network Capture

On October 29, 2026, I accessed our Ubuntu server through the VPN to complete a baseline network capture using Wireshark. Before starting the capture, I used the `ls -lh` and `find` commands to review the existing files and directories on the server. Since my group members had already completed portions of their work, I wanted to make sure I was not removing or overwriting any existing files.

I launched Wireshark through the Ubuntu terminal and selected the `enp0s3` network interface to begin capturing traffic. The capture started at 12:09 PM and ended at 12:45 PM, resulting in a total capture duration of 35 minutes and 39 seconds. During this time, Wireshark collected 918,324 packets. The completed capture had a file size of 1.03 GB, with an average packet rate of 429 packets per second and an average packet size of 1,083.75 bytes.

Once the capture was completed, I saved it as `baseline_2026-10-29.pcapng` in our shared baseline directory. Rather than replacing the original `baseline.pcapng` file, I saved my capture separately so that both files would remain available to the group.

### Packet Capture Verification

After saving the file, I used the `capinfos` command to review the capture statistics and confirm that the file had been saved successfully. The results provided information regarding the capture duration, number of packets, file size, network interface, encapsulation type, and packet rate. The results also confirmed that the capture was completed using Wireshark version 4.2.2 and saved in PCAPNG format.

The command also provided SHA-256 and SHA-1 hash values for the capture file. These values are important because they can be used to verify the integrity of a file if it needs to be examined at a later time. I also reviewed the contents of the baseline directory again to confirm that both the original capture and my newly created capture were present.

The purpose of completing a baseline capture was to collect network traffic that could serve as a reference when examining normal network activity. Having an understanding of what normal traffic looks like is important when determining whether certain network behavior may be considered unusual or suspicious.

### Project Documentation and Presentation

During the second half of the project, our group worked with a larger simulated network consisting of 70 systems, 589 network connections, and 890 simulated Suricata alerts. My responsibilities during this portion of the project focused primarily on documentation and presentation. I communicated with my group members regarding their findings and worked on organizing the information collected through Suricata, Zeek, traffic analysis, and Gephi.

The simulated dataset included several types of suspicious network activity, such as network scanning, SSH brute-force attempts, DNS tunneling, SMB lateral movement, and unusual TLS traffic. Nmap scanning was the most common simulated alert, accounting for 210 of the 890 alerts.

The simulated dataset was separate from the baseline network capture completed in October. While the original baseline involved capturing traffic within our lab environment, the larger dataset was created for educational purposes. There was no actual packet capture associated with the larger simulated network, which is why Zeek analysis was limited to the original baseline portion of the project.

### Conclusion

I found this project helpful because it allowed me to work with multiple network security tools within the same lab environment rather than studying each tool individually. Although my primary technical responsibility involved Wireshark, I was also able to gain a better understanding of how Suricata identifies potential security threats, how Zeek provides information about network connections, and how Gephi can be used to visualize relationships between devices.

Another important aspect of this project was understanding the importance of preserving original data and properly documenting the steps taken during an investigation or analysis. This is  relevant to digital forensics, where maintaining the integrity of collected data is important for future examination. 

For privacy and security reasons, the raw packet capture from my portion of the project will not be made publicly available through this repository. Instead, the capture statistics and relevant documentation are provided to demonstrate the work completed without exposing potentially sensitive network information.
