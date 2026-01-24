# Conditional statements in python - if-else, if-elif-else

#1 WAP to check if a number is positive or negative.

def check_num():
    num = int(input("Enter you number : "))
    if (num>0):
        print(num, " is positive number")
    elif num == 0:
        print("Number is zero")
    else:
        print(num, " is negative number")
# check_num()

#2 WAP to check if a number is even or odd.

def get_num():
    num = int(input("Enter you number : "))
    if (num%2 == 0):
        print(num, " is even number")
    else:
        print(num, " is odd number")
#get_num()

#3 WAP to check if a person is eligible to vote (age>=18).

def vote():
    age = int(input("Enter your age : "))
    if age >= 18:
        print("You are eligible to vote.")
    else:
        print("you are not eligible to vote.")
#vote()


#4 WAP to check if a number is divisible by 5.

def div5():
    num = int(input("Enter you number : "))
    if (num%5 == 0):
        print(num, " is divisible by 5")
    else:
        print(num," is not divisible by 5")
# div5()

#5 WAP to find largest of two numbers.

def great2():
    num1 = int(input("Enter your first number : "))
    num2 = int(input("Enter your second number : "))

    if (num1>num2):
        print(num1," is largest")
    elif (num1==num2):
        print("Both are equal")
    else:
        print(num2, " is largest")
# great2()

#6 WAP to find the largest of three numbers using if-elif-else.
def great3():
    num1 = int(input("Enter your first number : "))
    num2 = int(input("Enter your second number : "))
    num3 = int(input("Enter your third number : "))

    if (num1>num2 and num1>num3):
        print(f"{num1} is largest")
    elif(num2>num1 and num2>num3):
        print(f"{num2} is largest")
    else:
        print(f"{num3} is largest")
#great3()

#7 WAP to check if a give character is a vovel or consonant.

def check_char():
    char = input("Enter any character : ")
    vovel= ['A','E','I','O','U','a','e','i','o','u']
    if char in vovel:
        print(f"{char} is vovel")
    else:
        print(f"{char} is consonant")
#check_char()

#8 WAP to check if a given year is leap year or not.

def check_year():
    year = int(input("Enter year : "))
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0) :
        print (f"{year} is leap year")
    else:
        print(f"{year} is not leap year")
#check_year()

# -----Explanation:-----
# A year is a leap year if it is divisible by 4 but not divisible by 100,
# unless it is also divisible by 400. This means that:
# - Years like 2000 and 2400 are leap years because they are divisible by 4, 100 but also by 400.
# - Years like 1900 and 2100 are not leap years because they are divisible by 100 but not by 400.

#9 WAP to check if a number is multiple of 3 or 7.

def multiple_3_7():
    num = int(input("Enter you number : "))
    if (num % 3 == 0) and (num % 7 == 0):
        print(f"{num} is multiple of both 3 and 7")
    elif (num % 3 == 0):
        print(f"{num} is multiple of 3")
    elif (num % 7 == 0):
        print(f"{num} is multiple of 7")
    else:
        print(f"{num} is not multiple of either 3 or 7")
# multiple_3_7()

#10 WAP that takes marks and print grade: >=90: A, >=80: B, >=70: C, >=60: D, else: Fail.

def grade():
    marks = int(input("Enter your marks : "))
    if marks >= 90:
        print("Grade: A")
    elif marks >= 80:
        print("Grade: B")
    elif marks >= 70:
        print("Grade: C")
    elif marks >= 60:
        print("Grade: D")
    else:
        print("Grade: Fail")
# grade()

#11 WAP to check whether a number is prime or not (using simple logic).
def is_prime():
    num = int(input("Enter a number: "))
    if num <= 1:
        print(f"{num} is not a prime number")
        return
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            print(f"{num} is not a prime number")
            return
    print(f"{num} is a prime number")
# is_prime()

#12 WAP to check whether a person is a child, teenager, adult, or senior citizen based on age.
def age_group():
    age = int(input("Enter your age: "))
    if (age<=12):
        print("Person is a child.")
    elif (13<=age<=17):
        print("Person is a teenager.")
    elif (18<=age<=50):
        print("Person is a adult.")
    else:
        print("Person is a senior citizen.")
# age_group()

#13 WAP that takes a number and prints whether it's positive, negative,or zero.

def number():
    num = int(input("Enter a number: "))
    if num>0:
        print(f"{num} is a positive number")
    elif num<0:
        print(f"{num} is a negative number")
    else:
        print("it's zero")
# number()

#14 WAP to check if a given password is correct or not (compare with a stored password)

def check_pass():
    password = "Sameer"
    check_pass = input("Enter your password : ")
    if check_pass==password:
        print("Password is correct")
    else:
        print("Password is incorrect")
# check_pass()

#15 WAP to calculate electricity bill using conditionss:
# For first 100 units - ₹5/unit, next 100 units - ₹7/unit, above 200 units - ₹10/unit

def electricity_bill():
    unit_used = float(input("Enter electricity used : "))
    if unit_used <= 100:
        bill = unit_used * 5
    elif unit_used <= 200:
        bill = (100 * 5) + ((unit_used - 100) * 7)
    else:
        bill = (100 * 5) + (100 * 7) + ((unit_used - 200) * 10)
    print(f"Your electricity bill is : ₹ {bill}")
# electricity_bill()

# ---------------- MENU DRIVER ----------------

def menu():
    print("\n======= MENU =======")
    print("1. Check positive/negative")
    print("2. Check even/odd")
    print("3. Voting eligibility")
    print("4. Divisible by 5")
    print("5. Largest of two numbers")
    print("6. Largest of three numbers")
    print("7. Vowel or consonant")
    print("8. Leap year check")
    print("9. Multiple of 3 or 7")
    print("10. Grade system")
    print("11. Prime number check")
    print("12. Age group")
    print("13. Positive/negative/zero")
    print("14. Password check")
    print("15. Electricity bill")
    print("16. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1: check_num()
    elif choice == 2: get_num()
    elif choice == 3: vote()
    elif choice == 4: div5()
    elif choice == 5: great2()
    elif choice == 6: great3()
    elif choice == 7: check_char()
    elif choice == 8: check_year()
    elif choice == 9: multiple_3_7()
    elif choice == 10: grade()
    elif choice == 11: is_prime()
    elif choice == 12: age_group()
    elif choice == 13: number()
    elif choice == 14: check_pass()
    elif choice == 15: electricity_bill()
    elif choice == 16:
        print("Exiting program...")
        return
    else:
        print("Invalid choice! Try again.")
        

# Run the full menu once
menu()