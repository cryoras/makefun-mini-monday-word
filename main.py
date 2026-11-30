"""Write Renday, a proposed new name for Monday, as the entire entry.

The gate requires valid UTF-8 text of 1–20 characters that is not only
whitespace. This entry additionally requires one alphabetic word with no
spaces or other whitespace. It targets the judge's criteria in order:
one replacement weekday word, a name rather than a description or joke,
easy pronunciation and recall, a brisk working-week opening, and natural
use wherever Monday appears in ordinary sentences.

The content is constant. MAKEFUN_OUTPUT_DIR changes only its destination;
the default destination is /output/entry.txt. No newline is appended.
"""

import os
from pathlib import Path


ENTRY_TEXT = "Renday"


def validate_entry(text: str) -> bytes:
    """Validate the gate and single-word requirement before any file write."""
    if not 1 <= len(text) <= 20:
        raise ValueError("Entry must contain 1 to 20 characters.")
    if not text.strip():
        raise ValueError("Entry must not consist only of whitespace.")
    payload = text.encode("utf-8", errors="strict")
    if any(character.isspace() for character in text) or not text.isalpha():
        raise ValueError("Entry must be exactly one alphabetic word.")
    return payload


def main() -> None:
    """Create the output directory and write the validated, fixed entry."""
    payload = validate_entry(ENTRY_TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
