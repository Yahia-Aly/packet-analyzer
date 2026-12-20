from scapy.all import *

#Use Npcap
conf.use_pcap = True

# Get Interfaces
print("Interface list: ") 
show_interfaces()

#MAC address of the next hop
print("Next hop MAC address: \n" + scapy.layers.l2.getmacbyip("10.0.0.1"))

