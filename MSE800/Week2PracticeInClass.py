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

name = input("Enter your first and last name, separated by a single space: ")

# find the space in the given string
space_index = name.find(" ")

# use the space index to determine the first and last name
first_name = name[:space_index].capitalize()
last_name = name[space_index + 1:].capitalize()

# output the greeting
print(f"Hi {first_name} {last_name}")
