"""makefun-typing-dots: one line about dots that promised, then bailed."""

from pathlib import Path

# 11:47 p.m., one dumpling left in the steamer, a sister mid-sentence.
STEAMER_LAST_WORD = (
    "At 11:47 p.m. my sister's typing dots pulsed for a full minute, "
    "then died — so I ate the last dumpling she'd been about to claim."
)
DUMPLING_BUDGET = 140


def dots_that_bailed(line: str) -> str:
    """Return the line only if it keeps the contest's small promises."""
    if "\n" in line or "\r" in line:
        raise ValueError("one line means one line, even at midnight")
    if len(line) > DUMPLING_BUDGET:
        raise ValueError(f"{len(line)} chars: over the {DUMPLING_BUDGET} limit")
    lowered = line.lower()
    if "typing dots" not in lowered:
        raise ValueError("the dots must actually show up before vanishing")
    if "11:47" not in line:
        raise ValueError("the late-night timestamp is the personal detail")
    if "last dumpling" not in lowered:
        raise ValueError("no last dumpling, no punchline: hesitation must be edible")
    return line


def serve() -> None:
    entry = dots_that_bailed(STEAMER_LAST_WORD)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the entry file is exactly the sentence.
    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    serve()
