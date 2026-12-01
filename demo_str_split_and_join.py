#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO split strings and rejoin using the
# str.split() and str.join() methods
""" 
    DocString
"""
# Sample line from /etc/passwd on Linux for the root user account
#         0  1 2 3       4          5       6
line = "root:x:0:0:The Super User:/root:/bin/ksh"

# I want to MODIFY the str object! BUT str are immutable!
fields = line.split(":") # Returns a list object (mutable!)
fields[4] = "The administrator"
fields[6] = "/bin/bash"

line = ":".join(fields) # Return a new str
print("modified line =", line)
