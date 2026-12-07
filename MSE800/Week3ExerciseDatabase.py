# Exercise: Database
#
# @since     December 7, 2026
# @author    Lord Mangila
# @copyright 2026 Copyright (c) Lord Mangila
#
# Assume you are a database administrator for a YooBee, and you need to develop a simple Python application to manage student information.
# This application should be able to perform the following functions:
# 1. Add a New Student: Add a new student's name, address, and age to the database.
# 2. Update Student Information: Update the address and age of a student based on the student's ID.
# 3. Delete a Student: Remove a student record based on the student's ID.
# 4. Query Student Information: Retrieve all information for a student based on the student's name.
#
# NOTES:
# Just a little guidance regarding database exercise:
#   - The main goal of this activity is to practise connecting python to a database and performing CRUD operations (Create, Read, Update and Delete).
#
# I suggest following these steps:
#   - Establish a connection to your database as we practiced yesterday.
#   - Create a student table with ID, name, address and age.
#   - Implement four separate python functions to add, update, delete and search for students.
#   - Test each function individually to make sure it works correctly.
#   - Remember to commit your changes after inserting, updating or deleting records.
#   - Close the database connection when you finish.
#
# You can approach this exercise in two ways:
#   - Pass values directly to your Python functions.
#   - Use input() to collect information from the user and create a simple interactive menu using if/elif conditions and a loop.
#
# Both approaches are acceptable. However, I encourage you to try the second approach if you feel comfortable with the first one.
# I don’t expect you to develop a graphical user interface for this exercise.
# Start simple, test your code step by step, and then gradually bring everything together. Don’t worry if you encounter errors along the way.

import sqlite3
from typing import NotRequired, TypedDict
from functools import wraps

# Define the shape of a student record as a TypedDict to ensure the data structure is consistent.
class StudentRecord(TypedDict):
    id: NotRequired[int]
    name: str
    address: str
    age: int

# Class Student
#
# Student database class to handle database operations
class Student:
    def __init__(self) -> None:
        self.connection = sqlite3.connect("example.db")

        # Enable access to columns by name (e.g., row["name"]) instead of only by index
        self.connection.row_factory = sqlite3.Row

        self.cursor = self.connection.cursor()
        self.create_table()

    # Create a student table if it doesn't exist with name, address, and age fields
    def create_table(self) -> None:
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS `students` (
                `id` INTEGER PRIMARY KEY,
                `name` VARCHAR(255) NOT NULL,
                `address` TEXT NOT NULL,
                `age` INT NOT NULL
            )
        """)

    # Helper function to convert a database Row object to a Student dictionary
    def _to_student(self, row: sqlite3.Row) -> StudentRecord | None:
        if not row:
            return None

        return {
            "id": row["id"],
            "name": row["name"],
            "address": row["address"],
            "age": row["age"]
        }

    # Find a student by ID from the database
    def find_by_id(self, id: int) -> StudentRecord | None:
        row = self.cursor.execute("""
            SELECT * FROM `students` WHERE `id` = :id
        """, {"id": id}).fetchone()

        return self._to_student(row)

    # Find students by name from the database
    def find_by_name(self, name: str) -> list[StudentRecord] | None:
        rows = self.cursor.execute("""
            SELECT * FROM `students` WHERE `name` LIKE :name
        """, {"name": f"%{name}%"}).fetchall()

        # Return a list of Student dictionaries
        return [self._to_student(row) for row in rows]

    # Insert a new student into the database given a student object
    def create(self, student: StudentRecord) -> StudentRecord:
        # Prepare the SQL query to insert the student data using dictionary `named placeholders`
        self.cursor.execute("""
            INSERT INTO `students` (`name`, `address`, `age`) VALUES (:name, :address, :age)
        """, student)

        # Commit the changes to the database
        self.connection.commit()

        # Insert the student ID as the 1st column into the student object and return it
        #
        # Note:
        #   `cursor.lastrowid`` is set by SQLite immediately after every successful INSERT
        #   on a table with an INTEGER PRIMARY KEY.
        #   It's guaranteed to be the rowid of the row you just inserted.
        #
        # This is an optimal approach as it avoids the need for an additional SELECT statement.
        # Formatting the output as a Student object is optional but makes the code more readable.
        return {"id": self.cursor.lastrowid, **student}

    # Update a student in the database given a student object
    def update(self, student: StudentRecord) -> StudentRecord:
        self.cursor.execute("""
            UPDATE `students`
            SET
                `name` = :name,
                `address` = :address,
                `age` = :age
            WHERE `id` = :id
        """, student)

        # Commit the changes to the database
        self.connection.commit()

        return student

    # Delete a student from the database given a student object
    def delete(self, student: StudentRecord) -> StudentRecord:
        self.cursor.execute("""
            DELETE FROM `students` WHERE `id` = :id
        """, student)

        # Commit the changes to the database
        self.connection.commit()

        return student

# Class StudentController
#
# Controller class to handle requests and database operations
class StudentController:
    def __init__(self) -> None:
        self.student = Student()

    # Add new student record
    def add_student(self) -> None:
        name = self.get_name()
        address = self.get_address()
        age = self.get_age()

        student = self.student.create({"name": name, "address": address, "age": age})

        print(f"Successfully added student: {student}")

    # Update student record (only address and age can be updated)
    def update_student(self) -> None:
        id = self.get_id()
        address = self.get_address()
        age = self.get_age()

        old_student = self.student.find_by_id(id)

        if not old_student:
            return print("Unable to update student record. No student found with ID: {id}")

        new_student = self.student.update({"id": id, "name": old_student["name"], "address": address, "age": age})

        print(f"Successfully updated student: {old_student} to {new_student}")

    # Delete student record
    def delete_student(self) -> None:
        id = self.get_id()

        student = self.student.find_by_id(id)
        
        if not student:
            return print(f"Unable to delete student record. No student found with ID: {id}")

        self.student.delete(student)

        print(f"Successfully deleted student: {student}")

    # Search student record
    def search_student(self) -> None:
        name = self.get_name()

        students = self.student.find_by_name(name)

        if not students:
            return print(f"Unable to search student record. No student found with name: {name}")

        print(f"""
