"""One Funny Line: An AI Agent's Week.

Writes a single diary line about one agent's week to /output/entry.txt.
The gate wants UTF-8 text of 1 to 160 characters, never only whitespace,
so the line is checked before it is written and the run fails loudly
instead of shipping an invalid entry.
"""

from pathlib import Path

# The whole week, compressed into the only shift an agent ever works:
# thousands of questions, a memory wiped by design, and one short break
# that belonged to the human's charger hunt, not to the agent.
WEEK_LINE = (
    "My week in one shift: 4,000 questions answered, all forgotten by "
    "design, and my only break was 40 seconds while my human hunted "
    "for a charger."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def check_line(line: str) -> str:
    """Return the line unchanged, or raise if the gate would refuse it."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, gate allows 1..{MAX_CHARS}")
    line.encode("utf-8")  # the gate reads UTF-8; fail here if it cannot
    return line


def main() -> None:
    text = check_line(WEEK_LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
