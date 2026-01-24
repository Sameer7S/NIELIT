# Basic add function
def add():
    a=10
    b=20
    c=a+b
    print(c)
# add()

# Print "Hello World" 5 times
def fun():
    for i in range (5):
        print("Hello World")
# fun()

#1. Write a function named greet() that prints 'Hello, welcome to Python!'.
def greet():
    print("Hello, welcome to Python!")
# greet()

#2. Write a function add(a, b) that returns the sum of two numbers.
def add(a,b):
    a = int(input("Enter your first number : "))
    b = int(input("Enter your second number : "))
    return a+b
# print("Sum is :",add(0,0))

#3. Write a function square(num) that returns the square of a given number.
def square(num):
    return num**2
num = 5
# print(f"Square of {num} is :",square(num))

#4. Write a function is_even(num) that returns True if the number is even, otherwise False.
def is_even(num):
    if (num%2==0):
        return True
    else:
        return False
# print(is_even(50))

#5. Write a function multiply(a, b, c) that returns the product of three numbers.
def multiply(a,b,c):
    product=a*b*c
    return product
# print(multiply(1,2,3))

#6. Write a function find_max(a, b) that returns the larger of two numbers.
def find_max(a,b):
    if (a>b):
        return a
    else:
        return b
# print(find_max(5,8))

#7. Write a function greet_user(name) that prints a personalized greeting message like 'Hello, Sameer'.
def greet_user(name):
    print(f"Hello {name}")
# greet_user("Sameer")

#8. Write a function calculate_area(radius) that returns the area of a circle (use π = 3.14).
def calculate_area(radius):
    area=3.14*radius**2
    return area
# print(calculate_area(5))

#9. Write a function check_vowel(letter) that returns 'Vowel' if the letter is a vowel, otherwise 'Consonant'.
def check_vowel (letter):
    vowel=('a','e','i','o','u')
    if letter.lower() in vowel:
        return f"{letter} is vowel"
    else:
        return f"{letter} is consonant"
# print(check_vowel("A"))

#10. Write a function sum_list(numbers) that takes a list and returns the sum of all elements.
# def sum_list(numbers):
#     list=[1,2,3,4,5,]
#     return sum(list)
# print(sum_list(list))

def sum_list(numbers):
    return sum(numbers)

# print(sum_list([1, 2, 3, 4, 5]))

#11. Write a function factorial(n) that returns the factorial of a number.
def factorial(n):
    result=1
    for i in range (1, n+1):
        result*=i
    return result
n = 5
# print(f"factorial of {n} is : {factorial(n)}")

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)
# print(factorial(5))

# factorial(5) → return 5 * factorial(4) → 4 * factorial(3) → 3 * factorial(2) → 2 * factorial(1) → factorial(1) → return 1
# Now Backtracking Happens (Unfolding the calls)
# The calls return in reverse order:
# factorial(1) → 1
# factorial(2) → 2 * 1 = 2
# factorial(3) → 3 * 2 = 6
# factorial(4) → 4 * 6 = 24
# factorial(5) → 5 * 24 = 120

#12. Write a function reverse_string(s) that returns the reversed form of a given string.
def reverse_string(s):
    return s[::-1]
# print(reverse_string("ABCD"))

#13. Write a function is_palindrome(word) that checks whether a word is a palindrome.
def is_palidrome(word):
    if word == word[::-1]:
        return f"{word} is palindrome"
    else:
        return f"{word} is not palindrome"
# print(is_palidrome("DAD"))

#14. Write a function count_even(numbers) that returns how many even numbers are in a list.
def count_even(numbers):
    count=0
    for elements in numbers:
        if elements%2==0:
            count+=1
    return count
# print(count_even([1,2,3,4,5,6,7,8]))

#15. Write a function convert_temp(celsius) that converts Celsius to Fahrenheit using the formula: F = (C × 9/5) + 32.
def convert_temp(celsius):
    fahrenheit=(celsius*9/5)+32
    return fahrenheit
# print(convert_temp(35))
 
 
def fahrenheit_to_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * 5 / 9
    return celsius
# print(fahrenheit_to_celsius(95))