# Name: Dan Olufemi
# File Name: student_gpa.py
# Description:
# This program asks for a student’s first name, last name, and GPA.
# It checks if the student qualifies for the Dean’s List or Honor Roll.
# The program ends when the user enters 'ZZZ' as the last name.
L_Name = input("Please insert last name: ")

if L_Name == "ZZZ":
    print("Exiting program...")
else:
    F_Name = input("Please insert first name: ")
    Gpa= float(input("Please insert GPA: "))

    if Gpa >= 3.5 :
           print("Outstanding! You made both the Dean’s List and the Honor Roll!")
    elif Gpa >= 3.25 :
         print("Great job! You made the Honor Roll!")
    else:
         print("You didn’t make the list this time, but keep working hard!")