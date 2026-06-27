# from operator import __lt__

from bst import BST

class Book:
    def __init__(self, isbn, title, author):
        self.isbn = isbn      # BST key (integer)
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.isbn} | {self.title} | {self.author}"

    def __lt__(self,other):
        return self.isbn < other.isbn
    def __eq__(self, other):
        if other is None:
            return False
        return self.isbn == other.isbn


class LibraryCatalogue:
    
    def __init__(self):
        self.tree=BST()

    def add_book(self,isbn,title,author):
        new_book = Book(isbn, title, author)  ### create book object
        self.tree.insert(new_book)  ## builtin func

    def remove_book(self, isbn):
        dummy_book = Book(isbn, "", "")  ## to compare and find the book to delete
        self.tree.deletion(self.tree.root, dummy_book)
        print(f"Removing {isbn} ")

    def find_book(self,isbn):
        dummy_book = Book(isbn, "", "")  ## in lt and eq are checked with .isbn 
        result_node = self.tree.search(dummy_book)

        print(f"Searching {isbn}: ", end="")
        if result_node is not None:
            print(result_node.key)
        else:
            print("Not found.")

    def list_all(self):
        self.tree.inorder()


lib=LibraryCatalogue()

lib.add_book(1030,"Clean Code","Robert C. Martin")
lib.add_book(720,"The Pragmatic Programmer","Hunt & Thomas")
lib.add_book(1540,"Introduction to Algorithms","CLRS")
lib.add_book(510,"Structure and Interpretation","Abelson & Sussman")
lib.add_book(1280,"Design Patterns","Gang of Four")

print("All Books:")
lib.list_all()

print("Find Book 1280:")
lib.find_book(1280)

print("Find Book 9999:")
lib.find_book(9999)

print("Remove Book 0720:")
lib.remove_book(720)

print("Remove Book 1030:")
lib.remove_book(1030)

print("Remaining Books:")
lib.list_all()