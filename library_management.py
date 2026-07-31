import sqlite3

# ---------------- DATABASE CONNECTION ----------------
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Books(
    book_id INTEGER PRIMARY KEY,
    book_name TEXT NOT NULL,
    author TEXT NOT NULL,
    tot_copies INTEGER NOT NULL,
    remaining_copies INTEGER NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Customer(
    cust_id INTEGER PRIMARY KEY,
    cust_name TEXT NOT NULL,
    issued_books INTEGER DEFAULT 0,
    fees_paid REAL DEFAULT 0
)
""")

conn.commit()


# ---------------- ADD BOOK ----------------
def add_book():
    book_id = int(input("Enter Book ID: "))
    book_name = input("Enter Book Name: ")
    author = input("Enter Author Name: ")
    copies = int(input("Enter Total Copies: "))

    cursor.execute(
        "INSERT INTO Books VALUES (?, ?, ?, ?, ?)",
        (book_id, book_name, author, copies, copies)
    )

    conn.commit()
    print("Book added successfully.\n")


# ---------------- VIEW BOOKS ----------------
def view_books():
    cursor.execute("SELECT * FROM Books")
    books = cursor.fetchall()

    print("\nBOOKS")
    print("-----------------------------------------------")

    for book in books:
        print(book)

    print()


# ---------------- ADD CUSTOMER ----------------
def add_customer():
    cust_id = int(input("Enter Customer ID: "))
    cust_name = input("Enter Customer Name: ")

    cursor.execute(
        "INSERT INTO Customer(cust_id, cust_name) VALUES (?, ?)",
        (cust_id, cust_name)
    )

    conn.commit()
    print("Customer added successfully.\n")


# ---------------- VIEW CUSTOMERS ----------------
def view_customers():
    cursor.execute("SELECT * FROM Customer")
    customers = cursor.fetchall()

    print("\nCUSTOMERS")
    print("-----------------------------------------------")

    for customer in customers:
        print(customer)

    print()


# ---------------- ISSUE BOOK ----------------
def issue_book():
    book_id = int(input("Enter Book ID: "))
    cust_id = int(input("Enter Customer ID: "))

    cursor.execute(
        "SELECT remaining_copies FROM Books WHERE book_id=?",
        (book_id,)
    )

    result = cursor.fetchone()

    if result is None:
        print("Book not found.\n")
        return

    if result[0] == 0:
        print("No copies available.\n")
        return

    cursor.execute("""
        UPDATE Books
        SET remaining_copies = remaining_copies - 1
        WHERE book_id = ?
    """, (book_id,))

    cursor.execute("""
        UPDATE Customer
        SET issued_books = issued_books + 1
        WHERE cust_id = ?
    """, (cust_id,))

    conn.commit()
    print("Book issued successfully.\n")


# ---------------- RETURN BOOK ----------------
def return_book():
    book_id = int(input("Enter Book ID: "))
    cust_id = int(input("Enter Customer ID: "))

    cursor.execute("""
        UPDATE Books
        SET remaining_copies = remaining_copies + 1
        WHERE book_id = ?
    """, (book_id,))

    cursor.execute("""
        UPDATE Customer
        SET issued_books = issued_books - 1
        WHERE cust_id = ?
    """, (cust_id,))

    conn.commit()
    print("Book returned successfully.\n")


# ---------------- MAIN MENU ----------------
while True:

    print("===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Add Customer")
    print("4. View Customers")
    print("5. Issue Book")
    print("6. Return Book")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        add_customer()

    elif choice == "4":
        view_customers()

    elif choice == "5":
        issue_book()

    elif choice == "6":
        return_book()

    elif choice == "7":
        print("Thank you!")
        break

    else:
        print("Invalid choice.\n")

conn.close()
