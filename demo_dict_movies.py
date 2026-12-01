#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO create, and grow, and shrink,
# and access dict (Unordered Collection with unique keys).
# Py 3.6 onwards dict are INSERTION order!
""" 
    DocString
"""
import pprint

# Create a multi-dimensional dict
movies = { 'lewis': ['hot fuzz', 'wall e', 'the great escape'],
           'wendy': ['target', 'shawshank redemption', 'alien'],
           'jake': ['spider man', 'hot fuzz', 'inception']
}
# Grow a dict
movies['callum'] = ['schindlers list', 'godfather', 'the green mile']

# Shrink a dict..
# movies.pop('jake') # Remove key+value
# movies.popitem() # Remove last inserted key+value

# films = movies.copy() # Copies dict
# films.clear() # Empty dict

# Display the dict
pprint.pprint(movies)
print("-" * 60)
print(f"Jake's favourite movies are {movies['jake']}")
print(f"Jake's favourite movies are {movies.get('jake')}")
print(f"Wendy's favourite movie is {movies['wendy'][0]}")
print("-" * 60)

# ITERATE through dict keys using the dict.keys()
for name in movies.keys():
    print(f"{name} loves the films {movies[name]}")

print("-" * 60)
# ITERATE through dict VALUES using the dict.values()
for films in movies.values():
    print(f"Recommended films: {films}")

print("-" * 60)
# ITERATE through dict KEYS+VALUES using the dict.items()
for (name, films) in movies.items():
    print(f"{name} likes the films {films}")