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
    """ Return SUM of all parameters as a float
    >>> add(4, 3, 2, 1)
    10.0
    >>> add(10, 20)
    30.0
    """
    total = 0
    for num in args:
        total += num
    return float(total)

def mul(*args):
    """ Return PRODUCT of all parameters as a float
    >>> mul(4, 3, 2)
    24.0
    """
    total = 1
    for num in args:
        total *= num
    return float(total)

def div(x, z):
    """ Return RESULT of x divided by z to 3 decimal places
    >>> div(4, 3)
    1.333
    """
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
    import doctest
    doctest.testmod()
    main()
    sys.exit(0)