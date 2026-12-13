# SPDX-License-Identifier: MIT
# Copyright (c) 2026 SemiconFab.org
"""PEP 517 shim: materialize only from the canonical schema; fail on drift."""
from pathlib import Path
import argparse
import hashlib
import json

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "schema" / "schema.json"
PACKAGE = ROOT / "schemavalidator" / "schema.json"

def sync(*, reset=False, required=False, source=SOURCE, target=PACKAGE):
    data = source.read_bytes()
    json.loads(data)
    if target.is_file():
        if target.read_bytes() == data:
            return hashlib.sha256(data).hexdigest()
        if not reset:
            raise ValueError("Schema drift: regenerate the package via build_backend.py --sync")
    elif required:
        raise FileNotFoundError("Package schema mirror missing")
    target.write_bytes(data)
    return hashlib.sha256(data).hexdigest()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--sync", action="store_true")
    group.add_argument("--check", action="store_true")
    args = parser.parse_args()
    print(sync(reset=args.sync, required=args.check))
else:
    from setuptools import build_meta as _backend
    def _guard(hook):
        def run(*args, **kwargs):
            sync()
            return hook(*args, **kwargs)
        return run
    build_sdist = _guard(_backend.build_sdist)
    build_wheel = _guard(_backend.build_wheel)
    get_requires_for_build_wheel = _guard(_backend.get_requires_for_build_wheel)
    get_requires_for_build_sdist = _guard(_backend.get_requires_for_build_sdist)
    prepare_metadata_for_build_wheel = _guard(_backend.prepare_metadata_for_build_wheel)
    build_editable = _guard(_backend.build_editable)
    get_requires_for_build_editable = _guard(_backend.get_requires_for_build_editable)
    prepare_metadata_for_build_editable = _guard(_backend.prepare_metadata_for_build_editable)
