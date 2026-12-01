"""Copy the bundled line.txt file into the configured output directory."""

from pathlib import Path
import os


def main() -> None:
    """Write line.txt to entry.txt in the configured output directory."""
    # Resolve the source relative to this script so it does not depend on the
    # current working directory.
    source = Path(__file__).resolve().parent / "line.txt"

    # Allow the output location to be overridden through the environment.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    # Copy the file contents exactly, without any text decoding or newline
    # translation.
    destination = output_dir / "entry.txt"
    destination.write_bytes(source.read_bytes())

    # Apply the required permissions to the copied file.
    destination.chmod(0o644)


if __name__ == "__main__":
    main()
