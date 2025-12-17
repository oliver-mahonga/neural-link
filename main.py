import time
import random
from rich.live import Live
from core.orchestrator import Orchestrator
from dashboard.visualizer import create_dashboard

def launch():
    brain = Orchestrator(num_nodes=10)
    system_logs = ["Initializing Neural Mesh...", "Establishing Secure Handshake..."]
    
    with Live(refresh_per_second=4, screen=True) as live:
        while True:
            updates = brain.get_node_updates()
            
            if random.random() > 0.8:
                node_id = random.randint(0, 9)
                system_logs.append(f"Node-{node_id} completed sector scan.")
            
            dashboard_content = create_dashboard(updates, system_logs)
            live.update(dashboard_content)
            time.sleep(0.1)

if __name__ == "__main__":
    launch()