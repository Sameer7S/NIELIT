# Loops in python - for, while 

# for loop used when number of iterations is known
# while loop used when number of iterations is not known


#1. Write a program to print numbers from 1 to 10 using a for loop.
def loop1():
    print("Numbers from 1 to 10 :")
    for i in range (1, 11):
        print(i)
# loop1()

#2. Write a program to print all even numbers from 1 to 20 using a while loop.
def loop2():
    count = 2
    while (count <= 20):
        if (count % 2 == 0):
            print (count)
        count += 2
# loop2()

#3. Write a program to print whether numbers from 1 to 10 are even or odd using a for loop and if-else.
def loop3():
    for i in range(1,11):
        if (i%2==0):
            print(i," is even")
            i+=1
        else:
            print(i, " is odd")
# loop3()

#4. Write a program to find the sum of first 10 natural numbers using a while loop.
def loop4():
    total = 0
    count = 1
    while (count<=10):
        total+=count
        count+=1
    print("Sum of first 10 natural numbers : ",total)
# loop4()

#5. Write a program to print the multiplication table of a given number using a for loop.
def loop5():
    number = int(input("Enter a number to write its table : "))
    for i in range (1, 11):
        print(f"{number} x {i} = {number*i}")
# loop5()
    
#6. Write a program to print numbers from 10 to 1 using a while loop.
def loop6():
    count=11
    while(count>1):
        count-=1
        print(count)
# loop6()

#7. Write a program to print the squares of numbers from 1 to 5 using a for loop.
def loop7():
    for i in range(1, 6):
        print(f"Square of {i} is : {i**2}")
# loop7()

#8. Write a program to count how many numbers between 1 and 50 are divisible by 5 using a for loop an
def loop8():
    count=0
    for num in range(1,51):
        if num%5==0:
            count+=1
    print(count)
# loop8()

#9. Write a program to print the sum of all even numbers between 1 and 50 using a while loop.
def loop9():
    sum=0
    count=2
    while(count<=50):
        if count%2==0:
            sum+=count
            count+=2
    print("Sum of all even numbers between 1 and 50 :",sum)
# loop9()
        
# *10. Write a program to reverse the digits of a given number using a while loop.
def loop10():
    num = 187
    rev = 0
    while num > 0:
        digit = num % 10        # get the last digit
        rev = rev * 10 + digit  # add digit to reversed number
        num //= 10              # remove last digit
    print("Reversed number:", rev)
# loop10()

#11. Write a program to print all numbers from 1 to 30, but print 'Fizz' for multiples of 3 and 'Buzz' for multiples of "5"?
def loop11():
    for i in range(1,31):
        print(i)
        if i%3==0:
            print(f"Fizz - {i}")
        if i%5==0:
            print(f"Buzz - {i}")
# loop11()

#12. Write a program to find the factorial of a number using a for loop.
def loop12(num):
    #num=5     # Also valid
    result=1
    for i in range (1, num+1):
        result*=i
    print(result)
# loop12(5)

#13. Write a program to take 5 numbers from the user and print the largest number using if inside a loop
def loop13():
    largest = None   # start with no number stored yet

    for i in range(5):
        num = int(input(f"Enter number {i+1}: "))

        if largest is None or num > largest:  
            largest = num    # update largest number  -- "num > largest"

    print("The largest number is:", largest)
# loop13()

#14. Write a program to print the sum of digits of a given number using a while loop.

def loop14():
    sum = 0
    num = int(input("Enter your number :"))
    original = num    # save the original number
    while num > 0:
        digit = num % 10        # get the last digit
        sum += digit            # add digit sum
        num //= 10              # remove last digit
    print(f"Sum of digits of {original} :",sum)
# loop14()

#15. Write a program to print all prime numbers between 1 and 20 using nested for loops and if-else.

def loop15():
    print("All prime numbers between 1 and 20 : ")
    for i in range(2, 21): 
        for c in range(2, i):   
            if i % c == 0:
                break
        else:
            print(i)
# loop15()

# def loop15():
#     for i in range(2, 21):        # numbers from 2 to 20
#         is_prime = True           # assume number is prime
#         for c in range(2, i):     # check divisibility
#             if i % c == 0:
#                 is_prime = False  # not prime
#                 # break             # stop checking further
#         if is_prime:
#             print(i)
#         else:
#  continue
# loop15()