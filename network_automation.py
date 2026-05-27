import sys
import json
from datetime import datetime

try:
    from netmiko import ConnectHandler
except ImportError:
    print("[!] Error: Netmiko library not found. Run 'pip install netmiko'")
    sys.exit(1)


class NetworkAutomationEngine:
    def __init__(self, inventory_file):
        self.inventory_file = inventory_file
        self.load_inventory()

    def load_inventory(self):
        try:
            with open(self.inventory_file, "r") as f:
                self.devices = json.load(f)
        except FileNotFoundError:
            print(f"[!] Error: Inventory file {self.inventory_file} not found.")
            sys.exit(1)

    def backup_running_config(self, device):
        print(f"[*] Connecting to network device: {device['host']}...")
        try:
            ssh_session = ConnectHandler(**device)
            ssh_session.enable()
            print(f"[+] Connection ready. Fetching configuration...")
            config_data = ssh_session.send_command("show running-config")

            filename = f"backup_{device['host']}_{datetime.now().strftime('%Y%m%d')}.txt"
            with open(filename, "w") as f:
                f.write(config_data)

            print(f"[✔] Configuration backup saved to: {filename}")
            ssh_session.disconnect()
            print("-" * 50)
        except Exception as e:
            print(f"[!] Automation pipeline failed on host {device['host']}. Details: {e}\n" + "-" * 50)

    def run_pipeline(self):
        print(f"=== STARTING AUTOMATED ENTERPRISE NETWORK BACKUP PIPELINE ===")
        for device in self.devices:
            self.backup_running_config(device)


if __name__ == "__main__":
    automation = NetworkAutomationEngine("network_inventory.json")
    automation.run_pipeline()