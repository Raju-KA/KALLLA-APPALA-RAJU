"""
How to import math module in Python
Syntax: Import.module_name
learn how Syntax to importing only few function like..Square root, Natural logarithm and Sine of the number.
"""
import math
number = int(input("Enter a number: "))
output = math.sqrt(number)
print(f"Square root of {number} is:  {output}")
output = math.log(number)
print(f"Logarithm of {number} is: {output}")
output = math.sin(number)
print(f"Sine of {number} is: {output}")
