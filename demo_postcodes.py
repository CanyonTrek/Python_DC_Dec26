#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO 
""" 
    DocString
"""
import re

valid = 0
invalid = 0
# Open file handle for READING in TEXT mode
fh_in = open(r"f:\labs\postcodes.txt", mode="rt")

for postcode in fh_in:
    if postcode.isspace(): continue

    postcode = re.sub(r"\s+", r"", postcode)
    postcode = postcode.upper()
    postcode = re.sub(r"(\d[A-Z]{2})$", r" \1", postcode)

    m = re.search(r"^[A-Z]{1,2}\d{1,2}[A-Z]? \d[A-Z]{2}$", postcode)
    if m:
        print(postcode)
        valid += 1
    else:
        invalid += 1

print(f"Valid postcodes = {valid}")
print(f"Invalid postcodes = {invalid}")

fh_in.close()
