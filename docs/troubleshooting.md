# Troubleshooting

## Suricata interface

Suricata initially referenced `eth0`, but the Ubuntu interface was `enp0s3`. Updating the interface allowed the service to start.

## Suricata checksum noise

Virtualized captures produced invalid-checksum alerts. The capture was processed again with checksum validation disabled, and the cleanest final run was retained.

## Zeek interface

Zeek also initially referenced `eth0` and terminated. Updating the Zeek node configuration to `enp0s3` fixed live monitoring.

## Offline Zeek processing

The baseline PCAP was processed with checksum validation ignored because virtual network adapters can offload checksum calculation:

```bash
/opt/zeek/bin/zeek -C -r baseline.pcapng
```

## Remote desktop

XRDP was listening locally, but access from the Guacamole container required the correct firewall rule and container subnet.

## Shared access

Project folders were assigned to the shared `users` group and configured with group permissions so teammates could work with the same files.

