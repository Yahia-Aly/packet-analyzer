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

etherTypes = {
    2048: "IPv4",
    2054: "ARP",
    33024: "VLAN",
    34525: "IPv6"
}

def determineTrafficType(destMac):
    if destMac == "ff:ff:ff:ff:ff:ff":
        return "Broadcast"
    else: 
        octets = destMac.split(":")
        first_byte = int(octets[0], 16)
        last_bit = first_byte & 1
        return "Multicast" if last_bit else "Unicast"

def extractInfoFromPacket(pckt, protocol):
    match protocol:
        case "Ether":
            if pckt.haslayer(protocol) == 1:
                srcMac = pckt.getlayer(protocol).src.lower()
                destMac = pckt.getlayer(protocol).dst.lower()
                etherType = pckt.getlayer(protocol).type
                frameLength = len(pckt)
                trafficType = determineTrafficType(destMac)
                etherProtocol = etherTypes.get(etherType, "Unknown")
                return srcMac, destMac, etherType, etherProtocol, frameLength, trafficType
            else: 
                return "Error processing Ethernet packet"
        case "IP":
            return "TBD"
        case _:
            return "Unknown"

#Capture MAC Address Source and Destination
scapy.sendrecv.sniff(timeout=2,prn=lambda pckt: print("Packet captured: " + str(extractInfoFromPacket(pckt,"Ether"))))

