"""gen-doc with whole descriptions in tables.

LinkML cuts a table description at the first period or newline and at 80 characters.
Takes the same arguments as gen-doc.
"""

from linkml.generators import docgen


def table_cell(text):
    """The whole description on one line, so it fits a Markdown table cell."""
    return " ".join((text or "").split()).replace("|", "\\|")


docgen.enshorten = table_cell

if __name__ == "__main__":
    docgen.cli()
