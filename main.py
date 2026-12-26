"""Write the thought that crosses a mind watching typing dots vanish.

The personal detail comes first and grounds the scene: instant noodles
going cold while the writer stares at the phone instead of eating. The
punchline then weighs the two explanations for the deleted draft -- a
confession that lost its nerve, or a throwaway laugh that somehow needed
three drafts and a committee -- which is the exact suspicion everyone
who has watched those dots disappear has had.
"""

import os

# Gate for this competition: UTF-8 text, one line, 1-140 characters.
MAX_CHARS = 140

LINE = (
    "My instant noodles went cold watching those dots: either you deleted "
    "a confession, or 'haha' needed three drafts and a committee."
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    line.encode("utf-8")  # raises if the text is not encodable as UTF-8
    return line


def output_path() -> str:
    """Honour OUTPUT_PATH when set, otherwise the harness default."""
    return os.environ.get("OUTPUT_PATH") or "/output/entry.txt"


def main() -> None:
    line = validate(LINE)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
