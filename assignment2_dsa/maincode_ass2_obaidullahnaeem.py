### for each cricketer
class CricketerNode:
    def __init__(self, name):
        self.name = name
        self.next = None
        self.prev = None


class MatchNode:

    def __init__(self, match_id, date, location, team1_name, team2_name):
### 1 id of match
### 2 date of match
### 3 location of match
### 4 winner of match
### 5 team1 name
### 6 team2 name
### 7 team1 players
### 8 team2 players
### 9 next match
### 10 prev match
        self.match_id   = match_id      ## "PSL1-1"
        self.date       = date          ## "2/2/2023"
        self.location   = location      ## "Pakistan"
        self.winner     = None          ## set baad mein
        self.team1_name = team1_name    ## "Lahore Qalandars"
        self.team2_name = team2_name    ## "Karachi Kings"
        self.team1      = None          ## CricketList aayegi
        self.team2      = None          ## CricketList aayegi
        self.next       = None
        self.prev       = None


class CricketList:
    def __init__(self):
        self.head  = None
        self.tail  = None
        self.count = 0

    def add_player(self, name):
        new_node = CricketerNode(name)

        ## case 1 - list khaali hai
        if self.head is None:
            self.head =new_node
            self.tail=new_node
            new_node.next= self.head
            new_node.prev= self.tail
            self.count+=1
            return

        ## case 2 - already exist
        current = self.head
        for i in range(self.count):
            if current.name == name:
                print(f"{name} already in team")
                return
            current = current.next

        ## case 3 - sorted position dhundo
        current = self.head
        for i in range(self.count):

            if new_node.name < current.name:    ## explained below

                ## case 3a - insert at start 
                if current == self.head:
                    new_node.next  = self.head
                    new_node.prev  = self.tail
                    self.head.prev = new_node
                    self.tail.next = new_node
                    self.head      = new_node
                    self.count += 1
                    return

                ## case 3b - insert in middle
                prev_node      = current.prev
                new_node.next  = current
                new_node.prev  = prev_node
                prev_node.next = new_node
                current.prev   = new_node
                self.count += 1
                return

            current = current.next

        ## case 4 - sabse bada naam - insert at tail
        new_node.next  = self.head
        new_node.prev  = self.tail
        self.tail.next = new_node
        self.head.prev = new_node
        self.tail      = new_node
        self.count += 1

    def delete_player(self, name):
        if self.head is None:
            print("Emoty Team")
            return

        current = self.head
        for i in range(self.count):

            if current.name == name:

                ## case 1 - sirf ek node
                if self.count == 1:
                    self.head  = None
                    self.tail  = None
                    self.count -= 1
                    return

                ## case 2 - head delete
                if current == self.head:
                    self.head      = self.head.next
                    self.head.prev = self.tail
                    self.tail.next = self.head
                    self.count -= 1
                    return

                ## case 3 - tail delete
                if current == self.tail:
                    self.tail      = self.tail.prev
                    self.tail.next = self.head
                    self.head.prev = self.tail
                    self.count -= 1
                    return

                ## case 4 - middle delete
                prev_node      = current.prev
                next_node      = current.next
                prev_node.next = next_node
                next_node.prev = prev_node
                self.count -= 1
                return

            current = current.next

        print(f"{name} not found in team")

    def find_player(self, name):
        current = self.head
        for i in range(self.count):
            if current.name == name:
                return True
            current = current.next
        return False

    def display(self):
        if self.head is None:
            print("  No players")
            return
        current = self.head
        for i in range(self.count):
            print(f"    {current.name}")
            current = current.next

### testings 
# if "babar" < "shaheen":
#     print("babar comes before shaheen")

class MatchDatabase:

    def __init__(self):
        self.head  = None
        self.tail  = None
        self.count = 0

    ## "PSL1-1" → (1, 1)  so we can sort properly
    def id(self, match_id):       ## match_id  "PSL1-10"

        parts      = match_id.split("-")    ## ["PSL1", "10"]
        league_str = parts[0]               ## "PSL1"
        match_num  = int(parts[1])          ## 10
        league_num = int(league_str[3:])    ## 1  from PSL1
        return (league_num, match_num)

    def add_match(self,match_id,date,location,team1_name,team2_name):
        new_node       = MatchNode(match_id,date,location,team1_name,team2_name)
        new_node.team1 = CricketList()
        new_node.team2 = CricketList()

        ## case 1 - list khaali hai
        if self.head is None:
            self.head      = new_node
            self.tail      = new_node
            new_node.next  = self.head
            new_node.prev  = self.tail
            self.count += 1
            return

        ## case 2 - already exist earlierly
        current = self.head
        for i in range(self.count):
            if current.match_id == match_id:
                print(f"{match_id} already exists")
                return
            current = current.next

        ## case 3 - sorted position dhundo
        current = self.head
        for i in range(self.count):

            if self.id(new_node.match_id) < self.id(current.match_id):
