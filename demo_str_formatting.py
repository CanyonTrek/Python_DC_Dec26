#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO format strings several
# different ways including str concatenation, escape chars, str
# justification methods, using str.format() and f-strings!
""" 
    DocString
"""
# Distance of planets to Sun in giga metres(Gm).
planets = {'Mercury': 57.91,
           'Venus': 108.2,
           'Earth': 149.597870,
           'Mars': 227.94
}

# ITERATE through the dictionary keys and display planetary info
# using str concatenation and escape chars - Meh!
for planet in planets.keys():
    print("\t\t" + planet + ": \t" + str(planets[planet]) + " Gm")

print("-" * 50)
# using str concatenation and justification methods - OK!
for planet in planets.keys():
    print(planet.rjust(12) + ": " + str(planets[planet]).rjust(12, '.') + " Gm")

print("-" * 50)
# using str.format() - GOOD!
for planet in planets.keys():
    print("{0:>12s}: {1:.>12.3f} Gm ".format(planet, planets[planet]))

print("-" * 50)
# From Python 3.5 onwards -> f-strings! - my favourite!
for planet in planets.keys():
    print(f"{planet:>12s}: {planets[planet]:.>12.3f} Gm")
