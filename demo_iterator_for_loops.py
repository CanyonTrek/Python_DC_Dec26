#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO ITERATE through a
# sequence (str/tuples/list/dict keys/sets) using an ITERATOR
# for loop
""" 
    DocString
"""
#              0               1             2               3
heroes = ['lyndsey vonn', 'spongebob', 'ada lovelace', 'alan turing',
          'guido van rossum', 'patrick star']

# ITERATE through the sequence using an ITERATOR for loop
for name in heroes:
    print(name, end="\n")
print(heroes)

# ITERATE through the sequence using and modify the objects
# using an ITERATOR for loop
idx = 0
for name in heroes:
    print(name.upper(), end="\n")
    heroes[idx] = name.upper()
    idx += 1
print(heroes)

# using an ITERATOR for loop and the built-in enumerate(seq, start) function
for (idx, name) in enumerate(heroes, start=0):
    print(name.title(), end="\n")
    heroes[idx] = name.title()
print(heroes)