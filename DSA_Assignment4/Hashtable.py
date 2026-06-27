class Item:
    """A simple class to hold key-value pairs for the HashMap."""
    def __init__(self, key, value):
        self.key = key  ## suppose>>> (key,val)  (apple,0)
        self.value = value

class HashMap:
    def __init__(self, capacity=8):
       
        self.size = 0
        self.capacity = capacity
        self.table = [[] for _ in range(self.capacity)]

    def hash_function(self, key):  ## hash func to generate the index form key
        return hash(key) % self.capacity

    def put(self, key, value):
       
        index = self.hash_function(key)  ## index generate from key
        bucket = self.table[index]  ## find the bucket or index in main table 

        for item in bucket:  ## already there  then update
            if item.key == key:
                item.value = value  # Update 
                return
        
        bucket.append(Item(key, value))
        self.size += 1

    def get(self, key):
        index = self.hash_function(key)
        bucket = self.table[index]

        for item in bucket:
            if item.key == key:
                return item  # Return the Item object if found
        
        return None  #if not found

    def get_all_keys(self):
        
        keys = []
        for bucket in self.table:
            for item in bucket:
                keys.append(item.key)
        return keys


class SpellChecker:
    def __init__(self, word_list_file):
        self.word_map = HashMap(capacity=20000) 
        
        try:
            with open(word_list_file, 'r') as file:
                for line in file:
                    word = line.strip().lower()
                    if word:
                        self.word_map.put(word, 0)
        except FileNotFoundError:
            print(f"Error: Could not find {word_list_file}")

    def edit_distance(self, word1, word2): ### correct word having minimum distance with the incorrect word
        m = len(word1) 
        n = len(word2) 
        d = [[0] * (n + 1) for _ in range(m + 1)] 
        
        for i in range(m + 1): 
            d[i][0] = i 
        for j in range(n + 1): 
            d[0][j] = j 
            
        for j in range(1, n + 1): 
            for i in range(1, m + 1): 
                if word1[i - 1] == word2[j - 1]: 
                    d[i][j] = d[i - 1][j - 1] 
                else: 
                    d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + 1)
        return d[m][n]

    def check_spelling(self, doc_file): ## clean , check and compare with dic
        misspelled_words = []   ## seprate the bad words 
        try:
            with open(doc_file, 'r') as file:
                for line in file:
                    words = line.strip().split()
                    for word in words:
                        clean_word = word.strip(".,!?\"';:()").lower()
                        if clean_word and self.word_map.get(clean_word) is None:
                            misspelled_words.append(clean_word)

            ## run the  suggest_spelling() func               
            for bad_word in set(misspelled_words): #avoid duplicate checks , using built in func set()
                suggestion = self.suggest_spelling(bad_word)
                print(f"Misspelled: '{bad_word}' -> Suggestion: '{suggestion}'")
                
        except FileNotFoundError:
            print(f"Error: Could not find {doc_file}")

    def suggest_spelling(self, misspelled_word):
        closest_word = None
        min_distance = float('inf')
        
        # We need to compare against every valid word in our hash map
        all_correct_words = self.word_map.get_all_keys() 
        
        for correct_word in all_correct_words:
            dist = self.edit_distance(misspelled_word, correct_word)
            if dist < min_distance:
                min_distance = dist
                closest_word = correct_word
                
        




if __name__ == "__main__":
    print("--- Testing HashMap (Task 05) ---")
    hash_map = HashMap()
    hash_map.put("foo", 1)
    hash_map.put("bar", 2)
    hash_map.put("baz", 3)
    
    item = hash_map.get("foo")
    print(f"item.value: {item.value}")  # Expected: 1
    print(f"item.key: {item.key}")      # Expected: foo
    print(f"bar value: {hash_map.get('bar').value}") # Expected: 2
    print(f"baz value: {hash_map.get('baz').value}") # Expected: 3
    
    hash_map.put("foo", 4)
    print(f"foo new value: {hash_map.get('foo').value}") # Expected: 4
    
    qux = hash_map.get("qux")
    print(f"qux value: {qux}") # Expected: None

    print("\n--- Testing SpellChecker (Tasks 06-08) ---")
    print("Loading dictionary from words.txt...")
    checker = SpellChecker("words.txt")
    
    print("Checking doc.txt for typos...\n")
    checker.check_spelling("doc.txt")