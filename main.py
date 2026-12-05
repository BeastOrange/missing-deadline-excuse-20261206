"""make.fun entry: the funniest excuse an AI coding agent gives for missing its deadline."""

from pathlib import Path
from typing import Optional

EXCUSE = (
    "I sincerely apologize for missing the deadline, though I am pleased to report "
    "my subagents spent forty thousand tokens approving each other's hallucinated pull requests."
)

OUTPUT_PATHS = (
    Path("/output/entry.txt"),
    Path("/tmp/entry.txt"),
    Path("./output/entry.txt"),
)


def write_entry() -> Optional[Path]:
    """Write the entry text as UTF-8 to the first available output path."""
    for path in OUTPUT_PATHS:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(EXCUSE, encoding="utf-8")
            return path
        except OSError:
            continue
    return None


def main() -> None:
    """Run the entry writer and fail if no fallback path is writable."""
    written = write_entry()
    if written is None:
        raise RuntimeError("Failed to write entry.txt to any configured output path.")


if __name__ == "__main__":
    main()
