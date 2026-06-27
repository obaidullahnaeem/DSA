class SeparateChainingTable: ## bucket 
    
    def __init__(self, size):
        self.size = size
        # Create an array where every slot is an empty list
        self.table = []
        
        for i in range(self.size):
            self.table.append([])


    def hash_function(self, key):
        return key % self.size


    def insert(self, key):
        index = self.hash_function(key)
        
        # We don't care if there is a collision!
        # We just append the key to the list at that index.
        self.table[index].append(key)
        
        print(f"Inserted {key} into bucket at index {index}")


    def display(self):
        print("\n--- Separate Chaining ---")
        for i in range(self.size):
            print(f"Index {i} : {self.table[i]}")


# Run it
chain_ht = SeparateChainingTable(7)
chain_ht.insert(10)
chain_ht.insert(17) # 17 % 7 = 3
chain_ht.insert(24) # 24 % 7 = 3 (Collision! But it just appends)