## (1,1)<(1,2) true   (2,1)<(1,10) false 
                ## case 3a - insert before head
                if current == self.head:
                    new_node.next  = self.head
                    new_node.prev  = self.tail
                    self.head.prev = new_node
                    self.tail.next = new_node
                    self.head      = new_node
                    self.count += 1
                    return

                ## case 3b - insert in middle
                prev_node      = current.prev
                new_node.next  = current
                new_node.prev  = prev_node
                prev_node.next = new_node
                current.prev   = new_node
                self.count += 1
                return

            current = current.next

        ## case 4 - sabse bada id - insert at tail
        new_node.next  = self.head
        new_node.prev  = self.tail
        self.tail.next = new_node
        self.head.prev = new_node
        self.tail      = new_node
        self.count += 1

    def delete_match(self, match_id):
        if self.head is None:
            print("Database is Empty")
            return

        current = self.head
        for i in range(self.count):

            if current.match_id == match_id:

                ## case 1 - sirf ek node
                if self.count == 1:
                    self.head  = None
                    self.tail  = None
                    self.count -= 1
                    return

                ## case 2 - head delete
                if current == self.head:
                    self.head      = self.head.next
                    self.head.prev = self.tail
                    self.tail.next = self.head
                    self.count -= 1
                    return

                ## case 3 - tail delete
                if current == self.tail:
                    self.tail      = self.tail.prev
                    self.tail.next = self.head
                    self.head.prev = self.tail
                    self.count -= 1
                    return

                ## case 4 - middle delete
                prev_node      = current.prev
                next_node      = current.next
                prev_node.next = next_node
                next_node.prev = prev_node
                self.count -= 1
                return

            current = current.next

        print(f"{match_id} not found")

    def find_match(self, match_id):
        if self.head is None:
            print("Database khaali hai")
            return None

        current = self.head
        for i in range(self.count):
            if current.match_id == match_id:
                return current
            current = current.next

        print(f"{match_id} not found")
        return None

    def add_cricketer(self, match_id, team_no, player_name):
        match = self.find_match(match_id)
        if match is None:
            return

        if team_no == 1:
            match.team1.add_player(player_name)
        elif team_no == 2:
            match.team2.add_player(player_name)
        else:
            print("Team number 1 ya 2 hona chahiye")

    def delete_cricketer(self, match_id, team_no, player_name):
        match = self.find_match(match_id)
        if match is None:
            return

        if team_no == 1:
            match.team1.delete_player(player_name)
        elif team_no == 2:
            match.team2.delete_player(player_name)
        else:
            print("Team number 1 ya 2 hona chahiye")

    def print_all(self):
        if self.head is None:
            print("Database khaali hai")
            return

        current = self.head
        for i in range(self.count):
            print(f"\nMatch ID  : {current.match_id}")
            print(f"Date      : {current.date}")
            print(f"Location  : {current.location}")
            print(f"Winner    : {current.winner}") 
            print(f"Team 1    : {current.team1_name}")
            current.team1.display()
            print(f"Team 2    : {current.team2_name}")
            current.team2.display()
            print("-" * 30)
            current = current.next

    def find_matches_by_cricketer(self, player_name):

            if self.head is None:
                print("Database khaali hai")
                return None

            result = MatchDatabase()    ## naya sorted doubly linked list

            current = self.head
            for i in range(self.count):

                ## team1 mein check karo
                if current.team1.find_player(player_name):
                    result.add_match(
                        current.match_id,
                        current.date,
                        current.location,
                        current.team1_name,
                        current.team2_name
                    )

                ## team2 mein check karo
                elif current.team2.find_player(player_name):
                    result.add_match(
                        current.match_id,
                        current.date,
                        current.location,
                        current.team1_name,
                        current.team2_name
                    )

                current = current.next

            if result.count == 0:
                print(f"{player_name} not found")
                return None

            return result


    def save_to_file(self, filename="matches.txt"):
        if self.head is None:
            print("Database khaali hai - kuch save nahi hoga")
            return

        file = open(filename, "w")

        current = self.head
        for i in range(self.count):

            ## line 1 - match ki basic info
            file.write(f"{current.match_id},{current.date},{current.location},{current.team1_name},{current.team2_name},{current.winner}\n")

            ## line 2 - team1 players comma separated
            team1_players = []
            node = current.team1.head
            for j in range(current.team1.count):
                team1_players.append(node.name)
                node = node.next
            file.write("TEAM1:" + ",".join(team1_players) + "\n")

            ## line 3 - team2 players comma separated
            team2_players = []
            node = current.team2.head
            for j in range(current.team2.count):
                team2_players.append(node.name)
                node = node.next
            file.write("TEAM2:" + ",".join(team2_players) + "\n")

            ## separator
            file.write("   \n")

            current = current.next

        file.close()
        print(f"Saved to {filename}")

    def load_from_file(self, filename="matches.txt"):
        try:
            file = open(filename, "r")
        except FileNotFoundError:
            print(f"{filename} nahi mila")
            return

        lines = file.readlines()
        file.close()

        i = 0
        while i < len(lines):

            line = lines[i].strip()

            ## separator skip karo
            if line == "---" or line == "":
                i += 1
                continue

            ## line 1 - match info
            parts      = line.split(",")
            match_id   = parts[0]
            date       = parts[1]
            location   = parts[2]
            team1_name = parts[3]
            team2_name = parts[4]
            winner     = parts[5]

            self.add_match(match_id, date, location, team1_name, team2_name)

            ## winner set karo
            match = self.find_match(match_id)
            if match and winner != "None":
                match.winner = winner

            ## line 2 - team1 players
            i += 1
            team1_line   = lines[i].strip()          ## "TEAM1:Babar,Fakhar"
            team1_data   = team1_line[6:]             ## "Babar,Fakhar"  - TEAM1: hata do
            if team1_data:
                team1_players = team1_data.split(",")
                for name in team1_players:
                    if name:
                        self.add_cricketer(match_id, 1, name)

            ## line 3 - team2 players
            i += 1
            team2_line   = lines[i].strip()          ## "TEAM2:Rizwan,Imad"
            team2_data   = team2_line[6:]             ## "Rizwan,Imad"
            if team2_data:
                team2_players = team2_data.split(",")
                for name in team2_players:
                    if name:
                        self.add_cricketer(match_id, 2, name)

            i += 1

        print(f"Loaded from {filename}")




