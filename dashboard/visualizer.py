from rich.table import Table
from rich.panel import Panel
from rich.layout import Layout
from rich.console import Console, Group
from rich.text import Text
from datetime import datetime

console = Console()

def create_dashboard(updates, logs):
    # The Monitoring Table
    table = Table(expand=True)
    table.add_column("NODE", style="bold cyan")
    table.add_column("TASK PAYLOAD", style="magenta")
    table.add_column("LOAD", style="bold green")

    for up in updates:
        table.add_row(f"LINK-{up['id']}", up['hash'], up['load'])

    # The Scrolling Log Panel
    log_text = Text()
    for entry in logs[-10:]: # Show only last 10 logs
        log_text.append(f"[{datetime.now().strftime('%H:%M:%S')}] {entry}\n", style="dim yellow")
    
    log_panel = Panel(log_text, title="SYSTEM LOGS", border_style="blue")

    # Layout Assembly
    header = Panel("CORE NEURAL LINK: ONLINE | ORBITAL SYNC: 99.8%", style="bold green", subtitle="v2.0.4-alpha")
    
    return Group(header, table, log_panel)