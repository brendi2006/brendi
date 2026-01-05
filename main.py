#Write a script that calculates the perimeter and area of a rectangle with sides 4 and 8.
# Rectangle sides
length = 8
width = 4

perimeter = 2 * (length + width)
area = length * width

print("Perimeter of the rectangle:", perimeter)
print("Area of the rectangle:", area)

#Write a script that converts celsius temperature to fahrenheit and fahrenheit to celsius
temperature = float(input("Enter the temperature: "))
choice = input("Convert to (C/F): ").upper()

if choice == "F":
    # Celsius to Fahrenheit
    fahrenheit = (temperature * 9/5) + 32
    print("Temperature in Fahrenheit:", fahrenheit)

elif choice == "C":
    # Fahrenheit to Celsius
    celsius = (temperature - 32) * 5/9
    print("Temperature in Celsius:", celsius)

else:
    print("Invalid choice. Please enter C or F.")

#Write a program that asks for a student’s name and test score.
#The program should decide whether the students passes or fails and assign him a grade from A
#to F

name = input("Enter student's name: ")
score = float(input("Enter test score (0–100): "))

if score >= 90:
    grade = "A"
    result = "Pass"
elif score >= 80:
    grade = "B"
    result = "Pass"
elif score >= 70:
    grade = "C"
    result = "Pass"
elif score >= 60:
    grade = "D"
    result = "Pass"
else:
    grade = "F"
    result = "Fail"

print("\nStudent Name:", name)
print("Score:", score)
print("Grade:", grade)
print("Result:", result)

#Write a script that will take a 2 digit number and will display the tens
#and ones digit (Example: Set a number to 47 and print 4 and 7 in separate

# Two-digit number digit extractor

number = int(input("Enter a two-digit number: "))

tens = number // 10
ones = number % 10

print("Tens digit:", tens)
print("Ones digit:", ones)
