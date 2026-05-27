# IT Support & Network Automation Tools

This is a working project that I configured and tested using PyCharm and Ubuntu (WSL2). These tools are built to automate routine tasks for IT support and system administration.

## Project Components:

1. **Network Analyzer (`packet_analyzer.py`)** — A Python script that connects to the network interface and captures network traffic in real time. It detects packet types (TCP, UDP, ICMP) and calculates the exact amount of data (in KB) transferred between devices.
2. **System Auditor (`system_audit.sh`)** — A Bash script for Linux automation. It checks the system's health with a single command, gathering OS versions, free disk space, and checking critical file permissions.

---

## How to Run This in PyCharm:

To run these tools correctly, open the **Ubuntu** terminal tab at the bottom of PyCharm and follow these steps:

### 1. Install the required library (done once):
```bash
pip install scapy --break-system-packages 
```
### 2. Start the network traffic analyzer:

python3 packet_analyzer.py
### 3. How to see it in action:

After launch, the analyzer waits for active traffic. Open a second Ubuntu terminal tab next to it and start a simple ping:

```Bash
ping 8.8.8.8
```
The analyzer will instantly capture these packets and display a live statistics table directly in your console.