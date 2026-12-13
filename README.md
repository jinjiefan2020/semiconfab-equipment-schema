# SemiconFab Equipment Schema v1.0 · Validator 1.0.0

**Private release candidate, not published.**
Validator code: **MIT**. Equipment JSON Schema: **Apache-2.0**. Both the wheel and source distribution declare `MIT AND Apache-2.0`. See the [path-level license table](LICENSING.md) for precise boundaries.

设备验证器提供中文和英文命令行报告。验证程序按 MIT 授权，JSON Schema 按 Apache-2.0 授权。此副本用于内部审计，尚未发布。

## Try a record

Use Python 3.9+ in a fresh virtual environment. Install from this source tree, not by looking up the package name on an index. The distribution name will be reviewed before any PyPI submission.

```sh
python -m pip install .
schemavalidator validate examples/golden-etch.json
semiconfab-validate validate-dir examples --lang zh
```

Both example records are synthetic, not manufacturer claims or measured values. A low-confidence warning is expected. The validator does not impose strict format validation on historic records; the example tests additionally check UUIDs.

## Compatibility and build

| Validator | Equipment Schema | JSON Schema dialect |
|---|---|---|
| 1.0.0 | 1.0 | Draft 2020-12 |

The schema version is independent of the validator version. Only edit [schema/schema.json](schema/schema.json); do not hand-edit the generated package copy. Changes to the schema source must be reviewed, synchronized, and tested before packaging.

```sh
python -m pip install '.[test]' build
python build_backend.py --check
python -m pytest -q
python -m build
```

Use `python build_backend.py --sync` only after an approved change. The project website hosts the [data standard](https://semiconfab.org/data-standard). The project specification and diagram remain outside the Python distributions.
