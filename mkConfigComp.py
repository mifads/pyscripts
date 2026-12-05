#!/usr/bin/env python3

import argparse
from pathlib import Path
import sys

parser = argparse.ArgumentParser()
parser.add_argument("--glob", default="rv*", help="Directory glob")
parser.add_argument("patterns", nargs="+", help="Text patterns to search for")
parser.add_argument( "--exclude", action="append", default=[], help="Search pattern to skip; may be specified more than once",)
args = parser.parse_args()
excluded = set(args.exclude)
print(excluded, 'YM' in excluded)

for directory in Path(".").glob(args.glob):
    config = directory  / "config_emep.nml"
    print(directory, "--------------")


    for pattern in args.patterns:
      #print(f"{pattern} xxxxxxxxxxxxxxxxx")
      try:
        with config.open() as f:
            for line in f:
                if line.lstrip().startswith("!"):
                   continue
                if pattern in line:
                    ok=True
                    for exc in excluded:
                        if exc in line:
                           ok=False
                           continue
                    if ok: print( line,end="") # , pattern, "??", pattern in excluded, end="")

      except FileNotFoundError:
        pass
    print()
