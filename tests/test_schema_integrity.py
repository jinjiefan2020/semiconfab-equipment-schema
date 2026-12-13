# SPDX-License-Identifier: MIT
# Copyright (c) 2026 SemiconFab.org
import json
from pathlib import Path
import pytest
from jsonschema import Draft202012Validator, FormatChecker
from build_backend import SOURCE, PACKAGE, sync

def test_schema_mirror():
    assert sync(required=True)
    assert PACKAGE.read_bytes() == SOURCE.read_bytes()

def test_drift_detected(tmp_path):
    target = tmp_path / "schema.json"
    sync(target=target)
    target.write_bytes(target.read_bytes() + b" ")
    with pytest.raises(ValueError, match="Schema drift"):
        sync(required=True, target=target)
    sync(reset=True, target=target)
    assert SOURCE.read_bytes() == target.read_bytes()

def test_strict_examples():
    schema = json.loads(SOURCE.read_bytes())
    Draft202012Validator.check_schema(schema)
    assert schema["$id"] == "https://semiconfab.org/schema/equipment/1.0/schema.json"
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    files = list((SOURCE.parents[1] / "examples").glob("golden-*.json"))
    assert len(files) == 2
    for f in files:
        record = json.loads(f.read_bytes())
        validator.validate(record)
        record["record_id"] += "f"
        assert any(e.validator == "format" and list(e.path) == ["record_id"] for e in validator.iter_errors(record))
