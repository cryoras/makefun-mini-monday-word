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
    # The 1–20 limit counts Unicode code points, not encoded UTF-8 bytes.
    if not 1 <= len(text) <= 20:
        raise ValueError(f"Entry must contain 1 to 20 characters; got {len(text)}.")
    # A string containing only whitespace is not an eligible entry.
    if not text.strip():
        raise ValueError("Entry must not consist only of whitespace.")
    # Reject text that cannot be represented as valid UTF-8 before writing.
    try:
        payload = text.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise ValueError(
            "Entry must be valid UTF-8; unpaired surrogates are not allowed."
        ) from exc
    # The single-word requirement excludes all whitespace, including newlines.
    if any(character.isspace() for character in text):
        raise ValueError("Entry must be one word with no spaces or other whitespace.")
    # This entry uses letters only to exclude punctuation and numeric tokens.
    if not text.isalpha():
        raise ValueError("Entry must contain letters only; no digits or punctuation.")
    return payload


def main() -> None:
    """Create the output directory and write the validated, fixed entry."""
    payload = validate_entry(ENTRY_TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
