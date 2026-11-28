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

