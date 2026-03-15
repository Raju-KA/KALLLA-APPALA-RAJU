"""
Factorial is the product of all positive integers from that number down to 1.
Factorial of n=> n * (n-1) * (n-2) * (n-3) * .....2 * 1
for example Factorial of 7 is:
7! = 7 * (7-1) * (7-2) * .....(7-5) * (7-6)
also write like this 7! = 7 * (7-1)!

Recursion is a process in which a function calls itself till a certain condition is not met.
There are two parts for any recursion function
one is Base/ terminal condition and
second is recursive condition
"""
# let us know how to use recursion function to find the factorial of a number
n = int(input("Enter the number: "))
def factorial_recursion(n):
    if n == 1:
        return 1
    else:
        factorial = n * factorial_recursion(n-1)
        return factorial
print (f"The factorial of {n} is : {factorial_recursion(n)}")