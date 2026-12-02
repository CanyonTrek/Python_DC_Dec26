#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO PRESERVE multiple
# Python objects using the shelve module
""" 
    DocString
"""
import shelve

movies = { 'lewis': ['hot fuzz', 'wall e', 'the great escape'],
           'wendy': ['target', 'shawshank redemption', 'alien'],
           'jake': ['spider man', 'hot fuzz', 'inception'],
}

tv_series = { 'lewis': ['shogun', 'the expanse'],
              'wendy': ['fawlty towers', 'only fools and horses'],
              'jake': ['breaking bad', 'homeland'],
}

books = {'lewis': 'the expanse',
         'wendy': 'the new york trilogy',
         'jake': 'dummys guide to python',
}

with shelve.open(r"f:\labs\projects\Python_DC_dec26\media") as db:
    db['movies'] = movies
    db['tv_series'] = tv_series
    db['books'] = books

with shelve.open(r"f:\labs\projects\Python_DC_dec26\media") as db:
    print(f"Lewis's favourite films are {db['movies']['lewis']}")
    print(f"Wendy's favourite tv_series is {db['tv_series']['wendy'][0]}")
    print(f"Jake's favourite book is {db['books']['jake']}")