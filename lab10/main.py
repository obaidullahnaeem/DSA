from circular_linked_list import CircularLinkedList

def main():
    cll = CircularLinkedList()

    # Inserting elements
    for value in [5, 10, 20, 25, 30]:
        cll.insert_end(value)

    print("Circular Linked List:")
    cll.display()

    # Deleting a node
    print("\nDeleting node with value 10...")
    cll.delete_node(10)
    cll.display()

    # Searching for values
    print(f"\nSearching for 25: {cll.search(25)}")
    print(f"Searching for 100: {cll.search(100)}")

    # Reversing the list
    print("\nReversing the list...")
    cll.reverse()
    cll.display()

    # Metadata and Cleanup
    print(f"\nTotal nodes: {cll.count_nodes()}")
    
    print("Clearing the list...")
    cll.clear()
    cll.display()

if __name__ == "__main__":
    main()