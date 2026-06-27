from main import MinHeap

def main():

    h = MinHeap()

    print("Test 1")

    h.insert(10)
    h.insert(40)
    h.insert(20)
    h.insert(5)
    h.insert(30)

    h.display()

    print("Min:", h.peek())

    print("Test 2")

    print(h.extract_min())
    print(h.extract_min())

    h.display()

    print("Test 3")

    h2 = MinHeap()

    h2.build_heap([3, 1, 6, 5, 2, 4])

    h2.display()


if __name__ == "__main__":
    main()