# packet-analyzer wip
A command-line tool to capture and analyze traffic packets using Python, Scapy, and npcap for Windows.
To-do:
- [ ] Phase 1 Basic packet capture:
  - [x] List out the network interfaces
  - [x] MAC Addres next hop
  - [x] Capture x amounts of packets in a specific time 
  - [x] Log each time a packet is captured
  - [x] Log the packet's summary 
  - [x] Capture x amounts of packets in a specific time
- [ ] Phase 2 Layer 2 (MAC) Address Capture & Analysis: 
  - [ ] Extract source MAC address
  - [ ] Extract destination MAC address
  - [ ] Error handling for packets without ethernet layer
  - [ ] Extract ethertype and frame length
  - [ ] Identify unicast, multicast, and broadcast traffic
  - [ ] Identify IPv4, ARP, IPv6, and VLAN
- [ ] Phase 3 Layer 3 (IP) Address Capture & Analysis:
- [ ] Phase 4 Layer 3 (Transport) Protocols/Ports Capture & Analysis: 
- [ ] Phase 5 Improve Logging:
- [ ] Phase 6 Add User Input: 
- [ ] Phase 7A (Optional) Develop a GUI:
- [ ] Phase 7B (Optional) Host the app: 
