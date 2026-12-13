# Contributing

## Propose a change

For a schema change, open an RFC issue before submitting a patch. Describe the fields affected, show synthetic records before and after, and explain which existing producers and readers can still use them. Check optional additions against older readers: some objects reject unknown fields. Removing a supported field, requiring a new field or narrowing accepted values can break existing records. Breaking changes require a new major schema version and continued access to the previous version.

Edit only `schema/schema.json` for schema changes. After approval, run `python build_backend.py --sync` to regenerate the package copy. Add positive and negative tests and run the [build and validation checks](README.md#compatibility-and-build).

## Rights and sign-off

Contribute only work you have the right to submit under the [license for the affected path](LICENSING.md). Use synthetic examples. Exclude vendor records, datasheets, confidential information and third-party assets.

Read the DCO 1.1 terms before contributing. If you can certify the origin of your work under those terms, sign off each commit with `git commit -s`. The resulting `Signed-off-by` line includes your name and email address.
