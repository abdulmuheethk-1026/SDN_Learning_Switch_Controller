# SDN Learning Switch using Ryu Controller

---

## 📌 Problem Statement

This project implements a Software Defined Networking (SDN) learning switch using the Ryu controller. The controller dynamically learns MAC addresses and installs OpenFlow rules to efficiently forward packets between hosts in a Mininet network.

---

## 🎯 Objectives

* Implement MAC address learning
* Perform dynamic flow rule installation
* Validate packet forwarding
* Analyze network performance using ping and iperf
* Inspect flow tables in Open vSwitch

---

## 🛠️ Tools & Technologies

* Mininet
* Ryu Controller
* OpenFlow 1.3
* Python
* Ubuntu/Linux
* iperf (Throughput Analysis)
* ping (Latency Measurement)

---

## 🌐 Network Topology

Linear topology with multiple switches and hosts.

---

## ⚙️ Implementation Details

* Controller handles `PacketIn` events
* MAC addresses are dynamically learned
* Flow rules are installed using match-action mechanism
* Supports MAC-based forwarding and ICMP-based matching
* Logging system implemented using Python logging

---

## 🚀 How to Run

### Step 1: Start Ryu Controller

```bash
ryu-manager learning_switch.py
```

![Controller Running](Screenshots/image-1.png)
![Controller Output](Screenshots/image-2.png)

---

### Step 2: Start Mininet

```bash
sudo mn --topo linear,3 --controller remote --switch ovsk,protocols=OpenFlow13
```

![Mininet Started](Screenshots/image-8.png)

---

## 🧪 Testing & Validation

### ✔ Connectivity Test (Ping)

```bash
mininet> pingall
```

![Ping Output](Screenshots/image-3.png)

---

### ✔ Latency Measurement

```bash
mininet> h1 ping h2
```

![Latency Output](Screenshots/image-3.png)

---

### ✔ Throughput Measurement (iperf)

```bash
mininet> h2 iperf -s &
mininet> h1 iperf -c h2
```

![iperf Output](Screenshots/image-4.png)

---

## 📊 Flow Table Inspection

```bash
sudo ovs-ofctl -O OpenFlow13 dump-flows s1
```

![Flow Table](Screenshots/image-5.png)

---

## 🔄 Manual Flow Rule Testing

Flow rules were manually modified and reversed to demonstrate packet drop behavior.

![Flow Rule Modification](Screenshots/image-6.png)

```bash
mininet> pingall
```

![Packet Drop After Reverse](Screenshots/image-7.png)

---

## 📂 Log File

```bash
cat sdn_log.txt
```

![Log Output](Screenshots/image-9.png)

---

## 📈 Results

* 0% packet loss observed
* Reduced latency after flow installation
* High throughput achieved using iperf
* Dynamic flow rules successfully installed
* MAC learning verified

---

## 📌 Conclusion

The project successfully demonstrates SDN-based switching using the Ryu controller. It highlights dynamic MAC learning, efficient packet forwarding, and performance evaluation through latency and throughput testing.

---

## 📚 References

* Ryu Documentation
* Mininet Documentation
* OpenFlow Specification

---

## ⭐ Author

Abdul Muheeth K
