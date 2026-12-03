#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This modules defines several BASIC calculator
# functions
""" 
    BASIC calc functions including add, multiply and divide
"""
import sys

def add(*args):
    """ Return SUM of all parameters as a float """
    total = 0
    for num in args:
        total += num
    return float(total)

def mul(*args):
    """ Return PRODUCT of all parameters as a float """
    total = 1
    for num in args:
        total *= num
    return float(total)

def div(x, z):
    """ Return RESULT of x divided by z to 3 decimal places """
    return round(x/z, 3)

def main():
    print(f"------------ BASIC --------------")
    print(f"4 + 3 + 2 + 1 = {add(4, 3, 2, 1)}")
    print(f"4 * 3 * 2 = {mul(4, 3, 2)}")
    print(f"4 / 3 = {div(4, 3)}")
    print(f"------------ BASIC --------------")
    return None

# Namespace trick
if __name__ == "__main__":
    # Execute only if ran directly as a program
    # IGNORE if imported as a module
    main()
    sys.exit(0)