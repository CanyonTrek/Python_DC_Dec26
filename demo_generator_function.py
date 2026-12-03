#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO generate collections in a more
# memory efficient way using a generator function and the yield statement
""" 
    DocString
"""

def get_numbers():
    """ Return ENTIRE list of numbers """
    numbers = []
    for x in range(0, 10):
        numbers.append(x)
    return numbers

def generate_numbers():
    """ Yield one object from a collection at a time """
    for x in range(0, 10):
        yield x

# for z in get_numbers():
for z in generate_numbers():
    print(z)

print("-" * 60)
# Alternatively we could use a while loop...
gen = generate_numbers()
while True:
    num = next(gen, -1)
    if num != -1:
        print(num)
    else:
        break

# Alternatively we could manually request next value..
gen = generate_numbers()
num1 = next(gen)
num2 = next(gen)
num3 = next(gen)
print(num1, num2, num3)


