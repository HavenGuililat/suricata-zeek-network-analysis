# Network Design

The project used an Ubuntu virtual machine as the shared analysis server. Team members connected through a WireGuard VPN and used Apache Guacamole with XRDP and XFCE for browser-based remote desktop access.

The analysis workflow was:

1. Collect authorized lab traffic into a baseline packet capture.
2. Inspect individual packets with Wireshark.
3. Process the baseline with Zeek to create connection and protocol logs.
4. Process the baseline with Suricata to create IDS alerts and statistics.
5. Convert communication relationships into nodes and edges.
6. Visualize those relationships with Gephi.
7. Compare the baseline with a larger simulated environment.

Private VPN keys, credentials, the public endpoint, and the raw packet capture are not included.

