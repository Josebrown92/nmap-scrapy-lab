send(IP(dst="192.168.56.10")/ICMP())
sendp(Ether()/IP(dst="192.168.56.10")/ICMP())
send(IP(dst="192.168.56.10")/TCP(dport=80, flags="S"), count=10)
Purpose
Observe how the target responds and validate packet integrity with Wireshark.


