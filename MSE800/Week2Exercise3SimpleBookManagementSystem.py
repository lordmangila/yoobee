# Simple Book Management System
#
# @since     November 29, 2026
# @author    Lord Mangila
# @copyright 2026 Copyright (c) Lord Mangila
#
# Objective: Write a program to help users manage their personal book collection.
#            The program should allow the user to add, remove, and search for books.
#
# Requirements:
# • User Input:
#     The user will input commands like "ADD title, author", "REMOVE title", or "SEARCH title".
# • Book List:
#     The program should maintain a list of books, where each book is represented by a dictionary
#     containing the book"s title and author.
# • Adding Books:
#     When adding a book, the program should check to see if the book already exists in the collection.
# • Removing Books:
#     When removing a book, the program should verify that the book is in the list.
# • Searching for Books:
#     When searching for a book, if found, the program should display "Book found: title by author".
#     If the book is not found, it should display "Book not found".
# • Error Handling:
#     If the user enters an incorrect command format, the program should prompt them with
#     "Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author."

class Book:
    def __init__(self) -> None:
        # initialise empty dict for storing book records
        self.books = {}

    # get the book record. ensure it will return empty dict when not found
    def get(self, title: str) -> dict:
        return self.books.get(title, {}) 

    # store a new records using key value pair with the title as key and author as value
    def add(self, title: str, author: str) -> None:
        # check if book already exists in the collection and print error message
        if self.get(title):
            print("Failed to add record. Book already exists")
            return

        self.books[title] = author

        print("Successfully added book record")

    # update as of December 1, 2026
    # store a new record using setdefault to avoid overwriting an existing value
    def add_using_setdefault(self, title: str, author: str) -> None:
        new_author = self.books.setdefault(title, author)
        
        # if the new_author is the same as the author, then the new record is inserted
        if new_author == author:
            print("Successfully added book record")
        else:
            print("Failed to add record. Book already exists")

    # remove an existing record based on the title
    def remove(self, title) -> None:
        if not self.get(title):
            print("Failed to remove record. Book does not exists")
            return

        self.books.pop(title)

        print("Successfully removed book record")

    # search for an existing record based on the title
    def search(self, title) -> dict:
        author = self.get(title)

        if not author:
            print("Book not found")
            return

        print(f"Book found: {title} by {author}")

class BookManagementSystem:
    def __init__(self) -> None:
        self.display_welcome_screen()

        # initialize the book database
        self.book = Book()

        # initialize default variables
        self.reset()

    # display the book management system welcome screen including available commands
    def display_welcome_screen(self) -> None:
        print("""
##########################
# Book Management System
##########################

Available Commands:
- ADD title, author
- REMOVE title
- SEARCH title
- EXIT
""")

    # get the user command
    def get_command(self) -> None:
        self.command = input("Enter command: ")

    # extract the parameters from the user action input
    def extract_parameters(self) -> None:
        # get the action determined by the first space separator and convert to uppercase
        self.action = self.command.split(" ", 1)[0].upper()

        # check and exit if the action starts with ADD, REMOVE, SEARCH, or EXIT
        if not self.action in ["ADD", "REMOVE", "SEARCH", "EXIT"]:
            return

        # get the remaining parts of the command after the action parameter
        parts = self.command.split(" ", 1)[1:]

        # return if the required parameters (title and author) are missing
        if not parts:
            return

        params = parts[0].split(",")

        # check parameter length to determine title and author and assign default empty string
        self.title = params[0] if len(params) >= 1 else ''
        self.author = params[1] if len(params) >= 2 else ''

        # debug parameter values
        # print(f"Action: {self.action}, Title: {self.title}, Author: {self.author}")

    # validate the required parameters: action, title and author
    def validate(self) -> None:
        # exit if the action is EXIT
        if self.action == "EXIT":
            return

        # validate ADD action requires title and author
        if self.action == "ADD" and self.title and self.author:
            return

        # validate REMOVE and SEARCH action requires only title
        if self.action in ["REMOVE", "SEARCH"] and self.title:
            return

        # error handling when input format is not met
        print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")

    # execute the book action based on the extracted parameters
    def execute(self) -> None:
        # call corresponding book class method based on the action
        if self.action == "ADD":
            # self.book.add(self.title, self.author)
            self.book.add_using_setdefault(self.title, self.author)
        elif self.action == "REMOVE":
            self.book.remove(self.title)
        elif self.action == "SEARCH":
            self.book.search(self.title)

        # reset the parameters after execution except for exit action
        if book_system.action != "EXIT":
            self.reset()

    # reset default variables (action, title and author)
    def reset(self) -> None:
        self.action = ""
        self.title = ""
        self.author = ""

#################
# Main program
#################

# initialize book management system
book_system = BookManagementSystem()

# run the program until the user inputs EXIT
while book_system.action != "EXIT":
    book_system.get_command()
    book_system.extract_parameters()
    book_system.validate()
    book_system.execute()
