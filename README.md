# packet-analyzer wip
A command-line tool to capture and analyze traffic packets using Python, Scapy, and npcap for Windows.
To-do:
- [x] Phase 1 Basic packet capture:
  - [x] List out the network interfaces
  - [x] MAC Addres next hop
  - [x] Capture x amounts of packets in a specific time 
  - [x] Log each time a packet is captured
  - [x] Log the packet's summary 
  - [x] Capture x amounts of packets in a specific time
- [x] Phase 2 Layer 2 (MAC) Address Capture & Analysis: 
  - [x] Extract source MAC address
  - [x] Extract destination MAC address
  - [x] Error handling for packets without ethernet layer
  - [x] Extract ethertype and frame length
  - [x] Identify traffic type: unicast, multicast, and broadcast traffic
  - [x] Identify protocol: IPv4, ARP, IPv6, and VLAN
- [ ] Phase 3 Test Phase 1 and 2:
  - [ ] Manually test Phase 1
  - [ ] Manually test Phase 2
  - [ ] Modify code and/or add error handling if required
- [ ] Phase 4 Layer 3 (IP) Address Capture & Analysis:
- [ ] Phase 5 Layer 3 (Transport) Protocols/Ports Capture & Analysis: 
- [ ] Phase 6 Improve Logging:
- [ ] Phase 7 Add User Input: 
- [ ] Phase 8 Add ability to create packets:
- [ ] Phase 9 (Optional) Develop a GUI:
- [ ] Phase 9B (Optional) Host the app: 
