def bubble_sort(a):
    n = len(a)
    for p in range(n - 1):
        swapped = False
        for i in range(n - 1 - p):  ## 
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True
        if not swapped:
            break

def insertion_sort(a):
    n = len(a)
    for i in range(1, n):
        key = a[i]
        j = i
        while j > 0 and a[j - 1] > key:
            a[j] = a[j - 1]
            j -= 1
        a[j] = key


class GraphMatrix:
    def __init__(self, n): 
        self.n = n  ## num of vertices 
        self.mat = [[0] * n for _ in range(n)]

    def add_edge(self, u, v):
        self.mat[u][v] = 1
        self.mat[v][u] = 1   # Undirected graph

    def remove_edge(self, u, v):
        self.mat[u][v] = 0
        self.mat[v][u] = 0
    def display(self):
        for row in self.mat:
            print(row)
    def add_vertex(self): 
        self.n += 1
        ## add column to the right
        for row in self.mat:
            row.append(0)
        
        self.mat.append([0] * self.n)   ## add row   

    def remove_vertex(self, v):
        if v >= self.n:  ## out of range 
            print("Vertex does not exist.")
            return
        
        self.mat.pop(v)  ## remove row 
        for row in self.mat:
            row.pop(v)  ## remove column 
        
        self.n -= 1
    def bfs(self, start_vertex):
        if start_vertex >= self.n:
            print("Start vertex not found!")
            return

        # Keep track of visited vertices so we don't loop forever
        visited = [False] * self.n
        queue = [start_vertex]
        visited[start_vertex] = True

        print(f"BFS Traversal starting from vertex {start_vertex}:", end=" ")
        
        while queue:
            # Pop the first element from the queue
            current = queue.pop(0)
            print(current, end=" ")

            # Look at the current vertex's row to find its neighbors
            for i in range(self.n):
                # If there's an edge (1) and it hasn't been visited yet
                if self.mat[current][i] == 1 and not visited[i]:
                    queue.append(i)      # Add neighbor to queue
                    visited[i] = True    # Mark as visited
        print("\n")



# 1. Create a graph with 4 vertices (0, 1, 2, 3)
g = GraphMatrix(4)

# 2. Add some edges
g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(1, 2)
g.add_edge(2, 3)

g.display()

# 3. Perform BFS traversal
g.bfs(0)

# 4. Remove an edge and display
print("Removing edge between 1 and 2...")
g.remove_edge(1, 2)
g.display()

# 5. Add a new vertex (becomes vertex 4) and connect it
print("Adding a new vertex and connecting it to 3...")
g.add_vertex()
g.add_edge(3, 4)
g.display()

# 6. Remove vertex 0 and display (Note: remaining vertices shift indices down by 1)
print("Removing vertex 0...")
g.remove_vertex(0)
g.display()