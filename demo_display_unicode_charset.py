#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will display the entire Unicode (utf-8) charset
""" 
    DocString
"""

# ITERATE through the Unicode char positions 0->65535
for pos in range(0, 65535):
    try:
        print(chr(pos), end=" ")
        if pos % 16 == 0:
            print()
    except UnicodeEncodeError:
        print(" ")