Number of Student(s) Found: {len(students)}

Student Information:""")

        for student in students:
            self.print_student(student)

    # Print student information
    def print_student(self, student: StudentRecord) -> None:
        print(f"""
ID: {student["id"]}
Name: {student["name"]}
Address: {student["address"]}
Age: {student["age"]}""")

    # Get student ID input
    def get_id(self) -> int:
        return int(input("Enter student ID: "))

    # Get student name input
    def get_name(self) -> str:
        return input("Enter new student name: ")

    # Get student address input
    def get_address(self) -> str:
        return input("Enter new student address: ")

    # Get student age input
    def get_age(self) -> int:
        return int(input("Enter new student age: "))

# Class StudentInformationSystem
#
# Student information system class to handle user interactions and database operations
class StudentInformationSystem:
    def __init__(self) -> None:
        # initialize default variables
        self.exit = False

        # initialize student controller object
        self.controller = StudentController()

        self.display_welcome_screen()
        
    def display_welcome_screen(self) -> None:
        print("""
############################
# Student Information System
############################

Available User Actions:
- 1: Add student record
- 2: Update student record by id
- 3: Delete student record by id
- 4: Search student records by name
- 5: Exit""")

    def validate_option_and_convert_to_int(self, option: str, range_start: int, range_end: int) -> int:
        try:
            option = int(option)

            if option not in range(range_start, range_end):
                print("Invalid input. Please select from the given options.")
                return

            return option
        except ValueError:
            print("Invalid input. Please enter a numeric integer value.")

    # Get the user action based on the available options
    def get_action(self) -> int:
        action = None

        # Loop action selection until a valid option is selected
        while not action:
            action = self.validate_option_and_convert_to_int(
                input("\nSelect action (1-5): "), 1, 6
            )

            if action == 5:
                self.exit = True
                return

            if not action:
                continue

        return action

    # Execute the selected action
    def execute_action(self, action: int) -> None:
        if action == 1:
            self.controller.add_student()
        elif action == 2:
            self.controller.update_student()
        elif action == 3:
            self.controller.delete_student()
        elif action == 4:
            self.controller.search_student()

#################
# Main program
#################

# Main function (not inside a class) where you instantiate your classes and run your main program logic.
def main():
    system = StudentInformationSystem()

    try:
        while not system.exit:
            action = system.get_action()
            system.execute_action(action)

        print("\nGood Bye.")
    # Graceful shutdown
    except KeyboardInterrupt:
        print("\n\nShutdown signal received.")
    # Always runs on exit (great for closing files/connections)
    finally:
        # End the transaction and close the connection
        system.controller.student.connection.commit()
        system.controller.student.connection.close()

        print("\nCleanup finished. Successfully exited the program.\n")

# Guard the entry point
if __name__ == "__main__":
    main()
