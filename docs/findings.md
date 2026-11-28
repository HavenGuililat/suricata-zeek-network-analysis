# Findings

## Baseline

The baseline showed normal lab services including DNS, SSH, HTTP, and access to the remote analysis server. Zeek provided connection-level context and Suricata provided alert-focused results. The final baseline did not establish evidence of a confirmed high-confidence compromise.

## Simulated larger network

The larger educational dataset contained 70 systems and 589 communication relationships. Suricata-style output contained 890 simulated alerts including scanning, SSH brute-force attempts, DNS tunneling, beaconing, SMB lateral movement, web probing, unusual TLS activity, and cleartext credential attempts.

The Gephi visualization made it easier to identify central systems, device groups, and alert-associated communication paths.

