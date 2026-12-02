# from functools import wraps
# import random
# import time
#
#
#
# def add(a, b):
#     return a + b
#
# def sub(a, b):
#     return a - b
#
# def mul(a, b):
#     return a * b
#
# def div(a, b):
#     if b == 0:
#         raise ZeroDivisionError("Cannot divide by zero")
#     return a / b
#
# operations = {
#     "add": add,
#     "sub": sub,
#     "mul": mul,
#     "div": div,
# }
#
# x = float(input("Enter first number: "))
# y = float(input("Enter second number: "))
# op = input("Enter operation (add, sub, mul, div): ").strip()
#
# if op in operations:
#     print(operations[op](x, y))
# else:
#     print("Invalid operation")
#
#
#
#
#
# def greet(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         print("Starting...")
#         res = func(*args, **kwargs)
#         print("Done!")
#         return res
#     return wrapper
#
# @greet
# def say_hello(name):
#     print(f"Hello, {name}!")
#     return name
#
# say_hello("Giorgi")
#
#
#
#
#
#
# def timer(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         t0 = time.time()
#         res = func(*args, **kwargs)
#         dt = time.time() - t0
#         print(f"{func.__name__} executed in {dt:.4f} seconds")
#         return res