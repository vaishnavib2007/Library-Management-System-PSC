# 📚 Library Management System

### PSC Mini Project | Python | MIT Vishwaprayag University, Solapur

## 1. Project Overview

The Library Management System is a menu-driven Python application developed as part of the Problem Solving using Computation (PSC) mini project.

The application helps manage library book records and student borrowing activities. It provides options to add books, display book details, search for books, issue books, return books and view library statistics.

The project uses Python lists and dictionaries to maintain records temporarily while the program is running.

## 2. Problem Statement

Managing library books, their availability, and student borrowing records manually is time-consuming and prone to errors.

This project aims to develop a Python-based Library Management System that allows users to add, display, search, issue and return books while maintaining library records and calculating library statistics efficiently.

## 3. Project Objectives

- To reduce manual work in library management.
- To maintain book records systematically.
- To search books easily using Book ID, title or author.
- To manage book issuing and returning operations.
- To calculate available and issued book quantities.
- To apply Computational Thinking concepts through Python programming.

## 4. Features

### 4.1 Add Book
- Enter Book ID, title, author and quantity.
- Validate book details.
- Prevent duplicate Book IDs.
- Add new book records.

### 4.2 Display All Books
- Display all registered books.
- Show total, available and issued quantities.

### 4.3 Search Book
- Search by Book ID.
- Search by book title.
- Search by author name.
- Display matching book records.

### 4.4 Issue Book
- Issue available books to students.
- Maintain Student ID and Book ID records.
- Prevent duplicate issuing of the same book to the same student.
- Update available book quantity.

### 4.5 Return Book
- Accept previously issued books.
- Verify Book ID and Student ID.
- Update available book quantity.
- Remove the corresponding issue record.

### 4.6 Library Statistics
- Calculate total book titles.
- Calculate total book copies.
- Calculate available copies.
- Calculate issued copies.

## 5. Computational Thinking Methodology

The project is divided into five subproblems.

| Subproblem | Description |
|---|---|
| SP1 – Book Record Management | Add and display book records. |
| SP2 – Book Searching | Search books using ID, title or author. |
| SP3 – Issue and Return | Issue available books and process returns. |
| SP4 – Library Statistics | Calculate total, available and issued copies. |
| SP5 – Main Menu and Integration | Connect all operations through a menu-driven program. |

Each subproblem is implemented using appropriate Python functions, conditions, loops and data structures.

## 6. Technologies Used

- Programming Language: Python
- Code Editor: Visual Studio Code
- Version Control: Git
- Code Hosting: GitHub

## 7. Python Concepts Used

- Variables and data types
- Lists
- Dictionaries
- Functions
- Conditional statements
- For loops
- While loops
- Exception handling
- User input and output

## 8. Data Storage

This version uses Python lists and dictionaries for temporary data storage.

Two main lists are used:

- `books` – Stores book details.
- `issued_books` – Stores book issuing records.

**Important:** All records are stored in program memory only. When the application is closed, all records are lost.

This version does not use JSON, text files, file handling or database connectivity.

## 9. How to Run the Project

### Prerequisites

- Python 3 installed.
- Visual Studio Code installed.

### Steps

1. Download or clone this repository.
2. Open the project folder in Visual Studio Code.
3. Open the integrated terminal.
4. Run the application from the project directory:

```bash
python main.py
```

5. Select an option from the main menu.
6. Follow the instructions displayed on the terminal.

## 10. Run the Tests

The project includes standard-library `unittest` tests for adding, displaying,
searching, issuing and returning books, library statistics, and the complete
menu workflow. They use in-memory data and do not create or modify persistent
library records.

Run them from the project directory:

```bash
python -m unittest -v
```

## 11. Sample Main Menu

```text
======================================
       LIBRARY MANAGEMENT SYSTEM
======================================

1. Add Book
2. Display All Books
3. Search Book
4. Issue Book
5. Return Book
6. Library Statistics
7. Exit

Enter your choice (1-7):
```

## 12. Future Enhancements

The following features can be considered for future versions:

- Permanent data storage.
- Database connectivity.
- Student information management.
- Book return deadlines.
- Fine calculation.
- Graphical user interface.

These features are not included in the current version.

## 13. Project Team

**College:** MIT Vishwaprayag University, Solapur

**Course:** Problem Solving using Computation (PSC)

**Group Members:**

1. Member 1 – Name: Vaishnavi B Birajdar | PRN: SCFU126091
2. Member 2 – Name: | PRN: SCFU126086

## 14. GitHub Repository

Repository Link: https://github.com/vaishnavib2007/Library-Management-System-PSC

---

**Project:** Library Management System

**Version:** 1.0 – Without File Handling

**Language:** Python