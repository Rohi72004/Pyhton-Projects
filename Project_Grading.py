# Project for Grading System

marks = int(input("Enter the Marks 1 (0-100): "))
marks = int(input("Enter the Marks 2 (0-100): "))
marks = int(input("Enter the Marks 3 (0-100): "))

if marks >= 90:
    print("Grade: A")
    print("Pass")
elif marks >= 80:
    print("Grade: B")
    print("Pass")
elif marks >= 60:
    print("Grade: C")
    print("Pass")
elif marks >= 40:
    print("Grade: D")
    print("Pass")

else:
    print("Grade: F (Fail)")