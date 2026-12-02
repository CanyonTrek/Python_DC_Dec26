#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO define, name, call and
# optionally pass parameters in and optionally return a value.
""" 
    DocString
"""
# Example of a user function with optional
# parameter passing, and default values,
# and Annotations (embedded type comment)
# Can enforce named parameters(*,)
def say_hello(greeting: str = "hola", recipient: str = "mi amigo")->None:
    message = f"{greeting} {recipient}"
    print(message)
    return None

say_hello("hello", "my friends") # Positional parameter passing
say_hello(greeting="ciao", recipient="amici") # Named parameter passing
say_hello(recipient="mes amis", greeting="bonjour") # Named parameters (in different order)
say_hello("helo", recipient="frrind") # Mixed parameter passing (positional->named)
say_hello("hola", 'mi amigo')
say_hello()

print(f"Annotations for say_hello = {say_hello.__annotations__}") # FACT Finding