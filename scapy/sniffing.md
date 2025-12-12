sniff(count=10)
sniff(filter="icmp", count=5)
sniff(filter="tcp", prn=lambda x: x.summary())
Purpose
Capture, filter, and interpret traffic within the lab.


