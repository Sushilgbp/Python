#All Power is Within You, You can Do Anything and Everything - Swami Vivekananda
#Code by Sushil Kumar
#Chapter 6: Functions & Recursion
#Functions in Python
#block of statements that performs a specific task
#we can use function many times without rewriting the code
#syntax of function
# def calc_sum(a, b):
#     '''This function calculates the sum of two numbers.'''
#     sum = a + b
#     print("The sum is:", sum)
#     return sum

# #function call
# calc_sum(5, 10)
# # result = calc_sum(20, 30)
# # print("Returned value:", result)

# calc_sum(3.5, 2.5)

# def cal_sum(a, b): #function definition # a and b are formal parameters or placeholders or parameters
#     return a + b
# sum1 = cal_sum(5, 10) #function call # 5 and 10 are actual parameters or arguments
# print("The sum is:", sum1)

# def calc_mul(a, b):
#     return a * b
# mul1 = calc_mul(5, 10)
# print("The multiplication is:", mul1)

# let wap that write hello function
# def hello():
#     print("Hello, World!")
# hello() #function call
# hello()

# def calc_avg(a, b, c):
#     sum = a + b + c
#     avg = sum / 3
#     print("The average is:", avg)
#     return avg


# calc_avg(5.5, 6.5, 7.5)
# result = calc_avg(10, 20, 30)
# print("result is:", result)
# #print("Double the average:", result * 2) #this will give error because function is not returning any value
# print(result*2)
# #function without return statement returns None

# print("Sushil is learning Python", end=" study ")
# print("Sushil is learning Python")

# def cal_product(b, a=2):
#     product = a * b
#     print("The product is:", product)
#     return product

# cal_product(5)
# let practice some questions

# cities = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix']
# hero = ['Superman', 'Batman', 'Wonder Woman', 'Spider-Man', 'Iron Man', 'Captain America']
# def print_len(mycities):
#     print(len(mycities))


# print_len(cities)
# print_len(hero)

#waf to find the factorial of a number using function
# def factorial(n):
#     if n < 0:
#         return "Factorial is not defined for negative numbers."
#     elif n == 0 or n == 1:
#         return 1
#     else:
#         fact = 1
#         for i in range(1, n + 1):
#             fact *= i
#         return fact
# num = 5
# result = factorial(num)
# print(f"The factorial of {num} is: {result}")

# def cal_fact(n):
#     fact = 1
#     for i in range(1, n+1):
#         fact *= i
#     print("The factorial is:", fact)
#     return fact
# cal_fact(5)

#waf to covert usd to inr
# def converter(usd_val):
#     inr_val = usd_val * 82.74
#     print(usd_val, "USD is equal to", inr_val, "INR")
#     return inr_val
# converter(100)

def convert_to_Nepali(euro_val):
    nepalimoney = euro_val * 166.38
    print(euro_val, "euro is equal to", nepalimoney, "NPR")
    return nepalimoney
convert_to_Nepali(100)
