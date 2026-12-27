from scapy.all import *

#Master library of functions I could need to use

#Use Npcap
conf.use_pcap = True

# Get Interfaces: 
# show_interfaces()

#MAC address of the next hop
# print("Next hop MAC address: \n" + scapy.layers.l2.getmacbyip("10.0.0.1"))

#Capture X amounts of packets or until time runs  out
# print(scapy.sendrecv.sniff(count=1000,timeout=5))

#Log every time a packet is captured
#scapy.sendrecv.sniff(timeout=2,prn=lambda pckt: print("Packet captured: " + pckt.summary()))

def extractInfoFromPacket(pckt, protocol):
    match protocol:
        case "Ether":
            if pckt.haslayer(protocol) == 1:
                srcMac = pckt.getlayer(protocol).src
                destMac = pckt.getlayer(protocol).dst
                etherType = pckt.getlayer(protocol).type
                frameLength = len(pckt)
                return srcMac, destMac, etherType, frameLength
            else: 
                return "Error processing Ethernet packet"
        case "IP":
            return "TBD"
        case _:
            return "Unknown"

#Capture MAC Address Source and Destination
scapy.sendrecv.sniff(timeout=1,prn=lambda pckt: print("Packet captured: " + str(extractInfoFromPacket(pckt,"Ether"))))

