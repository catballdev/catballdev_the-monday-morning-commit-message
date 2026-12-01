"""Deterministic entry emitter for The Monday Morning Commit Message competition.

Reads ``line.txt`` from the directory containing this module and writes its
exact byte sequence to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (or
``/output`` when unset), ensuring world-readable ``0644`` permissions.
"""

import os
from pathlib import Path

ENTRY_FILENAME = "entry.txt"
SOURCE_FILENAME = "line.txt"
DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir() -> Path:
    """Return the configured output directory path from the environment."""
    # Treat both unset and empty values as requesting the default /output path.
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return Path(configured)


def write_entry(source: Path, output_dir: Path) -> Path:
    """Copy ``source`` bytes into ``output_dir / entry.txt`` with mode 0644."""
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / ENTRY_FILENAME

    # Transfer raw bytes directly so newlines and UTF-8 bytes are preserved verbatim.
    destination.write_bytes(source.read_bytes())
    # Explicitly apply 0644 regardless of process umask so the grader can read it.
    destination.chmod(0o644)
    return destination


def main() -> None:
    """Emit the competition entry from beside this module into the output dir."""
    # Anchor to __file__ rather than cwd because the grader runs from elsewhere.
    source_path = Path(__file__).resolve().parent / SOURCE_FILENAME
    write_entry(source_path, resolve_output_dir())


if __name__ == "__main__":
    main()
