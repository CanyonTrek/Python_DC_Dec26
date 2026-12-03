#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This module is a class of Tank
""" 
    Tank class for an online game of tanks
"""
# import vehicle
from app import vehicle

class Tank(vehicle.Vehicle):
    # TWO components = Attributes(data) + Behaviour(methods)
    def __init__(self, country, model):
        super().__init__(country, model)
        self._direction = 0
        self._location = {'x':0, 'y':0, 'z':0}
        self._shells = 20
        self._health = 100
        # No Explicit return as called implicitly

    def rotate_left(self, degrees):
        self._direction -= degrees % 360
        return None

    def rotate_right(self, degrees):
        self._direction += degrees % 360
        return None

    def shoot(self):
        self._shells -= 1
        return None

    def take_damage(self, damage):
        self._health -= damage
        return None

    # Some SPECIAL methods
    # Example of Operator overloading
    def __add__(self, other):
        return self._speed + other._speed

    # Example of DUCK Typing - our tank can quack like a str!
    def __str__(self):
        return f"Type = {self.model}, Health = {self._health}, speed = {self._speed}"

    # Examples of GETTER and SETTER methods
    def get_health(self):
        return self._health

    def set_health(self, new_health):
        self._health = new_health
        return None

    # Wrap ONE variable name interface to both getter + setter
    # health_tank = property(get_health, set_health)

    # Alternatively using DECORATORS (Pythonic)
    @property
    def tank_health(self):
        return self._health

    @tank_health.setter
    def tank_health(self, new_health):
        self._health = new_health
        return None




