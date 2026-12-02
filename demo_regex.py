#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO match text data from a file using
# str testing and then Regex Pattern matching using the re module
""" 
    DocString
"""
import re
# Open file handle for READING in TEXT mode
fh_in = open(r"f:\labs\words", mode="rt")

# Iterate through the file handle one line at a time
for line in fh_in:
    # Example of str testing
    # if line.startswith("Y") and line.rstrip("\n").endswith("n") and "town" in line:
    # m = re.search(r"the", line) # Match lines with 'the'
    # m = re.search(r"^the", line)  # Match lines START with 'the'
    # m = re.search(r"ing$", line)  # Match lines ENDING with 'ing'
    # m = re.search(r"^.ing$", line)  # Match lines of 4 chars ending in 'ing'
    # m = re.search(r"^[adpr]ing$", line)  # Match lines of 4 chars ending in 'ing'
    # m = re.search(r"^[A-Z]", line)  # Match lines start with a CAPITAL
    # m = re.search(r"^...................$", line)  # Match lines of EXACTLY 19 chars
    # m = re.search(r"^.{19}$", line)  # Match lines of EXACTLY 19 chars
    # m = re.search(r"[0-9][0-9][0-9]", line)  # Match lines with 3 consecutive digits
    # m = re.search(r"[aeiou][aeiou][aeiou][aeiou]", line)  # Match lines with 4 consecutive vowels
    # m = re.search(r"[aeiou]{5,}", line)  # Match lines at least 5 consecutive vowels
    # m = re.search(r"\.", line)  # Match lines with a DOT
    # m = re.search(r"[.]", line)  # Match lines with a DOT
    # m = re.search(r"^[A-Z].*[A-Z]$", line)  # Match lines start/end with a CAPITAL
    # m = re.search(r"^[A-Z].{4}[A-Z]$", line)  # Match lines 6 char start/end with a CAPITAL
    # m = re.search(r"^(.)(.).\2\1$", line, flags=re.IGNORECASE|re.MULTILINE) # Match 5 char palindromes
    m = re.search(r"^(.)(.).\2\1$", line)  # Match 5 char palindromes
    # m = re.search(r"^([A-Z]).*\1$", line)  # Match lines start/end with SAME CAPITAL
    # m = re.search(r"onomatopoeia|combust|zesty", line) # Match lines with any of these words
    # m = re.match(r"([A-Z]).*\1$", line)  # AUTO MATCHES START OF LINE!
    # m = re.fullmatch(r"^([A-Z]).*\1\n$", line)  # Match ENTIRE line including HIDDEN CHARS
    if m:
        print(f"Matched {m.group()} on {line.rstrip()} - {m.start()}-{m.end()} "
              f"Groupings = {m.groups()}, group 1 = {m.group(1)}")


fh_in.close()