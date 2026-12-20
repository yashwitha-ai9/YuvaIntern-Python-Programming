
# Task 3: Student Marks and Grading System

total = 0

for i in range(1, 6):
    marks = float(input(f"Enter marks for Subject {i} (out of 100): "))

    if marks < 0 or marks > 100:
        print("Invalid marks! Please enter marks between 0 and 100.")
        break

    total += marks

else:
    percentage = total / 5

    print("\n----- Student Result -----")
    print("Total Marks:", total, "/ 500")
    print("Percentage:", percentage, "%")

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "Fail"

    print("Grade:", grade)
