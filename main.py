"""Entry for the make.fun bounty "One sentence that makes a stranger smile".

This program writes the single approved one-line entry to /output/entry.txt.
It uses only the Python standard library, makes no network calls, and always
produces the same file.
"""

from pathlib import Path

LINE = "You look like someone whose day is about to get unexpectedly better — and I hope I'm right."

OUTPUT_PATH = Path("/output/entry.txt")


def main():
    # Make sure the output directory exists before writing.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the line, with no trailing newline, in UTF-8.
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
