#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO COPY and optionally filter
# a source collection using several approaches
""" 
    DocString
"""

students = ['jake', 'lewis', 'rebecca', 'connor', 'callum', 'sabah', 'jake',
            'grace', 'isla', 'jake']

# COPY and FILTER the source collection/list...USING
# 1. Iterator for loop + source, if condition (filtering), expression
wee_names = []
for name in students: # 1.Iterator loop plus source
    if len(name) <= 5: # 2.Condition (filtering):
        wee_names.append(name.upper()) # 3.Expression
print(f"1.Short names = {wee_names}")

def filter_names(name):
    """ Return True if parameter passes business logic """
    if len(name) <= 5:
        return True
    else:
        return False

# 2. Iterator for loop + source, User function (filtering), expression
wee_names = []
for name in students: # 1.Iterator loop plus source
    if filter_names(name): # 2.Condition (filtering):
        wee_names.append(name.upper()) # 3.Expression
print(f"2.Short names = {wee_names}")

# 3. Iterator for loop + source, built-in filter() + user function
wee_names = list(filter(filter_names, students))
print(f"3.Short names = {wee_names}")

# 4. Iterator for loop + source, built-in filter() + lambda function
wee_names = list(filter(lambda name:len(name) <= 5, students))
print(f"4.Short names = {wee_names}")

# 5. List COMPREHENSION = expression, for loop + source, optional condition
wee_names = [ name.upper() for name in students if len(name) <= 5 ]
print(f"5.Short names = {wee_names}")

# 5.1 List COMPREHENSION = expression, for loop + source, optional condition
wee_names = [ (name.upper(), len(name)) for name in students if len(name) <= 5 ]
print(f"5.1.Short names = {wee_names}")

# 5.2 DICT COMPREHENSION = expression, for loop + source, optional condition
# FREE EXTRA FILTERING - all duplicate keys are removed
wee_names = { name.upper(): len(name) for name in students if len(name) <= 5 }
print(f"5.1.Short names = {wee_names}")

# 5.3 SET COMPREHENSION = expression, for loop + source, optional condition
# FREE EXTRA FILTERING - all duplicate VALUES are removed
wee_names = { name.upper() for name in students if len(name) <= 5 }
print(f"5.3.Short names = {wee_names}")

# We could use a SET comprehension to solve the lotto generator scenario.
import random
# lotto = { num for num in random.sample(range(1, 50), 6) } # Using COMPREHENSION
lotto = sorted(random.sample(range(1, 50), 6)) # SIMPLER SOLUTION
print(lotto)