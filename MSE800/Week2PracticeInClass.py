# November 28, 2026

# Let's practice
#
# Greet the User by Name
# Write a Python program that asks the user to enter their first and last names, separated by a single space. The user may type the names in lowercase, uppercase, or a mix of both.
#
# Your program should:
# 1. Use find() to locate the space between the names.
# 2. Use string slicing to extract the first and last names.
# 3. Use capitalize) on each name.
# 4. Print Hi followed by the two names.

class NameParser:
    def __init__(self, name):
        self.name = name

        # extract the first and last name on initialization
        self.parse_name()

    def parse_name(self):
        # find the space in the given string
        space_index = self.name.find(" ")

        # use the space index to determine the first and last name
        self.first_name = self.name[:space_index].capitalize()
        self.last_name = self.name[space_index + 1:].capitalize()

    def greet(self):
        # output the greeting
        print(f"Hi {self.first_name} {self.last_name}")

# get the user's input
name = input("Enter your first and last name, separated by a single space: ")

parser = NameParser(name)
parser.greet()
