# Host Discovery Service using SDN

## Subject Details
- **Subject Code:** UE24CS252B
- **Subject Name:** Computer Networks

## Project Title
**Host Discovery Service using SDN (Mininet + POX Controller)**

## Problem Statement
The aim of this project is to implement a Host Discovery Service using Software Defined Networking (SDN). The controller dynamically detects hosts, monitors network traffic, and installs flow rules for efficient packet forwarding.

## Objective
- To create an SDN-based network using Mininet
- To connect the network with a POX controller
- To discover hosts dynamically using MAC learning
- To install flow rules for direct packet forwarding
- To observe ARP, IP traffic, and switch-controller interaction

## Tools and Technologies Used
- Ubuntu
- Mininet
- POX Controller
- Python
- OpenFlow
- Open vSwitch

## Project Files
- `host_discovery_pox.py` → POX controller program
- `topology.py` → Mininet custom topology
- `output.log` → Sample controller and Mininet output log

## Network Topology
This project uses:
- 1 switch (`s1`)
- 3 hosts (`h1`, `h2`, `h3`)

All hosts are connected to a central switch, forming a **star topology**.

## How to Run the Project

### Terminal 1: Start POX Controller
```bash
cd ~/pox
python3 pox.py log.level --DEBUG openflow.of_01 --port=6633 host_discovery_pox