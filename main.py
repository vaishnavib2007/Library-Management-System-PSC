# ============================================================
# PROJECT NAME: LIBRARY MANAGEMENT SYSTEM
# COURSE: PROBLEM SOLVING USING COMPUTATION (PSC)
# LANGUAGE: PYTHON

# PROJECT DESCRIPTION:
# This project manages library books and student book records.
# It allows users to add, display, search, issue and return books.
# It also calculates library statistics.
#
# DATA STORAGE:
# Python Lists and Dictionaries are used.
# All records are temporary and stored in program memory.
# ============================================================

# ------------------------------------------------------------
# PART 1: INITIALIZATION
# ------------------------------------------------------------

# Empty list to store all book records.
books = []

# Empty list to store book issuing records.
issued_books = []

# ------------------------------------------------------------
# PART 2: ADD BOOK FUNCTION
# ------------------------------------------------------------

def add_book():

    print("\n========== ADD NEW BOOK ==========")

    # Accept book details from the user.
    book_id = input("Enter Book ID: ").strip()
    title = input("Enter Book Title: ").strip()
    author = input("Enter Author Name: ").strip()

    # Check whether Book ID is empty.
    if book_id == "":
        print("Error: Book ID cannot be empty.")
        return

    # Check whether the Book ID already exists.
    for book in books:
        if book["book_id"].lower() == book_id.lower():
            print("Error: Book ID already exists.")
            return

    # Check whether title and author are empty.
    if title == "" or author == "":
        print("Error: Title and Author cannot be empty.")
        return

    # Accept and validate book quantity.
    try:
        quantity = int(input("Enter Book Quantity: "))

        # Quantity must be greater than zero.
        if quantity <= 0:
            print("Error: Quantity must be positive.")
            return

    except ValueError:
        print("Error: Please enter a valid integer quantity.")
        return

    # Create a dictionary containing book details.
    new_book = {
        "book_id": book_id,
        "title": title,
        "author": author,
        "total_quantity": quantity,
        "available_quantity": quantity
    }

    # Add the new book dictionary to the books list.
    books.append(new_book)

    print("\nBook added successfully!")


# ------------------------------------------------------------
# PART 3: DISPLAY ALL BOOKS FUNCTION
# ------------------------------------------------------------

def display_books():

    print("\n========== ALL LIBRARY BOOKS ==========")

    # Check whether the books list is empty.
    if len(books) == 0:
        print("No books found in the library.")
        return

    # Display details of every book.
    for book in books:

        # Calculate the number of issued copies.
        issued_quantity = (
            book["total_quantity"] -
            book["available_quantity"]
        )

        print("\n--------------------------------------")

        print("Book ID:", book["book_id"])
        print("Book Title:", book["title"])
        print("Author:", book["author"])
        print("Total Quantity:", book["total_quantity"])
        print("Available Quantity:", book["available_quantity"])
        print("Issued Quantity:", issued_quantity)

    print("--------------------------------------")


# ------------------------------------------------------------
# PART 4: SEARCH BOOK FUNCTION
# ------------------------------------------------------------

def search_book():

    print("\n========== SEARCH BOOK ==========")

    # Accept a keyword from the user.
    keyword = input(
        "Enter Book ID, Title or Author Name: "
    ).strip()

    # Check whether the search keyword is empty.
    if keyword == "":
        print("Error: Search keyword cannot be empty.")
        return

    # Variable to check whether a matching book is found.
    found = False

    # Search through all available book records.
    for book in books:

        # Compare keyword with Book ID, Title and Author.
        if (
            keyword.lower() in book["book_id"].lower()
            or keyword.lower() in book["title"].lower()
            or keyword.lower() in book["author"].lower()
        ):

            # Display matching book information.
            print("\nBook Found!")

            print("Book ID:", book["book_id"])
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Total Quantity:", book["total_quantity"])
            print("Available Quantity:", book["available_quantity"])

            found = True

    # Display message if no matching book is found.
    if not found:
        print("Book not found.")


# ------------------------------------------------------------
# PART 5: ISSUE BOOK FUNCTION
# ------------------------------------------------------------

