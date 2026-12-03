#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO HANDLE errors/exceptions
# gracefully using an exception handler = try/except block
""" 
    DocString
"""
import re
import sys

# Example of a user function with optional parameter
# passing and default values
def search_pattern(pattern=r"^.{19}$", file=r"f:\labs\words"):
    try:
        fh_in = open(file, mode="rt")
    except FileNotFoundError as err:
        print(f"Error {err.args[0]}, message={err.args[1]}, {err.filename}", file=sys.stderr)
        sys.exit(1)
    except PermissionError as err:
        print(f"Error {err.args[0]}, message={err.args[1]}, {err.filename}", file=sys.stderr)
        sys.exit(2)
    except OSError as err:
        print(f"Error {err.args[0]}, message={err.args[1]}, {err.filename}", file=sys.stderr)
        sys.exit(3)
    except Exception as err:
        print("Another error occurred - investigate", file=sys.stderr)
        sys.exit(4)
    else:
        # Executes ONLY if try block succeeds
        reobj = re.compile(pattern) # COMPILE pattern only once
        for line in fh_in:
            m = reobj.search(line)  # Match precompiled pattern against current line
            if m:
                print(f"Matched {m.group()} on {line.rstrip()}")
        fh_in.close()
    finally:
        # EXECUTES ALWAYS try(succeeds or fails)
        print("And now for something completely different..")
    return None

def main():
    search_pattern(r"[aeiou]{4}", r"f:\labs\wrds")
    return None

if __name__ == "__main__":
    main()
    sys.exit(0)