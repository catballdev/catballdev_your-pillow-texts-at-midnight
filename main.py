"""Entry runner for 'Your Pillow Texts You at Midnight' on make.fun.

Reads line.txt relative to this script and deterministically writes its bytes
to entry.txt in the target output directory with world-readable permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    # Prefer MAKEFUN_OUTPUT_DIR when non-empty; otherwise fall back to /output.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt verbatim to <output_dir>/entry.txt with mode 0644."""
    # Resolve line.txt relative to this file so execution works from any cwd.
    source_path = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = source_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "entry.txt"
    output_file.write_bytes(entry_bytes)
    # Enforce 0644 so the grader can always read entry.txt regardless of umask.
    os.chmod(output_file, 0o644)


if __name__ == "__main__":
    main()
