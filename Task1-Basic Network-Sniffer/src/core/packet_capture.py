from scapy.all import sniff
from core.packet_parser import parse_packet
from utils.logger import logger

packet_count = 0


def process_packet(packet):
    global packet_count
    packet_count += 1

    info = parse_packet(packet)

    log_message = (
        f"{info['time']} | "
        f"{info['protocol']} | "
        f"{info['src_ip']}:{info['src_port']} ---> "
        f"{info['dst_ip']}:{info['dst_port']} | "
        f"Payload: {info['payload']}"
    )

    # Save to log file
    logger.info(log_message)

    # Print on terminal
    print(
        f"[{packet_count}] "
        f"{info['time']} | "
        f"{info['protocol']} | "
        f"{info['src_ip']}:{info['src_port']} ---> "
        f"{info['dst_ip']}:{info['dst_port']}"
    )

    if info["payload"]:
        print(f"Payload: {info['payload']}")
        print("-" * 80)


def start_capture():
    print("\n[*] Starting Packet Capture...\n")

    sniff(
        prn=process_packet,
        store=False,
        count=100
    )