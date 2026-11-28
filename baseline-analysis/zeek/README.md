# Zeek Baseline Analysis

Zeek was used to create connection, DNS, HTTP, SSH, packet-filter, and unusual-activity logs from the baseline capture. The final processing run used `-C` to ignore checksum issues caused by virtual network offloading.

Raw log records that reveal unnecessary internal details are not included in the public package. The sanitized connection table, capture metadata, and written findings are included instead.

