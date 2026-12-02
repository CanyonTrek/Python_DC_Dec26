#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO open, and close, a TEXT file
# for reading, writing and appending
""" 
    DocString
"""
import sys
movies = { 'lewis': ['hot fuzz', 'wall e', 'the great escape'],
           'wendy': ['target', 'shawshank redemption', 'alien'],
           'jake': ['spider man', 'hot fuzz', 'inception'],
           'callum': ['schindlers list', 'godfather', 'the green mile']
}

# Open FILE HANDLE for WRITING in TEXT mode
fh_out = open(r"f:\labs\projects\Python_DC_dec26\movies.txt", mode="wt")

# ITERATE through the keys and write movie data to file
for name in movies.keys():
    print(f"{name} {movies[name]}", end="\n", file=sys.stdout)
    print(f"{name} {movies[name]}", end="\n", file=fh_out)
    # fh_out.write(f"{name} {movies[name]}\n")

# fh_out.flush() # Flush buffers
fh_out.close() # Flush buffers and close file handle

print("-" * 60)

# Open FILE HANDLE for READING in TEXT mode
fh_in = open(r"f:\labs\projects\Python_DC_dec26\movies.txt", mode="rt")

# text = fh_in.read() # Read ENTIRE file into str. BE CAREFUL!
# text = fh_in.read(30) # Read NEXT 30 chars into str.
# text = fh_in.readline() # Read NEXT LINE into str.
# lines = fh_in.readlines() # Read ENTIRE file into LIST! BE CAREFUL!
# print(f"Line 1 = {lines[0]}")
# print(f"Last lines = {lines[-1]}")

# ITERATE through file handle one line at a time using
# an ITERATOR for loop plus FileHandle (Iterator = next/iter)
# for line in open(r"f:\labs\projects\Python_DC_dec26\movies.txt", mode="rt"):
for line in fh_in:
    print(line, end="", file=sys.stdout)

fh_in.close()