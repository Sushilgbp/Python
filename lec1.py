"""
a = 5
b = 10
c = a + b
sub = a - b
print("The sum of", a, "and", b, "is:", c)
print(c)
print(sub)
"""
# This is a single line comment
""" 
This is a multi-line comment
"""

"""
# Variable naming conventions
my_variable = 20
myVariable = 30
_my_variable = 40
myVariable2 = 50
# 2myVariable = 60  # Invalid variable name


# Data types
# Integer
x = 10
print(type(x))  # <class 'int'>
# Float
y = 10.5
print(type(y))  # <class 'float'>
# String 
name = "John"
print(type(name))  # <class 'str'>
# Boolean
is_student = True
print(type(is_student))  # <class 'bool'>

# Type casting
num_str = "100"
num_int = int(num_str)
print(type(num_int))  # <class 'int'>
num_float = float(num_str)
print(type(num_float))  # <class 'float'>
num_str2 = str(num_int)
print(type(num_str2))  # <class 'str'>
# Converting float to int
float_num = 10.99
int_num = int(float_num)
print(int_num)  # 10
print(type(int_num))  # <class 'int'>
# Converting int to float
int_num2 = 20
float_num2 = float(int_num2)
print(float_num2)  # 20.0
print(type(float_num2))  # <class 'float'>

# Input from user
user_input = input("Enter something: ")
print("You entered:", user_input)
print("Type of input:", type(user_input))  # Always a string
# To convert input to int
user_input_int = int(input("Enter a number: "))
print("You entered number:", user_input_int)
print("Type of input number:", type(user_input_int))  # <class 'int'>
# To convert input to float
user_input_float = float(input("Enter a decimal number: "))
print("You entered decimal number:", user_input_float)
print("Type of input decimal number:", type(user_input_float))  # <class 'float
"""
#cont and forward slash for line comment out and also multi line comment out
# Print statements
# print("Hello, World!")
# print("Welcome to Python programming.")
# print("This is a simple print statement.")
# print("Python is fun!")
# print("Let's learn Python step by step.")

# Arithmetic operations and type of operators
"""
An operator is a symbol that performs a certain operation between operands.
a + b where a and b are operands and + is the operator.
Arithmetic operators are used to perform mathematical operations like addition, subtraction, multiplication, division, etc.
# Addition
a = 10
b = 5
c = a + b
print("Addition:", c)  # 15
# Subtraction
c = a - b
print("Subtraction:", c)  # 5
# Multiplication
c = a * b
print("Multiplication:", c)  # 50
# Division
c = a / b
print("Division:", c)  # 2.0
# Floor Division
c = a // b
print("Floor Division:", c)  # 2
# Modulus
c = a % b
print("Modulus:", c)  # 0
# Exponentiation
c = a ** b
print("Exponentiation:", c)  # 100000
# Order of operations
c = a + b * 2
print("Order of operations:", c)  # 20
# Using parentheses
c = (a + b) * 2
print("Using parentheses:", c)  # 30
"""
"""
a = 8
b = 8
print(a + b)  
print(a - b)  
print(a * b)  
print(a / b)  
print(a // b) 
print(a % b) 
print(a ** b)
print(type(a + b))
print(type(a / b))
print(type(a // b))
print(type(a ** b))
print(type(a % b))
print(type(a - b))
print(type(a * b))

"""
"""
#relational operators
a = 50
b = 20
print(a > b)   # True
print(a < b)   # False
print(a >= b)  # True
print(a <= b)  # False
print(a == b)  # False
print(a != b)  # True
print(type(a > b))  # <class 'bool'>
"""
#assignment operators
# num = 10
# num += 5  # num = num + 5
# print(num)  # 15
# num -= 3  # num = num - 3
# print(num)  # 12
# num *= 2  # num = num * 2
# print(num)  # 24
# num /= 4  # num = num / 4
# print(num)  # 6.0
# num //= 2  # num = num // 2
# print(num)  # 3.0
# num %= 2  # num = num % 2
# print(num)  # 1.0
# num **= 3  # num = num ** 3 power operator
# print(num)  # 1.0

# Logical operators
# and, or, not 
# a = 50
# b = 20
# print(a > 30 and b < 25)  # True
# print(a > 30 and b > 25)  # False
# print(not (a > b))

# Type Conversion
#conversion means changing the data type of a value to another data type, it work automatically
#casting means changing the data type of a value to another data type, it work manually
# a = 10        # int
# b = 3.14      # float
# sum = a + b   # int + float = float
# print("Sum:", sum)  # 13.14
# print("Type of sum:", type(sum))  # <class 'float'>
# # Explicit type conversion (casting)
# a = 10        # int
# b = 3.14      # float
# #a = float(a)  # int to float
# b = int(b)    # float to int
# sum = a + b   # float + int = float
# print("Sum after casting:", sum)  # 13.0
# print("Type of sum after casting:", type(sum))  # <class 'float'>

# Input and Output

# name = input("enter your name: ")
# age = input("enter your age: ") 
# height = input("enter your height: ")
# print("hello", name)
# print("you are", age, "years old")
# print("your height is", height, "meters")
# print(f"hello, {name}. you are {age} years old and {height} meters tall.")

# name = input("Enter your name: ")
# age = int(input("Enter your age: "))  # Converting input to integer
# mark = float(input("Enter your mark: "))  # Converting input to float
# print("Hello,", name)
# print("You are", age, "years old.")
# print("Your mark is", mark)
# print(f"Hello, {name}. You are {age} years old and your mark is {mark}.")

#let's do some practice questions
# Q1: Write a program to take two numbers as input and print their sum, difference, product, and quotient.
# num1 = 67
# num2 = 45
# sum = num1 + num2
# print("Sum:", num1 + num2)
# print("sum of two numbers is:", sum)
# first = int(input("Enter first number: "))
# second = int(input("Enter second number: "))
# sum = first + second
# print("The sum of", first, "and", second, "is:", sum)

#write a program to input side of a square and print its area and perimeter
# side =int(input("enter side of a square: "))
# area = side * side
# perimeter = 4 * side
# print("area of square is:", area)
# print("perimeter of square is:", perimeter)

#WAP to input 2 floating pint numbers & print their average
# num1 = float(input("Enter first floating point number: "))
# num2 = float(input("Enter second floating point number: "))
# average = (num1 + num2) / 2
# print("The average of", num1, "and", num2, "is:", average)

# WAP to input temperature in celsius and print it in fahrenheit
# celsius = float(input("Enter temperature in Celsius: "))
# fahrenheit = (celsius * 9/5) + 32
# print(f"{celsius} degree Celsius is equal to {fahrenheit} degree Fahrenheit.")

#WAP to input 2 int numbers, a and b.
#Print True if a is greater than b, if not print false
# a = int(input("enter first number:"))
# b = int(input("enter second number:"))
# print(a > b)
# print(a < b)
# print(a == b)
# print(a>=b)




