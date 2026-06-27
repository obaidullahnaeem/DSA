class CricketerNode:  ## individual playyer 
    def __init__(self, name):
        self.name =name
        self.next =None
## same as last  assignment
    
class PlayerList:   ## team of player 
    def __init__(self):
        self.head =None
        self.tail =None 
        self.count=0

    def add_player(self, name):
        new=CricketerNode(name)  ## individual player node created
        if self.head is None:
            self.head =self.tail=new
            self.count +=1
        else:
            self.tail.next =new
            self.tail =new
            self.count +=1

    def delete_player(self, name):
        if self.head is None:
            return
        if self.head.name ==name:
            self.head =self.head.next
            self.count -=1
            return
        current =self.head
        while current.next:
            if current.next.name ==name:
                current.next =current.next.next
                self.count -=1
                return
            current =current.next
        

    def find_player(self, name):
        current =self.head
        while current:
            if current.name ==name:
                return current
            current =current.next
        return None

    def print_players(self):
        current =self.head
        while current:
            print(current.name, end=" -> ")
            current =current.next
        print("None")

class MatchRecord:
    def __init__(self, match_id, team1_name, team2_name, date, winner, location):
        self.match_id =match_id        # e.g. "PSL2-1"
        self.team1_name = team1_name
        self.team2_name =team2_name
        self.team1_players =PlayerList()  # singly linked list
        self.team2_players =PlayerList()  # singly linked list
        self.date =date
        self.winner =winner
        self.location =location


class AVLNode:
    def __init__(self, match_record):
        self.match_id =match_record.match_id     # "PSL2-1" for transversing 
        self.record =match_record             ### whole record stored in node
        self.left =None
        self.right =None
        self.height =1


def height(node):
    return node.height if node else 0

def get_balance(node):
    if node:
        return height(node.left) - height(node.right)
    return 0

def update_height(node):
    if node:
        node.height =1 + max(height(node.left), height(node.right))

def rotate_right(z):
    y=z.left    
    z.left=y.right    
    y.right=z   
    update_height(z)
    update_height(y)
    return y  

def rotate_left(z):
    y=z.right   
    z.right=y.left  
    y.left=z    
    update_height(z)
    update_height(y)
    return y  


def compare_match_id(id1, id2):
    league1, num1 =id1.split("-")
    league2, num2 =id2.split("-")
    num1 =int(num1)
    num2 =int(num2)
      
    if league1 !=league2:
        if league1 < league2:
            return -1
        else:
            return 1
    
    if num1 !=num2:
        if num1 < num2:
            return -1
        else:
            return 1
    return 0


def insert(node, match_record):
    if node is None:
        return AVLNode(match_record)
    
    ## comparison for just inserting like bst
    cmp =compare_match_id(match_record.match_id, node.match_id)    
    if cmp < 0:  ## -1 small than node hence go left
        node.left =insert(node.left, match_record)
    elif cmp > 0:  ## +1 greater than node hence go right
        node.right =insert(node.right, match_record)
    else:
        return node    

## avl part starts here
    update_height(node)

    bf =get_balance(node)

    # LL
    if bf ==2 and get_balance(node.left) >=0:
        return rotate_right(node)

    # LR
    if bf ==2 and get_balance(node.left) < 0:
        node.left =rotate_left(node.left)
        return rotate_right(node)

    # RR    
    if bf ==-2 and get_balance(node.right) <=0:
        return rotate_left(node)

    # RL
    if bf ==-2 and get_balance(node.right) > 0:
        node.right =rotate_right(node.right)
        return rotate_left(node)

    return node

def find_match_avl(node, match_id):   ### rooot and match id 
    if node is None:
        return None                          # not found
    cmp =compare_match_id(match_id, node.match_id)
    
    if cmp < 0:
        return find_match_avl(node.left, match_id)   # go left
    elif cmp > 0:
        return find_match_avl(node.right, match_id)  # go right
    else:
        return node.record                        # found, return full record

def get_min_node(node):
    current =node
    while current.left:              # go all left>>  smallest
        current =current.left
    return current

def delete_match_avl(node, match_id):
    if node is None:
        return None                  # match not found

    cmp =compare_match_id(match_id, node.match_id)

    if cmp < 0:
        node.left =delete_match_avl(node.left, match_id)
    elif cmp > 0:
        node.right =delete_match_avl(node.right, match_id)
    else:                            # found the node to delete
        ### one child case , connect other side to parent
        if node.left is None:
            return node.right
        elif node.right is None:
            return node.left
        
        # right side smallest ,  or possible left side largest node
        successor =get_min_node(node.right)
        node.match_id =successor.match_id
        node.record =successor.record
        node.right =delete_match_avl(node.right, successor.match_id)

    update_height(node)
    bf =get_balance(node)

    if bf ==2 and get_balance(node.left) >=0:
        return rotate_right(node)
    if bf ==2 and get_balance(node.left) < 0:
        node.left =rotate_left(node.left)
        return rotate_right(node)
    if bf ==-2 and get_balance(node.right) <=0:
        return rotate_left(node)
    if bf ==-2 and get_balance(node.right) > 0:
        node.right =rotate_right(node.right)
        return rotate_left(node)

    return node

