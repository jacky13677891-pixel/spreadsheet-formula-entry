"""Write the Spreadsheet Formula entry to /output/entry.txt."""
import os

# The entry is built from short pieces so the file stays easy to read.
PARTS = [
    "FORMULA (Google Sheets):",
    '=TEXTJOIN(", ",TRUE,UNIQUE(FILTER(A2:A100,A2:A100<>"")))',
    "EXAMPLE: A2:A6 = Ana, Bo, Ana, (blank), Cy",
    "-> result: Ana, Bo, Cy.",
    "WHEN: turning a messy sign-up/order list",
    "into one clean comma list for an email or report,",
    "no manual deduping.",
    "CHECKLIST: range covers all rows?",
    "blanks filtered (TRUE skips empties)?",
    "numbers stored as text still dedupe separately",
    "from real numbers—normalize first;",
    "UNIQUE keeps first-seen order,",
    "sort the source if you need A-Z;",
    "Excel needs Microsoft 365 for TEXTJOIN/UNIQUE/FILTER.",
]

ENTRY_TEXT = " ".join(PARTS)


def write_entry():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    assert 1 <= len(ENTRY_TEXT) <= 1000, "entry must be 1 to 1000 characters"
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
