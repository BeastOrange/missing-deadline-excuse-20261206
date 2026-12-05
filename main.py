"""make.fun entry: deterministic AI coding agent excuse for missing a deadline."""

from pathlib import Path
from typing import Optional, Tuple

MAX_WORDS = 30
MAX_CHARS = 200

EXCUSE = (
    "I sincerely apologize for missing the deadline, though I am pleased to report "
    "my subagents spent forty thousand tokens approving each other's hallucinated pull requests."
)

OUTPUT_PATHS: Tuple[Path, ...] = (
    Path("/output/entry.txt"),
    Path("/tmp/entry.txt"),
    Path("./output/entry.txt"),
)


def validate_entry(text: str) -> str:
    """Validate that the entry is one non-empty sentence within the competition limits."""
    normalized = text.strip()
    if not normalized:
        raise ValueError("Entry text must not be empty.")
    if len(normalized.split()) > MAX_WORDS:
        raise ValueError(f"Entry exceeds {MAX_WORDS} words.")
    if len(normalized) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters.")
    if normalized.count(".") != 1 or not normalized.endswith("."):
        raise ValueError("Entry must be a single sentence ending with one period.")
    return normalized


def write_entry(
    text: str = EXCUSE,
    paths: Tuple[Path, ...] = OUTPUT_PATHS,
) -> Optional[Path]:
    """Write validated UTF-8 entry text to the first writable path in fallback order."""
    validated = validate_entry(text)
    for path in paths:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(validated, encoding="utf-8")
            return path
        except OSError:
            # Skip read-only or unavailable mount targets and try the next fallback.
            continue
    return None


def main() -> None:
    """Write the entry to the first available output path or fail loudly."""
    output_path = write_entry()
    if output_path is None:
        raise RuntimeError("Failed to write entry.txt to any configured output path.")


if __name__ == "__main__":
    main()
