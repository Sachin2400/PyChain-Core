from core.blockchain import Blockchain

def run_pychain():
    print("Starting PyChain...")
    my_coin = Blockchain()
    
    # 1. Add some fake transactions
    my_coin.add_transaction(sender="Alice", recipient="Bob", amount=50)
    my_coin.add_transaction(sender="Bob", recipient="Charlie", amount=15)
    
    # 2. Mine the block!
    print("Mining block 1... (solving proof of work)")
    mined_block = my_coin.mine()
    
    print(f"\nSuccess! Block {mined_block.index} mined.")
    print(f"Winning Hash: {mined_block.hash}")
    print(f"Computations (Proof) required: {mined_block.proof}")
    
    # Let's do one more block
    my_coin.add_transaction(sender="Charlie", recipient="Alice", amount=5)
    print("\nMining block 2...")
    mined_block_2 = my_coin.mine()
    
    print(f"Success! Block {mined_block_2.index} mined.")
    print(f"Winning Hash: {mined_block_2.hash}")
    print(f"Computations (Proof) required: {mined_block_2.proof}")
    
if __name__ == "__main__":
    run_pychain()