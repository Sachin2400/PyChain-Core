from flask import Flask, jsonify, request
from core.blockchain import Blockchain
import uuid

# 1. Initialize the Node
app = Flask(__name__)

# Generate a globally unique address for this specific node
node_identifier = str(uuid.uuid4()).replace('-', '')

# Instantiate our Blockchain
pychain = Blockchain()

@app.route('/mine', methods=['GET'])
def mine_block():
    """
    Endpoint to trigger the mining process.
    """
    # We run the proof of work algorithm to get the next proof...
    block = pychain.mine()
    
    if not block:
        return jsonify({"message": "No transactions to mine!"}), 400

    response = {
        'message': "New Block Forged successfully!",
        'index': block.index,
        'transactions': block.transactions,
        'proof': block.proof,
        'previous_hash': block.previous_hash,
        'hash': block.hash
    }
    return jsonify(response), 200

@app.route('/transactions/new', methods=['POST'])
def new_transaction():
    """
    Endpoint to add a new transaction to the waiting pool.
    Expected JSON: {"sender": "address1", "recipient": "address2", "amount": 5}
    """
    values = request.get_json()

    # Check that the required fields are in the POST data
    required = ['sender', 'recipient', 'amount']
    if not all(k in values for k in required):
        return 'Missing values', 400

    # Create a new transaction
    index = pychain.add_transaction(values['sender'], values['recipient'], values['amount'])
    
    response = {'message': f'Transaction will be added to Block {index}'}
    return jsonify(response), 201

@app.route('/chain', methods=['GET'])
def full_chain():
    """
    Endpoint to return the full blockchain data.
    """
    # We format the blocks into dictionaries so Flask can convert them to JSON
    chain_data = []
    for block in pychain.chain:
        chain_data.append({
            'index': block.index,
            'timestamp': block.timestamp,
            'transactions': block.transactions,
            'proof': block.proof,
            'previous_hash': block.previous_hash,
            'hash': block.hash
        })
        
    response = {
        'chain': chain_data,
        'length': len(chain_data),
    }
    return jsonify(response), 200

if __name__ == '__main__':
    # Start the server on port 5000
    app.run(host='0.0.0.0', port=5000)