#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO create and use lambda function
""" 
    DocString
"""

def add(x, z):
    """ Return SUM of the parameters x and z as a float """
    return float(x + z)

def mul(x, z):
    """ Return PRODUCT of the parameters x and z as a float """
    return float(x * z)

print(f"4 + 3 = {add(4, 3)}")
print(f"4 * 3 = {mul(4, 3)}")

# Alternatively we could use a LAMBDA function and embed the code
# where it is called from
print(f"4 + 3 = {(lambda x, z:float(x + z))(4, 3)}")
