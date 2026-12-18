"""Write project/enum_names.json: the title of each enum value that has one.

The JSON Schema lists only an enum's keys, so apps read display names from this file.
Its shape, {EnumName: {key: title}}, is what a form library takes as a label map.

    python scripts/enum_names.py           write the file
    python scripts/enum_names.py --check   fail if the file is out of date
"""

import json
import sys
from pathlib import Path

from linkml_runtime.utils.schemaview import SchemaView

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_YAML = ROOT / "src" / "oae_data_protocol" / "schema" / "oae_data_protocol.yaml"
OUTPUT = ROOT / "project" / "enum_names.json"


def enum_names(schema_yaml=SCHEMA_YAML):
    names = {}
    for name, enum in sorted(SchemaView(str(schema_yaml)).all_enums().items()):
        titles = {key: pv.title for key, pv in enum.permissible_values.items() if pv.title}
        if titles:
            names[name] = titles
    return json.dumps(names, indent=1, ensure_ascii=False) + "\n"


if __name__ == "__main__":
    expected = enum_names()
    if sys.argv[1:] == ["--check"]:
        if not OUTPUT.exists() or OUTPUT.read_text() != expected:
            sys.exit(f"{OUTPUT.relative_to(ROOT)} is out of date; run `just gen-all`")
    else:
        OUTPUT.write_text(expected)
        print(f"wrote {OUTPUT.relative_to(ROOT)}")