def main():   ## test casses made by gpt 

    db = MatchDatabase()

    ## matches add karo
    db.add_match("PSL1-1",  "1/2/2023",  "Lahore",    "Lahore Qalandars", "Karachi Kings")
    db.add_match("PSL1-4",  "5/2/2023",  "Karachi",   "Multan Sultans",   "Peshawar Zalmi")
    db.add_match("PSL2-1",  "10/3/2023", "Rawalpindi", "Islamabad United", "Quetta Gladiators")

    ## same match dobara dalo - error aana chahiye
    db.add_match("PSL1-1",  "1/2/2023",  "Lahore",    "Lahore Qalandars", "Karachi Kings")

    ## players add karo
    db.add_cricketer("PSL1-1", 1, "Shaheen Afridi")
    db.add_cricketer("PSL1-1", 1, "Fakhar Zaman")
    db.add_cricketer("PSL1-1", 1, "Babar Azam")      ## alphabetically pehle - head banega
    db.add_cricketer("PSL1-1", 2, "Rizwan")
    db.add_cricketer("PSL1-1", 2, "Imad Wasim")
    db.add_cricketer("PSL1-1", 2, "Babar Azam")      ## Babar dono teams mein test

    db.add_cricketer("PSL2-1", 1, "Babar Azam")      ## Babar doosre match mein bhi
    db.add_cricketer("PSL2-1", 1, "Shadab Khan")
    db.add_cricketer("PSL2-1", 2, "Sarfaraz Ahmed")

    ## same player dobara dalo - error aana chahiye
    db.add_cricketer("PSL1-1", 1, "Fakhar Zaman")

    print("\n============ ALL MATCHES ============")
    db.print_all()

    ## find match test
    print("\n============ FIND MATCH ============")
    match = db.find_match("PSL1-4")
    if match:
        print(f"Mila: {match.match_id} - {match.date}")

    ## cricketer delete test
    print("\n============ DELETE CRICKETER ============")
    db.delete_cricketer("PSL1-1", 1, "Fakhar Zaman")
    db.print_all()

    ## match delete test
    print("\n============ DELETE MATCH ============")
    db.delete_match("PSL1-4")
    db.print_all()

    ## find matches by cricketer
    print("\n============ BABAR AZAM KE MATCHES ============")
    babar_matches = db.find_matches_by_cricketer("Babar Azam")
    if babar_matches:
        babar_matches.print_all()

    ## jo player exist nahi karta
    print("\n============ UNKNOWN PLAYER ============")
    db.find_matches_by_cricketer("Virat Kohli")


main()