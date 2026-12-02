#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO define a Variadic function - a function
# that allows a variable number of parameters
"""
    This program consists of several functions to search for
    regex patterns in one or more files..
"""
import re

# Example of a Variadic function that allows variable number
# of parameters as a TUPLE(arg1, arg2,. arg3...)
def search_pattern(pattern=r"^.{19}$", *files):
    """ Search for Regex pattern in one or more files and return lines matched """
    lines = 0
    for file in files:
        fh_in = open(file, mode="rt")
        reobj = re.compile(pattern) # PRECOMPILE pattern ONCE ONLY

        for line in fh_in:
            m = reobj.search(line) # Match precompiled pattern against current line
            if m:
                print(f"Matched {m.group()} on {line.rstrip()}")
                lines += 1
        fh_in.close()
    return lines


num_lines = search_pattern(r"^.{19}$", r"f:\labs\words", r"f:\labs\words2", r"f:\labs\words3")
print(f"Lines matched = {num_lines}")