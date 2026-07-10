from scapy.all import IP, TCP, UDP, ICMP, ARP, Raw
from datetime import datetime


def parse_packet(packet):
    packet_info = {
        "time": datetime.now().strftime("%H:%M:%S"),
        "protocol": "Unknown",
        "src_ip": "-",
        "dst_ip": "-",
        "src_port": "-",
        "dst_port": "-",
        "payload": ""
    }

    # IP Layer
    if packet.haslayer(IP):
        packet_info["src_ip"] = packet[IP].src
        packet_info["dst_ip"] = packet[IP].dst

        # TCP
        if packet.haslayer(TCP):
            packet_info["protocol"] = "TCP"
            packet_info["src_port"] = packet[TCP].sport
            packet_info["dst_port"] = packet[TCP].dport

        # UDP
        elif packet.haslayer(UDP):
            packet_info["protocol"] = "UDP"
            packet_info["src_port"] = packet[UDP].sport
            packet_info["dst_port"] = packet[UDP].dport

        # ICMP
        elif packet.haslayer(ICMP):
            packet_info["protocol"] = "ICMP"

    # ARP
    elif packet.haslayer(ARP):
        packet_info["protocol"] = "ARP"

    # Payload
    if packet.haslayer(Raw):
        try:
            packet_info["payload"] = bytes(packet[Raw].load)[:50].hex()
        except:
            packet_info["payload"] = "N/A"

    return packet_info