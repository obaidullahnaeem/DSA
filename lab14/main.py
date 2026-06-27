class MinHeap:
    def __init__(self):
        self.heap = []

    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def _heapify_up(self, index):  ## for insertion
        if index == 0:
            return
        parent_index = (index - 1) // 2

        if self.heap[index] < self.heap[parent_index]:  ## if child smaller than parent
            self.heap[index], self.heap[parent_index] = (self.heap[parent_index],self.heap[index])  ## swap
            self._heapify_up(parent_index)  ## recursive up call 

    def _heapify_down(self, index):
        left = 2 * index + 1  ## left child index 
        right = 2 * index + 2 ## right child index
        smallest = index # Assume current index is smallest
       ## left exists and  smaller than current
        if left < len(self.heap) and self.heap[left] < self.heap[smallest]:## index < length   
            smallest = left

    ##  right exists and 
        if right < len(self.heap) and self.heap[right] < self.heap[smallest]:
            smallest = right

        if smallest != index:  ## swapping 
            self.heap[index], self.heap[smallest] = (
                self.heap[smallest],
                self.heap[index])

            self._heapify_down(smallest)


    def insert(self, val):
        self.heap.append(val)  ## last index append
        self._heapify_up(len(self.heap) - 1)    ### up used for insertion 

    def extract_min(self):
        if len(self.heap) == 0:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()
        min_val = self.heap[0]

        self.heap[0] = self.heap.pop()

        self._heapify_down(0)

        return min_val

    def build_heap(self, lst):
        self.heap = lst[:]

        for i in range((len(self.heap) // 2) - 1, -1, -1):  ### last parent , 0, reverse 
            self._heapify_down(i)

    def peek(self):
        if len(self.heap) == 0:
            return None

        return self.heap[0]

    def display(self):
        print(self.heap)