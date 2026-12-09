"""project/enum_names.json matches the titles in the LinkML schema."""

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).parent.parent

spec = importlib.util.spec_from_file_location("enum_names", ROOT / "scripts" / "enum_names.py")
en = importlib.util.module_from_spec(spec)
spec.loader.exec_module(en)


def test_committed_file_is_up_to_date():
    assert en.OUTPUT.read_text() == en.enum_names()


def test_names_are_keyed_by_enum_then_value():
    names = json.loads(en.enum_names())
    assert names["SeaNames"]["north_atlantic_ocean"] == "North Atlantic Ocean"
    assert names["PlatformType"]["research_vessel"] == "research vessel"
