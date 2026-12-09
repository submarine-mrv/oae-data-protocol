## Add your own just recipes here. This is imported by the main justfile.
##
## Overriding recipes from the root justfile by adding a recipe with the same
## name in this file is not possible until a known issue in just is fixed,
## https://github.com/casey/just/issues/2540

# Full OAE build. Kept as the documented entry point; CI's drift check calls it.
gen-all: gen-project gen-enum-names
    @echo "✓ Full gen-all completed"

# Display names of enum values, which the JSON Schema does not carry.
gen-enum-names:
    uv run python scripts/enum_names.py

# Assemble the distributable oae-metadata skill (and a zip) from skills/, the docs and the schema.
build-skill out="dist/oae-metadata":
    uv run python scripts/build_skill.py --out {{out}}

# ---------- NERC Vocabulary Server (NVS) terms ----------

# Snapshot the NVS concepts the schema uses into ontologies/nvs/ (needs network)
vocab-fetch:
    uv run python scripts/nvs.py fetch

# Regenerate nvs_enums.yaml from nvs-vocabs.yaml and the snapshots
vocab-sync:
    uv run python scripts/nvs.py sync

# Check every NVS meaning and mapping against the snapshots (offline)
vocab-check:
    uv run python scripts/nvs.py check

# ---------- QUDT dynamic enum pipeline ----------

# QUDT's unit.ttl omits an rdf:type declaration for qudt:hasQuantityKind, so
# vskit/oaklib can't resolve it as an ObjectProperty when expanding the unit
# enum. We append the missing declaration to the fetched file.
fetch-qudt-units:
    @mkdir -p ontologies
    rm -f ontologies/unit.ttl
    curl 'https://qudt.org/3.1.7/vocab/unit' -H "Accept: text/turtle" > ontologies/unit.ttl
    echo 'qudt:hasQuantityKind rdf:type owl:ObjectProperty .' >> ontologies/unit.ttl

fetch-vocabularies: vocab-fetch fetch-qudt-units

# Expand dynamic enums from external vocabularies via vskit (installed by oaklib).
enums:
    uv run vskit expand \
        -s src/oae_data_protocol/schema/dynamic_enums.yaml \
        -o src/oae_data_protocol/schema/dynamic_enums_expanded.yaml \
        --config vskit-config.yaml
