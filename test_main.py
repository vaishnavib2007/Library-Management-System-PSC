import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import main


class LibraryManagementTests(unittest.TestCase):
    def setUp(self):
        main.books.clear()
        main.issued_books.clear()

    def run_with_input(self, function, responses):
        output = io.StringIO()
        with patch("builtins.input", side_effect=responses):
            with redirect_stdout(output):
                function()
        return output.getvalue()

    def add_sample_book(self, quantity="2"):
        self.run_with_input(
            main.add_book,
            ["B001", "The Hobbit", "J. R. R. Tolkien", quantity],
        )

    def test_add_book_and_reject_case_insensitive_duplicate_id(self):
        add_output = self.run_with_input(
            main.add_book,
            ["B001", "The Hobbit", "J. R. R. Tolkien", "2"],
        )

        output = self.run_with_input(
            main.add_book,
            ["b001", "Another title", "Another author", "1"],
        )

        self.assertEqual(len(main.books), 1)
        self.assertEqual(main.books[0]["available_quantity"], 2)
        self.assertIn("Book added successfully!", add_output)
        self.assertIn("Book ID already exists.", output)

    def test_display_and_search_books(self):
        self.add_sample_book()

        display_output = self.run_with_input(main.display_books, [])
        search_output = self.run_with_input(main.search_book, ["hobbit"])

        self.assertIn("Book Title: The Hobbit", display_output)
        self.assertIn("Available Quantity: 2", display_output)
        self.assertIn("Book Found!", search_output)
        self.assertIn("J. R. R. Tolkien", search_output)

    def test_issue_and_return_book_update_quantities(self):
        self.add_sample_book()

        issue_output = self.run_with_input(
            main.issue_book, ["B001", "S001"]
        )
        duplicate_output = self.run_with_input(
            main.issue_book, ["b001", "s001"]
        )

        self.assertEqual(main.books[0]["available_quantity"], 1)
        self.assertEqual(len(main.issued_books), 1)
        self.assertIn("Book issued successfully!", issue_output)
        self.assertIn("already issued this book", duplicate_output)

        return_output = self.run_with_input(
            main.return_book, ["b001", "s001"]
        )

        self.assertEqual(main.books[0]["available_quantity"], 2)
        self.assertEqual(main.issued_books, [])
        self.assertIn("Book returned successfully!", return_output)

    def test_statistics_count_titles_copies_and_issues(self):
        self.add_sample_book()
        self.run_with_input(main.issue_book, ["B001", "S001"])

        output = self.run_with_input(main.library_statistics, [])

        self.assertIn("Total Book Titles: 1", output)
        self.assertIn("Total Book Copies: 2", output)
        self.assertIn("Available Copies: 1", output)
        self.assertIn("Issued Copies: 1", output)

    def test_complete_menu_workflow(self):
        responses = [
            "1", "B002", "Dune", "Frank Herbert", "1",
            "2",
            "3", "Dune",
            "4", "B002", "S002",
            "6",
            "5", "B002", "S002",
            "6",
            "7",
        ]

        output = self.run_with_input(main.main, responses)

        self.assertIn("Book added successfully!", output)
        self.assertIn("Book Title: Dune", output)
        self.assertIn("Book Found!", output)
        self.assertIn("Book issued successfully!", output)
        self.assertIn("Book returned successfully!", output)
        self.assertIn("Program terminated successfully.", output)
        self.assertEqual(main.books[0]["available_quantity"], 1)
        self.assertEqual(main.issued_books, [])


if __name__ == "__main__":
    unittest.main()
