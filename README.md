# OAE Data Protocol Schemas

Machine-readable schemas for the [OAE Data Management Protocol](https://www.carbontosea.org/oae-data-protocol/1-0-0/),
which sets out how to produce consistent data and metadata for Ocean Alkalinity Enhancement (OAE)
research. The schemas cover OAE projects, experiments, datasets and the variables inside them,
including instrument, analysis and calibration metadata.

📖 **Documentation: [schema.oaedata.org](https://schema.oaedata.org)**

To write a metadata file, use the [OAE Metadata Builder](https://metadata.oaedata.org). It walks
through each section and exports JSON that validates against these schemas. The Excel templates
from the protocol's v1.0 launch (August 25, 2025) are in [`templates/excel`](./templates/excel).

## Versioning

`main` holds work in progress. A release is a tag (`v0.7.0`) with notes on
[GitHub Releases](https://github.com/submarine-mrv/oae-data-protocol/releases), and publishing one
deploys [schema.oaedata.org](https://schema.oaedata.org), the AI skill included. The docs site
always matches the latest release, which is what the public Metadata Builder uses.

The version is the `version` field of `oae_data_protocol.yaml` and of the generated JSON Schema. It
names the latest release and changes only in a release. A metadata file built from an unreleased
commit says so in its `version`: `0.6.1+dev.3c014f7`. See [RELEASE_PROCESS.md](RELEASE_PROCESS.md).

## Generated artifacts

The schemas are written in [LinkML](https://linkml.io). Generated files are committed:

- `project/jsonschema/oae_data_protocol.schema.json`: JSON Schema, for validating metadata files
  and used by the Metadata Builder
- `project/typescript/`: TypeScript types
- `project/vocabularies/nvs_enums.json`: key, title and NERC URI of each Sea Names and Platform Type
  value, for apps that show labels (the JSON Schema lists only the keys)
- `src/oae_data_protocol/datamodel/`: Pydantic models

## Repository layout

```
src/oae_data_protocol/schema/   LinkML schemas, the source of truth
src/oae_data_protocol/datamodel/ generated Pydantic models
src/docs/files/                 hand-written documentation pages
project/                        generated JSON Schema and TypeScript
templates/excel/                v1.0 protocol Excel templates
ontologies/                     NERC snapshots and the QUDT unit vocabulary
tests/                          tests
```

`docs/` is built by `just gen-doc` and is not committed.

## Development

Requires [uv](https://docs.astral.sh/uv/) and [just](https://just.systems/).

```bash
git clone https://github.com/submarine-mrv/oae-data-protocol.git
cd oae-data-protocol
just install
just gen-all
```

| Command | What it does |
|---|---|
| `just gen-all` | Regenerate JSON Schema, TypeScript and Pydantic models |
| `just test` | Validate the schema and run the tests |
| `just lint` | LinkML lint |
| `just vocab-sync` | Regenerate the NERC-backed enums from `nvs-vocabs.yaml` and the snapshots |
| `just vocab-fetch` | Refresh the NERC snapshots in `ontologies/nvs/` |
| `just enums` | Expand the QUDT unit enum |
| `just testdoc` | Build the docs and serve them locally |
| `just` | List every command |

Edit the YAML in `src/oae_data_protocol/schema/`, run `just gen-all`, and commit the schema and
generated files together. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

Built with [LinkML](https://linkml.io) and
[linkml-project-copier](https://github.com/linkml/linkml-project-copier). Developed by
[Submarine Scientific](https://www.submarine.earth), with funding and steering from
[Carbon to Sea](https://www.carbontosea.org). Questions: [data@carbontosea.org](mailto:data@carbontosea.org).

## License

[Apache 2.0](LICENSE)
