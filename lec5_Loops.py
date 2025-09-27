#All Power is Within You, You Can Do Anything And Everything - Swami Vivekananda
#Loops in Python
#Loops are used to repeat instructions.
#There are two types of loops in Python
#1. While Loop
#2. For Loop
#While Loop
#while mean "as long as" condition is true keep executing the block of code inside the loop
# count = 1
# while count <= 5:
#     print("Sushil Gupta")
#     count += 1
#     print(count)

# print(count)

# i = 10
# while i >= 1:
#     print("Sushil Gupta", i)
#     i -= 1

##############################################################################
#let practice some more examples of while loop
# print numbers from 1 to 100
# i = 1
# while i <= 100: #this is the stopping condition
#     print(i, end = " ")
#     i += 1
# print()
# # print numbers from 100 to 1
# i = 100
# while i >= 1:
#     print(i, end = " ")
#     i -= 1
# print()

# print the multiplication table of a given number n
# n = int(input("Enter a number to print its multiplication table: "))
# i = 1
# while i <= 10:
#     print(f"{n} x {i} = {n*i}")
#     print(n, "x", i, "=", n*i)          # Without f-string (older method)
#     i += 1

#print the elements of the following list using while loop
# lst = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# i = 0
# while i < len(lst):
#     print(lst[i], end = " ")
#     i += 1
# #print()


#search for a number x in this tuple using loop
# tup = (10, 20, 30, 40, 50, 60, 70, 80, 90)
# x = 50
# i = 0 #initialize the index variable
# while i < len(tup):
#     if tup[i] == x:
#         print(f"Found {x} at index {i}")
#         break
#     i += 1
# else:
#     print(f"{x} not found in tuple")

#For Loop
#for loop is used to iterate over a sequence (list, tuple, string) or other iterable objects
#for i in range(1, 6): #range(start, stop) stop is exclusive
#    print("Sushil Gupta", i)

# for i in range(10, 0, -1): #range(start, stop, step)
# veggies = ["Potato", "Tomato", "Onion", "Carrot", "Cabbage"]
# for veg in veggies:
#     print(veg)

# tup = (1, 2, 3, 4, 2, 8, 9)
# for item in tup:
#     print(item)

#let Practice some more examples of for loop
#wap to find the sum of first n numbers using while loop
# n = int(input("Enter a number: "))
# sum = 0
# i = 1
# while i <= n:
#     sum += i
#     i += 1
# print("The sum of first", n, "numbers is:", sum)
#wap to find the factorical of a n numbers using for loop
# n = int(input("Enter a number: "))
# factorial = 1
# for i in range(1, n+1):
#     factorial *= i
# print("The factorial of", n, "is:", factorial)
