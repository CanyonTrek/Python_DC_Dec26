#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO PRESERVE ONE Python object
# to a pickle file using the pickle module
""" 
    DocString
"""
import pickle
import pprint
import gzip # Others including tarfile, shutil, bz2
movies = { 'lewis': ['hot fuzz', 'wall e', 'the great escape'],
           'wendy': ['target', 'shawshank redemption', 'alien'],
           'jake': ['spider man', 'hot fuzz', 'inception'],
           'callum': ['schindlers list', 'godfather', 'the green mile']
}

# Open FILE HANDLE for WRITING in BINARY mode
# with open(r"f:\labs\projects\Python_DC_dec26\movies.p", mode="wb") as fh_out:
with gzip.open(r"f:\labs\projects\Python_DC_dec26\movies.pgz", mode="wb") as fh_out:
    # pickle.dump(movies, fh_out, protocol=5) # Pickle protocol (0=ASCII, 1-5=BINARY)
    pickle.dump(movies, fh_out, pickle.DEFAULT_PROTOCOL)  # Default=4
    # pickle.dump(movies, fh_out, pickle.HIGHEST_PROTOCOL)  # Default=5

# with open(r"f:\labs\projects\Python_DC_dec26\movies.p", mode="rb") as fh_in:
with gzip.open(r"f:\labs\projects\Python_DC_dec26\movies.pgz", mode="rb") as fh_in:
    films = pickle.load(fh_in)

pprint.pprint(movies)
print("-" * 60)
pprint.pprint(films)
