# SemiconFab Equipment Schema v1.0 · Validator 1.0.1

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25171178.svg)](https://doi.org/10.5281/zenodo.25171178)

Validate a single equipment record or a directory of JSON files. The CLI reports missing fields and invalid values in English or Chinese.

Validator code: **MIT**. Equipment JSON Schema: **Apache-2.0**. Both the wheel and source distribution declare `MIT AND Apache-2.0`. The [specification and diagram](https://github.com/jinjiefan2020/semiconfab-equipment-schema/blob/main/docs/SPEC.md) are available separately under CC BY 4.0. See the [license map](LICENSING.md) for details.

验证器可检查单份或成批设备记录，并用中英文报告错误。验证程序采用 MIT 许可，设备 JSON Schema 采用 Apache-2.0 许可，规范正文和分层图采用 CC BY 4.0 许可。

## Try a record

Use Python 3.9+ in a fresh virtual environment. Install from this source tree, not by looking up the package name on an index. The distribution will be renamed before any PyPI submission. The Python import remains `schemavalidator`.

```sh
python -m pip install .
schemavalidator validate examples/golden-etch.json
semiconfab-validate validate-dir examples --lang zh
```

Both example records are synthetic, not manufacturer claims or measured values. A low-confidence warning is expected. The validator does not impose strict format validation on historic records; the example tests additionally check UUIDs.

## Compatibility and build

| Validator | Equipment Schema | JSON Schema dialect |
|---|---|---|
| 1.0.1 | 1.0 | Draft 2020-12 |

The schema version is independent of the validator version. Only edit [schema/schema.json](schema/schema.json); do not hand-edit the generated package copy. Changes to the schema source must be reviewed, synchronized, and tested before packaging.

```sh
python -m pip install '.[test]' build
python build_backend.py --check
python -m pytest -q
python -m build
```

Use `python build_backend.py --sync` only after an approved change. The project website hosts the [data standard](https://semiconfab.org/data-standard). The project specification and diagram remain outside the Python distributions.
