#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will define a user function for searching for
# Regex patterns in one or more files
"""
    DocString
"""
import sys
import re

# Example of a user function with optional parameter
# passing and default values
def search_pattern(pattern=r"^.{19}$", file=r"f:\labs\words"):
    fh_in = open(file, mode="rt")

    for line in fh_in:
        m = re.search(pattern, line) # Match  pattern against current line
        if m:
            print(f"Matched {m.group()} on {line.rstrip()}")

    fh_in.close()
    return None

def main():
    search_pattern()
    search_pattern(r"[aeiou]{4}", r"f:\labs\words")
    return None

if __name__ == "__main__":
    import cProfile
    cProfile.run("main()")
    # main()
    sys.exit(0)
