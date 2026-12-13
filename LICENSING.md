# SemiconFab Equipment Schema license map

Copyright 2026 SemiconFab.org. The following terms apply to the listed files in this version. Previously distributed copies retain their original terms.

| Material | License and boundary |
|---|---|
| `schemavalidator/*.py`, build tools, configuration, tests, CI, project README and administrative text | [MIT](LICENSE) |
| `examples/golden-*.json` | [MIT](LICENSE); newly generated, wholly synthetic examples, no vendor data |
| `schema/schema.json`, its generated copy `schemavalidator/schema.json` and `schema/README.md` | [Apache-2.0](LICENSES/Apache-2.0.txt) |
| `docs/SPEC.md` and `docs/diagrams/layers.svg` | [CC BY 4.0](LICENSES/CC-BY-4.0.txt) for the project’s specification text and diagram only. Neither is included in the wheel or sdist. Credit SemiconFab.org, link to the source and license, and indicate changes. |
| External dependency notices and legal texts | Original terms; [third-party notices](THIRD-PARTY-NOTICES.md) reproduced without relicensing |

The wheel and sdist both declare `MIT AND Apache-2.0`: they contain MIT validator code and the Apache-2.0 schema, not a choice of licenses for either component. The full MIT and Apache-2.0 texts are included. This table does not grant rights to trademarks, software dependencies, externally referenced standards, unrelated data, or platform material. No external dependency code is bundled.
