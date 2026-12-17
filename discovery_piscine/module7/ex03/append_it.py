#!/usr/bin/env python3

import sys

if len(sys.argv) < 2:
    print("none")
else:
    for word in sys.argv[1:]:
        if word.find("ism", max(0, len(word) - 3)) == -1:
            print(f"{word}ism")