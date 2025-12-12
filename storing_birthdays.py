# Storing the Birthdays
# Solution

# Creating a dictionary for storing birthdays
birthdays = {
    "John": "2005-01-12",
    "Emma": "2006-07-19",
    "David": "2004-11-03"
}

# Print the dictionary
print("Stored Birthdays are...\n")
print(birthdays)

# Accessing a birthday
print("\nJohn's birthday is:", birthdays["John"])

# Adding a new birthday using user input
name = input("\nEnter a name to add: ")
bday = input("Enter the birthday (YYYY-MM-DD): ")

birthdays[name] = bday

print("\nUpdated Birthdays List:")
print(birthdays)

# Searching for a birthday
search = input("\nEnter a name to search: ")

if search in birthdays:
    print("\nFound!")
    print(search, "birthday is:", birthdays[search])
else:
    print("\nName not found.")
