from main import SocialNetwork

if __name__ == "__main__":
    # 1. Initialize the social network
    fb = SocialNetwork()

    # 2. Add connections (this will automatically add the users due to your logic)
    print("--- Setting up the Social Network ---")
    fb.add_connection("Alice", "Bob")
    fb.add_connection("Alice", "Charlie")
    fb.add_connection("Bob", "David")
    fb.add_connection("Bob", "Eve")
    fb.add_connection("Charlie", "Frank")
    fb.add_connection("Eve", "Frank") # Creates a loop to make traversals interesting
    print("Connections added successfully.\n")

    # Let's peek at the raw dictionary to ensure it looks right
    print("--- Current Network Dictionary ---")
    for user, friends in fb.network.items():
        print(f"{user}'s friends: {friends}")
    print("\n")

    # 3. Test Depth-First Search (DFS)
    # DFS goes deep down one branch before backing up. 
    print("--- Testing DFS (Starting from Alice) ---")
    print("Expected: Alice goes to Bob, Bob goes to David, then back to Eve, Eve to Frank, back to Charlie...")
    print("Actual Output: ", end="")
    fb.dfs("Alice")
    print("\n\n")

    # 4. Test Breadth-First Search (BFS)
    # BFS explores all immediate friends first, then friends of friends.
    print("--- Testing BFS (Starting from Alice) ---")
    print("Expected: Alice visits immediate friends (Bob, Charlie) first, then their friends (David, Eve, Frank).")
    print("Actual Output: ", end="")
    fb.bfs("Alice")
    print("\n\n")

    # 5. Test Removing a Connection
    print("--- Testing Remove Connection ---")
    print("Bob and Eve had a falling out. Removing their connection...")
    fb.remove_connection("Bob", "Eve")
    
    # Verify the removal
    print(f"Bob's friends now: {fb.network.get('Bob')}")
    print(f"Eve's friends now: {fb.network.get('Eve')}")