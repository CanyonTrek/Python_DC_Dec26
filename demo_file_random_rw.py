#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO open, and close file handle
# for RANDOM read and writing.
""" 
    DocString
"""
SOF = 0 # Start of file
CUR = 1 # Current file position
EOF = 2 # End of file

# Open FILE HANDLE for READING in TEXT mode (seek from 0=SOF)
with open(r"f:\labs\projects\Python_DC_dec26\movies.txt", mode="rt") as fh_in:
    fh_in.seek(90, SOF) # Seek forwards 90 chars from SOF
    text = fh_in.read(30)
    print(f"Text at {fh_in.tell() - len(text)}: {text}")

    fh_in.seek(135, SOF) # Seek forwards 135 chars from SOF
    text = fh_in.read(30)
    print(f"Text at {fh_in.tell() - len(text)}: {text}")

# Open FILE HANDLE for READING in BINARY (seek from 0, 1, and 2) mode
with open(r"f:\labs\projects\Python_DC_dec26\movies.txt", mode="rb") as fh_in:
    fh_in.seek(-85, EOF) # Seek back 85 bytes from EOF
    text = fh_in.read(30)
    print(f"Text at {fh_in.tell() - len(text)}: {text}")

    fh_in.seek(-90, CUR) # Seek backwards 90 bytes from current byte position
    text = fh_in.read(30)
    print(f"Text at {fh_in.tell() - len(text)}: {text}")