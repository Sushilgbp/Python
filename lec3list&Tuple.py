#Tuples in Python
#Tuples are immutable sequences, typically used to store collections of heterogeneous data.
#list are mutable sequences, typically used to store collections of homogeneous data.
#strings are immutable sequences of Unicode code points.
"""
#Tuples are defined by enclosing the elements in parentheses () and separating them with commas.
#Example:
my_tuple = (1, "hello", 3.14)  
print(my_tuple)  # Output: (1, 'hello', 3.14)

#Lists are defined by enclosing the elements in square brackets [] and separating them with commas.
#Example:
my_list = [1, "hello", 3.14]
print(my_list)  # Output: [1, 'hello', 3.14]

"""
# tup = (1,2,3,4,5)
# print(tup)
# print(type(tup))
# print(tup[0])
# print(tup[1])
# tup[0] = 10  # This will raise an error because tuples are immutable
"""
tup = (1)
print(tup)  # Output: 1
print(type(tup))  # Output: <class 'int'>
"""
# tup = (1,)
# print(tup)  # Output: (1,)
# print(type(tup))  # Output: <class 'tuple'>
# #Note the comma after 1, which makes it a tuple with one element.
# #If you omit the comma, Python treats it as an integer.
# #You can create a tuple without parentheses by just separating the values with commas.
# tup2 = 1, 2, 3
# print(tup2)  # Output: (1, 2, 3)    
# print(type(tup2))  # Output: <class 'tuple'>

"""
#Tuple Methods
tup = (1, 2, 3, 1, 4, 1)
print(tup.count(1))  # Output: 3 (counts occurrences of 1)
print(tup.index(3))  # Output: 2 (index of first occurrence of 3)
#Note: If the value is not found, index() raises a ValueError.
#Lists Methods
my_list = [1, 2, 3, 1, 4, 1]
print(my_list.count(1))  # Output: 3 (counts occurrences of 1)
print(my_list.index(3))  # Output: 2 (index of first occurrence of 3)
my_list.append(5)  # Adds 5 to the end of the list 
print(my_list)  # Output: [1, 2, 3, 1, 4, 1, 5]
my_list.remove(1)  # Removes the first occurrence of 1
print(my_list)  # Output: [2, 3, 1, 4, 1, 5]
my_list.pop()  # Removes and returns the last item  
print(my_list)  # Output: [2, 3, 1, 4, 1]
"""
#let's practice
#Wap to ask the user to enter names of their 3 favorite movies and store thenm in a list
# movies = []
# mov = input("Enter the name of your first favorite movie: ")
# movies.append(mov)
# mov = input("Enter the name of your second favorite movie: ")
# movies.append(mov)
# mov = input("Enter the name of your third favorite movie: ")
# movies.append(mov)
# print("Your favorite movies are:", movies)

#wap to check if a list contains palindrome of elements.(hint: use copy() method)

# list1 = [1, 2, 3]
# #list2 = [1, 2, 3]
# copy_list1 = list1.copy()
# copy_list1.reverse()
# if copy_list1 == list1:
#     print("list1 is a palindrome")
# else:
#     print("list1 is not a palindrome")

#wap to count the number of students with the "A" grade in the following tuple
grades = ('A', 'B', 'C', 'A', 'D', 'A', 'B')
count_A = grades.count('A')
print("Number of students with 'A' grade:", count_A)

#STROE the above values in a list and sort them in ascending order
grades_list = list(grades)
grades_list.sort() 
print("Sorted grades:", grades_list)
#OR
grades_list = sorted(grades)
print("Sorted grades:", grades_list)

# now in descending order
grades_list.sort(reverse=True)
print("Grades in descending order:", grades_list)

