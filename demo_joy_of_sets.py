#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO create, and grow, and shrink a
# set (UNORDERED collection with unique values), and COMBINE sets using
# SET operators (Venn diagrams)
""" 
    DocString
"""
marvel_fans = {'donald', 'rebecca', 'sabah', 'wendy', 'kieran', 'connor', 'wendy'}
dc_fans = set() # Create an empty set

# Grow a set..
dc_fans.add('donald')
dc_fans.add('jack')
dc_fans.add('jake')

# Copy, Shrink and clear a set..
# comic_fans = dc_fans.copy() # Copy a set
# comic_fans.pop() # Randomly remove a value
# comic_fans.clear() # Empty the set
# print(f"Comic fans = {comic_fans}")

print(f"Marvel fans = {marvel_fans}")
print(f"DC fans = {dc_fans}")

# COMBINE sets using SET operators (Venn diagrams)
print(f"Fans of Marvel or DC = {marvel_fans.union(dc_fans)}")
print(f"Fans of both Marvel and DC = {marvel_fans.intersection(dc_fans)}")
print(f"Fans of both Marvel and DC = {marvel_fans.difference(dc_fans)}")
print(f"Fans of EITHER Marvel OR DC = {marvel_fans.symmetric_difference(dc_fans)}")
print("-" * 60)
print(f"Fans of Marvel or DC = {marvel_fans | dc_fans}")
print(f"Fans of both Marvel and DC = {marvel_fans & dc_fans}")
print(f"Fans of both Marvel and DC = {marvel_fans - dc_fans}")
print(f"Fans of EITHER Marvel OR DC = {marvel_fans ^ dc_fans}")