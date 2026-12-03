#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This is a Game of Tanks
""" 
    GOT - Game of Tanks
"""
import sys
from app import tank

def main():
    # Create/Instantiate 3 new Tank objects
    jack_tank = tank.Tank('german', 'tiger')
    wendy_tank = tank.Tank('america', 'sherman')
    sabah_tank = tank.Tank('british', 'churchill')

    # And the game begins..
    jack_tank.accel(64)
    wendy_tank.accel(38)

    sabah_tank.rotate_left(289)
    sabah_tank.accel(29)
    sabah_tank.shoot()

    # And success...
    jack_tank.take_damage(59)
    wendy_tank.take_damage(24)

    # And now for some visuals..
    print(f"Health of Jack's tank is {jack_tank._health}") # POOR CODE!

    # Example of operator overloading (+ operator)
    print(f"Health of Jack's and Wendy's tanks = {jack_tank + wendy_tank}")

    # Jack receives a health boost
    # jack_tank._health = 100 # POOR CODE!
    # print(f"New health of Jack's tank is {jack_tank._health}") # POOR CODE!
    jack_tank.set_health(101) # SETTER :-)
    print(f"New Health of Jack's tank is {jack_tank.get_health()}") # GETTER :-)

    jack_tank.tank_health = 102 # PROPERTY Variable!
    print(f"New Health of Jack's tank is {jack_tank.tank_health}")

    # Example of DUCK Typing
    print(f"Status of Wendys tank is ", str(wendy_tank))
    return None


if __name__ == "__main__":
    main()
    sys.exit(0)