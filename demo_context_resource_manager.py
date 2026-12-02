#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo a SAFER way of managing resources
# like file handles using a context resource manager (with statement)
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
with open(r"f:\labs\projects\Python_DC_dec26\movies.txt", mode="wt") as fh_out:
    for name in movies.keys():
        print(f"{name} {movies[name]}", end="\n")
        fh_out.write(f"{name} {movies[name]}\n")
    # end of BLOCK, file handle auto closed

print("-" * 60)

with open(r"f:\labs\projects\Python_DC_dec26\movies.txt", mode="rt") as fh_in:
    for line in fh_in:
        print(line, end="", file=sys.stdout)
