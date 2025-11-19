# library_management.py

library = {}

def add_book():
    title = input("Enter book title: ")
    author = input("Enter author: ")
    library[title] = {"author": author, "status": "Available"}
    print(f" '{title}' added successfully!\n")

def issue_book():
    title = input("Enter the title of the book to issue: ")
    if title in library and library[title]["status"] == "Available":
        library[title]["status"] = "Issued"
        print(f" '{title}' has been issued.")
    else:
        print("❌ Book not available or already issued.")

def return_book():
    title = input("Enter the title of the book to return: ")
    if title in library and library[title]["status"] == "Issued":
        library[title]["status"] = "Available"
        print(f"'{title}' has been returned.")
    else:
        print("❌ Book not found or wasn't issued.")

def view_books():
    print("\nLibrary Books:")
    for title, info in library.items():
        print(f"{title} by {info['author']} - [{info['status']}]")

def main():
    while True:
        print("\n--- LIBRARY MANAGEMENT SYSTEM ---")
        print("1. Add Book")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. View All Books")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == '1':
            add_book()
        elif choice == '2':
            issue_book()
        elif choice == '3':
            return_book()
        elif choice == '4':
            view_books()
        elif choice == '5':
            print(" Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
