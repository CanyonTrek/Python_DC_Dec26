#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO 
""" 
    DocString
"""
import re
#             block      TOTAL   USED    AVAIL   %USED   MOUNTPOINT
home_fs = "/dev/sda2   1467729  48728   123123    %15    /home/rebecca"

nums = re.findall(r"\b\d+\b", home_fs) # Returns LIST of all digit sequences
print(nums)

# OR ITERATE through each sequence of digits one at a time
for m in re.finditer(r"\b\d+\b", home_fs):
    print(f"Matched {m.group()} at {m.start()}-{m.end()}")