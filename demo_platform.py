#! /usr/bin/env python3
# Author: DCameron
# Version: 1.0
# Description: This script will demo HOWTO test what platform your script is
# running on
""" 
    DocString
"""

import sys
import os

if sys.platform == "win32":
    h_path = os.environ['HOMEPATH']
    net_svc = "c\windows\system32\drivers\etc\services"
elif sys.platform == "linux":
    h_path = os.environ['HOME']
    net_svc = "/etc/services"
else:
    print("Running on", sys.platform)

print("Home directory is", h_path)