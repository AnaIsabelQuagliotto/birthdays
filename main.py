#! /usr/bin/env python3
"""This script parses a person's first and last name from command-line
arguments and prints their birthday using the bdpackage module."""

import sys
from bdpackage.bdmodule import return_birthday


if len(sys.argv) == 3:
    first_name, last_name = sys.argv[1], sys.argv[2]
    return_birthday(f"{first_name} {last_name}")
else:
    sys.exit("Usage: python main.py <firstname> <lastname>")
