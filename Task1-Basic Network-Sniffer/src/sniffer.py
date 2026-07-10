from utils.banner import show_banner
from core.packet_capture import start_capture

def main():
    show_banner()

    print("\n[*] Initializing Network Sniffer...")
    print("[*] Press Ctrl + C to stop.\n")

    start_capture()

if __name__ == "__main__":
    main()