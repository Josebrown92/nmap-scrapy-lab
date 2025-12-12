from scapy.all import *

pkt = IP(dst="192.168.56.10")/ICMP()
pkt.show()
Example Variants
TCP SYN packets

Packets with unusual flags

Modified TTL or checksum values


