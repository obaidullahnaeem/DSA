class SocialNetwork:
    def __init__(self):
        # The dictionary that will hold users as keys and a list of friends as values
        self.network = {}

    def add_user(self, user): ## add in dict 
        if user not in self.network:
            self.network[user] = []

    def add_connection(self, user1, user2):
        ## check if present in dic
        self.add_user(user1)
        self.add_user(user2)
        
        if user2 not in self.network[user1]:
            self.network[user1].append(user2)
        if user1 not in self.network[user2]:
            self.network[user2].append(user1)

    def remove_connection(self, user1, user2):
        if user1 in self.network and user2 in self.network[user1]:
            self.network[user1].remove(user2)  ### .remove built in func for list 
            self.network[user2].remove(user1)
## {
#   "Alice":   ["Bob", "Charlie"],
#   "Bob":     ["Alice", "Diana", "Eve"],
#   "Charlie": ["Alice", "Eve"],
#   "Diana":   ["Bob"],
#   "Eve":     ["Bob", "Charlie"]
# }




    def dfs(self, start_user, visited=None):
        if visited is None:
            visited = set()  ### set : not alloww duplicates 
        
        if start_user not in visited:
            print(start_user, end=" ")
            visited.add(start_user)
            # Recursively visit all friends
            for friend in self.network.get(start_user, []):  ## get to find friends
                ## get assign empty list if empty if nothing there 
                self.dfs(friend, visited)

    def bfs(self, start_user):
        visited = {start_user}
        queue = [start_user]
        
        while queue:
            current_user = queue.pop(0) 
            print(current_user, end=" ")
            
            for friend in self.network.get(current_user, []):
                if friend not in visited:
                    visited.add(friend)
                    queue.append(friend)
