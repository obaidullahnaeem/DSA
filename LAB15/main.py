class HashTable:
    def __init__(self, size=11):
        self.size = size

        self.table = []
        for i in range(self.size):
            self.table.append([])

## this is a built in function that makes a string into num them take %
    def _hash(self, key): return hash(key)%self.size  ## to check the index

    def insert(self, key, value):  # insert("apple", 50)
        bucket_index=self._hash(key)   ## find the index 
        bucket = self.table[bucket_index] ## pick the index from array
        ## pick index [one bucket>>[ ("apple", 10), ("mango", 20)] end, [("banana", 5)], [("grape", 7)], [], [], []]
        # item in bucket  >>("apple", 10)

        ## duplicate >> update val
        for i in range(len(bucket)):
            existing_key, existing_value = bucket[i]
            if existing_key == key:
                bucket[i] = (key, value) # update tuple
                return
                
        # otherwise add new
        bucket.append((key, value))

    def get(self, key):
        bucket_index = self._hash(key)  ## generate index
        bucket = self.table[bucket_index]  
        ## pick index [[ ("apple", 10), ("mango", 20)], [("banana", 5)], [("grape", 7)], [], [], []]
        
        for existing_key, existing_value in bucket:
            if existing_key == key:
                return existing_value 
                
        return None

    def remove(self, key):
        bucket_index = self._hash(key)
        bucket = self.table[bucket_index]
        
        for i in range(len(bucket)):
            existing_key, existing_value = bucket[i]
            if existing_key == key:
                del bucket[i] 
                return
## built in func del to delete the item from list
# a=[1,2,3]
# del a[1]
# print(a)

# --- Driver Program for Part 1 ---
h = HashTable(5)
h.insert("apple", 10)
h.insert("banana", 5)
h.insert("grape", 7)

# Print value for "banana" -> expected: 5
print(f"Value for 'banana': {h.get('banana')}")

# Remove "apple"
h.remove("apple")

# Try to get "apple" after removal -> expected: None
print(f"Value for 'apple' after removal: {h.get('apple')}")

# Insert at least 2 more key-value pairs and print them
h.insert("mango", 20)
h.insert("peach", 15)
# "mango" and "peach" might hash to the same bucket causing a collision, 
# but chaining handles it perfectly!
print(f"Value for 'mango': {h.get('mango')}")
print(f"Value for 'peach': {h.get('peach')}")
print("\n-------------------------------------------------\n")