def IsBSTBalanced(node):
    if node is None:
        return True                      # empty tree is balanced
    
    bf =get_balance(node)
    
    if abs(bf) > 1:  ### absolute value make neg posi
        return False                     # this node is unbalanced
    
    left_balanced =IsBSTBalanced(node.left)    # check left subtree
    right_balanced =IsBSTBalanced(node.right)  # check right subtree
    
    return left_balanced and right_balanced        # both must be balanced

def BalanceTree(node):
    if node is None:
        return None
    
    # postorder start from leaf to root
    node.left =BalanceTree(node.left)
    node.right =BalanceTree(node.right)
    
    #  fix current node
    update_height(node)
    bf =get_balance(node)
    
    # LL
    if bf ==2 and get_balance(node.left) >=0:
        return rotate_right(node)
    
    # LR
    if bf ==2 and get_balance(node.left) < 0:
        node.left =rotate_left(node.left)
        return rotate_right(node)
    
    # RR
    if bf ==-2 and get_balance(node.right) <=0:
        return rotate_left(node)
    
    # RL
    if bf ==-2 and get_balance(node.right) > 0:
        node.right =rotate_right(node.right)
        return rotate_left(node)
    
    return node

def inorder(root):
    if root is None:
        return
    inorder(root.left)
    print(f"{root.match_id}(bf={get_balance(root)})", end=" ")
    inorder(root.right)


# print("PSL2-1" < "PSL2-2")  # True
# print("PSL2-10" < "PSL2-2") # True (
# print("PSL1-10" < "PSL2-10") # False
# print("PSL2-10" > "PSL1-10")  # True


def save_to_file(node, file):
    if node is None:
        return
    r =node.record
    
    # write current node first (preorder)
    file.write(f"{r.match_id},{r.team1_name},{r.team2_name},{r.date},{r.winner},{r.location}\n")
    
    # write team1 players
    current =r.team1_players.head
    while current:
        file.write(f"T1,{current.name}\n")
        current =current.next
    
    # write team2 players
    current =r.team2_players.head
    while current:
        file.write(f"T2,{current.name}\n")
        current =current.next
    
    file.write("END\n")           # marks end of this match
    
    save_to_file(node.left, file)
    save_to_file(node.right, file)

def save_avl(root, filename="matches.txt"):
    with open(filename, "w") as file:
        save_to_file(root, file)
    print("Saved successfully")

def load_avl(filename="matches.txt"):
    root =None
    try:
        with open(filename, "r") as file:
            lines =file.readlines()
        
        i =0
        while i < len(lines):
            line =lines[i].strip()
            
            if line =="END" or line =="":
                i +=1
                continue
            
            parts =line.split(",")
            match_id, t1, t2, date, winner, location =parts
            record =MatchRecord(match_id, t1, t2, date, winner, location)
            i +=1
            
            while i < len(lines) and lines[i].strip() !="END":
                pline =lines[i].strip().split(",")
                if pline[0] =="T1":
                    record.team1_players.add_player(pline[1])
                elif pline[0] =="T2":
                    record.team2_players.add_player(pline[1])
                i +=1
            
            root =insert(root, record)   # insert back into AVL
        
        print("Loaded successfully")
    except FileNotFoundError:
        print("No saved file found, starting fresh")
    
    return root


class DLLNode:
    def __init__(self, record):
        self.record =record
        self.next =None
        self.prev =None

class DoublyLinkedList:
    def __init__(self):
        self.head =None
        self.tail =None

    def insert_sorted(self,record):
        new =DLLNode(record)
        if self.head is None:
            self.head =self.tail=new
            return
        current =self.head
        while current:
            if compare_match_id(record.match_id, current.record.match_id) < 0:
                new.next =current
                new.prev =current.prev
                if current.prev:
                    current.prev.next =new
                else:
                    self.head =new
                current.prev=new
                return
            current =current.next
        new.prev =self.tail
        self.tail.next =new
        self.tail =new

    def print_all(self):
        current =self.head
        while current:
            r =current.record
            print(f"{r.match_id} | {r.team1_name} vs {r.team2_name} | {r.date}")
            current =current.next


