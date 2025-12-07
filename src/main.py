import typer
from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn
import scapy.all as scapy
from mac_vendor_lookup import MacLookup

app = typer.Typer()
console = Console()

# --- HELPER FUNCTION (We will test this!) ---
def get_vendor(mac_address, lookup_obj=None):
    """
    Identifies manufacturer. 
    Allows passing a mock lookup_obj for testing.
    """
    try:
        # If no lookup object is provided, create a new one
        if lookup_obj is None:
            lookup_obj = MacLookup()
        return lookup_obj.lookup(mac_address)
    except:
        return "Unknown"

# --- MAIN COMMAND ---
@app.command()
def scan(ip_range: str = typer.Argument(..., help="The IP range to scan (e.g. 192.168.1.1/24)")):
    """Scans the network for active devices."""
    console.print(f"[bold blue]Initializing scan for target:[/bold blue] {ip_range}\n")

    # Scapy logic (Same as before)
    arp_request = scapy.ARP(pdst=ip_range)
    broadcast = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
    arp_request_broadcast = broadcast / arp_request

    clients_list = []
    
    with Progress(SpinnerColumn("dots", style="bold red"), TextColumn("{task.description}")) as progress:
        progress.add_task(description="Scanning...", total=None)
        # Note: We wrap scapy in a try/except because it might fail on CI/CD servers
        try:
            answered_list = scapy.srp(arp_request_broadcast, timeout=2, verbose=0)[0]
        except PermissionError:
            console.print("[red]Error: You need root/admin privileges to scan.[/red]")
            return

    # Process results
    try:
        MacLookup().update_vendors()
    except:
        pass 

    for sent, received in answered_list:
        vendor = get_vendor(received.hwsrc) # Use our helper function
        clients_list.append({"ip": received.psrc, "mac": received.hwsrc, "vendor": vendor})

    # Render Table (Same as before)
    table = Table(title=f"Network Scan Results ({len(clients_list)} devices found)")
    table.add_column("IP Address", style="cyan")
    table.add_column("MAC Address", style="green")
    table.add_column("Vendor", style="yellow")

    for client in clients_list:
        table.add_row(client["ip"], client["mac"], client["vendor"])

    console.print(table)

if __name__ == "__main__":
    app()