import hashlib
import json
from time import time

class Block:
    def __init__(self, index, timestamp, data, previous_hash, nonce=0):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.compute_hash()

    def compute_hash(self):
        block_string = json.dumps({
            'index': self.index,
            'timestamp': self.timestamp,
            'data': self.data,
            'previous_hash': self.previous_hash,
            'nonce': self.nonce
        }, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()

class Blockchain:
    difficulty = 2

    def __init__(self):
        self.chain = []
        self.create_genesis_block()

    def create_genesis_block(self):
        genesis_block = Block(0, time(), {"info": "Genesis Block"}, "0")
        genesis_block.hash = self.proof_of_work(genesis_block)
        self.chain.append(genesis_block)

    def latest_block(self):
        return self.chain[-1]

    def proof_of_work(self, block):
        block.nonce = 0
        computed_hash = block.compute_hash()
        while not computed_hash.startswith('0' * Blockchain.difficulty):
            block.nonce += 1
            computed_hash = block.compute_hash()
        return computed_hash

    def add_block(self, data):
        index = len(self.chain)
        timestamp = time()
        previous_hash = self.latest_block().hash
        new_block = Block(index, timestamp, data, previous_hash)
        new_block.hash = self.proof_of_work(new_block)
        self.chain.append(new_block)

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i-1]
            if current.hash != current.compute_hash():
                return False
            if current.previous_hash != previous.hash:
                return False
        return True


if name == "__main__":
    blockchain = Blockchain()
    blockchain.add_block({"user_id": 1, "action": "login"})
    blockchain.add_block({"user_id": 2, "action": "update profile"})
    blockchain.add_block({"user_id": 3, "action": "transaction"})

    for block in blockchain.chain:
        print(f"Index: {block.index}, Data: {block.data}, Hash: {block.hash}")

    print("Is blockchain valid?", blockchain.is_chain_valid())
