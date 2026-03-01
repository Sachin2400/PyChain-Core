import hashlib
import time
import json
from typing import List, Dict, Any

class Block:
    """
    Represents a single block in the blockchain.
    """
    def __init__(self, index: int, previous_hash: str, transactions: List[Dict[str, Any]], proof: int):
        self.index: int = index
        self.timestamp: float = time.time()
        self.transactions: List[Dict[str, Any]] = transactions
        self.previous_hash: str = previous_hash
        self.proof: int = proof  # The "math problem" solved by miners
        
        # Calculate the hash upon initialization
        self.hash: str = self.calculate_hash()

    def calculate_hash(self) -> str:
        """
        Creates a SHA-256 hash of a Block by converting its contents into a JSON string.
        """
        block_content = {
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": self.transactions,
            "previous_hash": self.previous_hash,
            "proof": self.proof
        }
        
        block_string = json.dumps(block_content, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

    def __repr__(self) -> str:
        return f"<Block {self.index} | Hash: {self.hash[:10]}...>"