def issue_book():

    print("\n========== ISSUE BOOK ==========")

    # Accept Book ID and Student ID.
    book_id = input("Enter Book ID: ").strip()
    student_id = input("Enter Student ID: ").strip()

    # Check whether both IDs are entered.
    if book_id == "" or student_id == "":
        print("Error: Book ID and Student ID are required.")
        return

    # Check whether the same student has already issued
    # the same book.
    for record in issued_books:

        if (
            record["book_id"].lower() == book_id.lower()
            and record["student_id"].lower() == student_id.lower()
        ):
            print("This student has already issued this book.")
            return

    # Search for the requested book.
    selected_book = None

    for book in books:

        if book["book_id"].lower() == book_id.lower():
            selected_book = book
            break

    # Check whether the book exists.
    if selected_book is None:
        print("Error: Book not found.")
        return

    # Check whether the book is available.
    if selected_book["available_quantity"] <= 0:
        print("Sorry! Book is not available.")
        return

    # Decrease available quantity by one.
    selected_book["available_quantity"] -= 1

    # Create an issue record.
    issue_record = {
        "book_id": book_id,
        "student_id": student_id
    }

    # Add issue record to the issued_books list.
    issued_books.append(issue_record)

    print("\nBook issued successfully!")
    print("Book ID:", book_id)
    print("Student ID:", student_id)


# ------------------------------------------------------------
# PART 6: RETURN BOOK FUNCTION
# ------------------------------------------------------------

def return_book():

    print("\n========== RETURN BOOK ==========")

    # Accept Book ID and Student ID.
    book_id = input("Enter Book ID: ").strip()
    student_id = input("Enter Student ID: ").strip()

    # Check whether both IDs are entered.
    if book_id == "" or student_id == "":
        print("Error: Both IDs are required.")
        return

    # Search for the matching issue record.
    issue_index = -1

    for index, record in enumerate(issued_books):

        if (
            record["book_id"].lower() == book_id.lower()
            and record["student_id"].lower() == student_id.lower()
        ):
            issue_index = index
            break

    # Check whether the issue record exists.
    if issue_index == -1:
        print("Invalid return! No matching issue record found.")
        return

    # Find the corresponding book record.
    selected_book = None

    for book in books:

        if book["book_id"].lower() == book_id.lower():
            selected_book = book
            break

    # Check whether the corresponding book record exists.
    if selected_book is None:
        print("Error: Corresponding book record not found.")
        return

    # Increase available quantity without exceeding total.
    if (
        selected_book["available_quantity"]
        < selected_book["total_quantity"]
    ):
        selected_book["available_quantity"] += 1

    # Remove the returned book's issue record.
    issued_books.pop(issue_index)

    print("\nBook returned successfully!")
    print("Book ID:", book_id)
    print("Student ID:", student_id)


# ------------------------------------------------------------
# PART 7: LIBRARY STATISTICS FUNCTION
# ------------------------------------------------------------

def library_statistics():

    print("\n========== LIBRARY STATISTICS ==========")

    # Count the total number of book titles.
    total_titles = len(books)

    # Initialize total and available copies.
    total_copies = 0
    available_copies = 0

    # Calculate total and available copies.
    for book in books:

        total_copies += book["total_quantity"]

        available_copies += book["available_quantity"]

    # Calculate the number of issued copies.
    issued_copies = total_copies - available_copies

    # Display all library statistics.
    print("\nTotal Book Titles:", total_titles)
    print("Total Book Copies:", total_copies)
    print("Available Copies:", available_copies)
    print("Issued Copies:", issued_copies)


# ------------------------------------------------------------
# PART 8: MAIN MENU AND PROGRAM INTEGRATION
# ------------------------------------------------------------

def main():

    print("\n======================================")
    print("       LIBRARY MANAGEMENT SYSTEM")
    print("======================================")

    # Repeat the menu until the user chooses Exit.
    while True:

        print("\n--------------- MAIN MENU ---------------")

        print("1. Add Book")
        print("2. Display All Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Library Statistics")
        print("7. Exit")

        print("-----------------------------------------")

        # Accept the user's menu choice.
        choice = input("Enter your choice (1-7): ").strip()

        # Call the appropriate function.
        if choice == "1":

            add_book()

        elif choice == "2":

            display_books()

        elif choice == "3":

            search_book()

        elif choice == "4":

            issue_book()

        elif choice == "5":

            return_book()

        elif choice == "6":

            library_statistics()

        elif choice == "7":

            print("\nThank you for using Library Management System!")
            print("Program terminated successfully.")

            break

        else:

            # Handle invalid menu choices.
            print("\nInvalid choice! Please select between 1 and 7.")


# ------------------------------------------------------------
# PART 9: PROGRAM EXECUTION
# ------------------------------------------------------------

# Start the main program.
if __name__ == "__main__":

    main()

# ===================== END OF PROJECT =======================