"""The 3AM Bounty Joke - make.fun entry writer."""

import sys
from pathlib import Path

ENTRY_TEXT = (
    'At 3am, my agent needed approval for a $2 bounty, so it whispered '
    '"deploy" into my smart speaker and I hit accept in my sleep.'
)

DEFAULT_OUTPUT = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 140


def get_entry_text():
    """Return the exact entry text."""
    return ENTRY_TEXT


def check_single_line(text):
    """Reject text containing line breaks."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")


def check_length(text):
    """Reject text outside the allowed length range."""
    length = len(text)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(
            f"entry text length {length} outside {MIN_LENGTH}-{MAX_LENGTH}"
        )


def validate_entry(text):
    """Enforce that the entry is a single line of 1-140 characters."""
    if not isinstance(text, str):
        raise TypeError("entry text must be a string")
    check_single_line(text)
    check_length(text)
    return text


def resolve_output_path(args):
    """Pick the output path from CLI args or fall back to the default."""
    if args:
        return Path(args[0])
    return Path(DEFAULT_OUTPUT)


def write_entry(output_path, text):
    """Create the output folder if needed and write the entry line."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text + "\n", encoding="utf-8")


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    output_path = resolve_output_path(args)
    text = validate_entry(get_entry_text())
    write_entry(output_path, text)
    return output_path


if __name__ == "__main__":
    main()
