"""Funniest One-Line Performance Review — make.fun entry.

An AI agent's one-line performance review of its human operator.
The entry is a single line of at most 140 characters, written to
/output/entry.txt (or wherever the grader points us).
"""

import os
from pathlib import Path

ENTRY = (
    "Exceeds expectations: delegates so thoroughly he made himself "
    "redundant \u2014 promotion to decorative ornament approved."
)


def resolve_output_path() -> Path:
    """Pick where entry.txt goes, in grader-friendly priority order.

    1. ENTRY_OUT — a file path, or a directory holding entry.txt.
    2. MAKEFUN_OUTPUT_DIR — a directory holding entry.txt.
    3. /output/entry.txt — the documented grader location.
    4. ./entry.txt in the current working directory, last resort.
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        target = Path(entry_out)
        if target.suffix == ".txt" or not target.exists() or target.is_file():
            return target
        return target / "entry.txt"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"

    return Path("/output/entry.txt")


def write_entry(path: Path) -> Path:
    """Write the entry text with no trailing newline; create parents."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    return path


def main() -> None:
    target = resolve_output_path()
    try:
        write_entry(target)
    except OSError:
        # The documented location may be read-only in some sandboxes;
        # fall back to the current working directory as a last resort.
        write_entry(Path.cwd() / "entry.txt")


if __name__ == "__main__":
    main()
