import hashlib
import time
from typing import List, Dict, Any, Optional
from core.block import Block

class Blockchain:
    """
    The core engine of PyChain. Manages the ledger, handles mining (Proof of Work), 
    and validates the integrity of the chain.
    """
    def __init__(self):
        self.chain: List[Block] = []
        self.unconfirmed_transactions: List[Dict[str, Any]] = []
        
        # Difficulty '4' means the hash must start with 4 zeros (e.g., 0000a4b7...)
        self.difficulty: int = 4 
        self.create_genesis_block()

    def create_genesis_block(self) -> None:
        genesis_block = Block(index=0, previous_hash="0" * 64, transactions=[], proof=0)
        self.chain.append(genesis_block)

    @property
    def last_block(self) -> Block:
        return self.chain[-1]

    def add_transaction(self, sender: str, recipient: str, amount: float) -> int:
        transaction = {
            "sender": sender,
            "recipient": recipient,
            "amount": amount,
            "timestamp": time.time()
        }
        self.unconfirmed_transactions.append(transaction)
        return self.last_block.index + 1

    def proof_of_work(self, block: Block) -> str:
        """
        The Mining Algorithm: Keeps guessing the 'proof' number until 
        the block's hash starts with the required number of zeros.
        """
        block.proof = 0
        computed_hash = block.calculate_hash()
        
        while not computed_hash.startswith('0' * self.difficulty):
            block.proof += 1
            computed_hash = block.calculate_hash()
            
        return computed_hash

    def mine(self) -> Optional[Block]:
        if not self.unconfirmed_transactions:
            return None # Nothing to mine

        last_block = self.last_block
        
        new_block = Block(
            index=last_block.index + 1,
            previous_hash=last_block.hash,
            transactions=self.unconfirmed_transactions,
            proof=0
        )

        # Miners go to work here!
        proof_hash = self.proof_of_work(new_block)
        
        new_block.hash = proof_hash
        self.chain.append(new_block)
        self.unconfirmed_transactions = []
        
        return new_block