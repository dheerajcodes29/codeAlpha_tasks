from rich.console import Console
from rich.panel import Panel

console = Console()

def show_banner():
    banner = """
 ███╗   ██╗███████╗████████╗
 ████╗  ██║██╔════╝╚══██╔══╝
 ██╔██╗ ██║█████╗     ██║
 ██║╚██╗██║██╔══╝     ██║
 ██║ ╚████║███████╗   ██║
 ╚═╝  ╚═══╝╚══════╝   ╚═╝

 Network Packet Sniffer
"""

    console.print(
        Panel.fit(
            banner,
            title="[bold green]CodeAlpha Internship[/bold green]",
            border_style="cyan",
        )
    )