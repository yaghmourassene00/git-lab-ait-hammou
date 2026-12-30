"""
Programming Lab 1
Author: Ait Hammou Yaghmourassene
Group: ФМ-12-26

A simple program demonstrating arithmetic operations
and string manipulation.
"""

def addition(a, b):
    return a + b


def multiplication(a, b):
    return a * b


def greeting(name):
    return f"Hello, {name}! Welcome to Programming Lab 1."


def main():
    print("=== Programming Lab 1 ===")

    name = input("Enter your name: ")
    print(greeting(name))

    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))

    print(f"Addition: {a} + {b} = {addition(a, b)}")
    print(f"Multiplication: {a} * {b} = {multiplication(a, b)}")


if __name__ == "__main__":
    main()