# Week 2 - Task 2: Student Performance Analysis

names = [
    "Yash", "Yashna", "Yashu", "Yashwitha", "Vinay",
    "Ammulu", "Ammu", "Vinni", "Vinny", "Yashvinni"
]

marks = [85, 92, 76, 98, 95, 96, 72, 81, 58, 99]

topper_index = marks.index(max(marks))
lowest_index = marks.index(min(marks))

average = sum(marks) / len(marks)

above_average = sum(1 for mark in marks if mark > average)

print("----- Class Performance Report -----")

print("\nStudent Marks:")
for i in range(len(names)):
    print(names[i], ":", marks[i])

print("\nTopper:", names[topper_index], "-", marks[topper_index])
print("Lowest Scorer:", names[lowest_index], "-", marks[lowest_index])
print("Class Average:", round(average, 2))
print("Students Above Average:", above_average)
