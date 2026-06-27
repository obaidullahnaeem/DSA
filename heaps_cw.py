##binary tree has the following properties:
##1. complete binary tree 
##2. every node is greater than or equal to its children (max heap) or less than or equal to its children (min heap)

### heapify cost >>> O(log n) time complexity

## max heap root node is largest 
## min heap leaf nodes are the largest

## to calculate the parent position
#      position-1
##     ----------
##         2

## removal 
## left child = 2*position + 1
## right child = 2*position + 2
## position  parent node  (position-1) // 2



## priority que 
# higest at root 
# second higest  at 1 index 
# priority que and heap 
## priority que  using link list o(n) time complexity
## priority que using heap o(log n) time complexity

## bubble sort       (O(n^2) time complexity)
## merge sort        (O(n log n) time complexity)
## selection sort    (O(n^2) time complexity)   largest val at 0 second largest at 1
## insertion sort    (O(n^2) time complexity) 
