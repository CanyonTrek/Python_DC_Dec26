#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO match text data from a file using
# str testing and then Regex Pattern matching using the re module
"""
    DocString
"""
import re
import sys

# Example of a user function with optional parameter
# passing and default values
def search_pattern(pattern=r"^.{19}$", file=r"f:\labs\words"):
    fh_in = open(file, mode="rt")
    reobj = re.compile(pattern) # COMPILE pattern only once

    for line in fh_in:
        m = reobj.search(line)  # Match precompiled pattern against current line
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
    # cProfile.run("main()") # Analysis output to STDOUT
    cProfile.run("main()", "stats.prof") # Analysis output to a file c:\ python -m pstats stats.prof
    # main()
    sys.exit(0)