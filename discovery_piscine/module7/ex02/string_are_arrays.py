#!/usr/bin/env python3

import sys

if len(sys.argv) != 2:
    print("none")
else:
    result = ""
    for ch in sys.argv[1]:
        if ch == "z":
            result += "z"
    if result == "":
        print("none")
    else:
        print(result)