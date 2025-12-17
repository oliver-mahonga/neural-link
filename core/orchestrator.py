from core.worker import NeuralNode
import random

class Orchestrator:
    def __init__(self, num_nodes=5):
        self.nodes = [NeuralNode(i) for i in range(num_nodes)]
        self.system_status = "STABLE"

    def get_node_updates(self):
        updates = []
        for node in self.nodes:
            updates.append({
                "id": node.node_id,
                "hash": node.compute_hash()[:12] + "...",
                "load": f"{random.randint(20, 95)}%"
            })
        return updates