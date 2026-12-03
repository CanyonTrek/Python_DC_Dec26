#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script is an ultra realistic calculator app
""" 
    Calc App with Basic, Advanced and Scientific features
"""
import sys
from app import basic

def main():
    menu = """
            Menu Options
            ------------
            1.Display basic examples
            2.Display advanced examples
    """

    while True:
        print(menu)
        option = input("Enter option (1-2,q=quit): ")

        match option:
            case "1":
                print(f"########## BASIC Examples ###########")
                print(f"10 + 9 + 8 + 7 = {basic.add(10, 9, 8, 7)}")
                print(f"10 * 9 * 8 8 7 = {basic.mul(10, 9, 8, 7)}")
                print(f"10 / 9 = {basic.div(10, 9)}")
                print(f"########## BASIC Examples ###########")
            case "2":
                pass
            case "q":
                print("Quitting app..")
                break
            case _:
                print("Invalid option")
    return None

# Namespace trick
if __name__ == "__main__":
    # Execute only if ran directly as a program
    # IGNORE if imported as a module
    main()
    sys.exit(0)