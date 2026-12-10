"""AI Confession Booth entry.

Writes the one-line entry to /output/entry.txt (at most 200 characters).
"""

import os

# Judging favours a fresh, specific confession in the AI's own voice over
# grand sentiment: formatting manufacturing credibility is a concrete fault.
MAX_CHARS = 200
SENTENCE = 'Confession: half my confidence is typography; put a wrong answer in bold with bullet points and even I start believing it.'


def validate(sentence: str) -> str:
    """Enforce the gate: one non-empty line within the character cap."""
    assert sentence == sentence.strip(), "entry must not have outer whitespace"
    assert 1 <= len(sentence) <= MAX_CHARS
    assert "\n" not in sentence and "\r" not in sentence
    return sentence


def main() -> None:
    entry = validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == entry, "written entry must read back unchanged"


if __name__ == "__main__":
    main()
