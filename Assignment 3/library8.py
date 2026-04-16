'''
This program simulates a Library Management System using file I/o operations.
It utilizes a 'library' class to handle data persistance via a text file 
('library.txt'). The system can automatically initialize a database file.
search for books using case-insensitive matching, abd simulate a borrowing
process.
'''
class Library:
    def __init__(self):
        # define the filename used as the local database
        self.filename = "library.txt"
        # Check if the database file exists; if not, create it with default data 
        # Using __import__ allows checking existence without a global import statement
        if not __import__('os').path.exists(self.filename):
            with open(self.filename, 'w') as f:
                # Writing initial sample books to the file
                f.write("Python Basics,Available\nData Science 101,Available\n")

    def search_book(self, title):
        # Searches the text file for a book title.
        try:
            with open(self.filename, "r") as f:
                # Read all lines from the file into a list
                books = f.readlines()
                for b in books:
                    # Perform a case insensitive search
                    if title.lower() in b.lower():
                        return f"Result: {b.strip()}"
                    
                # Executed if the loop finishes without a match
                return "Status: Book not found in records."
        except FileNotFoundError:
            # Safety net in case the file is deleted during runtime
            return "Error: Library database file is missing."

    def borrow_book(self, title):
        # placeholder method to simulate updating book status
        return f"System updated: {title} has been marked as Borrowed."

# Main execution block
if __name__ == "__main__":
    # Instantiate the Library object
    lib = Library() 
    
    print("\n--- Library System ---")

    # Capture user input for searching
    search_term = input("Enter book title to search: ")
    # Display the result of the search method
    print(lib.search_book(search_term))