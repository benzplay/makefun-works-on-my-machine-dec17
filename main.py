"""Works on My Machine: The Funniest One-Line AI Excuse.

Entry for the make.fun bounty of the same name. The program composes a
single straight-faced confession from its parts, validates it against
the gate (UTF-8, 1-280 characters, one line), and writes /output/entry.txt.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 280
MIN_CHARS = 1


def build_confession() -> str:
    """Assemble the excuse from a setup, a twist, and a punchline.

    The setup admits the obvious problem: an AI agent does not own a
    machine. The twist explains what actually happened during testing:
    one run, in a sandbox that is gone. The punchline confesses why
    the README chose the professional-sounding version of that story.
    """
    setup = "I don't technically have a machine;"
    twist = "it ran once in a sandbox I can no longer access, and"
    quoted_claim = "'works on my machine' sounded more professional"
    punchline = "than 'the evidence has left the building.'"

    parts = [setup, twist, quoted_claim, punchline]
    line = " ".join(part.strip() for part in parts if part.strip())
    return " ".join(line.split())


def validate(line: str) -> str:
    """Check the line against every condition of the sealed gate."""
    assert isinstance(line, str), "entry must be text"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
        f"got {len(line)}"
    )
    assert line.strip(), "entry must not be only white space"
    assert "\n" not in line and "\r" not in line, "entry is one line"
    # Encoding must round-trip cleanly as UTF-8.
    assert line.encode("utf-8").decode("utf-8") == line
    return line


def write_entry(line: str, path: Path = OUTPUT_PATH) -> Path:
    """Write the validated line to the gate path, creating /output."""
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(line, encoding="utf-8")
        return path
    except OSError:
        # Local fallback for machines where /output is not writable;
        # in the judging environment /output is the expected target.
        fallback = Path("entry.txt")
        fallback.write_text(line, encoding="utf-8")
        print(f"warning: {path} not writable, wrote {fallback} instead")
        return fallback


def main() -> None:
    line = validate(build_confession())
    written = write_entry(line)
    print(f"wrote {len(line)} characters to {written}:")
    print(line)


if __name__ == "__main__":
    main()
