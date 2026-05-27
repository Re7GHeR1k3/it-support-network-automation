# Enterprise IT Support & Network Automation Suite

A production-ready toolkit combining automated Helpdesk diagnostics utilities and core Network Administration pipeline orchestration engines.

## Suite Modules

### 1. Helpdesk Tier 1/2 Automation (`system_audit.sh`)
A lightweight Bash engine built to automate workstation diagnostics. It benchmarks hardware footprints, verifies system storage thresholds, audits local network configurations (ICMP routing boundaries), and flags weak local account permissions configuration.

### 2. Live Wire-Level Traffic Analyzer (`packet_analyzer.py`)
An active Python script leveraging raw socket capturing capabilities to decapsulate network packets across OSI Layers 3 & 4. Dynamically logs protocol metrics distribution (TCP, UDP, ICMP) and computes realtime conversational byte metrics between endpoints.

### 3. Asynchronous NetDevOps Pipeline (`network_automation.py`)
A structural Python network management script built with **Netmiko** to interact with remote Cisco IOS architectures over SSH. Automatically ingests target nodes defined in `network_inventory.json`, initiates configuration backups, and maintains persistent logging.

## Execution Matrix
* Run Helpdesk Audit: `sudo ./system_audit.sh`
* Run Network Sniffer: `sudo python3 packet_analyzer.py`
* Run SSH Automation: `python3 network_automation.py`