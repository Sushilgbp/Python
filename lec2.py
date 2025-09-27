#All power is within you; you can do anything and everything. 
#Chapter 2: Strings and condional statements
# Strings: String is data type that stores a sequence of characters, it is enclosed in single or double quotes.
# \n is used to print in new line.
# \t is used to print in tab space.
# \' is used to print single quote in a string.
# \" is used to print double quote in a string.
# \\ is used to print backslash in a string.
# String concatenation: It is used to join two or more strings.
# String indexing: It is used to access individual characters in a string.
# String slicing: It is used to access a substring from a string.
# String methods: It is used to perform various operations on strings.
#len() function is used to get the length of a string.
#lower() function is used to convert a string to lowercase.
#upper() function is used to convert a string to uppercase.

# str1 = "Sushil"
# str2 = "Gupta"
# print("Hello, " + str1 + " " + str2 + "!")  # String concatenation
# print("Length of str1:", len(str1))  # Length of string
# print("Lowercase str1:", str1.lower())  # Lowercase
# print("Uppercase str2:", str2.upper())  # Uppercase
# print("First character of str1:", str1[0])  # Indexing
# print("Substring of str2:", str2[1:4])  # Slicing
# print("Escape sequences: He said, \"It's a beautiful day!\"\nNew line and\ttab space.")
# len2 = len(str2)
# print(len2)
# str2 = str2.replace("pt", "de")  # Replaces all occurrences by default
# print(str2)  # This will print "Gudea"
# print(str1[0:7])  # Prints 'Sushil'
# print(str1[0:len(str1)])  # Prints 'Sushil'
# print(str1[-1])  # Prints 'l'
# print(str1[-3:-1])  # Prints 'hi'
# str3 = "i am an infromatics engineer"
# print(str3.endswith("eer"))
# print(str3.capitalize())
# print(str3)
# print(str3.find("z"))
# print(str3.count("e"))

#lets practice 
#WAP to input user's first name and prints its length
# name = input("enter your first name: ")
# print("length of your name is :", len(name))

# str1 = "$$$$$djfdsihfh"
# print(str1.count("$"))

#Conditional statements: It is used to perform different actions based on different conditions.
# if, elif, else (syntax)
# if condition:
#     # code to be executed if condition is true
# elif condition:
#     # code to be executed if condition is true
# else:
#     # code to be executed if all conditions are false

# age = int(input("enter your age: "))
# if(age >= 18):
#     print("you are eligible to vote")
#     print("can get driving license")
# else:
#     print("you are not eligible to vote")

# grade = int(input("enter your grade: "))
# if(grade >= 90):
#     print("A grade")
# elif(grade >= 80):
#     print("B grade")
# elif(grade >= 70):
#     print("C grade")
# elif(grade >= 60):
#     print("D grade")
# else:
#     print("F grade")
# if(grade >= 90):
#     print("A grade")
# elif(grade >= 80 and grade < 90):
#     print("B grade")
# elif(grade >= 70 and grade < 80):
#     print("C grade")
# elif(grade >= 60 and grade < 70):
#     print("D grade")
# else:
#     print("F grade")


# Nesting of if-else
# age = int(input("enter your age: "))
# if(age >= 18):
#     if(age >= 75):
#         print("cann't drive")
#     else:
#         print("can drive")
# else:
#     print("cann't drive")

#wap to find the greatest of 4 numbers entered by the user
num1 = int(input("enter first number: "))
num2 = int(input("enter second number: "))
num3 = int(input("enter third number: "))
num4 = int(input("enter fourth number: "))
if(num1 >= num2 and num1 >= num3 and num1 >= num4):
    print(num1, "is the greatest number")
elif(num2 >= num3 and num2 >= num4):
    print(num2, "is the greatest number")
elif(num3 >= num4):
    print(num3, "is the greatest number")
else:
    print(num4, "is the greatest number")
















