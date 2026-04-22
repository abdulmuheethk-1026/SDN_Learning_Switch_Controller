# SDN Learning Switch using Ryu Controller

---

## 📌 Problem Statement
This project implements a Software Defined Networking (SDN) learning switch using the Ryu controller. The controller dynamically learns MAC addresses and installs OpenFlow rules to efficiently forward packets between hosts in a Mininet network.

---

## 🎯 Objectives
- Implement MAC address learning
- Perform dynamic flow rule installation
- Validate packet forwarding
- Analyze network performance using ping and iperf
- Inspect flow tables in Open vSwitch

---

## 🛠️ Tools & Technologies
- Mininet
- Ryu Controller
- OpenFlow 1.3
- Python
- Ubuntu/Linux
- iperf (Throughput Analysis)
- ping (Latency Measurement)

---

## 🌐 Network Topology
Linear topology with 3 switches and multiple hosts:


---

## ⚙️ Implementation Details
- Controller handles `PacketIn` events
- MAC addresses are dynamically learned
- Flow rules are installed using match-action mechanism
- Supports:
  - MAC-based forwarding
  - Protocol-based matching (ICMP)
  - Optional traffic blocking
- Logging system implemented using Python logging

---

## 🚀 How to Run

### Step 1: Start Ryu Controller
```bash
ryu-manager learning_switch.py
![Ping Output](Screenshots/image-1.png)

![Ping Output](Screenshots/image-2.png)
Step 2: Start Mininet
sudo mn --topo linear,3 --controller remote --switch ovsk,protocols=OpenFlow13

![Ping Output](Screenshots/image-8.png)
🧪 Testing & Validation
✔ Connectivity Test (Ping)
mininet> pingall

and 
✔ Latency Measurement
mininet> h1 ping h2



![Ping Output](Screenshots/image-3.png)

✔ Throughput Measurement (iperf)
mininet> h2 iperf -s &
mininet> h1 iperf -c h2

![Ping Output](Screenshots/image-4.png)


📊 Flow Table Inspection
sudo ovs-ofctl -O OpenFlow13 dump-flows s1

![Ping Output](Screenshots/image-5.png)

Adding FLow rules manually then reversing them to showpackets being dropped
![Ping Output](Screenshots/image-6.png)

mininet>pingall (after refersing the flow)
![Ping Output](Screenshots/image-7.png)

📂 Log File
cat sdn_log.txt

![Ping Output](Screenshots/image-9.png)
