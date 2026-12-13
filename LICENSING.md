# License map for the private D8 candidate

Copyright 2026 SemiconFab.org. This is a project-owned candidate for internal review, not an announcement or change to previously issued copies.

| Material | License and boundary |
|---|---|
| `schemavalidator/*.py`, build tools, configuration, tests, CI, project README and administrative text | [MIT](LICENSE) |
| `examples/golden-*.json` | [MIT](LICENSE); newly generated, wholly synthetic examples, no vendor data |
| `schema/schema.json`, its generated copy `schemavalidator/schema.json` and `schema/README.md` | [Apache-2.0](LICENSES/Apache-2.0.txt) |
| `docs/SPEC.md` and `docs/diagrams/layers.svg` | Proposed [CC BY 4.0](LICENSES/CC-BY-4.0.txt) on project-owned material only. Staged for separate review, not included in the wheel or sdist. |
| External dependency notices and legal texts | Original terms; [third-party notices](THIRD-PARTY-NOTICES.md) reproduced without relicensing |

The wheel and sdist both declare `MIT AND Apache-2.0`: they contain MIT validator code and the Apache-2.0 schema, not a choice of licenses for either component. The full MIT and Apache-2.0 texts are included. This table does not grant rights to trademarks, software dependencies, externally referenced standards, unrelated data, or platform material. No external dependency code is bundled.
