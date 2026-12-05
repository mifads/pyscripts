#!/usr/bin/env python3

import argparse
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--glob", default="rv4_15a*.[12]*", help="Directory glob")
parser.add_argument("patterns", nargs="+", help="Text patterns to search for")
args = parser.parse_args()

for pattern in args.patterns:
    print(f"{pattern} xxxxxxxxxxxxxxxxx")

    for directory in Path(".").glob(args.glob):
        config = directory / "Base" / "config_emep.nml"
        print(directory, end="")

        try:
            with config.open() as f:
                for line in f:
                    if pattern in line:
                        print(line, end="")
        except FileNotFoundError:
            pass
