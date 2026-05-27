import os
import sys
from collections import defaultdict

try:
    from scapy.all import sniff, IP, TCP, UDP, ICMP
except ImportError:
    print("[!] Error: Scapy library not found. Run 'pip install scapy --break-system-packages'")
    sys.exit(1)

# Цветовая палитра для красивого терминала
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"


class NetworkTrafficAnalyzer:
    def __init__(self):
        self.total_packets = 0
        self.protocol_stats = defaultdict(int)
        self.traffic_matrix = defaultdict(int)

    def print_dashboard(self, last_packet_info):
        # Очистка экрана (работает и в Linux, и в PyCharm)
        os.system('clear')

        print(f"{GREEN}{BOLD}===================================================================={RESET}")
        print(f"{GREEN}{BOLD}          NAGUSH ENTERPRISE NETWORK PERFORMANCE ANALYZER            {RESET}")
        print(f"{GREEN}{BOLD}===================================================================={RESET}")
        print(
            f"[+] Operational Status: {GREEN}LIVE SNIFFING (WSL2 ENGINE){RESET} | Total Packets: {self.total_packets}")
        print("-" * 68)
        print(f"{BOLD}[+] L3/L4 LIVE FRAME INGESTION:{RESET}\n    └── {last_packet_info}\n" + "-" * 68)
        print(f"{BOLD}[+] L4 PROTOCOL DISTRIBUTION (FRAME COUNT):{RESET}")
        for proto, count in self.protocol_stats.items():
            print(f"    ├── {proto}: {count} packets")
        print("-" * 68)
        print(f"{BOLD}[+] TOP NETWORK TRAFFIC VOLUMES (BYTES TRANSFERRED):{RESET}")

        # Сортируем самые прожорливые направления
        sorted_traffic = sorted(self.traffic_matrix.items(), key=lambda x: x[1], reverse=True)[:3]
        for connection, total_bytes in sorted_traffic:
            print(f"    └── {connection}: {total_bytes / 1024:.2f} KB")

    def process_packet(self, packet):
        if not packet.haslayer(IP):
            return

        self.total_packets += 1
        ip_layer = packet[IP]
        src_ip = ip_layer.src
        dst_ip = ip_layer.dst
        packet_size = len(packet)

        # Считаем объем трафика между IP
        self.traffic_matrix[f"{src_ip} -> {dst_ip}"] += packet_size

        # Определяем протокол L4
        proto_name = "OTHER IP"
        if packet.haslayer(TCP):
            proto_name = "TCP"
            info = f"TCP Connection | {src_ip}:{packet[TCP].sport} -> {dst_ip}:{packet[TCP].dport} | Size: {packet_size} bytes"
        elif packet.haslayer(UDP):
            proto_name = "UDP"
            info = f"UDP Datagram   | {src_ip}:{packet[UDP].sport} -> {dst_ip}:{packet[UDP].dport} | Size: {packet_size} bytes"
        elif packet.haslayer(ICMP):
            proto_name = "ICMP"
            info = f"ICMP Echo Msg  | {src_ip} -> {dst_ip} | Type: {packet[ICMP].type}"
        else:
            info = f"IP Protocol    | {src_ip} -> {dst_ip} | Protocol ID: {ip_layer.proto}"

        self.protocol_stats[proto_name] += 1

        # Обновляем дашборд на каждый 5-й пакет, чтобы терминал не мерцал
        if self.total_packets % 5 == 0:
            self.print_dashboard(info)

    def start(self):
        print("[*] Activating Linux L2/L3 Sniffing Engine...")
        # store=False гарантирует, что RAM не забьется при долгой работе
        sniff(prn=self.process_packet, store=False)


if __name__ == "__main__":
    # Проверяем, что скрипт запущен с правами суперпользователя (root) в Linux
    if os.getuid() != 0:
        print("[!] Error: ROOT privileges required to bind raw network sockets. Run via sudo or as root user.")
        sys.exit(1)

    analyzer = NetworkTrafficAnalyzer()
    analyzer.start()