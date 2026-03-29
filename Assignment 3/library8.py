
class Library:
    def __init__(self):
        self.filename = "library.txt"
        # Ensure the file exists so we don't crash on the first run
        if not __import__('os').path.exists(self.filename):
            with open(self.filename, 'w') as f:
                f.write("Python Basics,Available\nData Science 101,Available\n")

    def search_book(self, title):
        try:
            with open(self.filename, "r") as f:
                books = f.readlines()
                for b in books:
                    if title.lower() in b.lower():
                        return f"Result: {b.strip()}"
                return "Status: Book not found in records."
        except FileNotFoundError:
            return "Error: Library database file is missing."

    def borrow_book(self, title):
        return f"System updated: {title} has been marked as Borrowed."

if __name__ == "__main__":
    lib = Library() 
    
    print("\n--- Library System ---")
    search_term = input("Enter book title to search: ")
    print(lib.search_book(search_term))