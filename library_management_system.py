import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    available INTEGER
)
""")
conn.commit()

def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    cursor.execute(
        "INSERT INTO books (title, author, available) VALUES (?, ?, ?)",
        (title, author, 1)
    )
    conn.commit()
    print("Book added successfully!")

def view_books():
    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()
    print("\nLibrary Books:")
    for book in books:
        status = "Available" if book[3] else "Issued"
        print(f"ID: {book[0]}, Title: {book[1]}, Author: {book[2]}, Status: {status}")

def issue_book():
    book_id = int(input("Enter Book ID to issue: "))
    cursor.execute(
        "UPDATE books SET available = 0 WHERE id = ? AND available = 1",
        (book_id,)
    )
    conn.commit()
    print("Book issued successfully!" if cursor.rowcount else "Book not available!")

def return_book():
    book_id = int(input("Enter Book ID to return: "))
    cursor.execute("UPDATE books SET available = 1 WHERE id = ?", (book_id,))
    conn.commit()
    print("Book returned successfully!")

while True:
    print("\\n===== Library Management System =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        issue_book()
    elif choice == "4":
        return_book()
    elif choice == "5":
        break
    else:
        print("Invalid choice!")

conn.close()
