import hashlib
import time
import random

class NeuralNode:
    def __init__(self, node_id):
        self.node_id = node_id

    def compute_hash(self):
        """Simulates solving a cryptographic puzzle."""
        nonce = random.randint(0, 10**6)
        data = f"NODE-{self.node_id}-{nonce}".encode()
        result = hashlib.sha256(data).hexdigest()
        time.sleep(random.uniform(0.1, 0.5)) # Simulate work
        return result