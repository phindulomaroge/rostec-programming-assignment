
# ROSTEC TECHNICAL FET COLLEGE
# QUESTION 1: STUDENT MARKS

# Get student's name
student_name = input("Enter student's name: ")

# Get three subject marks
mark1 = float(input("Enter first subject mark: "))
mark2 = float(input("Enter second subject mark: "))
mark3 = float(input("Enter third subject mark: "))

# Calculate average
average = (mark1 + mark2 + mark3) / 3

# Display results
print("\n--- STUDENT RESULTS ---")
print("Student Name:", student_name)
print("Average:", round(average, 2))

# Check PASS or FAIL
if average >= 50:
    print("PASS")
else:
    print("FAIL")