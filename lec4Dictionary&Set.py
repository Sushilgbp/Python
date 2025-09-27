# Dictionaries in Python
#Dictionaries are used to store data values in key:value pairs.
#A dictionary is a collection which is ordered*, changeable and does not allow duplicates.
#Dictionaries are written with curly brackets, and have keys and values.
#They are unordered, mutable(changeable), and do not allow duplicate keys.
#Example:
"""
key :value
"name" : "Alice"    
"""
# my_dict = {
#     "name": "Alice",
#     "age": 25,
#     "city": "New York"
# }
# print(my_dict)  # Output: {'name': 'Alice', 'age': 25, 'city': 'New York'}
# print(type(my_dict))  # Output: <class 'dict'>
# print(my_dict["name"])  # Output: Alic

#Nested Dictionary
# student = {
#     "name": "John",
#     "age": 22,
#     "courses": {
#         "math": 90,
#         "science": 85
#     }
# }
# print(student)
# print(student["courses"]["math"])  # Output: 90

#Dictionary Methods
"""
myDict.keys() #returns all the keys in the dictionary
myDict.values() #returns all the values in the dictionary
myDict.items() #returns all the key-value pairs in the dictionary as tuples in a list
myDict.get("key") #returns the value associated with the key
myDict.update({"key": "value"}) #updates the dictionary with the key-value pair
myDict.pop("key") #removes the key-value pair with the specified key
myDict.clear() #removes all the key-value pairs from the dictionary
myDict.copy() #returns a shallow copy of the dictionary
myDict.fromkeys(["key1", "key2"], "value") #creates a new dictionary with the specified keys and value
"""
student = {
    "name": "John",
    "age": 22,
    "courses": {
        "math": 90,
        "science": 85
    }
}
# print(student.keys())  # Output: dict_keys(['name', 'age', 'courses'])
# print(student.values())  # Output: dict_values(['John', 22, {'math': 90, 'science': 85}])
# print(student.items())  # Output: dict_items([('name', 'John'), ('age', 22), ('courses', {'math': 90, 'science': 85})])
# print(student.get("name"))  # Output: John
# student.update({"age": 23})  # Updates age to 23
# print(student)  # Output: {'name': 'John', 'age': 23,

# # 'courses': {'math': 90, 'science': 85}}
# student.pop("age")  # Removes the age key-value pair
# print(student)  # Output: {'name': 'John', 'courses': {'math': 90, 'science': 85}}
# student_copy = student.copy()  # Creates a shallow copy of the dictionary
# print(student_copy)  # Output: {'name': 'John', 'courses': {'math': 90, 'science': 85}}
# new_dict = dict.fromkeys(["a", "b", "c"], 0)  # Creates a new dictionary with keys 'a', 'b', 'c' and value 0
# print(new_dict)  # Output: {'a': 0, 'b': 0, 'c': 0}

# student = {
#     "name": "John",
#     "age": 22,
#     "courses": {
#         "math": 90,
#         "science": 85
#     }
# }
# student.update({"city": "Braganca"})
# new_dict = {"name": "Doe", "age": 30}
# student.update(new_dict)

# print(student.keys())
# print("\n")
# print(student.values())
# print("\n")
# print(list(student.values()))
# print("\n")
# print(student.items())
 
#Sets in Python
#A set is a collection which is unordered, unchangeable*, and unindexed.
#each set item is unique and cannot be duplicated.
#Sets are written with curly brackets.
#Example:
# my_set = {1, 2, 3, 4, 5}
# print(my_set)  # Output: {1, 2, 3, 4, 5}
# print(type(my_set))  # Output: <class 'set'>
# print(my_set[0])  # This will raise an error because sets are unordered and do not support indexing
# my_set.add(6)  # Adds 6 to the set
# print(my_set)  # Output: {1, 2, 3, 4, 5, 6}
# my_set.remove(3)  # Removes 3 from the set
# print(my_set)  # Output: {1, 2, 4, 5, 6}
# my_set.discard(10)  # Does nothing because 10 is not in the set
# print(my_set)  # Output: {1, 2, 4, 5, 6}
# my_set.pop()  # Removes and returns an arbitrary set element
# print(my_set)  # Output: {2, 4, 5, 6} (example output, actual output may vary)
# my_set.clear()  # Removes all elements from the set
# print(my_set)  # Output: set()
# del my_set  # Deletes the set
# print(my_set)  # This will raise an error because my_set is deleted
#Set Methods
#set ignore duplicate values
# my_set = {1, 2, 2, 3, 4, 4, 5}
# print(my_set)  # Output: {1, 2, 3, 4, 5}
# print(type(my_set))  # Output: <class 'set'> 


# collection = {1, 2, 3, 4, 5, "hello", 3.14, (1, 2), 2, 3, 4, 5}
# print(collection)
# print(type(collection))
# print(len(collection))

