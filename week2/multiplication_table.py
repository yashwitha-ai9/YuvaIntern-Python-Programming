# Week 2 - Task 1: Multiplication Table

number = int(input("Enter a number: "))

print("\nMultiplication Table")

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")
