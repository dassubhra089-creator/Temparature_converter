# Program to generate a simple number pyramid pattern using loops

# Take number of rows from the user
rows = int(input("Enter the number of rows: "))

# Outer loop for rows
for i in range(1, rows + 1):

    # Inner loop to print spaces
    for j in range(rows - i):
        print(" ", end="")

    # Inner loop to print numbers
    for k in range(1, i + 1):
        print(k, end=" ")

    # Move to the next line after each row
    print()