class MatchDatabase:
    def __init__(self):
        self.root =None

    def add_match(self, match_id, team1_name, team2_name, date, winner, location):
        if find_match_avl(self.root, match_id):
            print(f"Match {match_id} already exists")
            return
        record =MatchRecord(match_id, team1_name, team2_name, date, winner, location)
        self.root =insert(self.root, record)
        print(f"Match {match_id} added")

    def delete_match(self, match_id):
        if not find_match_avl(self.root, match_id):
            print(f"Match {match_id} not found")
            return
        self.root =delete_match_avl(self.root, match_id)
        print(f"Match {match_id} deleted")

    def find_match(self, match_id):
        result =find_match_avl(self.root, match_id)
        if not result:
            print(f"Match {match_id} not found")
        return result

    def print_all(self):
        if self.root is None:
            print("No matches")
            return
        self._print_inorder(self.root)

    def _print_inorder(self, node):
        if node is None:
            return
        self._print_inorder(node.left)
        r =node.record
        print(f"\nMatch   : {r.match_id}")
        print(f"Teams   : {r.team1_name} vs {r.team2_name}")
        print(f"Date    : {r.date}")
        print(f"Location: {r.location}")
        print(f"Winner  : {r.winner}")
        print(f"Team1   : ", end=""); r.team1_players.print_players()
        print(f"Team2   : ", end=""); r.team2_players.print_players()
        self._print_inorder(node.right)

    def add_cricketer(self, match_id, team_number, player_name):
        record =find_match_avl(self.root, match_id)
        if not record:
            print(f"Match {match_id} not found")
            return
        if team_number ==1:
            if record.team1_players.find_player(player_name):
                print(f"{player_name} already in team 1")
                return
            record.team1_players.add_player(player_name)
        else:
            if record.team2_players.find_player(player_name):
                print(f"{player_name} already in team 2")
                return
            record.team2_players.add_player(player_name)
        print(f"{player_name} added to team {team_number}")

    def delete_cricketer(self, match_id, team_number, player_name):
        record =find_match_avl(self.root, match_id)
        if not record:
            print(f"Match {match_id} not found")
            return
        if team_number ==1:
            record.team1_players.delete_player(player_name)
        else:
            record.team2_players.delete_player(player_name)
        print(f"{player_name} removed from team {team_number}")

    def find_matches_by_cricketer(self, name):
        result =DoublyLinkedList()
        self._search_cricketer(self.root, name, result)
        if result.head is None:
            print(f"{name} not found in any match")
            return None
        return result

    def _search_cricketer(self, node, name, result):
        if node is None:
            return
        self._search_cricketer(node.left, name, result)
        r =node.record
        if r.team1_players.find_player(name) or r.team2_players.find_player(name):
            result.insert_sorted(r)
        self._search_cricketer(node.right, name, result)

    def is_balanced(self):
        return IsBSTBalanced(self.root)

    def balance_tree(self):
        self.root =BalanceTree(self.root)
        print("Tree balanced")

    def save(self, filename="matches.txt"):
        save_avl(self.root, filename)

    def load(self, filename="matches.txt"):
        self.root =load_avl(filename)


def main():
    db =MatchDatabase()
    db.load()

    print("\n=====ADD MATCHES =====")
    db.add_match("PSL1-1", "Lahore Qalandars",  "Karachi Kings",     "1/2/2023",  "Lahore Qalandars", "Lahore")
    db.add_match("PSL1-4", "Multan Sultans",    "Peshawar Zalmi",    "5/2/2023",  "Multan Sultans",   "Karachi")
    db.add_match("PSL2-1", "Islamabad United",  "Quetta Gladiators", "10/3/2023", "Islamabad United", "Rawalpindi")
    db.add_match("PSL1-1", "Lahore Qalandars",  "Karachi Kings",     "1/2/2023",  "Lahore Qalandars", "Lahore")

    print("\n=====ADD CRICKETERS =====")
    db.add_cricketer("PSL1-1", 1, "Shaheen Afridi")
    db.add_cricketer("PSL1-1", 1, "Fakhar Zaman")
    db.add_cricketer("PSL1-1", 1, "Babar Azam")
    db.add_cricketer("PSL1-1", 2, "Rizwan")
    db.add_cricketer("PSL1-1", 2, "Imad Wasim")
    db.add_cricketer("PSL1-1", 1, "Fakhar Zaman")
    db.add_cricketer("PSL2-1", 1, "Babar Azam")
    db.add_cricketer("PSL2-1", 1, "Shadab Khan")
    db.add_cricketer("PSL2-1", 2, "Sarfaraz Ahmed")

    print("\n=====ALL MATCHES =====")
    db.print_all()

    print("\n=====FIND MATCH =====")
    db.find_match("PSL1-4")

    print("\n=====DELETE CRICKETER =====")
    db.delete_cricketer("PSL1-1", 1, "Fakhar Zaman")

    print("\n=====ALL MATCHES AFTER CRICKETER DELETE =====")
    db.print_all()

    print("\n=====DELETE MATCH =====")
    db.delete_match("PSL1-4")

    print("\n=====ALL MATCHES AFTER MATCH DELETE =====")
    db.print_all()

    print("\n=====BABAR AZAM KE MATCHES =====")
    result =db.find_matches_by_cricketer("Babar Azam")
    if result:
        result.print_all()

    print("\n=====UNKNOWN PLAYER =====")
    db.find_matches_by_cricketer("Virat Kohli")

    print("\n=====IS BALANCED =====")
    print(db.is_balanced())

    print("\n=====BALANCE TREE =====")
    db.balance_tree()
    print(db.is_balanced())

    db.save()

main()