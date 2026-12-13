# SPDX-License-Identifier: MIT
# Copyright (c) 2026 SemiconFab.org
"""Schema mirror check and regeneration commands."""
import argparse
from _build.backend import SOURCE, PACKAGE, sync

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--sync", action="store_true")
    group.add_argument("--check", action="store_true")
    args = parser.parse_args()
    print(sync(reset=args.sync, required=args.check))