###############################################################################################
# let learn how to create an empty set
# my_set = {}  # This creates an empty dictionary, not a set
# print(type(my_set))  # Output: <class 'dict'>
# my_set = set()  # This creates an empty set
# print(type(my_set))  # Output: <class 'set'>
# my_set.add(1)
# my_set.add(2)
# my_set.add(3)
# print(my_set)  # Output: {1, 2, 3}
# my_set.add(2)  # Adding a duplicate value, will be ignored
# print(my_set)  # Output: {1, 2, 3}
# my_set.remove(2)  # Removes 2 from the set
# print(my_set)  # Output: {1, 3}
# my_set.discard(4)  # Does nothing because 4 is not in the set
# print(my_set)  # Output: {1, 3}
# my_set.pop()  # Removes and returns an arbitrary set element
# print(my_set)  # Output: {3} (example output, actual output may vary)
# my_set.clear()  # Removes all elements from the set
# print(my_set)  # Output: set()
# del my_set  # Deletes the set
# print(my_set)  # This will raise an error because my_set is deleted

# collection = set() #empty set; syntax to create an empty set
# print(type(collection))
# collection.add(1)
# collection.add(2)
# collection.add(3)
# print(collection)

#Set Methods
# set.add() #Adds an element to the set
# set.remove() #Removes the specified element from the set. Raises KeyError if the element is not found.
# set.clear() #Removes all elements from the set
# set.pop() #Removes and returns an arbitrary element from the set. Raises KeyError if the set is empty.

# collection = set() #empty set; syntax to create an empty set
# print(type(collection))
# collection.add(1)
# collection.add(2)
# collection.add(3)
# print(collection)
# collection.remove(2)
# print(collection)
# print(len(collection))
# collection.add("sushil")
# print(collection)
# collection.clear()
# print(collection)
# collection.pop()
# print(collection)
# collection.pop() #this will raise an error because the set is empty
# collection = {"sushil", "kumar", "Gupta", "hello", "python"}
# #print(collection)

# print(collection.pop()) #removes and returns an arbitrary element from the set
# print(collection.pop()) #removes and returns an arbitrary element from the set

# setx.union(y) #returns a new set with all the elements from both sets
# setx.intersection(y) #returns a new set with only the elements that are common to both sets
# setx.difference(y) #returns a new set with the elements that are in setx but not in y
# setx.symmetric_difference(y) #returns a new set with the elements that are in either setx or y but not in both
# setx.issubset(y) #returns True if all elements of setx are in
# setx.issuperset(y) #returns True if all elements of y are in setx
# setx.isdisjoint(y) #returns True if setx and y have no elements in common
# setx.update(y) #updates setx with the elements from y
# setx.intersection_update(y) #updates setx with the elements that are common to both sets
# setx.difference_update(y) #updates setx with the elements that are in setx but not in y
# setx.symmetric_difference_update(y) #updates setx with the elements that are in either setx or y but not in both
# x = {"apple", "banana", "cherry"}
# y = {"google", "microsoft", "apple"} 

# print(x.union(y)) #returns a new set with all the elements from both sets
# print(x.intersection(y)) #returns a new set with only the elements that are common to both sets
# # print(x.difference(y)) #returns a new set with the elements that are in setx but not in y
# # print(x.symmetric_difference(y)) #returns a new set with the elements that are in either set
# # print(x.issubset(y)) #returns True if all elements of setx are in
# # print(x.issuperset(y)) #returns True if all elements of y are in setx
# # print(x.isdisjoint(y)) #returns True if setx and y have no elements in
# # print(x.update(y)) #updates setx with the elements from y
# print(x)
# print(y)
# # print(x.intersection_update(y)) #updates setx with the elements that are common to both sets
# # print(x)


#store following word meanings in a python dictionary
# word_meanings = {
#     "python": "a high-level programming language",
#     "java": "a high-level, class-based, object-oriented programming language",
#     "html": "the standard markup language for creating web pages",
#     "css": "a style sheet language used for describing the presentation of a document written in a markup language",
#     "javascript": "a programming language that conforms to the ECMAScript specification"
# }
# print(word_meanings)

#you are give a list of subjects for students. Assume one classrom is required for 1 sunject.
#how many classromms are needed by all students
# subjects = {"python", "java", "c++", "javascript", "python", "java", "c++", "html", "c"}
# print(subjects)

# unique_subjects = set(subjects)
# print(f"Number of classrooms needed: {len(unique_subjects)}")
# print(f"Unique subjects: {unique_subjects}")
# #output: Number of classrooms needed: 6
# #output: Unique subjects: {'c++', 'c', 'html', 'python', 'java', 'javascript'}

#wap to enter marks of 3 subjects from the user and store them  in a 
#dictionary. Start with an empaty dictionary & add one by one.
#Use subject name as key & marks as value.
# marks = {}
# x = int(input("enter marks of physics: "))
# marks.update({"physics": x})
# x = int(input("enter marks of chemistry: "))
# marks.update({"chemistry": x})
# x = int(input("enter marks of biology: "))
# marks.update({"biology": x})
# print(marks)

#next question
#figure out a way to store 9 and 9.0 as seperate values in a set.
#(You can take help of built-in data types)
# values = {9, 9.0}
# print(values)
# print(len(values)) #output: 1 because 9 and 9.0 are considered equal in Python
# values = {9, "9"}
# print(values)
# print(len(values)) #output: 2 because 9 and "9" are considered different in Python

# values = {
#     ("float", 9.0),
#     ("int", 9 )
# }
# print(values)
# print(len(values)) #output: 2 because ("float", 9.0) and
