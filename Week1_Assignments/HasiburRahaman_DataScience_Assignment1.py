
# TASK 1: Basic Operations

print("TASK 1: Basic Operations\n")

# Taking two integer inputs from the user
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

# Performing all arithmetic operations and printing with f-strings
print(f"\nResults for {a} and {b}:")
print(f"  Addition        : {a} + {b} = {a + b}")
print(f"  Subtraction     : {a} - {b} = {a - b}")
print(f"  Multiplication  : {a} * {b} = {a * b}")

# Handling division by zero just in case
if b != 0:
    print(f"  Division        : {a} / {b} = {a / b:.2f}")
    print(f"  Modulus         : {a} % {b} = {a % b}")
else:
    print("  Division        : Cannot divide by zero")
    print("  Modulus         : Cannot divide by zero")

print(f"  Exponentiation  : {a} ** {b} = {a ** b}")


# TASK 2: Working with Lists and Arrays

import numpy as np

print("\nTASK 2: Working with Lists and Arrays\n")

# Creating a list with 10 numbers
numbers = [34, 7, 89, 12, 55, 3, 67, 41, 28, 76]
print(f"\nOriginal list: {numbers}")

# Printing the length of the list
print(f"Length of list: {len(numbers)}")

# Finding max and min values
print(f"Maximum value : {max(numbers)}")
print(f"Minimum value : {min(numbers)}")

# Adding a new element and removing one element
numbers.append(100)          # Adding 100 at the end
numbers.remove(3)            # Removing the element 3
print(f"\nAfter adding 100 and removing 3: {numbers}")

# Sorting the list in ascending order
asc = sorted(numbers)
print(f"Ascending order  : {asc}")

# Sorting the list in descending order
desc = sorted(numbers, reverse=True)
print(f"Descending order : {desc}")

# Converting the list into a NumPy array
np_array = np.array(numbers)
print(f"\nNumPy Array : {np_array}")

# Calculating mean, median, and standard deviation
print(f"Mean               : {np.mean(np_array):.2f}")
print(f"Median             : {np.median(np_array):.2f}")
print(f"Standard Deviation : {np.std(np_array):.2f}")


# TASK 3: Dictionaries and Sets

print("\nTASK 3: Dictionaries and Sets\n")

# Creating the student dictionary with required keys
student = {
    "name"   : "Hasibur Rahaman",
    "age"    : 24,
    "course" : "Data Science",
    "marks"  : 88
}

# Printing each key-value pair using a loop
print("\nStudent Details:")
for key, value in student.items():
    print(f"  {key.capitalize():<10}: {value}")

# Adding a new key 'grade' to the dictionary
student["grade"] = "A"
print(f"\nAfter adding grade -> grade: {student['grade']}")

# Creating a set of unique courses (duplicates are removed automatically)
courses = {"Python", "Data Science", "AI", "Python", "Machine Learning"}
print(f"\nUnique Courses Set: {courses}")

# Defining two sets for set operations
set_a = {"Python", "Data Science", "AI", "SQL"}
set_b = {"AI", "SQL", "Cloud Computing", "Cybersecurity"}

# Union -- all elements from both sets
print(f"\nSet A : {set_a}")
print(f"Set B : {set_b}")
print(f"Union        (A | B) : {set_a | set_b}")

# Intersection -- only common elements
print(f"Intersection (A & B) : {set_a & set_b}")

# Difference -- elements in A but not in B
print(f"Difference   (A - B) : {set_a - set_b}")


# TASK 4: File Handling

print("\nTASK 4: File Handling\n")

# Step 1: Creating and writing student data to a text file
with open("student_data.txt", "w") as file:
    # Writing a header line first for readability
    file.write("Name,Course,Marks\n")

    # Writing data for at least 5 students
    file.write("Hasib,Python,82\n")
    file.write("Virat,Data Science,65\n")
    file.write("Rohit,AI,91\n")
    file.write("Rahul,Machine Learning,70\n")
    file.write("Ankit,SQL,88\n")
    file.write("Dinesh,Cybersecurity,55\n")
    file.write("Varun,Python,77\n")


# Step 2: Reading the file and filtering students with marks above 75
print("\nStudents with marks above 75:")
print(f"  {'Name':<20} {'Course':<20} {'Marks'}")
print("  " + "-" * 50)

with open("student_data.txt", "r") as file:
    # Skipping the header line
    next(file)

    # Reading through each line one by one
    for line in file:
        # Splitting each line by comma to get individual values
        parts = line.split(",")
        name, course, marks = parts[0], parts[1], int(parts[2])

        # Only printing students whose marks are greater than 75
        if marks > 75:
            print(f"  {name:<20} {course:<20} {marks}")

print("\nAll Tasks Completed!")