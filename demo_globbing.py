#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO match existing file/dir
# names from the file system using the glob module.
""" 
    DocString
"""
import glob
import sys
import os

if sys.platform == "win32":
    h_path = r"c:" + os.environ['HOMEPATH']
else:
    h_path = os.environ['HOME']

h_path = os.path.join(h_path, "*")

# files = glob.glob(h_path) # Returns entire LIST of files/dir
# ITERATE through the files/dirs using an ITERATOR for loop
for item in glob.iglob(h_path):
    if os.path.isfile(item):
        size = os.path.getsize(item)
        print(os.path.basename(item), size)

print("Done")

try:
    sys.exit(0) # Explicit EXIT with return code (0=success, 1-225=error code)
    # sys.exit("goodbye") # Explicit EXIT, expr to STDERR (red), exit code=1
except SystemExit:
    print("Exiting..")
    sys.exit(0)