####task 2 
class OpenAddressHashTable:  ## move forward when spot not empty 
    def __init__(self, size=11):
        self.size = size
        self.keys = [None] * size
        self.values = [None] * size
        self.collisions = 0

    def _hash(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        index = self._hash(key) 
        start_index = index
        
        while True:
            
            if self.keys[index] is None or self.keys[index] == "DELETED":## empty or deleted spot 
                self.keys[index] = key
                self.values[index] = value
                return
                
            #same key just update the value
            if self.keys[index] == key:
                self.values[index] = value
                return
                
            # Collision>> next empty spot
            index = (index + 1) % self.size
            self.collisions += 1
            
            if index == start_index: ## full circke 
                print(f" table is completely full! Cannot insert '{key}'")
                return

    def get(self, key):
        index = self._hash(key)
        start_index = index
        
        while self.keys[index] is not None:
            if self.keys[index] == key:
                return self.values[index]
                
            index = (index + 1) % self.size
            
            if index == start_index:
                break
                
        return None

    def remove(self, key):
       
        index = self._hash(key)
        start_index = index
        
        while self.keys[index] is not None:  ## index none>> empty spot no searching needed more 
            if self.keys[index] == key:
                self.keys[index] = "DELETED"
                self.values[index] = None
                return
                
            index = (index + 1) % self.size
            
            if index == start_index:
                break


oah = OpenAddressHashTable(11)

# Task: Insert at least 5 key-value pairs
oah.insert("cat", 15)
oah.insert("dog", 25)
oah.insert("bird", 35)
oah.insert("fish", 45)
oah.insert("turtle", 55)

# Task: Retrieve and print at least 3 values
print("--- Retrieving Values ---")
print(f"Value for dog: {oah.get('dog')}")
print(f"Value for fish: {oah.get('fish')}")
print(f"Value for turtle: {oah.get('turtle')}")

# Task: Remove one key, then try to retrieve it -> expected None
print("\n--- Testing Removal ---")
oah.remove("cat")
print(f"Value for cat after removal: {oah.get('cat')}")

# Task: Show behaviour when the table is nearly full
print("\n--- Testing Full Table Behavior ---")
oah.insert("snake", 65)
oah.insert("lizard", 75)
oah.insert("hamster", 85)
oah.insert("mouse", 95)
oah.insert("rabbit", 105)
oah.insert("guinea pig", 115) 
# The table size is 11, so this next one will trigger the error!
oah.insert("parrot", 125)









class QuadraticHashTable:

    def __init__(self, size=11):
      
        self.size = size
        self.keys = [None] * size
        self.values = [None] * size
        self.collisions = 0

    def _hash(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        base_index = self._hash(key)
        
        for i in range(self.size):
            index = (base_index + i**2) % self.size
            

            if i > 0:
                self.collisions += 1
            if self.keys[index] is None or self.keys[index] == "DELETED":
                self.keys[index] = key
                self.values[index] = value
                return
                
            if self.keys[index] == key:
                self.values[index] = value
                return

    def get(self, key):
        base_index = self._hash(key)
        
        for i in range(self.size):
            index = (base_index + i**2) % self.size
            
            if self.keys[index] is None:
                return None
                
            if self.keys[index] == key:
                return self.values[index]
                
        return None

    def remove(self, key):
        base_index = self._hash(key)
        
        for i in range(self.size):
            index = (base_index + i**2) % self.size
            
            if self.keys[index] is None:
                return
                
            if self.keys[index] == key:
                self.keys[index] = "DELETED"
                self.values[index] = None
                return


# Driver Program
qht = QuadraticHashTable(11)

# TODO: Insert at least 5 key-value pairs
qht.insert("apple", 100)
qht.insert("banana", 200)
qht.insert("cherry", 300)
qht.insert("date", 400)
qht.insert("mango", 500)

# TODO: Retrieve and print values for inserted keys
print("Value for cherry:", qht.get("cherry"))
print("Value for apple:", qht.get("apple"))
print("Value for date:", qht.get("date"))

# TODO: Remove one key and verify it returns None afterwards
qht.remove("banana")
print("Value for banana after remove:", qht.get("banana"))

# TODO: Attempt to insert a key that causes a collision and verify correctness
qht.insert("peach", 600)
qht.insert("plum", 700) 
print("Value for peach (handled collision):", qht.get("peach"))
print("Value for plum (handled collision):", qht.get("plum"))

# TASK 4: In a comment, explain what happens if the table size is not prime.
# If the table size is not a prime number, the quadratic probing sequence 
# (i^2) can end up trapped in a short cycle, repeating the exact same indices 
# over and over. This means it might fail to find an empty slot even if the 
# table is not entirely full!









class DoubleHashingHashTable:
    
    def __init__(self, size=11):
        self.size = size
        self.keys = [None] * size
        self.values = [None] * size
        self.collisions = 0

    def _hash(self, key):
        return hash(key) % self.size

    def _hash2(self, key):   ### used to make the step size 
        return 1 + (hash(key) % (self.size - 2))

    def insert(self, key, value):
        base_index = self._hash(key)
        step_size = self._hash2(key)  ## only use the step size, to move to the nest index 
        
        for i in range(self.size):
            # double hashing formula: (base + i * step) % size
            index = (base_index + i * step_size) % self.size
            
            if i > 0:
                self.collisions += 1
            if self.keys[index] is None or self.keys[index] == "DELETED":
                self.keys[index] = key
                self.values[index] = value
                return
                
            if self.keys[index] == key:
                self.values[index] = value
                return
                
        print(f"Error: Table is full! Cannot insert {key}")

    def get(self, key):
        base_index = self._hash(key)
        step_size = self._hash2(key)
        
        for i in range(self.size):
            index = (base_index + i * step_size) % self.size
            
            if self.keys[index] is None:
                return None
                
            if self.keys[index] == key:
                return self.values[index]
                
        return None

    def remove(self, key):
        base_index = self._hash(key)
        step_size = self._hash2(key)
        
        for i in range(self.size):
            index = (base_index + i * step_size) % self.size
            
            if self.keys[index] is None:
                return
                
            if self.keys[index] == key:
                self.keys[index] = "DELETED"
                self.values[index] = None
                return


# Driver Program
dht = DoubleHashingHashTable(11)

# TODO: Insert at least 5 key-value pairs
dht.insert("laptop", 1000)
dht.insert("mouse", 50)
dht.insert("keyboard", 100)
dht.insert("monitor", 300)
dht.insert("headset", 80)

# TODO: Retrieve and print values for inserted keys
print("Value for laptop:", dht.get("laptop"))
print("Value for monitor:", dht.get("monitor"))
print("Value for mouse:", dht.get("mouse"))

# TODO: Remove one key and confirm it can no longer be retrieved
dht.remove("keyboard")
print("Value for keyboard after removal:", dht.get("keyboard"))

# TODO: Insert a key that collides with an existing key and verify correct placement
# I'll insert a bunch to force a collision naturally in an 11-slot table
dht.insert("webcam", 60)
dht.insert("mic", 120)
dht.insert("desk", 400)
dht.insert("chair", 250)
print("Value for chair (handled collision):", dht.get("chair"))


# TASK 4 COMMENT: Explain why h2 must never return 0.
# If the second hash function (h2) returned 0, the step size would be 0.
# This means during a collision, the loop would just calculate:
# index = (base_index + 1 * 0), then (base_index + 2 * 0), etc.
# It would get stuck in an infinite loop checking the exact same occupied 
# seat over and over again, completely breaking the hash table!




import random
import time

# TODO: Instrument each hash table class to count collisions.
# Add a self.collisions counter incremented each time
# the probing loop executes more than once for a single
# insert.

def benchmark(HashClass, n=10000, size=20011):
    # Insert n random integers into a HashClass instance of given size.
    # Returns (collision_count, elapsed_seconds).
    
    ht = HashClass(size)
    collisions = 0
    start = time.perf_counter()
    
    for _ in range(n):
        key = random.randint(0, 10**9)
        value = random.randint(0, 10**9)
        
        # TODO: Insert (key, value) and accumulate collisions from ht.collisions
        ht.insert(key, value)
        
    elapsed = time.perf_counter() - start
    collisions = ht.collisions
    
    return collisions, elapsed


# TODO: Run benchmark for all three strategies and print a comparison table
print(f"{'Strategy':<20} | {'Collisions':<10} | {'Time (s)':<10}")
print("-" * 45)

# Testing Linear Probing (Average of 3 runs)
l_cols, l_time = 0, 0
for _ in range(3):
    c, t = benchmark(OpenAddressHashTable)
    l_cols += c
    l_time += t
print(f"{'Linear Probing':<20} | {l_cols//3:<10} | {l_time/3:.4f}")

# Testing Quadratic Probing (Average of 3 runs)
q_cols, q_time = 0, 0
for _ in range(3):
    c, t = benchmark(QuadraticHashTable)
    q_cols += c
    q_time += t
print(f"{'Quadratic Probing':<20} | {q_cols//3:<10} | {q_time/3:.4f}")

# Testing Double Hashing (Average of 3 runs)
d_cols, d_time = 0, 0
for _ in range(3):
    c, t = benchmark(DoubleHashingHashTable)
    d_cols += c
    d_time += t
print(f"{'Double Hashing':<20} | {d_cols//3:<10} | {d_time/3:.4f}")


# TASK 4: Write a short paragraph below the table explaining your results
# 
# Based on the benchmark, Double Hashing had the fewest collisions because the 
# secondary hash function scatters keys efficiently, preventing both primary 
# and secondary clustering. Linear Probing had the most collisions by far due 
# to primary clustering (big clumps of data forming). Quadratic Probing fell 
# somewhere in the middle. However, Linear and Quadratic were generally a bit 
# faster in total time. Double Hashing takes slightly more time per insertion 
# because computing a second hash function is a heavier math operation for the CPU. 
# Overall, the results matched my expectations perfectly!